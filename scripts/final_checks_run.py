#!/usr/bin/env python3
"""
Two closing checks, deterministic, 70% RE, price encoding unless stated:
 1. tuned NSGA-II (best setting of the parameter check) on fresh seeds (runs 10-29) in the three parameter-check cases,
    with default HADE-NS on the same seeds where no saved run exists (IEEE 30-bus with the battery);
 2. NREL-118 with the battery: four algorithms, runs 0-9, in the price encoding and in the original encoding.
Restartable. Usage: python scripts/final_checks_run.py [n_workers]
"""
import os
os.environ.setdefault('OMP_NUM_THREADS', '1')
os.environ.setdefault('OPENBLAS_NUM_THREADS', '1')
os.environ.setdefault('MKL_NUM_THREADS', '1')

import json
import sys
import time
import warnings
from multiprocessing import Pool

import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'simulation'))
sys.path.insert(0, os.path.join(ROOT, 'scripts'))
import moeld_algorithms as algs
import moeld_systems as ms
from lambda_run30 import coefficient_scale

PEN = 70
ETA = float(np.sqrt(0.90))
BEST_NSGA2 = {'IEEE 30-bus 70%': ('30', False, {'eta_c': 20, 'eta_m': 5, 'pm': 0.1}),
              'NREL-118 70%': ('118', False, {'eta_c': 5, 'eta_m': 5, 'pm': None}),
              'IEEE 30-bus 70% + battery': ('30', True, {'eta_c': 20, 'eta_m': 5, 'pm': 0.1})}
FRESH, FIRST = list(range(10, 30)), list(range(10))
ALGS = ['HADE-NS', 'NSGA-II', 'MOPSO', 'MOEA/D']
OUT_DIR = os.path.join(ROOT, 'results', 'final_checks')
OUT_FILE = os.path.join(OUT_DIR, 'fronts_final_checks.json')


def storage(system):
    peak = ms.SYSTEMS[system].demand().max()
    return {'p_s': 0.10 * peak, 'e_max': 0.40 * peak, 'eta': ETA}


def key_for(system, price, battery):
    base = ms.SYSTEMS[system]
    key = system + ('lambda' if price else '') + ('storage' if battery else '')
    ms.SYSTEMS[key] = ms.System(base.name, base._mod, base.pop_size, base.n_gen,
                                decoder={'s': coefficient_scale(system)} if price else None,
                                storage=storage(system) if battery else None)
    return key


def run_one(task):
    label, system, price, battery, alg, params, run_id = task
    prob = algs.Problem(key_for(system, price, battery), PEN, False)
    seed = run_id * 1000 + PEN * 10
    fn = {'HADE-NS': algs.hade_ns, 'NSGA-II': algs.nsga2, 'MOPSO': algs.mopso, 'MOEA/D': algs.moead}[alg]
    r = fn(prob, seed, **params)
    return label, run_id, {'seed': seed, 'front': r['F'].tolist(), 'cv': r['cv'].tolist(), 'time': r['time'], 'nfe': r['nfe']}


def tasks():
    t = []
    for case, (system, battery, params) in BEST_NSGA2.items():
        t += [(f'1|{case}|NSGA-II tuned', system, True, battery, 'NSGA-II', params, r) for r in FRESH]
    t += [('1|IEEE 30-bus 70% + battery|HADE-NS default', '30', True, True, 'HADE-NS', {}, r) for r in FRESH]
    for price in (True, False):
        enc = 'price + battery' if price else 'original + battery'
        t += [(f'2|NREL-118 70%|{enc}|{a}', '118', price, True, a, {}, r) for a in ALGS for r in FIRST]
    return t


def exact_118_battery():
    """Exact optimum of NREL-118 70% with the battery, and its construction in the price + battery encoding."""
    warnings.filterwarnings('ignore')
    import flex_exact as fx
    from lambda_representable import construct
    S, st = ms.SYSTEMS['118'], storage('118')
    E = ms.SYSTEMS[key_for('118', True, False)]
    C = ms.SYSTEMS[key_for('118', True, True)]
    D, R = S.demand(), S.re_avail(PEN)
    out = {}
    for k, (name, w) in enumerate((('cost', 1.0), ('emission', 0.0), ('curtailment', 1.0))):
        r = fx.solve_one(S, PEN, (st['p_s'], st['e_max']), 1.0, name)
        x = C.repair(np.concatenate([construct(E, r['P'].sum(axis=0), w), r['s']]), D, R)[0]
        o, cv = C.evaluate(x, D, R, False, 0)
        out[name] = {'exact': float(r[name]), 'method': r['method'], 'simultaneous': float(r['simultaneous']),
                     'construction': float(o[0, k]), 'construction_cv': float(cv[0])}
        print(name, out[name], flush=True)
    return out


def main():
    n_workers = int(sys.argv[1]) if len(sys.argv) > 1 else max(1, (os.cpu_count() or 2) - 1)
    os.makedirs(OUT_DIR, exist_ok=True)
    data = {'best_nsga2': {c: v[2] for c, v in BEST_NSGA2.items()}, 'storage_118': storage('118'), 'runs': {}}
    if os.path.exists(OUT_FILE):
        with open(OUT_FILE) as fh:
            data = json.load(fh)
    if 'exact_118_battery' not in data:
        data['exact_118_battery'] = exact_118_battery()
        with open(OUT_FILE, 'w') as fh:
            json.dump(data, fh)
    all_t = sorted(tasks(), key=lambda t: t[4] != 'MOEA/D')
    todo = [t for t in all_t if str(t[6]) not in data['runs'].get(t[0], {})]
    print(f'{len(all_t) - len(todo)} of {len(all_t)} saved, {len(todo)} to do', flush=True)
    t0, last = time.time(), time.time()
    with Pool(n_workers) as pool:
        for n, (label, run_id, r) in enumerate(pool.imap_unordered(run_one, todo, chunksize=1), 1):
            data['runs'].setdefault(label, {})[str(run_id)] = r
            if time.time() - last > 60 or n == len(todo):
                with open(OUT_FILE + '.tmp', 'w') as fh:
                    json.dump(data, fh)
                os.replace(OUT_FILE + '.tmp', OUT_FILE)
                last = time.time()
                print(f'{n}/{len(todo)} runs done, {(time.time() - t0) / 60:.1f} min', flush=True)
    with open(OUT_FILE, 'w') as fh:
        json.dump(data, fh)
    print(f'Saved {OUT_FILE}')


if __name__ == '__main__':
    main()
