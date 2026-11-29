#!/usr/bin/env python3
"""
Best-compromise solutions (fuzzy membership) and run times, for the main study (original encoding) and the price
encoding, 30 seeds, both systems and modes; the network runs are added when present.
Best compromise of a front: the point with the largest normalised sum of linear memberships (1 at the front's best
value of an objective, 0 at its worst), as is usual in economic-emission dispatch studies.
Usage: python scripts/bcs_runtime.py
"""
import json
import os
import sys
import time
import warnings

import cvxpy as cp
import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'simulation'))
sys.path.insert(0, os.path.join(ROOT, 'scripts'))
import moeld_systems as ms
from gap_to_optimum import dispatch_model
from metrics import ALGORITHMS

OUT = os.path.join(ROOT, 'results', 'bcs_runtime')
SC = {'Low (30%)': 30, 'High (50%)': 50, 'Ultra-High (70%)': 70}
FEAS_TOL = 1e-2


def load(*p):
    with open(os.path.join(ROOT, 'results', *p)) as fh:
        return json.load(fh)


def best_compromise(F):
    lo, hi = F.min(axis=0), F.max(axis=0)
    span = np.where(hi - lo > 0, hi - lo, 1.0)
    mu = np.where(hi - lo > 0, (hi - F) / span, 1.0).sum(axis=1)
    return F[int(np.argmax(mu))]


def front_cost_at(front, e):
    """Least cost on the exact cost-emission front with emission at most e (linear interpolation)."""
    fr = front[np.argsort(front[:, 1])]
    if e <= fr[0, 1]:
        return fr[0, 0]
    if e >= fr[-1, 1]:
        return fr[-1, 0]
    return float(np.interp(e, fr[:, 1], fr[:, 0]))


def runs_for(system, mode, sc, alg, enc, saved, price):
    if enc == 'original':
        return saved[system][f'{sc}|{mode}|{alg}']
    d = price[system, mode]
    return [d[f'{sc}|{mode}|{alg} (price encoding)'][str(i)] for i in range(30)]


def main():
    warnings.filterwarnings('ignore')
    os.makedirs(OUT, exist_ok=True)
    saved = {s: load(f'fronts_{s}_unified_v2.json') for s in ('30', '118')}
    price = {(s, m): load('lambda_pilot', f'fronts_lambda_{s}_{m.lower()}_30seeds.json')['runs']
             for s in ('30', '118') for m in ('Deterministic', 'Robust')}
    igd = load('igd_plus_30.json')['groups']
    gaps = {s: load(f'gap_to_optimum_{s}.json')['groups'] for s in ('30', '118')}
    out = {'bcs': {}, 'runtime': {}, 'exact_time': {}}
    L = ['# Best-compromise solutions and run times', '',
         'Best compromise (BCS) of each run: the archive point with the largest normalised sum of linear fuzzy memberships. '
         'Medians over 30 seeds. "BCS cost above front" (IEEE 30-bus only) compares the BCS cost with the exact front\'s least cost '
         'at the same or lower emission; NREL-118 has no front (essentially one point), so its BCS is compared with the exact minimum cost.', '']
    for system in ('30', '118'):
        L += [f"## {ms.SYSTEMS[system].name}", '',
              '| Mode | RE | Algorithm | Encoding | BCS cost ($/day) | BCS emission (t/day) | BCS curtailment (MWh) | BCS cost above front / optimum |',
              '|---|---|---|---|---|---|---|---|']
        for mode in ('Deterministic', 'Robust'):
            for sc in SC:
                g = f'{sc}|{mode}'
                front = np.array(igd[g]['exact_front']) if system == '30' else None
                c_star = gaps[system][g]['optimum']['min_cost']['cost']
                for alg in ALGORITHMS:
                    for enc in ('original', 'price'):
                        b, ex = [], []
                        for r in runs_for(system, mode, sc, alg, enc, saved, price):
                            F = np.array(r['front']).reshape(-1, 3)[np.array(r['cv']) <= FEAS_TOL]
                            x = best_compromise(F)
                            b.append(x)
                            ref = front_cost_at(front, x[1]) if front is not None else c_star
                            ex.append(100 * (x[0] / ref - 1))
                        b = np.array(b)
                        m = np.median(b, axis=0)
                        out['bcs'][f'{system}|{g}|{alg}|{enc}'] = {'cost': float(m[0]), 'emission': float(m[1]),
                                                                   'curtailment': float(m[2]), 'cost_above_ref_pct': float(np.median(ex))}
                        L.append(f'| {mode} | {sc} | {alg} | {enc} | {m[0]:,.1f} | {m[1]:,.4f} | {m[2]:,.2f} | {np.median(ex):.2f}% |')
        L.append('')

    # run times and the exact solver
    L += ['## Run times', '', 'Median wall-clock time per run (s), all scenarios and modes, 30 seeds. Runs were executed 6-7 at a time '
          'on an 8-core laptop, so absolute times are indicative. Exact solver: one convex QP for the least-cost dispatch (cvxpy + Clarabel).', '',
          '| System | Algorithm | Original encoding | Price encoding |', '|---|---|---|---|']
    for system in ('30', '118'):
        for alg in ALGORITHMS:
            t = {}
            for enc in ('original', 'price'):
                t[enc] = float(np.median([r['time'] for mode in ('Deterministic', 'Robust') for sc in SC
                                          for r in runs_for(system, mode, sc, alg, enc, saved, price)]))
            out['runtime'][f'{system}|{alg}'] = t
            L.append(f"| {ms.SYSTEMS[system].name} | {alg} | {t['original']:.1f} | {t['price']:.1f} |")
    L += ['', '| System | Exact least-cost QP: median solve time (s) over the six scenario-mode groups |', '|---|---|']
    for system in ('30', '118'):
        S, ts = ms.SYSTEMS[system], []
        for mode in ('Deterministic', 'Robust'):
            for pen in SC.values():
                P, cons, f, *_ = dispatch_model(S, pen, mode == 'Robust')
                t0 = time.time()
                cp.Problem(cp.Minimize(f['cost']), cons).solve(solver=cp.CLARABEL)
                ts.append(time.time() - t0)
        out['exact_time'][system] = float(np.median(ts))
        L.append(f'| {S.name} | {np.median(ts):.2f} |')
    with open(os.path.join(OUT, 'bcs_runtime.md'), 'w', encoding='utf-8') as fh:
        fh.write('\n'.join(L) + '\n')
    with open(os.path.join(OUT, 'bcs_runtime.json'), 'w') as fh:
        json.dump(out, fh, indent=1)
    print('\n'.join(L))


if __name__ == '__main__':
    main()
