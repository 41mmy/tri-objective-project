#!/usr/bin/env python3
"""
Full 30-seed runs of the three positive extensions, runs 0-29, reusing the saved runs 0-9 where the settings are identical.
  C: tuned NSGA-II (eta_m = 5; best setting of the parameter check per system) in the price encoding, all 12 groups;
  B: battery 10% / 4 h at 70% RE on both systems, original and price encoding, four algorithms, deterministic;
  A: IEEE 30-bus with the DC network, original and price encoding, four algorithms, 30/50/70%, deterministic.
Restartable. Usage: python scripts/full_runs.py <C|B|A> [n_workers]
"""
import os
os.environ.setdefault('OMP_NUM_THREADS', '1')
os.environ.setdefault('OPENBLAS_NUM_THREADS', '1')
os.environ.setdefault('MKL_NUM_THREADS', '1')

import json
import sys
import time
from multiprocessing import Pool

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'simulation'))
sys.path.insert(0, os.path.join(ROOT, 'scripts'))
import moeld_algorithms as algs
import moeld_systems as ms
from final_checks_run import storage
from lambda_run30 import coefficient_scale
from network_exact import RE_BUS

SCENARIO = {30: 'Low (30%)', 50: 'High (50%)', 70: 'Ultra-High (70%)'}
RUNS = list(range(30))
FOUR = ['MOEA/D', 'HADE-NS', 'NSGA-II', 'MOPSO']
TUNED = {'30': {'eta_c': 20, 'eta_m': 5, 'pm': 0.1}, '118': {'eta_c': 5, 'eta_m': 5, 'pm': None}}
OUT_DIR = os.path.join(ROOT, 'results', 'full_runs')


def system_key(system, price, battery=False, network=False):
    base = ms.SYSTEMS[system]
    key = system + ('lambda' if price else '') + ('storage' if battery else '') + ('net' if network else '')
    ms.SYSTEMS[key] = ms.System(base.name, base._mod, base.pop_size, base.n_gen,
                                decoder={'s': coefficient_scale(system)} if price else None,
                                storage=storage(system) if battery else None,
                                network={'re_bus': RE_BUS} if network else None)
    return key


def run_one(task):
    label, system, price, battery, network, alg, params, pen, robust, run_id = task
    prob = algs.Problem(system_key(system, price, battery, network), pen, robust)
    seed = run_id * 1000 + pen * 10 + (1 if robust else 0)
    fn = {'HADE-NS': algs.hade_ns, 'NSGA-II': algs.nsga2, 'MOPSO': algs.mopso, 'MOEA/D': algs.moead}[alg]
    r = fn(prob, seed, **params)
    return label, run_id, {'seed': seed, 'front': r['F'].tolist(), 'cv': r['cv'].tolist(), 'time': r['time'], 'nfe': r['nfe']}


def load(*p):
    with open(os.path.join(ROOT, 'results', *p)) as fh:
        return json.load(fh)


def plan(part):
    tasks, reuse = [], {}
    if part == 'C':
        for system in ('30', '118'):
            for mode in ('Deterministic', 'Robust'):
                for pen, sc in SCENARIO.items():
                    lab = f'{system}|{sc}|{mode}|NSGA-II tuned (price encoding)'
                    tasks += [(lab, system, True, False, False, 'NSGA-II', TUNED[system], pen, mode == 'Robust', r) for r in RUNS]
    if part == 'B':
        fc = load('final_checks', 'fronts_final_checks.json')['runs']
        st = load('lambda_storage_pilot', 'fronts_lambda_storage_30_70_10seeds.json')['runs']
        orig30 = load('flexibility_pilot', 'fronts_storage_30_70_10seeds.json')
        for system in ('30', '118'):
            for price in (False, True):
                enc = 'price + battery' if price else 'original + battery'
                for a in FOUR:
                    lab = f'{system}|Ultra-High (70%)|Deterministic|{a}|{enc}'
                    tasks += [(lab, system, price, True, False, a, {}, 70, False, r) for r in RUNS]
                    if system == '118':
                        reuse[lab] = fc[f'2|NREL-118 70%|{enc}|{a}']
                    elif price:
                        reuse[lab] = st[a]
                    else:
                        reuse[lab] = {str(i): r for i, r in enumerate(orig30[a])}
    if part == 'A':
        net = load('network_pilot', 'fronts_network_10seeds.json')['runs']
        for a in FOUR:
            for price in (False, True):
                enc = 'price' if price else 'original'
                for pen, sc in SCENARIO.items():
                    lab = f'30|{sc}|Deterministic|{a}|{enc}'
                    tasks += [(lab, '30', price, False, True, a, {}, pen, False, r) for r in RUNS]
                    reuse[lab] = net[f'{sc}|Deterministic|{a}|{enc}']
    return tasks, reuse


def main():
    part = sys.argv[1]
    n_workers = int(sys.argv[2]) if len(sys.argv) > 2 else max(1, (os.cpu_count() or 2) - 1)
    os.makedirs(OUT_DIR, exist_ok=True)
    out_file = os.path.join(OUT_DIR, f'fronts_{part}.json')
    data = {'part': part, 'tuned_nsga2': TUNED, 'runs': {}}
    if os.path.exists(out_file):
        with open(out_file) as fh:
            data = json.load(fh)
    tasks, reuse = plan(part)
    seeds = {(t[0], str(t[9])): t[9] * 1000 + t[7] * 10 + (1 if t[8] else 0) for t in tasks}
    n_reused = 0
    for lab, runs in reuse.items():
        for i, r in runs.items():
            if (lab, i) in seeds and i not in data['runs'].get(lab, {}):
                assert r['seed'] == seeds[lab, i], (lab, i)
                data['runs'].setdefault(lab, {})[i] = r
                n_reused += 1
    tasks.sort(key=lambda t: t[5] != 'MOEA/D')
    todo = [t for t in tasks if str(t[9]) not in data['runs'].get(t[0], {})]
    print(f'part {part}: {len(tasks)} runs in total, reused {n_reused}, {len(tasks) - len(todo)} saved, {len(todo)} to do', flush=True)
    t0, last = time.time(), time.time()
    with Pool(n_workers) as pool:
        for n, (lab, run_id, r) in enumerate(pool.imap_unordered(run_one, todo, chunksize=1), 1):
            data['runs'].setdefault(lab, {})[str(run_id)] = r
            if time.time() - last > 60 or n == len(todo):
                with open(out_file + '.tmp', 'w') as fh:
                    json.dump(data, fh)
                os.replace(out_file + '.tmp', out_file)
                last = time.time()
                print(f'{n}/{len(todo)} runs done, {(time.time() - t0) / 60:.1f} min', flush=True)
    with open(out_file, 'w') as fh:
        json.dump(data, fh)
    print(f'Saved {out_file}')


if __name__ == '__main__':
    main()
