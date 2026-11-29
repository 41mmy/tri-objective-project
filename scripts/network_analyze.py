#!/usr/bin/env python3
"""
Network runs (IEEE 30-bus, DC losses and line limits, renewable hub at bus 22) against the exact network reference.
Usage: python scripts/network_analyze.py [30]   (30 = the full 30-seed runs of results/full_runs/fronts_A.json)
"""
import json
import os
import sys

import numpy as np
from scipy.stats import mannwhitneyu

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'simulation'))
sys.path.insert(0, os.path.join(ROOT, 'scripts'))
import moeld_systems as ms
from bcs_runtime import best_compromise, front_cost_at
from metrics import ALGORITHMS, cliffs_delta, compare, holm, hv3d, igd_plus, magnitude, rank

OUT = os.path.join(ROOT, 'results', 'network_pilot')
SC = {'Low (30%)': 30, 'High (50%)': 50, 'Ultra-High (70%)': 70}
REF, FEAS_TOL = 1.1, 1e-2
MET = {'cost gap (%)': False, 'emission gap (%)': False, 'curtailment above floor (MWh)': False, 'HV': True, 'IGD+': False,
       'BCS cost above front (%)': False}


def load(*p):
    with open(os.path.join(ROOT, 'results', *p)) as fh:
        return json.load(fh)


