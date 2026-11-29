#!/usr/bin/env python3
"""
Smoke test of HADE-NS-LS: IEEE 30-bus, deterministic, 30% and 70% RE, seeds of runs 0-2.
Usage: python scripts/hybrid_pilot.py <tag> <tchebycheff|weighted_sum> [K] [m] [S] [steps for the two extreme points, pure objective]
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
import moeld_hybrid as hybrid

SCENARIO = {30: 'Low (30%)', 70: 'Ultra-High (70%)'}
RUNS = [0, 1, 2]
OUT = os.path.join(ROOT, 'results', 'hybrid_pilot')


def run_one(args):
    pen, run_id, kind, K, m, S, E = args
    seed = run_id * 1000 + pen * 10
    r = hybrid.hade_ns_ls(algs.Problem('30', pen, False), seed, ls_every=K, ls_points=m, ls_steps=S, scalarisation=kind,
                          extreme_steps=E)
    keep = ('time', 'nfe', 'n_gen', 'de_evals', 'ls_evals', 'ls_events', 'ls_starts', 'ls_starts_improved',
            'ls_steps_accepted')
    return pen, run_id, {'seed': seed, 'front': r['F'].tolist(), 'cv': r['cv'].tolist(), **{k: r[k] for k in keep}}


def original_reproduces():
    with open(os.path.join(ROOT, 'results', 'fronts_30_unified_v2.json')) as fh:
        saved = json.load(fh)['Low (30%)|Deterministic|HADE-NS'][0]
    r = algs.run('30', 'HADE-NS', 30, False, saved['seed'])
    return np.array_equal(np.array(saved['front']), r['F']) and saved['nfe'] == r['nfe']


def main():
    tag, kind = sys.argv[1], sys.argv[2]
    K, m, S = (int(sys.argv[i]) if len(sys.argv) > i else d for i, d in ((3, 15), (4, 3), (5, 3)))
    E = int(sys.argv[6]) if len(sys.argv) > 6 else None
    os.makedirs(OUT, exist_ok=True)
    same = original_reproduces()
    print(f"original HADE-NS, 30-bus 30% seed 300: {'bit-identical to the saved v2 run' if same else 'DIFFERENT'}", flush=True)
    if not same:
        sys.exit(1)
    with Pool(6) as pool:
        res = pool.map(run_one, [(pen, r, kind, K, m, S, E) for pen in SCENARIO for r in RUNS])
    out = {'setting': {'tag': tag, 'scalarisation': kind, 'K': K, 'm': m, 'S': S, 'extreme_steps_pure_objective': E, 'fd_step': hybrid.FD_STEP},
           'budget': algs.SYSTEMS['30'].budget, 'original_hade_ns_reproduces': same, 'runs': {}}
    for pen, run_id, r in sorted(res, key=lambda y: (y[0], y[1])):
        out['runs'].setdefault(f'{SCENARIO[pen]}|Deterministic', []).append(r)
        print(f"{pen}% seed {r['seed']}: evaluations {r['nfe']} (DE {r['de_evals']}, local search {r['ls_evals']} = "
              f"{100 * r['ls_evals'] / r['nfe']:.1f}%), generations {r['n_gen']}, searches {r['ls_starts']}, "
              f"accepted steps {r['ls_steps_accepted']}, lowest cost {min(p[0] for p in r['front']):.1f}, "
              f"archive {len(r['front'])}, {r['time']:.0f} s", flush=True)
    with open(os.path.join(OUT, f'runs_{tag}.json'), 'w') as fh:
        json.dump(out, fh)


if __name__ == '__main__':
    main()
