#!/usr/bin/env python3
"""
Four configurations on the same 10 seeds (IEEE 30-bus, 70% RE, deterministic):
original encoding without / with the battery, price encoding without / with the battery.
Usage: python scripts/lambda_storage_analyze.py
"""
import json
import os
import sys

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
from scipy.stats import mannwhitneyu

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'scripts'))
from metrics import ALGORITHMS, cliffs_delta, compare, holm, hv3d, magnitude, rank

OUT = os.path.join(ROOT, 'results', 'lambda_storage_pilot')
GROUP, N, REF, FEAS_TOL = 'Ultra-High (70%)|Deterministic', 10, 1.1, 1e-2
CONFIGS = ['original', 'original + battery', 'price', 'price + battery']
METRICS = {'cost gap (%)': False, 'lowest cost ($)': False, 'emission gap (%)': False,
           'curtailment above floor (MWh)': False, 'lowest curtailment (MWh)': False, 'HV (common frame)': True}
COLOR = {'HADE-NS': '#eb6834', 'NSGA-II': '#8e44ad', 'MOPSO': '#1baa7c', 'MOEA/D': '#2a78d6'}


def load(*p):
    with open(os.path.join(ROOT, 'results', *p)) as fh:
        return json.load(fh)


def main():
    saved = load('fronts_30_unified_v2.json')
    batt = load('flexibility_pilot', 'fronts_storage_30_70_10seeds.json')
    price = load('lambda_pilot', 'fronts_lambda_30_deterministic_30seeds.json')['runs']
    new = load('lambda_storage_pilot', 'fronts_lambda_storage_30_70_10seeds.json')
    ideal_plain = np.array(load('compare_30_variants.json')['groups'][GROUP]['ideal'])
    ex = new['exact']
    ideal_batt = np.array([ex['cost']['exact'], ex['emission']['exact'], 0.0])
    runs = {}
    for a in ALGORITHMS:
        runs['original', a] = saved[f'{GROUP}|{a}'][:N]
        runs['original + battery', a] = batt[a][:N]
        runs['price', a] = [price[f'{GROUP}|{a} (price encoding)'][str(i)] for i in range(N)]
        runs['price + battery', a] = [new['runs'][a][str(i)] for i in range(N)]
        seeds = {c: [r['seed'] for r in runs[c, a]] for c in CONFIGS}
        assert all(v == seeds['original'] for v in seeds.values()), seeds
    fronts, bad = {}, {}
    for key, rs in runs.items():
        fronts[key] = []
        bad[key] = 0
        for r in rs:
            fr, cv = np.array(r['front']).reshape(-1, 3), np.array(r['cv'])
            bad[key] += int(np.sum(cv > FEAS_TOL)) + int(np.sum(cv <= FEAS_TOL) == 0)
            fronts[key].append(fr[cv <= FEAS_TOL])
    allpts = np.vstack([f for v in fronts.values() for f in v if len(f)])
    ideal_c = np.minimum(ideal_plain, ideal_batt)
    span_c = allpts.max(axis=0) - ideal_c

    vals = {}
    for (c, a), fl in fronts.items():
        ideal = ideal_batt if 'battery' in c else ideal_plain
        v = {m: [] for m in METRICS}
        for f in fl:
            v['cost gap (%)'].append(100 * (f[:, 0].min() / ideal[0] - 1))
            v['lowest cost ($)'].append(f[:, 0].min())
            v['emission gap (%)'].append(100 * (f[:, 1].min() / ideal[1] - 1))
            v['curtailment above floor (MWh)'].append(f[:, 2].min() - ideal[2])
            v['lowest curtailment (MWh)'].append(f[:, 2].min())
            v['HV (common frame)'].append(hv3d((f - ideal_c) / span_c, np.full(3, REF)))
        vals[c, a] = v
    med = lambda x: float(np.median(x))
    fm = lambda m, x: f'{x:.3f}' if m.startswith('HV') else (f'{x:,.0f}' if '$' in m else f'{x:.2f}')

    lines = ['# Price encoding plus battery storage: IEEE 30-bus, 70% RE, deterministic, 10 seeds', '',
             f"Battery: {new['storage']['p_s']:.2f} MW, {new['storage']['e_max']:.1f} MWh (10% of peak demand, 4 h), 90% round trip, "
             'state of charge from 50% back to at least 50%, thermal-only reserve (as in the storage pilot). Emission scale '
             f"s = {new['emission_scale_s']:.1f} $/t (coefficients only). Price + battery: 49 variables (24 prices, one weight, 24 storage powers).", '',
             'Same seeds (runs 0-9) and budget in all four configurations. Gaps are measured against the optimum of the same '
             f"configuration: without the battery cost {ideal_plain[0]:,.2f}, emission {ideal_plain[1]:.4f}, floor {ideal_plain[2]:.2f}; "
             f"with the battery cost {ideal_batt[0]:,.2f}, emission {ideal_batt[1]:.4f}, floor 0. HV uses one frame for all four configurations.", '',
             'Checks before the runs: the convex default path, the price encoding without storage and the storage without price encoding '
             'each reproduce a saved run bit-for-bit. The exact optimum with the battery is representable in the 49 variables: a construction '
             f"(prices matched to the optimum's hourly thermal totals, storage powers of the optimum) reaches cost {ex['cost']['construction']:,.2f} "
             f"(exact {ex['cost']['exact']:,.2f}), emission {ex['emission']['construction']:.4f} (exact {ex['emission']['exact']:.4f}) and curtailment "
             f"{ex['curtailment']['construction']:.4f} MWh.", '',
             f"Infeasible archive points or runs without a feasible point: {sum(bad.values())}.", '',
             '## Medians over 10 seeds', '', '| Algorithm | Configuration | ' + ' | '.join(METRICS) + ' |', '|---|---|' + '---|' * len(METRICS)]
    out = {'medians': {}, 'tests': {}, 'ranking': {}, 'infeasible': sum(bad.values())}
    for a in ALGORITHMS:
        for c in CONFIGS:
            out['medians'][f'{a}|{c}'] = {m: med(vals[c, a][m]) for m in METRICS}
            lines.append(f'| {a} | {c} | ' + ' | '.join(fm(m, med(vals[c, a][m])) for m in METRICS) + ' |')

    for title, x, y in (('Battery effect under the price encoding: price + battery against price', 'price + battery', 'price'),
                        ('Encoding effect with the battery: price + battery against original + battery', 'price + battery', 'original + battery'),
                        ('Combined: price + battery against the original encoding without battery', 'price + battery', 'original')):
        lines += ['', f'## {title} (two-sided Mann-Whitney U, Holm over the 4 algorithms)', '',
                  '| Metric | Algorithm | Median first | Median second | p (Holm) | Significant | Cliff\'s delta | Better |', '|---|' + '---|' * 7]
        out['tests'][title] = {}
        for m, higher in METRICS.items():
            raw = [mannwhitneyu(vals[x, a][m], vals[y, a][m], alternative='two-sided')[1] for a in ALGORITHMS]
            adj = holm(np.array(raw))
            for a, pa in zip(ALGORITHMS, adj):
                d = cliffs_delta(vals[x, a][m], vals[y, a][m])
                better = 'tie' if d == 0 else (x if (d > 0) == higher else y)
                out['tests'][title][f'{a}|{m}'] = {'p_holm': float(pa), 'sig': bool(pa < 0.05), 'better': better, 'delta': d}
                lines.append(f"| {m} | {a} | {fm(m, med(vals[x, a][m]))} | {fm(m, med(vals[y, a][m]))} | {pa:.4f} | "
                             f"{'yes' if pa < 0.05 else 'no'} | {d:+.2f} ({magnitude(d)}) | {better} |")

    lines += ['', '## Ranking of the four algorithms (best first, by median)', '', '| Metric | ' + ' | '.join(CONFIGS) + ' |', '|---|' + '---|' * 4]
    for m, higher in METRICS.items():
        rk = {c: rank({a: med(vals[c, a][m]) for a in ALGORITHMS}, higher) for c in CONFIGS}
        out['ranking'][m] = rk
        lines.append(f'| {m} | ' + ' | '.join(' > '.join(rk[c]) for c in CONFIGS) + ' |')
    lines += ['', '## Algorithm against algorithm, price + battery (Holm over the 6 pairs)', '',
              '| Metric | Pair | p (Holm) | Significant | Cliff\'s delta | Favours |', '|---|' + '---|' * 5]
    out['pairs'] = {}
    for m in ('cost gap (%)', 'curtailment above floor (MWh)', 'HV (common frame)'):
        t = compare({a: vals['price + battery', a][m] for a in ALGORITHMS}, METRICS[m])
        out['pairs'][m] = t
        for pair, r in t.items():
            lines.append(f"| {m} | {pair} | {r['p_holm']:.4f} | {'yes' if r['sig_holm'] else 'no'} | {r['cliffs_delta']:+.2f} ({r['magnitude']}) | {r['favors']} |")
    rt = {a: float(np.median([r['time'] for r in runs['price + battery', a]])) for a in ALGORITHMS}
    ev = {a: runs['price + battery', a][0]['nfe'] for a in ALGORITHMS}
    lines += ['', 'Evaluations per run (price + battery): ' + ', '.join(f'{a} {ev[a]:,}' for a in ALGORITHMS)
              + '. Median time (s): ' + ', '.join(f'{a} {rt[a]:.0f}' for a in ALGORITHMS) + '.']
    with open(os.path.join(OUT, 'lambda_storage_10seeds.md'), 'w', encoding='utf-8') as fh:
        fh.write('\n'.join(lines) + '\n')
    with open(os.path.join(OUT, 'lambda_storage_10seeds.json'), 'w') as fh:
        json.dump(out, fh, indent=1)

    fig, axes = plt.subplots(1, 4, figsize=(20, 4.8), sharex=True, sharey=True)
    for ax, c in zip(axes, CONFIGS):
        for a in ALGORITHMS:
            for k, f in enumerate(fronts[c, a]):
                ax.scatter(f[:, 0], f[:, 2], s=6, alpha=0.4, color=COLOR[a], label=a if k == 0 else None)
        ax.scatter([ideal_plain[0]], [ideal_plain[2]], marker='*', s=150, color='grey', label='Exact optimum, no battery')
        ax.scatter([ideal_batt[0]], [ideal_batt[2]], marker='*', s=150, color='k', label='Exact optimum, battery')
        ax.set_title(c), ax.set_xlabel('Cost ($/day)'), ax.grid(alpha=0.3)
    axes[0].set_ylabel('Curtailment (MWh/day)')
    axes[0].legend(fontsize=7)
    fig.tight_layout()
    fig.savefig(os.path.join(OUT, 'fronts_lambda_storage.png'), dpi=180)
    print('\n'.join(lines))


if __name__ == '__main__':
    main()
