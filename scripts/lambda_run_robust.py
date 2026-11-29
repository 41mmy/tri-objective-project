#!/usr/bin/env python3
"""
Price encoding, Robust mode, 10 seeds: four algorithms and random search, 30% / 50% / 70% RE.
Emission scale s from the coefficients only. Restartable. Usage: python scripts/lambda_run_robust.py <30|118> [n_workers]
"""
import os
os.environ.setdefault('OMP_NUM_THREADS', '1')
os.environ.setdefault('OPENBLAS_NUM_THREADS', '1')
os.environ.setdefault('MKL_NUM_THREADS', '1')

import json
import sys
import time
from multiprocessing import Pool

import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'simulation'))
import moeld_algorithms as algs
import moeld_baselines  # noqa: F401  (registers 'Random search')
import moeld_systems as ms

SCENARIO = {30: 'Low (30%)', 50: 'High (50%)', 70: 'Ultra-High (70%)'}
RUNS = list(range(10))
FOUR = ['MOEA/D', 'HADE-NS', 'NSGA-II', 'MOPSO']


def coefficient_scale(system):
    S = ms.SYSTEMS[system]
    mid = 0.5 * (S.P_MIN + S.P_MAX)
    return float(np.mean(S.COST[1] + 2 * S.COST[2] * mid) / np.mean(S.EMIT[1] + 2 * S.EMIT[2] * mid))


def run_one(args):
    system, label, alg, encoded, pen, run_id = args
    key = system
    if encoded:
        base, key = ms.SYSTEMS[system], f'{system}lambda'
        ms.SYSTEMS[key] = ms.System(base.name + ' (price encoding)', base._mod, base.pop_size, base.n_gen,
                                    decoder={'s': coefficient_scale(system)})
    seed = run_id * 1000 + pen * 10 + 1
    r = algs.run(key, alg, pen, True, seed)
    return f'{SCENARIO[pen]}|Robust|{label}', run_id, {
        'seed': seed, 'front': r['F'].tolist(), 'cv': r['cv'].tolist(), 'time': r['time'], 'nfe': r['nfe'],
        'n_gen': r['n_gen']}


def main():
    system = sys.argv[1]
    n_workers = int(sys.argv[2]) if len(sys.argv) > 2 else max(1, (os.cpu_count() or 2) - 1)
    out_file = os.path.join(ROOT, 'results', 'lambda_pilot', f'fronts_lambda_{system}_robust_10seeds.json')
    data = {'system': system, 'emission_scale_s': coefficient_scale(system), 'runs': {}}
    if os.path.exists(out_file):
        with open(out_file) as fh:
            data = json.load(fh)
    tasks = [(system, f'{a} (price encoding)', a, True, pen, r) for a in FOUR for pen in SCENARIO for r in RUNS]
    tasks += [(system, 'Random search (price encoding)', 'Random search', True, pen, r) for pen in SCENARIO for r in RUNS]
    tasks += [(system, 'Random search (original space)', 'Random search', False, pen, r) for pen in SCENARIO for r in RUNS]
    todo = [t for t in tasks if str(t[5]) not in data['runs'].get(f'{SCENARIO[t[4]]}|Robust|{t[1]}', {})]
    print(f'system {system}, s = {data["emission_scale_s"]:.3f}; {len(tasks) - len(todo)} runs already saved, {len(todo)} to do', flush=True)
    t0, last = time.time(), time.time()
    with Pool(n_workers) as pool:
        for n, (key, run_id, r) in enumerate(pool.imap_unordered(run_one, todo, chunksize=1), 1):
            data['runs'].setdefault(key, {})[str(run_id)] = r
            if time.time() - last > 60 or n == len(todo):
                with open(out_file + '.tmp', 'w') as fh:
                    json.dump(data, fh)
                os.replace(out_file + '.tmp', out_file)
                last = time.time()
                print(f'{n}/{len(todo)} runs done, {(time.time() - t0) / 60:.1f} min', flush=True)
    print(f'Saved {out_file}')


if __name__ == '__main__':
    main()
