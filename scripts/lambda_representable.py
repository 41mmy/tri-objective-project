#!/usr/bin/env python3
"""
How close to the exact optimum can the 25-variable price encoding get? Two upper bounds on the best representable cost
(and emission) per scenario:
  construction : hourly prices chosen so that the decoded thermal total equals that of the exact optimum (w = 1 or 0);
  search       : a long single-objective differential-evolution run in the 25 variables, started from the construction.
Both are evaluated with the normal decode -> repair -> evaluate chain and must be feasible.
Usage: python scripts/lambda_representable.py [n_workers]
"""
import os
os.environ.setdefault('OMP_NUM_THREADS', '1')
os.environ.setdefault('OPENBLAS_NUM_THREADS', '1')
os.environ.setdefault('MKL_NUM_THREADS', '1')

import json
import sys
import warnings
from multiprocessing import Pool

import cvxpy as cp
import numpy as np
from scipy.optimize import differential_evolution, minimize

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'simulation'))
sys.path.insert(0, os.path.join(ROOT, 'scripts'))
import moeld_systems as ms
from gap_to_optimum import dispatch_model
from lambda_run30 import coefficient_scale

SCENARIO = {30: 'Low (30%)', 50: 'High (50%)', 70: 'Ultra-High (70%)'}
OUT = os.path.join(ROOT, 'results', 'lambda_pilot')
PENALTY = 1e6


def encoded(system):
    base = ms.SYSTEMS[system]
    return ms.System(base.name + ' (price encoding)', base._mod, base.pop_size, base.n_gen,
                     decoder={'s': coefficient_scale(system)})


def construct(E, totals, w):
    """Prices (as u in [0, 1]) whose decoded thermal total matches `totals` hour by hour, by bisection."""
    lo, hi = np.zeros(E.HOURS), np.ones(E.HOURS)
    for _ in range(60):
        mid = 0.5 * (lo + hi)
        tot = E.decode(np.concatenate([mid, [w]])).reshape(E.N_GEN, E.HOURS).sum(axis=0)
        low = tot < totals
        lo, hi = np.where(low, mid, lo), np.where(low, hi, mid)
    return np.concatenate([0.5 * (lo + hi), [w]])


def one_group(args):
    warnings.filterwarnings('ignore')
    system, pen, mode = args
    robust = mode == 'Robust'
    S, E = ms.SYSTEMS[system], encoded(system)
    P, cons, f, D, re_avail, re_eff = dispatch_model(S, pen, robust)
    gamma = ms.GAMMA if robust else 0
    out = {'system': system, 'group': f'{SCENARIO[pen]}|{mode}'}
    for k, (name, w) in enumerate((('cost', 1.0), ('emission', 0.0))):
        cp.Problem(cp.Minimize(f[name]), cons).solve(solver=cp.CLARABEL)
        p_star = np.clip(P.value, S.P_MIN[:, None], S.P_MAX[:, None])
        o_star, cv_star = S.evaluate(p_star.reshape(1, -1), D, re_avail, robust, gamma)
        best = float(o_star[0, k])
        ramp_slack = S.RAMP[:, None] - np.abs(np.diff(p_star, axis=1))
        interior = (p_star > S.P_MIN[:, None] + 1e-3) & (p_star < S.P_MAX[:, None] - 1e-3)
        coef = S.COST if name == 'cost' else S.EMIT
        marg = coef[1][:, None] + 2 * coef[2][:, None] * p_star
        spread = [float(np.ptp(marg[interior[:, t], t])) if interior[:, t].sum() > 1 else 0.0 for t in range(S.HOURS)]

        def fun(x):
            X = np.atleast_2d(x.T if x.ndim == 2 else x)
            o, cv = E.evaluate(X, D, re_avail, robust, gamma)
            v = o[:, k] + PENALTY * np.maximum(cv - 0.5 * ms.FEAS_TOL, 0)
            return v if x.ndim == 2 else float(v[0])

        x0 = construct(E, p_star.sum(axis=0), w)
        o0, cv0 = E.evaluate(x0, D, re_avail, robust, gamma)
        res = differential_evolution(fun, [(0.0, 1.0)] * E.DIM, x0=x0, popsize=16, maxiter=1500, tol=0, atol=0,
                                     mutation=(0.4, 0.9), recombination=0.9, seed=1, polish=False, vectorized=True,
                                     updating='deferred', init='sobol')
        pol = minimize(fun, res.x, method='Nelder-Mead', options={'maxfev': 40000, 'xatol': 1e-10, 'fatol': 1e-10})
        x1 = np.clip(pol.x if pol.fun < res.fun else res.x, 0, 1)
        o1, cv1 = E.evaluate(x1, D, re_avail, robust, gamma)
        out[name] = {
            'exact_minimum': best,
            'binding_ramp_limits_at_exact_optimum': int(np.sum(ramp_slack < 1e-3)),
            'largest_marginal_spread_between_interior_units': float(max(spread)),
            'construction': {'value': float(o0[0, k]), 'gap_pct': float(100 * (o0[0, k] / best - 1)), 'cv': float(cv0[0])},
            'search': {'value': float(o1[0, k]), 'gap_pct': float(100 * (o1[0, k] / best - 1)), 'cv': float(cv1[0]),
                       'weight_w': float(x1[-1]), 'evaluations': int(res.nfev * 16 * E.DIM + pol.nfev)},   # one vectorised call = 400 points
        }
        out[name]['best_representable_gap_pct'] = min(v['gap_pct'] for v in (out[name]['construction'], out[name]['search'])
                                                      if v['cv'] <= ms.FEAS_TOL)
    return out


