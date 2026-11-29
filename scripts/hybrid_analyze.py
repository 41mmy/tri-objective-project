#!/usr/bin/env python3
"""
Compare the HADE-NS-LS smoke runs with the saved v2 runs of HADE-NS and MOPSO on the same seeds.
Usage: python scripts/hybrid_analyze.py
"""
import glob
import json
import os
import sys

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'scripts'))
from metrics import hv3d, igd_plus

OUT = os.path.join(ROOT, 'results', 'hybrid_pilot')
GROUPS = ['Low (30%)|Deterministic', 'Ultra-High (70%)|Deterministic']
REF, FEAS_TOL, LOW_COST = 1.1, 1e-2, 13000.0


def load(name):
    with open(os.path.join(ROOT, 'results', name)) as fh:
        return json.load(fh)


def main():
    saved, cmp_, igd = load('fronts_30_unified_v2.json'), load('compare_30_variants.json'), load('igd_plus_30.json')
    settings = {}
    for path in sorted(glob.glob(os.path.join(OUT, 'runs_*.json'))):
        with open(path) as fh:
            d = json.load(fh)
        s = d['setting']
        settings[f"HADE-NS-LS {s['tag']} ({s['scalarisation'].replace('_', ' ')}, K={s['K']}, m={s['m']}, S={s['S']}" + (f", pure extremes S={s['extreme_steps_pure_objective']}" if s.get('extreme_steps_pure_objective') else '') + ')'] = d

    rows, fronts = [], {}
    for group in GROUPS:
        g = cmp_['groups'][group]
        ideal, nadir = np.array(g['ideal']), np.array(g['nadir'])
        span = np.where(nadir - ideal > 0, nadir - ideal, 1.0)
        exact = np.array(igd['groups'][group]['exact_front'])
        e_ideal, e_span = exact.min(axis=0), np.array(igd['groups'][group]['normalisation_span'])
        exact_n = (exact - e_ideal) / e_span
        sources = {name: d['runs'][group] for name, d in settings.items()}
        sources['HADE-NS (saved)'] = saved[f'{group}|HADE-NS'][:3]
        sources['MOPSO (saved)'] = saved[f'{group}|MOPSO'][:3]
        for name, runs in sources.items():
            for r in runs:
                fr = np.array(r['front'])
                infeasible = int(np.sum(np.array(r['cv']) > FEAS_TOL))
                fr = fr[np.array(r['cv']) <= FEAS_TOL]
                fronts.setdefault(group, {}).setdefault(name, []).append(fr)
                rows.append({
                    'group': group, 'algorithm': name, 'seed': r['seed'],
                    'cost gap (%)': 100 * (fr[:, 0].min() / ideal[0] - 1),
                    'emission gap (%)': 100 * (fr[:, 1].min() / ideal[1] - 1),
                    'curtailment above floor (MWh)': fr[:, 2].min() - ideal[2],
                    'HV': hv3d((fr - ideal) / span, np.full(3, REF)),
                    'IGD+': igd_plus((fr - e_ideal) / e_span, exact_n),
                    'lowest cost ($)': fr[:, 0].min(), 'points below $13,000': int(np.sum(fr[:, 0] < LOW_COST)),
                    'archive size': len(fr), 'infeasible archive points': infeasible, 'evaluations': r['nfe'],
                    'DE evaluations': r.get('de_evals'), 'local-search evaluations': r.get('ls_evals'),
                    'generations': r['n_gen'], 'runtime (s)': r['time']})

    metrics = ['cost gap (%)', 'emission gap (%)', 'curtailment above floor (MWh)', 'HV', 'IGD+', 'archive size',
               'evaluations', 'runtime (s)']
    names = list(settings) + ['HADE-NS (saved)', 'MOPSO (saved)']
    lines = ['# HADE-NS-LS smoke test: comparison on the same seeds (IEEE 30-bus, deterministic)', '',
             'HV: frame of the main study (results/compare_30_variants.json, reference point 1.1). IGD+: exact front and '
             'normalisation of results/igd_plus_30.json. Gaps: relative to the exact optimum.', '']
    summary = {}
    for group in GROUPS:
        lines += [f'## {group}: medians over 3 seeds', '', '| Algorithm | ' + ' | '.join(metrics) + ' |',
                  '|---|' + '---|' * len(metrics)]
        for name in names:
            sel = [r for r in rows if r['group'] == group and r['algorithm'] == name]
            med = {m: float(np.median([r[m] for r in sel])) for m in metrics}
            summary[f'{group}|{name}'] = med
            lines.append(f'| {name} | ' + ' | '.join(f'{med[m]:,.3f}' if m in ('HV', 'IGD+') else f'{med[m]:,.2f}'
                                                    for m in metrics) + ' |')
        lines += ['', f'### {group}: every run', '',
                  '| Algorithm | Seed | Cost gap (%) | Emission gap (%) | Curtailment above floor | HV | IGD+ | Lowest cost ($) | '
                  'Points below $13,000 | Archive | Infeasible in archive | Evaluations | DE | Local search | Generations | Time (s) |',
                  '|---|' + '---|' * 15]
        for r in [r for r in rows if r['group'] == group]:
            ls = '-' if r['local-search evaluations'] is None else f"{r['local-search evaluations']} ({100 * r['local-search evaluations'] / r['evaluations']:.0f}%)"
            de = '-' if r['DE evaluations'] is None else str(r['DE evaluations'])
            lines.append(f"| {r['algorithm']} | {r['seed']} | {r['cost gap (%)']:.2f} | {r['emission gap (%)']:.2f} | "
                         f"{r['curtailment above floor (MWh)']:.2f} | {r['HV']:.3f} | {r['IGD+']:.3f} | "
                         f"{r['lowest cost ($)']:,.0f} | {r['points below $13,000']} | {r['archive size']} | "
                         f"{r['infeasible archive points']} | {r['evaluations']} | {de} | {ls} | {r['generations']} | "
                         f"{r['runtime (s)']:.0f} |")
        lines.append('')
    with open(os.path.join(OUT, 'smoke_table.md'), 'w', encoding='utf-8') as fh:
        fh.write('\n'.join(lines) + '\n')
    with open(os.path.join(OUT, 'smoke_table.json'), 'w') as fh:
        json.dump({'rows': rows, 'medians': summary}, fh, indent=1)

    palette = ['#eb6834', '#b8860b', '#8e44ad'][:len(settings)] + ['#2a78d6', '#1baa7c']
    colors = dict(zip(names, palette))
    markers = dict(zip(names, ['o', 'D', 'v'][:len(settings)] + ['s', '^']))
    fig, axes = plt.subplots(1, 2, figsize=(12, 5))
    for ax, group in zip(axes, GROUPS):
        exact = np.array(igd['groups'][group]['exact_front'])
        exact = exact[np.argsort(exact[:, 0])]
        ax.plot(exact[:, 0], exact[:, 1], 'k-', lw=1.6, label='Exact front')
        for name in names:
            for i, fr in enumerate(fronts[group][name]):
                ax.scatter(fr[:, 0], fr[:, 1], s=9, alpha=0.55, color=colors[name], marker=markers[name],
                           label=name if i == 0 else None)
        if '30%' in group:
            ax.axvline(LOW_COST, color='grey', ls=':', lw=1)
        ax.set_title(f"{group.split('|')[0]} RE, deterministic (3 seeds per algorithm)")
        ax.set_xlabel('Cost ($/day)')
        ax.set_ylabel('CO2 emission (t/day)')
        ax.grid(alpha=0.3)
        ax.legend(fontsize=7)
    fig.tight_layout()
    fig.savefig(os.path.join(OUT, 'fronts_smoke.png'), dpi=200)
    print('\n'.join(lines))


if __name__ == '__main__':
    main()