def main():
    ex = load('network_pilot', 'exact_network.json')
    full = len(sys.argv) > 1 and sys.argv[1] == '30'
    N = 30 if full else 10
    if full:
        raw = load('full_runs', 'fronts_A.json')['runs']
        data = {'runs': {k.split('|', 1)[1]: v for k, v in raw.items()}}
    else:
        data = load('network_pilot', 'fronts_network_10seeds.json')
    S = ms.SYSTEMS['30']
    copper = load('gap_to_optimum_30.json')['groups']
    med = lambda x: float(np.median(x))
    fm = lambda m, x: f'{x:.3f}' if m in ('HV', 'IGD+') else f'{x:.2f}'
    out = {'groups': {}}
    L = [f'# IEEE 30-bus with the DC network: losses, line limits, renewable hub at bus 22 ({N} seeds, deterministic)', '',
         'Network: MATPOWER IEEE 30-bus branch data (r, x) and the Alsac & Stott line limits; DC power flow (tap ratios ignored); losses '
         'r f^2 on every line; demand spread by the IEEE bus-load shares; wind and solar at one hub at bus 22 (a generator site in MATPOWER '
         'case30; an assumption of this study). Exact reference: convex model with the losses linearised successively until the nonlinear '
         'balance holds (residual below 1e-9 MW). The hub is curtailed when demand is covered or when its injection would overload a line, '
         'in the evaluation shared by both encodings; the price decoder adds loss penalty factors.', '',
         '| RE | Copper plate: least cost / floor | Network: least cost / floor | Losses at least cost (MWh/day) | Binding line-hours at least cost |',
         '|---|---|---|---|---|']
    for sc in SC:
        g = ex['groups'][f'{sc}|Deterministic']
        o = copper[f'{sc}|Deterministic']['optimum']
        L.append(f"| {sc} | {o['min_cost']['cost']:,.2f} / {o['min_curtailment']['curtailment']:.2f} | {g['cost']['cost']:,.2f} / "
                 f"{g['curtailment']['curtailment']:.2f} | {g['cost']['losses_mwh']:.1f} | {g['cost']['binding_line_hours']} |")
    L.append('')
    for sc, pen in SC.items():
        grp = f'{sc}|Deterministic'
        g = ex['groups'][grp]
        ideal = np.array([g['cost']['cost'], g['emission']['emission'], max(g['curtailment']['curtailment'], 0.0)])
        front = np.array(g['front'])
        e_ideal = front.min(axis=0)
        e_span = front.max(axis=0) - e_ideal
        e_span[2] = S.re_avail(pen).sum()
        e_span = np.where(e_span > 0, e_span, 1.0)
        front_n = (front - e_ideal) / e_span
        fronts, bad = {}, 0
        for a in ALGORITHMS:
            for enc in ('original', 'price'):
                rs = data['runs'][f'{grp}|{a}|{enc}']
                fl = []
                for i in range(N):
                    F, cv = np.array(rs[str(i)]['front']).reshape(-1, 3), np.array(rs[str(i)]['cv'])
                    bad += int(np.sum(cv > FEAS_TOL)) + int(np.sum(cv <= FEAS_TOL) == 0)
                    fl.append(F[cv <= FEAS_TOL])
                fronts[a, enc] = fl
        pts = np.vstack([f for v in fronts.values() for f in v if len(f)])
        span = np.where(pts.max(axis=0) - ideal > 0, pts.max(axis=0) - ideal, 1.0)
        below = int(np.sum(pts[:, 0] < ideal[0] - 1e-6) + np.sum(pts[:, 1] < ideal[1] - 1e-9))
        vals = {}
        for k, fl in fronts.items():
            v = {m: [] for m in MET}
            for F in fl:
                if not len(F):
                    for m, hi in MET.items():
                        v[m].append(0.0 if hi else np.inf)
                    continue
                v['cost gap (%)'].append(100 * (F[:, 0].min() / ideal[0] - 1))
                v['emission gap (%)'].append(100 * (F[:, 1].min() / ideal[1] - 1))
                v['curtailment above floor (MWh)'].append(F[:, 2].min() - ideal[2])
                v['HV'].append(hv3d((F - ideal) / span, np.full(3, REF)))
                v['IGD+'].append(igd_plus((F - e_ideal) / e_span, front_n))
                x = best_compromise(F)
                v['BCS cost above front (%)'].append(100 * (x[0] / front_cost_at(front, x[1]) - 1))
            vals[k] = v
        go = {'medians': {f'{a}|{e}': {m: med(vals[a, e][m]) for m in MET} for a, e in vals}, 'infeasible': bad,
              'points_below_exact': below, 'tests_encoding': {}, 'pairs_price': {}, 'ranking': {}}
        L += [f'## {sc}', '', f"Exact: least cost {ideal[0]:,.2f}, least emission {ideal[1]:.4f}, curtailment floor {ideal[2]:.2f} MWh. "
              f"Infeasible archive points or runs: {bad}. Archive points below the exact minimum cost or emission: {below}.", '',
              '| Algorithm | Encoding | ' + ' | '.join(MET) + ' |', '|---|---|' + '---|' * len(MET)]
        for a in ALGORITHMS:
            for e in ('original', 'price'):
                L.append(f'| {a} | {e} | ' + ' | '.join(fm(m, med(vals[a, e][m])) for m in MET) + ' |')
        L += ['', '| Metric | Ranking, original | Ranking, price |', '|---|---|---|']
        for m, hi in MET.items():
            r = {e: rank({a: med(vals[a, e][m]) for a in ALGORITHMS}, hi) for e in ('original', 'price')}
            go['ranking'][m] = r
            L.append(f"| {m} | {' > '.join(r['original'])} | {' > '.join(r['price'])} |")
        L += ['', f'Price against original, same algorithm and seeds (two-sided Mann-Whitney U, n = {N}, Holm over the 4 algorithms):', '',
              '| Metric | Algorithm | Median price | Median original | p (Holm) | Significant | Cliff\'s delta | Better |', '|---|' + '---|' * 7]
        for m, hi in MET.items():
            raw = [mannwhitneyu(vals[a, 'price'][m], vals[a, 'original'][m], alternative='two-sided')[1] for a in ALGORITHMS]
            for a, pa in zip(ALGORITHMS, holm(np.array(raw))):
                d = cliffs_delta(vals[a, 'price'][m], vals[a, 'original'][m])
                b = 'tie' if d == 0 else ('price' if (d > 0) == hi else 'original')
                go['tests_encoding'][f'{a}|{m}'] = {'p_holm': float(pa), 'sig': bool(pa < 0.05), 'better': b}
                L.append(f"| {m} | {a} | {fm(m, med(vals[a, 'price'][m]))} | {fm(m, med(vals[a, 'original'][m]))} | {pa:.4f} | "
                         f"{'yes' if pa < 0.05 else 'no'} | {d:+.2f} ({magnitude(d)}) | {b} |")
        L += ['', 'Algorithm against algorithm, price encoding (Holm over the 6 pairs):', '',
              '| Metric | Pair | p (Holm) | Significant | Favours |', '|---|---|---|---|---|']
        for m in ('cost gap (%)', 'HV', 'IGD+'):
            for pair, r in compare({a: vals[a, 'price'][m] for a in ALGORITHMS}, MET[m]).items():
                go['pairs_price'][f'{pair}|{m}'] = {'p_holm': r['p_holm'], 'sig': r['sig_holm'], 'favors': r['favors']}
                L.append(f"| {m} | {pair} | {r['p_holm']:.4f} | {'yes' if r['sig_holm'] else 'no'} | {r['favors']} |")
        L.append('')
        out['groups'][grp] = go
    rt = {f'{a}|{e}': med([data['runs'][f'{sc}|Deterministic|{a}|{e}'][str(i)]['time'] for sc in SC for i in range(N)])
          for a in ALGORITHMS for e in ('original', 'price')}
    out['runtime'] = rt
    L += ['## Run times (median s per run)', '', '| Algorithm | Original | Price |', '|---|---|---|']
    L += [f"| {a} | {rt[f'{a}|original']:.1f} | {rt[f'{a}|price']:.1f} |" for a in ALGORITHMS]
    with open(os.path.join(OUT, f'network_{N}seeds.md'), 'w', encoding='utf-8') as fh:
        fh.write('\n'.join(L) + '\n')
    with open(os.path.join(OUT, f'network_{N}seeds.json'), 'w') as fh:
        json.dump(out, fh, indent=1)
    print('\n'.join(L))


if __name__ == '__main__':
    main()
