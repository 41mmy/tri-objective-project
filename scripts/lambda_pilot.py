#!/usr/bin/env python3
"""
Smoke test of the price (lambda) encoding and of random search: IEEE 30-bus, deterministic, 30% and 70% RE, runs 0-2.
Usage: python scripts/lambda_pilot.py [n_workers]
"""
import os
os.environ.setdefault('OMP_NUM_THREADS', '1')
os.environ.setdefault('OPENBLAS_NUM_THREADS', '1')
os.environ.setdefault('MKL_NUM_THREADS', '1')

import json
import sys
from multiprocessing import Pool

import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'simulation'))
import moeld_algorithms as algs
import moeld_baselines  # noqa: F401  (registers 'Random search')
import moeld_systems as ms

SCENARIO = {30: 'Low (30%)', 70: 'Ultra-High (70%)'}
RUNS = [0, 1, 2]
FOUR = ['MOEA/D', 'HADE-NS', 'NSGA-II', 'MOPSO']
OUT = os.path.join(ROOT, 'results', 'lambda_pilot')


def emission_scale(pen):
    """s = cost range / emission range between the exact least-cost and least-emission solutions."""
    with open(os.path.join(ROOT, 'results', 'gap_to_optimum_30.json')) as fh:
        o = json.load(fh)['groups'][f'{SCENARIO[pen]}|Deterministic']['optimum']
    return ((o['min_emission']['cost'] - o['min_cost']['cost'])
            / (o['min_cost']['emission'] - o['min_emission']['emission']))


def register(pen):
    base = ms.SYSTEMS['30']
    key = f'30lambda{pen}'
    ms.SYSTEMS[key] = ms.System(base.name + ' (price encoding)', base._mod, base.pop_size, base.n_gen,
                                decoder={'s': emission_scale(pen)})
    return key


def run_one(args):
    label, alg, encoded, pen, run_id = args
    key = register(pen) if encoded else '30'
    seed = run_id * 1000 + pen * 10
    r = algs.run(key, alg, pen, False, seed)
    return label, pen, run_id, {'seed': seed, 'front': r['F'].tolist(), 'cv': r['cv'].tolist(), 'time': r['time'],
                                'nfe': r['nfe'], 'n_gen': r['n_gen']}


def reproduces(alg):
    with open(os.path.join(ROOT, 'results', 'fronts_30_unified_v2.json')) as fh:
        saved = json.load(fh)[f'Low (30%)|Deterministic|{alg}'][0]
    r = algs.run('30', alg, 30, False, saved['seed'])
    return np.array_equal(np.array(saved['front']), r['F']) and saved['nfe'] == r['nfe']


def main():
    n_workers = int(sys.argv[1]) if len(sys.argv) > 1 else max(1, (os.cpu_count() or 2) - 1)
    os.makedirs(OUT, exist_ok=True)
    for alg in ('HADE-NS', 'MOPSO'):
        same = reproduces(alg)
        print(f"default code path, {alg} 30-bus 30% seed 300: {'bit-identical to the saved v2 run' if same else 'DIFFERENT'}",
              flush=True)
        if not same:
            sys.exit(1)
    tasks = [(f'{a} (price encoding)', a, True, pen, r) for a in FOUR for pen in SCENARIO for r in RUNS]
    tasks += [('Random search (original space)', 'Random search', False, pen, r) for pen in SCENARIO for r in RUNS]
    tasks += [('Random search (price encoding)', 'Random search', True, pen, r) for pen in SCENARIO for r in RUNS]
    with Pool(n_workers) as pool:
        res = pool.map(run_one, tasks, chunksize=1)
    out = {'emission_scale_s': {str(pen): emission_scale(pen) for pen in SCENARIO}, 'runs': {}}
    for label, pen, run_id, r in sorted(res, key=lambda y: (y[0], y[1], y[2])):
        out['runs'].setdefault(f'{SCENARIO[pen]}|Deterministic|{label}', []).append(r)
        print(f"{pen}% {label} seed {r['seed']}: lowest cost {min(p[0] for p in r['front']) if r['front'] else float('nan'):.1f}, "
              f"archive {len(r['front'])}, evaluations {r['nfe']}, {r['time']:.0f} s", flush=True)
    with open(os.path.join(OUT, 'runs.json'), 'w') as fh:
        json.dump(out, fh)
    print('emission scale s:', out['emission_scale_s'])


if __name__ == '__main__':
    main()
