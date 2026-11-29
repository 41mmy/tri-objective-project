#!/usr/bin/env python3
"""
Tiny metaheuristic check with storage: MOPSO and HADE-NS, 3 seeds, one case, main-study budget.
Usage: python scripts/flex_pilot.py <30|118> <penetration> [power fraction] [hours] [output tag]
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
sys.path.insert(0, os.path.join(ROOT, 'scripts'))
import moeld_algorithms as algs
import moeld_systems as ms
import flex_exact as fx

SCENARIO = {30: 'Low (30%)', 50: 'High (50%)', 70: 'Ultra-High (70%)'}
ALGS, RUNS = ['MOPSO', 'HADE-NS'], [0, 1, 2]


def register(system, frac, hours):
    base = ms.SYSTEMS[system]
    p_s = frac * base.demand().max()
    storage = {'p_s': p_s, 'e_max': p_s * hours, 'eta': fx.ETA}
    key = f'{system}flex'
    ms.SYSTEMS[key] = ms.System(base.name + ' + storage', base._mod, base.pop_size, base.n_gen, storage=storage)
    return key, storage


def run_one(args):
    system, frac, hours, alg, pen, run_id = args
    key, _ = register(system, frac, hours)
    seed = run_id * 1000 + pen * 10
    r = algs.run(key, alg, pen, False, seed)
    return alg, run_id, {'seed': seed, 'front': r['F'].tolist(), 'cv': r['cv'].tolist(), 'time': r['time'],
                         'nfe': r['nfe']}


def main():
    system, pen = sys.argv[1], int(sys.argv[2])
    frac = float(sys.argv[3]) if len(sys.argv) > 3 else 0.10
    hours = float(sys.argv[4]) if len(sys.argv) > 4 else 4
    name = 'metaheuristic_check' + (f'_{sys.argv[5]}' if len(sys.argv) > 5 else '')
    key, storage = register(system, frac, hours)
    S, base = ms.SYSTEMS[key], ms.SYSTEMS[system]
    D, R = S.demand(), S.re_avail(pen)
    out_dir = os.path.join(ROOT, 'results', 'flexibility_pilot')
    os.makedirs(out_dir, exist_ok=True)

    exact, check = {}, []
    st = (storage['p_s'], storage['e_max'])
    for target in fx.OBJECTIVES:
        r = fx.solve_one(base, pen, st, 1.0, target)
        exact[target] = r[target]
        x = np.concatenate([r['P'].ravel(), r['s']])
        obj, cv = S.evaluate(x, D, R, False, 0)
        check.append({'target': target, 'exact': [r['cost'], r['emission'], r['curtailment']],
                      'evaluate': obj[0].tolist(), 'cv': float(cv[0])})
        print(f"exact min {target}: {r[target]:.4f} ({r['method']}); System.evaluate on that solution: "
              f"cost {obj[0, 0]:.4f} emission {obj[0, 1]:.4f} curtailment {obj[0, 2]:.4f} cv {cv[0]:.2e}", flush=True)

    rng = np.random.RandomState(0)
    X = S.repair(rng.uniform(S.LOWER, S.UPPER, (2000, S.DIM)), D, R)
    _, cv = S.evaluate(X, D, R, False, 0)
    print(f"repair on 2000 random vectors: {np.mean(cv <= ms.FEAS_TOL) * 100:.1f}% feasible, max cv {cv.max():.3g}", flush=True)

    with Pool(6) as pool:
        res = pool.map(run_one, [(system, frac, hours, a, pen, r) for a in ALGS for r in RUNS])
    with open(os.path.join(ROOT, 'results', f'fronts_{system}_unified_v2.json')) as fh:
        saved = json.load(fh)
    with open(os.path.join(ROOT, 'results', f'gap_to_optimum_{system}.json')) as fh:
        old = json.load(fh)['groups'][f'{SCENARIO[pen]}|Deterministic']['optimum']
    old_cost, old_floor = old['min_cost']['cost'], old['min_curtailment']['curtailment']

    rows = []
    for alg, run_id, r in sorted(res):
        fr = np.array(r['front']).reshape(-1, 3)
        ref = saved[f'{SCENARIO[pen]}|Deterministic|{alg}'][run_id]
        fr0 = np.array(ref['front']).reshape(-1, 3)
        assert ref['seed'] == r['seed']
        rows.append({
            'algorithm': alg, 'seed': r['seed'], 'feasible': bool(len(fr)), 'archive size': len(fr),
            'lowest cost ($)': float(fr[:, 0].min()) if len(fr) else None,
            'cost gap to new optimum (%)': float((fr[:, 0].min() / exact['cost'] - 1) * 100) if len(fr) else None,
            'curtailment above new floor (MWh)': float(fr[:, 2].min() - exact['curtailment']) if len(fr) else None,
            'runtime (s)': r['time'], 'evaluations': r['nfe'],
            'no storage: archive size': len(fr0), 'no storage: lowest cost ($)': float(fr0[:, 0].min()),
            'no storage: cost gap (%)': float((fr0[:, 0].min() / old_cost - 1) * 100),
            'no storage: curtailment above floor (MWh)': float(fr0[:, 2].min() - old_floor),
            'no storage: runtime (s)': ref['time']})
    out = {'system': system, 'penetration': pen, 'storage': storage, 'exact_optimum_with_storage': exact,
           'exact_optimum_without_storage': {'cost': old_cost, 'curtailment': old_floor},
           'exact_solution_in_System_evaluate': check, 'runs': rows, 'fronts': [r for _, _, r in sorted(res)]}
    with open(os.path.join(out_dir, name + '.json'), 'w') as fh:
        json.dump(out, fh, indent=1)
    cols = list(rows[0])
    with open(os.path.join(out_dir, name + '.md'), 'w', encoding='utf-8') as fh:
        fh.write(f"# Metaheuristic check with storage: {base.name}, {pen}% RE, storage {frac * 100:.0f}% of peak / {hours:g} h\n\n")
        fh.write(f"Exact optimum with storage: cost {exact['cost']:,.2f}, emission {exact['emission']:,.4f}, "
                 f"curtailment floor {exact['curtailment']:,.3f}. Without storage: cost {old_cost:,.2f}, floor {old_floor:,.3f}.\n\n")
        fh.write('| ' + ' | '.join(cols) + ' |\n|' + '---|' * len(cols) + '\n')
        for r in rows:
            fh.write('| ' + ' | '.join(f'{r[c]:,.2f}' if isinstance(r[c], float) else str(r[c]) for c in cols) + ' |\n')
    for r in rows:
        print({k: (round(v, 2) if isinstance(v, float) else v) for k, v in r.items()})


if __name__ == '__main__':
    main()