def main():
    n_workers = int(sys.argv[1]) if len(sys.argv) > 1 else 6
    tasks = [(s, pen, mode) for s in ('30', '118') for mode in ('Deterministic', 'Robust') for pen in SCENARIO]
    with Pool(n_workers) as pool:
        res = pool.map(one_group, tasks, chunksize=1)
    alg = {}
    for s in ('30', '118'):
        for mode in ('deterministic', 'robust'):
            with open(os.path.join(OUT, f'lambda_{s}_{mode}_30seeds.json')) as fh:
                for g, go in json.load(fh)['groups'].items():
                    alg[s, g] = go['medians']
    lines = ['# What the price encoding can represent', '',
             'Upper bounds on the best cost and emission reachable in the 25 price-encoding variables, against the exact optimum. '
             '"Construction" sets each hourly price so that the decoded thermal total equals that of the exact optimum. "Search" is a '
             'single-objective differential-evolution run of about 0.6 million evaluations in the 25 variables, started from the '
             'construction and polished with Nelder-Mead. Both go through the normal decode, repair and evaluate chain; all are feasible.',
             'These are bounds from above: the true best representable value can only be lower.', '',
             '| System | Group | Ramp limits binding at the exact optimum | Cost: construction | Cost: search | Cost: best representable gap | '
             'HADE-NS median cost gap (30 seeds) | MOPSO | MOEA/D | NSGA-II | Emission: best representable gap | HADE-NS median emission gap |',
             '|---|' + '---|' * 11]
    for r in res:
        m = alg[r['system'], r['group']]
        c, e = r['cost'], r['emission']
        lines.append(f"| {ms.SYSTEMS[r['system']].name} | {r['group']} | {c['binding_ramp_limits_at_exact_optimum']} | "
                     f"{c['construction']['gap_pct']:.3f}% | {c['search']['gap_pct']:.3f}% | {c['best_representable_gap_pct']:.3f}% | "
                     + ' | '.join(f"{m[f'{a}|price']['cost gap (%)']:.2f}%" for a in ('HADE-NS', 'MOPSO', 'MOEA/D', 'NSGA-II'))
                     + f" | {e['best_representable_gap_pct']:.3f}% | {m['HADE-NS|price']['emission gap (%)']:.2f}% |")
        print(lines[-1], flush=True)
    with open(os.path.join(OUT, 'lambda_representable.md'), 'w', encoding='utf-8') as fh:
        fh.write('\n'.join(lines) + '\n')
    with open(os.path.join(OUT, 'lambda_representable.json'), 'w') as fh:
        json.dump(res, fh, indent=1)
    bad = [(r['system'], r['group'], n, k) for r in res for n in ('cost', 'emission') for k in ('construction', 'search')
           if r[n][k]['cv'] > ms.FEAS_TOL]
    print('infeasible bound points:', bad)


if __name__ == '__main__':
    main()
