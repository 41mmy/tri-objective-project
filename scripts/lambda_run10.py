#!/usr/bin/env python3
"""
Price encoding, 10 seeds: four algorithms and random search, IEEE 30-bus, deterministic, 30% / 50% / 70% RE.
Restartable. Usage: python scripts/lambda_run10.py [n_workers]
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
import moeld_algorithms as algs
import moeld_baselines  # noqa: F401  (registers 'Random search')
import moeld_systems as ms

SCENARIO = {30: 'Low (30%)', 50: 'High (50%)', 70: 'Ultra-High (70%)'}
RUNS = list(range(10))
FOUR = ['MOEA/D', 'HADE-NS', 'NSGA-II', 'MOPSO']
OUT_FILE = os.path.join(ROOT, 'results', 'lambda_pilot', 'fronts_lambda_10seeds.json')


def emission_scale(pen):
    with open(os.path.join(ROOT, 'results', 'gap_to_optimum_30.json')) as fh:
        o = json.load(fh)['groups'][f'{SCENARIO[pen]}|Deterministic']['optimum']
    return ((o['min_emission']['cost'] - o['min_cost']['cost'])
            / (o['min_cost']['emission'] - o['min_emission']['emission']))


def run_one(args):
    label, alg, encoded, pen, run_id = args
    key = '30'
    if encoded:
        base, key = ms.SYSTEMS['30'], f'30lambda{pen}'
        ms.SYSTEMS[key] = ms.System(base.name + ' (price encoding)', base._mod, base.pop_size, base.n_gen,
                                    decoder={'s': emission_scale(pen)})
    seed = run_id * 1000 + pen * 10
    r = algs.run(key, alg, pen, False, seed)
    return f'{SCENARIO[pen]}|Deterministic|{label}', run_id, {
        'seed': seed, 'front': r['F'].tolist(), 'cv': r['cv'].tolist(), 'time': r['time'], 'nfe': r['nfe'],
        'n_gen': r['n_gen']}


def main():
    n_workers = int(sys.argv[1]) if len(sys.argv) > 1 else max(1, (os.cpu_count() or 2) - 1)
    data = {'emission_scale_s': {str(p): emission_scale(p) for p in SCENARIO}, 'runs': {}}
    if os.path.exists(OUT_FILE):
        with open(OUT_FILE) as fh:
            data = json.load(fh)
    tasks = [(f'{a} (price encoding)', a, True, pen, r) for a in FOUR for pen in SCENARIO for r in RUNS]
    tasks += [('Random search (price encoding)', 'Random search', True, pen, r) for pen in SCENARIO for r in RUNS]
    tasks += [('Random search (original space)', 'Random search', False, pen, r) for pen in SCENARIO for r in RUNS]
    todo = [t for t in tasks if str(t[4]) not in data['runs'].get(f'{SCENARIO[t[3]]}|Deterministic|{t[0]}', {})]
    print(f'{len(tasks) - len(todo)} runs already saved, {len(todo)} to do', flush=True)
    t0, last = time.time(), time.time()
    with Pool(n_workers) as pool:
        for n, (key, run_id, r) in enumerate(pool.imap_unordered(run_one, todo, chunksize=1), 1):
            data['runs'].setdefault(key, {})[str(run_id)] = r
            if time.time() - last > 60 or n == len(todo):
                with open(OUT_FILE + '.tmp', 'w') as fh:
                    json.dump(data, fh)
                os.replace(OUT_FILE + '.tmp', OUT_FILE)
                last = time.time()
                print(f'{n}/{len(todo)} runs done, {(time.time() - t0) / 60:.1f} min', flush=True)
    print(f'Saved {OUT_FILE}')


if __name__ == '__main__':
    main()
