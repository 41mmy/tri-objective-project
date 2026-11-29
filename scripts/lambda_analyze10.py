#!/usr/bin/env python3
"""
Price encoding, 10 seeds, against the saved v2 runs (original encoding) on the same seeds.
Usage: python scripts/lambda_analyze10.py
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
from metrics import ALGORITHMS, cliffs_delta, compare, holm, hv3d, igd_plus, magnitude, rank

OUT = os.path.join(ROOT, 'results', 'lambda_pilot')
GROUPS = ['Low (30%)|Deterministic', 'High (50%)|Deterministic', 'Ultra-High (70%)|Deterministic']
REF, FEAS_TOL, N = 1.1, 1e-2, 10
METRICS = {'cost gap (%)': False, 'emission gap (%)': False, 'curtailment above floor (MWh)': False, 'HV': True,
           'IGD+': False}
COLOR = {'HADE-NS': '#eb6834', 'NSGA-II': '#8e44ad', 'MOPSO': '#1baa7c', 'MOEA/D': '#2a78d6'}
RANDOM = ['Random search (price encoding)', 'Random search (original space)']


def load(path):
    with open(os.path.join(ROOT, 'results', path)) as fh:
        return json.load(fh)


def main():
    saved, cmp_, igd = load('fronts_30_unified_v2.json'), load('compare_30_variants.json'), load('igd_plus_30.json')
    new = load(os.path.join('lambda_pilot', 'fronts_lambda_10seeds.json'))
    med = lambda x: float(np.median(x))
    out = {'emission_scale_s': new['emission_scale_s'], 'groups': {}}
    lines = ['# Price encoding, 10 seeds: IEEE 30-bus, deterministic', '',
             'Same seeds (runs 0-9) and budget as the saved v2 runs of the main study, which use the original 144-variable encoding.',
             'Emission scale s ($/t): ' + ', '.join(f"{float(v):,.1f} at {k}% RE" for k, v in new['emission_scale_s'].items()) + '.',
             'HV: frame of the main study (reference point 1.1). IGD+: exact front and normalisation of results/igd_plus_30.json.',
             'Tests: two-sided Mann-Whitney U, n = 10 per sample, Holm correction within each table block; Cliff\'s delta.', '']
    fronts_all = {}
    for group in GROUPS:
        g = cmp_['groups'][group]
        ideal, nadir = np.array(g['ideal']), np.array(g['nadir'])
        span = np.where(nadir - ideal > 0, nadir - ideal, 1.0)
        exact = np.array(igd['groups'][group]['exact_front'])
        e_ideal, e_span = exact.min(axis=0), np.array(igd['groups'][group]['normalisation_span'])
        exact_n = (exact - e_ideal) / e_span

        def values(runs):
            v = {m: [] for m in METRICS}
            v.update({'archive': [], 'evaluations': [], 'time': [], 'infeasible points': 0, 'feasible runs': 0, 'fronts': []})
            for r in runs:
                fr, cv = np.array(r['front']).reshape(-1, 3), np.array(r['cv'])
                v['infeasible points'] += int(np.sum(cv > FEAS_TOL))
                fr = fr[cv <= FEAS_TOL]
                v['feasible runs'] += int(len(fr) > 0)
                v['fronts'].append(fr)
                v['cost gap (%)'].append(100 * (fr[:, 0].min() / ideal[0] - 1))
                v['emission gap (%)'].append(100 * (fr[:, 1].min() / ideal[1] - 1))
                v['curtailment above floor (MWh)'].append(fr[:, 2].min() - ideal[2])
                v['HV'].append(hv3d((fr - ideal) / span, np.full(3, REF)))
                v['IGD+'].append(igd_plus((fr - e_ideal) / e_span, exact_n))
                v['archive'].append(len(fr)), v['evaluations'].append(r['nfe']), v['time'].append(r['time'])
            return v

        price, orig, rnd = {}, {}, {}
        for a in ALGORITHMS:
            pr = new['runs'][f'{group}|{a} (price encoding)']
            price[a] = values([pr[str(i)] for i in range(N)])
            sv = saved[f'{group}|{a}'][:N]
            assert [pr[str(i)]['seed'] for i in range(N)] == [r['seed'] for r in sv]
            orig[a] = values(sv)
        for label in RANDOM:
            rr = new['runs'][f'{group}|{label}']
            rnd[label] = values([rr[str(i)] for i in range(N)])
        fronts_all[group] = (exact, price, orig, rnd)

        go = {'group': group, 'medians': {}, 'algorithm_tests_price': {}, 'encoding_tests': {}, 'ranking': {}}
        lines += [f'## {group}', '', '### Medians over 10 seeds', '',
                  '| Algorithm | Encoding | ' + ' | '.join(METRICS) + ' | Archive | Evaluations | Time (s) | Feasible runs | Infeasible archive points |',
                  '|---|---|' + '---|' * (len(METRICS) + 5)]
        fm = lambda m, x: f'{x:.3f}' if m in ('HV', 'IGD+') else f'{x:.2f}'
        table = [(a, 'price', price[a]) for a in ALGORITHMS] + [(a, 'original', orig[a]) for a in ALGORITHMS]
        table += [('Random search', 'price', rnd[RANDOM[0]]), ('Random search', 'original', rnd[RANDOM[1]])]
        table.sort(key=lambda t: (ALGORITHMS + ['Random search']).index(t[0]))
        for a, enc, v in table:
            go['medians'][f'{a}|{enc}'] = {m: med(v[m]) for m in METRICS}
            lines.append(f'| {a} | {enc} | ' + ' | '.join(fm(m, med(v[m])) for m in METRICS)
                         + f" | {med(v['archive']):.0f} | {med(v['evaluations']):.0f} | {med(v['time']):.0f} | "
                           f"{v['feasible runs']}/{N} | {v['infeasible points']} |")

        lines += ['', '### Ranking of the four algorithms (best first, by median)', '', '| Metric | Price encoding | Original encoding |', '|---|---|---|']
        for m, higher in METRICS.items():
            rp = rank({a: med(price[a][m]) for a in ALGORITHMS}, higher)
            ro = rank({a: med(orig[a][m]) for a in ALGORITHMS}, higher)
            go['ranking'][m] = {'price': rp, 'original': ro}
            lines.append(f"| {m} | {' > '.join(rp)} | {' > '.join(ro)} |")

        lines += ['', '### Price against original encoding, same algorithm and seeds (Holm over the 4 algorithms)', '',
                  '| Metric | Algorithm | Median price | Median original | p | p (Holm) | Significant | Cliff\'s delta | Better |', '|---|' + '---|' * 8]
        for m, higher in METRICS.items():
            raw = [mannwhitneyu(price[a][m], orig[a][m], alternative='two-sided')[1] for a in ALGORITHMS]
            adj = holm(np.array(raw))
            go['encoding_tests'][m] = {}
            for a, p, pa in zip(ALGORITHMS, raw, adj):
                d = cliffs_delta(price[a][m], orig[a][m])
                better = 'tie' if d == 0 else ('price' if (d > 0) == higher else 'original')
                go['encoding_tests'][m][a] = {'p': float(p), 'p_holm': float(pa), 'sig_holm': bool(pa < 0.05),
                                              'cliffs_delta': d, 'magnitude': magnitude(d), 'better': better}
                lines.append(f"| {m} | {a} | {fm(m, med(price[a][m]))} | {fm(m, med(orig[a][m]))} | {p:.4f} | {pa:.4f} | "
                             f"{'yes' if pa < 0.05 else 'no'} | {d:+.2f} ({magnitude(d)}) | {better} |")

        lines += ['', '### Algorithm against algorithm, price encoding (Holm over the 6 pairs)', '',
                  '| Metric | Pair | p | p (Holm) | Significant | Cliff\'s delta | Favours |', '|---|' + '---|' * 6]
        for m, higher in METRICS.items():
            t = compare({a: price[a][m] for a in ALGORITHMS}, higher)
            go['algorithm_tests_price'][m] = t
            for pair, r in t.items():
                lines.append(f"| {m} | {pair} | {r['p']:.4f} | {r['p_holm']:.4f} | {'yes' if r['sig_holm'] else 'no'} | "
                             f"{r['cliffs_delta']:+.2f} ({r['magnitude']}) | {r['favors']} |")
        lines.append('')
        out['groups'][group] = go

    with open(os.path.join(OUT, 'lambda_10seeds.md'), 'w', encoding='utf-8') as fh:
        fh.write('\n'.join(lines) + '\n')
    with open(os.path.join(OUT, 'lambda_10seeds.json'), 'w') as fh:
        json.dump(out, fh, indent=1)

    fig, axes = plt.subplots(2, 3, figsize=(17, 9.5))
    for j, group in enumerate(GROUPS):
        exact, price, orig, rnd = fronts_all[group]
        exact = exact[np.argsort(exact[:, 0])]
        for i, (src, title, rs) in enumerate([(price, 'price encoding', RANDOM[0]), (orig, 'original encoding (saved v2)', RANDOM[1])]):
            ax = axes[i, j]
            ax.plot(exact[:, 0], exact[:, 1], 'k-', lw=1.6, label='Exact front')
            for a in ALGORITHMS:
                for k, fr in enumerate(src[a]['fronts']):
                    ax.scatter(fr[:, 0], fr[:, 1], s=5, alpha=0.35, color=COLOR[a], label=a if k == 0 else None)
            for k, fr in enumerate(rnd[rs]['fronts']):
                ax.scatter(fr[:, 0], fr[:, 1], s=22, marker='x', color='#555555', label='Random search' if k == 0 else None)
            ax.set_title(f"{group.split('|')[0]} RE: {title}", fontsize=10)
            ax.set_xlabel('Cost ($/day)'), ax.set_ylabel('CO2 emission (t/day)')
            ax.grid(alpha=0.3), ax.legend(fontsize=7)
        lims = [axes[0, j].get_xlim(), axes[1, j].get_xlim()]
        for i in range(2):
            axes[i, j].set_xlim(min(l[0] for l in lims), max(l[1] for l in lims))
    fig.tight_layout()
    fig.savefig(os.path.join(OUT, 'fronts_lambda_10seeds.png'), dpi=180)

    for group in GROUPS:
        go = out['groups'][group]
        print(group)
        for k, v in go['medians'].items():
            print(f"  {k:26s} " + '  '.join(f"{m.split(' (')[0]} {v[m]:.3f}" for m in METRICS))
        for m in METRICS:
            print(f"  rank {m}: price {' > '.join(go['ranking'][m]['price'])} | original {' > '.join(go['ranking'][m]['original'])}")
        for m in METRICS:
            print(f"  encoding effect {m}: " + ', '.join(f"{a} {t['better']}{'*' if t['sig_holm'] else ''}" for a, t in go['encoding_tests'][m].items()))


if __name__ == '__main__':
    main()
