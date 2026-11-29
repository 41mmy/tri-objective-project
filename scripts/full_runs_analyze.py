#!/usr/bin/env python3
"""
Analysis of the full 30-seed parts C (tuned NSGA-II baseline) and B (battery at 70% RE). Part A: network_analyze.py 30.
Usage: python scripts/full_runs_analyze.py
"""
import json
import os
import sys

import numpy as np
from scipy.stats import mannwhitneyu

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'scripts'))
from metrics import ALGORITHMS, cliffs_delta, compare, holm, hv3d, igd_plus, rank

OUT = os.path.join(ROOT, 'results', 'full_runs')
SC = ['Low (30%)', 'High (50%)', 'Ultra-High (70%)']
REF, FEAS_TOL, N = 1.1, 1e-2, 30


def load(*p):
    with open(os.path.join(ROOT, 'results', *p)) as fh:
        return json.load(fh)


def feas(r):
    F, cv = np.array(r['front']).reshape(-1, 3), np.array(r['cv'])
    return F[cv <= FEAS_TOL], int(np.sum(cv > FEAS_TOL)) + int(np.sum(cv <= FEAS_TOL) == 0)


def mw(x, y, higher):
    p = mannwhitneyu(x, y, alternative='two-sided')[1]
    d = cliffs_delta(x, y)
    return p, d, ('tie' if d == 0 else ('first' if (d > 0) == higher else 'second'))


def part_c(L, out):
    C = load('full_runs', 'fronts_C.json')
    igd = load('igd_plus_30.json')['groups']
    med = lambda x: float(np.median(x))
    L += ['## C: tuned NSGA-II as an extra baseline (price encoding, 30 seeds, all 12 groups)', '',
          f"Setting: IEEE 30-bus {C['tuned_nsga2']['30']}, NREL-118 {C['tuned_nsga2']['118']} (pm None = 1/D), from the parameter check. "
          'Compared with default HADE-NS, MOPSO and MOEA/D of the 30-seed price-encoding study (same seeds). HV frames and IGD+ as in the main study. '
          'Tests: tuned NSGA-II against default HADE-NS, two-sided Mann-Whitney U, n = 30, Holm over the 12 groups for each metric.', '',
          '| System | Group | Cost gap: tuned NSGA-II / HADE-NS / MOPSO / MOEA/D | HV: tuned NSGA-II / HADE-NS / MOPSO / MOEA/D | IGD+: tuned NSGA-II / HADE-NS |',
          '|---|---|---|---|---|']
    rows, bad = [], 0
    for system in ('30', '118'):
        cmp_ = load(f'compare_{system}_variants.json')['groups']
        for mode in ('Deterministic', 'Robust'):
            price = load('lambda_pilot', f'fronts_lambda_{system}_{mode.lower()}_30seeds.json')['runs']
            for sc in SC:
                g = f'{sc}|{mode}'
                ideal, nadir = np.array(cmp_[g]['ideal']), np.array(cmp_[g]['nadir'])
                span = np.where(nadir - ideal > 0, nadir - ideal, 1.0)
                if system == '30':
                    ex = np.array(igd[g]['exact_front'])
                    e_i, e_s = ex.min(axis=0), np.array(igd[g]['normalisation_span'])
                v = {}
                sources = {'tuned': [C['runs'][f'{system}|{g}|NSGA-II tuned (price encoding)'][str(i)] for i in range(N)]}
                for a in ('HADE-NS', 'MOPSO', 'MOEA/D'):
                    sources[a] = [price[f'{g}|{a} (price encoding)'][str(i)] for i in range(N)]
                assert [r['seed'] for r in sources['tuned']] == [r['seed'] for r in sources['HADE-NS']]
                for k, rs in sources.items():
                    v[k] = {'cost': [], 'hv': [], 'igd': []}
                    for r in rs:
                        F, b = feas(r)
                        bad += b
                        v[k]['cost'].append(100 * (F[:, 0].min() / ideal[0] - 1))
                        v[k]['hv'].append(hv3d((F - ideal) / span, np.full(3, REF)))
                        v[k]['igd'].append(igd_plus((F - e_i) / e_s, (ex - e_i) / e_s) if system == '30' else np.nan)
                rows.append((system, g, v))
    tests = {}
    for m, higher in (('cost', False), ('hv', True), ('igd', False)):
        idx = [i for i, (s, _, _) in enumerate(rows) if m != 'igd' or s == '30']
        raw = [mw(rows[i][2]['tuned'][m], rows[i][2]['HADE-NS'][m], higher) for i in idx]
        adj = holm(np.array([r[0] for r in raw]))
        for i, (p, d, b), pa in zip(idx, raw, adj):
            tests[i, m] = (pa, b)
    wins = {'tuned NSGA-II': 0, 'HADE-NS': 0, 'none': 0}
    for i, (system, g, v) in enumerate(rows):
        cell = lambda m: ' / '.join(f"{med(v[k][m]):.{3 if m != 'cost' else 2}f}" for k in ('tuned', 'HADE-NS', 'MOPSO', 'MOEA/D'))
        sig = {}
        for m in ('cost', 'hv', 'igd'):
            if (i, m) in tests:
                pa, b = tests[i, m]
                sig[m] = ('tuned NSGA-II' if b == 'first' else 'HADE-NS') if pa < 0.05 else 'none'
                wins[sig[m]] += 1
        mark = lambda m: '' if m not in sig else (' (n.s.)' if sig[m] == 'none' else f' ({sig[m]}*)')
        igd_cell = f"{med(v['tuned']['igd']):.3f} / {med(v['HADE-NS']['igd']):.3f}{mark('igd')}" if system == '30' else '-'
        L.append(f"| {system} | {g} | {cell('cost')}{mark('cost')} | {cell('hv')}{mark('hv')} | {igd_cell} |")
        out['C'][f'{system}|{g}'] = {k: {m: med(v[k][m]) for m in ('cost', 'hv', 'igd')} for k in v} | {'significant': sig}
    L += ['', f"Significant results (tuned NSGA-II against default HADE-NS, over 12 groups x cost and HV plus 6 groups x IGD+ = 30 tests): "
          f"tuned NSGA-II better in {wins['tuned NSGA-II']}, HADE-NS better in {wins['HADE-NS']}, no significant difference in {wins['none']}. "
          f"Infeasible archive points or runs: {bad}.", '']
    out['C_summary'] = wins


