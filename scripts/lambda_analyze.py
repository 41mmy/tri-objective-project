#!/usr/bin/env python3
"""
Price-encoding smoke runs and random search against the saved v2 runs on the same seeds.
Usage: python scripts/lambda_analyze.py
"""
import json
import os
import sys

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'scripts'))
from metrics import ALGORITHMS, hv3d, igd_plus

OUT = os.path.join(ROOT, 'results', 'lambda_pilot')
GROUPS = ['Low (30%)|Deterministic', 'Ultra-High (70%)|Deterministic']
REF, FEAS_TOL, LOW_COST = 1.1, 1e-2, 13000.0
METRICS = ['cost gap (%)', 'emission gap (%)', 'curtailment above floor (MWh)', 'HV', 'IGD+', 'archive size', 'evaluations']
COLOR = {'HADE-NS': '#eb6834', 'NSGA-II': '#8e44ad', 'MOPSO': '#1baa7c', 'MOEA/D': '#2a78d6'}


def load(path):
    with open(os.path.join(ROOT, 'results', path)) as fh:
        return json.load(fh)


def main():
    saved, cmp_, igd = load('fronts_30_unified_v2.json'), load('compare_30_variants.json'), load('igd_plus_30.json')
    new = load(os.path.join('lambda_pilot', 'runs.json'))
    labels = []
    for a in ALGORITHMS:
        labels += [f'{a} (price encoding)', f'{a} (saved v2)']
    labels += ['Random search (price encoding)', 'Random search (original space)']

    rows, fronts, med = [], {}, {}
    for group in GROUPS:
        g = cmp_['groups'][group]
        ideal, nadir = np.array(g['ideal']), np.array(g['nadir'])
        span = np.where(nadir - ideal > 0, nadir - ideal, 1.0)
        exact = np.array(igd['groups'][group]['exact_front'])
        e_ideal, e_span = exact.min(axis=0), np.array(igd['groups'][group]['normalisation_span'])
        exact_n = (exact - e_ideal) / e_span
        for label in labels:
            if label.endswith('(saved v2)'):
                runs = saved[f"{group}|{label[:-11]}"][:3]
            else:
                runs = new['runs'][f'{group}|{label}']
            for r in runs:
                fr = np.array(r['front']).reshape(-1, 3)
                cv = np.array(r['cv'])
                bad = int(np.sum(cv > FEAS_TOL))
                fr = fr[cv <= FEAS_TOL]
                fronts.setdefault(group, {}).setdefault(label, []).append(fr)
                rows.append({'group': group, 'algorithm': label, 'seed': r['seed'], 'feasible': bool(len(fr)),
                             'cost gap (%)': 100 * (fr[:, 0].min() / ideal[0] - 1),
                             'emission gap (%)': 100 * (fr[:, 1].min() / ideal[1] - 1),
                             'curtailment above floor (MWh)': fr[:, 2].min() - ideal[2],
                             'HV': hv3d((fr - ideal) / span, np.full(3, REF)),
                             'IGD+': igd_plus((fr - e_ideal) / e_span, exact_n),
                             'lowest cost ($)': fr[:, 0].min(), 'points below $13,000': int(np.sum(fr[:, 0] < LOW_COST)),
                             'archive size': len(fr), 'infeasible archive points': bad, 'evaluations': r['nfe'],
                             'runtime (s)': r['time']})
            sel = [x for x in rows if x['group'] == group and x['algorithm'] == label]
            med[f'{group}|{label}'] = {m: float(np.median([x[m] for x in sel])) for m in METRICS + ['lowest cost ($)', 'runtime (s)']}

    fmt = lambda m, v: f'{v:.3f}' if m in ('HV', 'IGD+') else (f'{v:,.0f}' if m in ('archive size', 'evaluations') else f'{v:.2f}')
    lines = ['# Price (lambda) encoding and random search: smoke test (IEEE 30-bus, deterministic, 3 seeds)', '',
             f"Emission scale s ($ per t): {new['emission_scale_s']['30']:.1f} at 30% RE, {new['emission_scale_s']['70']:.1f} at 70% RE.",
             'HV: frame of the main study (reference point 1.1). IGD+: exact front and normalisation of results/igd_plus_30.json.', '']
    for group in GROUPS:
        lines += [f'## {group}: medians over 3 seeds', '', '| Algorithm | ' + ' | '.join(METRICS) + ' |', '|---|' + '---|' * len(METRICS)]
        for label in labels:
            lines.append(f'| {label} | ' + ' | '.join(fmt(m, med[f"{group}|{label}"][m]) for m in METRICS) + ' |')
        lines += ['', f'### {group}: every run', '',
                  '| Algorithm | Seed | Cost gap (%) | Emission gap (%) | Curtailment above floor | HV | IGD+ | Lowest cost ($) | '
                  'Points below $13,000 | Archive | Infeasible in archive | Evaluations | Time (s) |', '|---|' + '---|' * 12]
        for r in [x for x in rows if x['group'] == group]:
            lines.append(f"| {r['algorithm']} | {r['seed']} | {r['cost gap (%)']:.2f} | {r['emission gap (%)']:.2f} | "
                         f"{r['curtailment above floor (MWh)']:.2f} | {r['HV']:.3f} | {r['IGD+']:.3f} | {r['lowest cost ($)']:,.0f} | "
                         f"{r['points below $13,000']} | {r['archive size']} | {r['infeasible archive points']} | "
                         f"{r['evaluations']} | {r['runtime (s)']:.0f} |")
        lines.append('')
    with open(os.path.join(OUT, 'smoke_table.md'), 'w', encoding='utf-8') as fh:
        fh.write('\n'.join(lines) + '\n')
    with open(os.path.join(OUT, 'smoke_table.json'), 'w') as fh:
        json.dump({'rows': rows, 'medians': med}, fh, indent=1)

    fig, axes = plt.subplots(2, 2, figsize=(13, 10))
    for j, group in enumerate(GROUPS):
        exact = np.array(igd['groups'][group]['exact_front'])
        exact = exact[np.argsort(exact[:, 0])]
        for i, (suffix, title) in enumerate([('(price encoding)', 'price encoding'), ('(saved v2)', 'original encoding (saved v2 runs)')]):
            ax = axes[i, j]
            ax.plot(exact[:, 0], exact[:, 1], 'k-', lw=1.6, label='Exact front')
            for a in ALGORITHMS:
                for k, fr in enumerate(fronts[group][f'{a} {suffix}']):
                    ax.scatter(fr[:, 0], fr[:, 1], s=7, alpha=0.5, color=COLOR[a], label=a if k == 0 else None)
            rs = 'Random search (price encoding)' if i == 0 else 'Random search (original space)'
            for k, fr in enumerate(fronts[group][rs]):
                ax.scatter(fr[:, 0], fr[:, 1], s=28, marker='x', color='#555555', label='Random search' if k == 0 else None)
            if '30%' in group:
                ax.axvline(LOW_COST, color='grey', ls=':', lw=1)
            ax.set_title(f"{group.split('|')[0]} RE: {title}")
            ax.set_xlabel('Cost ($/day)')
            ax.set_ylabel('CO2 emission (t/day)')
            ax.grid(alpha=0.3)
            ax.legend(fontsize=7)
        lims = [axes[0, j].get_xlim(), axes[1, j].get_xlim()]
        for i in range(2):
            axes[i, j].set_xlim(min(l[0] for l in lims), max(l[1] for l in lims))
    fig.tight_layout()
    fig.savefig(os.path.join(OUT, 'fronts_lambda.png'), dpi=200)
    for group in GROUPS:
        print(group)
        for label in labels:
            m = med[f'{group}|{label}']
            print(f"  {label:34s} cost {m['cost gap (%)']:6.2f}  emis {m['emission gap (%)']:6.2f}  curt {m['curtailment above floor (MWh)']:7.2f}  "
                  f"HV {m['HV']:.3f}  IGD+ {m['IGD+']:.3f}  arch {m['archive size']:5.0f}  nfe {m['evaluations']:.0f}")
    print('infeasible archive points, all runs:', sum(r['infeasible archive points'] for r in rows),
          '| runs below $13,000 at 30% (price encoding):',
          sum(r['points below $13,000'] > 0 for r in rows if '30%' in r['group'] and 'price' in r['algorithm'] and 'Random' not in r['algorithm']), 'of 12')


if __name__ == '__main__':
    main()
