#!/usr/bin/env python3
"""
Sensitivity of the price encoding to the emission scale s: IEEE 30-bus, deterministic, 30% and 70% RE, 10 seeds.
s values: from the coefficients only (no exact solution), and 0.25x / 4x the value taken from the exact optima.
Restartable. Usage: python scripts/lambda_s_sensitivity.py [n_workers]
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
sys.path.insert(0, os.path.join(ROOT, 'scripts'))
import moeld_algorithms as algs
import moeld_systems as ms
from lambda_run10 import FOUR, RUNS, emission_scale

SCENARIO = {30: 'Low (30%)', 70: 'Ultra-High (70%)'}
OUT_FILE = os.path.join(ROOT, 'results', 'lambda_pilot', 'fronts_lambda_s_sensitivity.json')


def coefficient_scale():
    """Mean marginal cost over mean marginal emission at mid-range output: needs the coefficients only."""
    S = ms.SYSTEMS['30']
    mid = 0.5 * (S.P_MIN + S.P_MAX)
    return float(np.mean(S.COST[1] + 2 * S.COST[2] * mid) / np.mean(S.EMIT[1] + 2 * S.EMIT[2] * mid))


def scales(pen):
    s0 = emission_scale(pen)
    return {'coefficients': coefficient_scale(), '0.25x': 0.25 * s0, '4x': 4 * s0}


def run_one(args):
    tag, s, alg, pen, run_id = args
    base, key = ms.SYSTEMS['30'], f'30lambda{pen}{tag}'
    ms.SYSTEMS[key] = ms.System(base.name + ' (price encoding)', base._mod, base.pop_size, base.n_gen, decoder={'s': s})
    seed = run_id * 1000 + pen * 10
    r = algs.run(key, alg, pen, False, seed)
    return f'{SCENARIO[pen]}|Deterministic|{alg}|{tag}', run_id, {
        'seed': seed, 's': s, 'front': r['F'].tolist(), 'cv': r['cv'].tolist(), 'time': r['time'], 'nfe': r['nfe']}


def main():
    n_workers = int(sys.argv[1]) if len(sys.argv) > 1 else max(1, (os.cpu_count() or 2) - 1)
    data = {'scales': {str(p): {**scales(p), '1x (exact optima)': emission_scale(p)} for p in SCENARIO}, 'runs': {}}
    if os.path.exists(OUT_FILE):
        with open(OUT_FILE) as fh:
            data = json.load(fh)
    print('emission scales:', data['scales'], flush=True)
    tasks = [(tag, s, a, pen, r) for a in FOUR for pen in SCENARIO for tag, s in scales(pen).items() for r in RUNS]
    todo = [t for t in tasks if str(t[4]) not in data['runs'].get(f'{SCENARIO[t[3]]}|Deterministic|{t[2]}|{t[0]}', {})]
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