def part_b(L, out):
    B = load('full_runs', 'fronts_B.json')['runs']
    med = lambda x: float(np.median(x))
    MET = {'cost gap (%)': False, 'lowest cost ($)': False, 'curtailment above floor (MWh)': False, 'lowest curtailment (MWh)': False, 'HV': True}
    fm = lambda m, x: f'{x:.3f}' if m == 'HV' else (f'{x:,.0f}' if '$' in m or 'lowest curt' in m else f'{x:.2f}')
    L += ['## B: battery 10% / 4 h at 70% RE, 30 seeds, deterministic', '',
          'Four configurations on the same seeds: original and price encoding, without battery (main study and 30-seed price study) and with it. '
          'Gaps against the optimum of the same configuration; HV in one frame for all four configurations of a system.', '']
    ex30 = load('lambda_storage_pilot', 'fronts_lambda_storage_30_70_10seeds.json')['exact']
    ex118 = load('final_checks', 'fronts_final_checks.json')['exact_118_battery']
    configs = ['original', 'original + battery', 'price', 'price + battery']
    for system, ex in (('30', ex30), ('118', ex118)):
        g = 'Ultra-High (70%)|Deterministic'
        plain = np.array(load(f'compare_{system}_variants.json')['groups'][g]['ideal'])
        batt = np.array([ex['cost']['exact'], ex['emission']['exact'], max(ex['curtailment']['exact'], 0.0)])
        saved = load(f'fronts_{system}_unified_v2.json')
        price = load('lambda_pilot', f'fronts_lambda_{system}_deterministic_30seeds.json')['runs']
        runs = {}
        for a in ALGORITHMS:
            runs['original', a] = saved[f'{g}|{a}'][:N]
            runs['price', a] = [price[f'{g}|{a} (price encoding)'][str(i)] for i in range(N)]
            for c in ('original + battery', 'price + battery'):
                runs[c, a] = [B[f'{system}|{g}|{a}|{c}'][str(i)] for i in range(N)]
            assert len({tuple(r['seed'] for r in runs[c, a]) for c in configs}) == 1
        fronts = {k: [feas(r) for r in rs] for k, rs in runs.items()}
        bad = sum(b for v in fronts.values() for _, b in v)
        pts = np.vstack([F for v in fronts.values() for F, _ in v])
        ideal_c = np.minimum(plain, batt)
        span_c = pts.max(axis=0) - ideal_c
        vals = {}
        for (c, a), fl in fronts.items():
            ideal = batt if 'battery' in c else plain
            vals[c, a] = {'cost gap (%)': [100 * (F[:, 0].min() / ideal[0] - 1) for F, _ in fl],
                          'lowest cost ($)': [F[:, 0].min() for F, _ in fl],
                          'curtailment above floor (MWh)': [F[:, 2].min() - ideal[2] for F, _ in fl],
                          'lowest curtailment (MWh)': [F[:, 2].min() for F, _ in fl],
                          'HV': [hv3d((F - ideal_c) / span_c, np.full(3, REF)) for F, _ in fl]}
        name = 'IEEE 30-bus' if system == '30' else 'NREL-118'
        L += [f'### {name}', '', f"Exact optimum without / with the battery: cost {plain[0]:,.2f} / {batt[0]:,.2f}; curtailment floor "
              f"{plain[2]:,.2f} / {batt[2]:,.2f} MWh. Infeasible archive points or runs: {bad}.", '',
              '| Algorithm | Configuration | ' + ' | '.join(MET) + ' |', '|---|---|' + '---|' * len(MET)]
        res = {'medians': {}, 'tests': {}, 'pairs': {}}
        for a in ALGORITHMS:
            for c in configs:
                res['medians'][f'{a}|{c}'] = {m: med(vals[c, a][m]) for m in MET}
                L.append(f'| {a} | {c} | ' + ' | '.join(fm(m, med(vals[c, a][m])) for m in MET) + ' |')
        for title, x, y in (('Battery under the price encoding', 'price + battery', 'price'),
                            ('Battery under the original encoding', 'original + battery', 'original'),
                            ('Encoding with the battery', 'price + battery', 'original + battery')):
            L += ['', f'{title}: {x} against {y} (Holm over the 4 algorithms):', '', '| Metric | ' + ' | '.join(ALGORITHMS) + ' |',
                  '|---|' + '---|' * 4]
            for m, hi in MET.items():
                raw = [mw(vals[x, a][m], vals[y, a][m], hi) for a in ALGORITHMS]
                adj = holm(np.array([r[0] for r in raw]))
                cells = []
                for a, (p, d, b), pa in zip(ALGORITHMS, raw, adj):
                    better = {'first': x, 'second': y, 'tie': 'tie'}[b]
                    res['tests'][f'{title}|{a}|{m}'] = {'p_holm': float(pa), 'sig': bool(pa < 0.05), 'better': better}
                    cells.append(f"{better}{' *' if pa < 0.05 else ''}")
                L.append(f'| {m} | ' + ' | '.join(cells) + ' |')
        L += ['', 'Algorithm against algorithm, price + battery (Holm over the 6 pairs):', '', '| Metric | Ranking | Pairs involving HADE-NS |', '|---|---|---|']
        for m in ('cost gap (%)', 'curtailment above floor (MWh)', 'HV'):
            t = compare({a: vals['price + battery', a][m] for a in ALGORITHMS}, MET[m])
            res['pairs'][m] = t
            rk = rank({a: med(vals['price + battery', a][m]) for a in ALGORITHMS}, MET[m])
            L.append(f"| {m} | {' > '.join(rk)} | " + '; '.join(f"{p.replace(' vs ', '/')}: {r['favors']}{'*' if r['sig_holm'] else ''}"
                                                            for p, r in t.items() if 'HADE-NS' in p) + ' |')
        L.append('')
        out['B'][system] = res


def main():
    out, L = {'C': {}, 'B': {}}, ['# Full 30-seed runs: tuned NSGA-II baseline (C) and battery at 70% RE (B)', '',
                                  'Part A (network) is in results/network_pilot/network_30seeds.md.', '']
    if os.path.exists(os.path.join(OUT, 'fronts_C.json')):
        part_c(L, out)
    if os.path.exists(os.path.join(OUT, 'fronts_B.json')):
        part_b(L, out)
    with open(os.path.join(OUT, 'full_runs_CB.md'), 'w', encoding='utf-8') as fh:
        fh.write('\n'.join(L) + '\n')
    with open(os.path.join(OUT, 'full_runs_CB.json'), 'w') as fh:
        json.dump(out, fh, indent=1)
    print('\n'.join(L))


if __name__ == '__main__':
    main()
