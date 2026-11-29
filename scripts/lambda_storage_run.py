#!/usr/bin/env python3
"""
Price encoding plus battery storage: IEEE 30-bus, 70% RE, deterministic, 10 seeds, four algorithms.
Decision vector: 24 hourly prices and one weight (price encoding) plus 24 hourly net storage powers (49 variables).
Battery as in the storage pilot: 10% of peak demand, 4 h, 90% round trip. Restartable.
Usage: python scripts/lambda_storage_run.py [n_workers]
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

PEN, RUNS = 70, list(range(10))
ORDER = ['HADE-NS', 'NSGA-II', 'MOPSO', 'MOEA/D']
OUT_DIR = os.path.join(ROOT, 'results', 'lambda_storage_pilot')
OUT_FILE = os.path.join(OUT_DIR, 'fronts_lambda_storage_30_70_10seeds.json')
ETA = float(np.sqrt(0.90))


def storage():
    peak = ms.SYSTEMS['30'].demand().max()
    return {'p_s': 0.10 * peak, 'e_max': 0.40 * peak, 'eta': ETA}


def register(price, battery):
    base = ms.SYSTEMS['30']
    key = '30' + ('lambda' if price else '') + ('storage' if battery else '')
    ms.SYSTEMS[key] = ms.System(base.name, base._mod, base.pop_size, base.n_gen,
                                decoder={'s': coefficient_scale('30')} if price else None,
                                storage=storage() if battery else None)
    return key


def run_one(args):
    alg, run_id = args
    seed = run_id * 1000 + PEN * 10
    r = algs.run(register(True, True), alg, PEN, False, seed)
    return alg, run_id, {'seed': seed, 'front': r['F'].tolist(), 'cv': r['cv'].tolist(), 'time': r['time'],
                         'nfe': r['nfe'], 'n_gen': r['n_gen']}


def checks():
    """Each existing code path must reproduce a saved run bit-for-bit."""
    def same(saved, key, alg, pen):
        r = algs.run(key, alg, pen, False, saved['seed'])
        return bool(np.array_equal(np.array(saved['front']), r['F']) and saved['nfe'] == r['nfe'])

    with open(os.path.join(ROOT, 'results', 'fronts_30_unified_v2.json')) as fh:
        convex = same(json.load(fh)['Low (30%)|Deterministic|HADE-NS'][0], '30', 'HADE-NS', 30)
    with open(os.path.join(ROOT, 'results', 'lambda_pilot', 'fronts_lambda_30_deterministic_30seeds.json')) as fh:
        price = same(json.load(fh)['runs']['Ultra-High (70%)|Deterministic|MOPSO (price encoding)']['0'], register(True, False), 'MOPSO', 70)
    with open(os.path.join(ROOT, 'results', 'flexibility_pilot', 'fronts_storage_30_70_10seeds.json')) as fh:
        batt = same(json.load(fh)['HADE-NS'][0], register(False, True), 'HADE-NS', 70)
    return {'convex default path': convex, 'price encoding without storage': price, 'storage without price encoding': batt}


def exact_and_representable():
    """Exact optimum with the battery, and how close the 49-variable encoding can get to it by construction."""
    warnings.filterwarnings('ignore')
    import flex_exact as fx
    from lambda_representable import construct
    S, st = ms.SYSTEMS['30'], storage()
    E_price = ms.SYSTEMS[register(True, False)]
    C = ms.SYSTEMS[register(True, True)]
    D, R = S.demand(), S.re_avail(PEN)
    out = {}
    for k, (name, w) in enumerate((('cost', 1.0), ('emission', 0.0), ('curtailment', 1.0))):
        r = fx.solve_one(S, PEN, (st['p_s'], st['e_max']), 1.0, name)
        x = np.concatenate([construct(E_price, r['P'].sum(axis=0) if name != 'curtailment' else r['P'].sum(axis=0), w), r['s']])
        x = C.repair(x, D, R)[0]
        o, cv = C.evaluate(x, D, R, False, 0)
        out[name] = {'exact': float(r[name]), 'method': r['method'], 'construction': float(o[0, k]), 'construction_cv': float(cv[0])}
    return out


def main():
    n_workers = int(sys.argv[1]) if len(sys.argv) > 1 else max(1, (os.cpu_count() or 2) - 1)
    os.makedirs(OUT_DIR, exist_ok=True)
    c = checks()
    print('reproduction checks:', c, flush=True)
    if not all(c.values()):
        sys.exit(1)
    data = {'storage': storage(), 'emission_scale_s': coefficient_scale('30'), 'checks': c, 'runs': {}}
    if os.path.exists(OUT_FILE):
        with open(OUT_FILE) as fh:
            data = json.load(fh)
    if 'exact' not in data:
        data['exact'] = exact_and_representable()
        print('exact optimum with storage and construction in the encoding:', data['exact'], flush=True)
    todo = [(a, r) for a in ORDER for r in RUNS if str(r) not in data['runs'].get(a, {})]
    print(f'{40 - len(todo)} runs saved, {len(todo)} to do', flush=True)
    t0, last = time.time(), time.time()
    with Pool(n_workers) as pool:
        for n, (alg, run_id, r) in enumerate(pool.imap_unordered(run_one, todo, chunksize=1), 1):
            data['runs'].setdefault(alg, {})[str(run_id)] = r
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
