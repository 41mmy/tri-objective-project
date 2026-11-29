#!/usr/bin/env python3
"""
Exact dispatch model with an optional battery and a must-run (Pmin) sensitivity. Pilot, deterministic mode only.
Usage: python scripts/flex_exact.py
"""
import csv
import json
import os
import sys

import cvxpy as cp
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'simulation'))
from moeld_systems import SYSTEMS

OUT = os.path.join(ROOT, 'results', 'flexibility_pilot')
PENETRATIONS = [30, 50, 70]
ETA = float(np.sqrt(0.90))
POWER_FRACTIONS, DURATIONS, PMIN_SCALES = [0.05, 0.10, 0.20], [2, 4], [0.75, 0.5]
SIM_TOL, PENALTY, COST_SLACK = 1e-3, 1e-6, 1e-6
OBJECTIVES = ['curtailment', 'cost', 'emission']


def build(S, pen, storage, pmin_scale, flag=None):
    """flag: None = no charge/discharge flag, 'var' = binary variable, array = fixed 0/1 pattern (1 = charging allowed)."""
    D, R = S.demand(), S.re_avail(pen)
    N, T = S.N_GEN, S.HOURS
    pmin = S.P_MIN * pmin_scale
    (ca, cb, cc), (ea, eb, ec) = S.COST, S.EMIT
    P, A = cp.Variable((N, T)), cp.Variable(T)
    cons = [P >= pmin[:, None], P <= S.P_MAX[:, None], A >= 0, A <= R,
            cp.sum(S.P_MAX[:, None] - P, axis=0) >= S.RESERVE * D,
            cp.abs(P[:, 1:] - P[:, :-1]) <= S.RAMP[:, None]]
    v = {'P': P, 'A': A}
    if storage:
        p_s, e_max = storage
        c, d, E = cp.Variable(T), cp.Variable(T), cp.Variable(T)
        e0 = 0.5 * e_max
        cons += [cp.sum(P, axis=0) + A + d - c == D, c >= 0, d >= 0, c <= p_s, d <= p_s,
                 E == cp.hstack([e0, E[:-1]]) + ETA * c - d / ETA, E >= 0, E <= e_max, E[-1] >= e0]
        if flag is not None:
            u = cp.Variable(T, boolean=True) if isinstance(flag, str) else flag
            cons += [c <= p_s * u, d <= p_s * (1 - u)]
            v['u'] = u
        v.update(c=c, d=d, E=E)
        throughput = cp.sum(c + d)
    else:
        cons += [cp.sum(P, axis=0) + A == D]
        throughput = 0
    f = {'cost': T * ca.sum() + cp.sum(cb @ P) + cp.sum(cp.multiply(cc[:, None], cp.square(P))),
         'emission': T * ea.sum() + cp.sum(eb @ P) + cp.sum(cp.multiply(ec[:, None], cp.square(P))),
         'curtailment': cp.sum(R - A)}
    return v, cons, f, throughput, (D, R, pmin)


def verify(S, v, data, storage):
    """Objectives and the largest constraint violation, recomputed with numpy from the solution."""
    D, R, pmin = data
    P, A = v['P'].value, v['A'].value
    (ca, cb, cc), (ea, eb, ec) = S.COST, S.EMIT
    quad = lambda a, b, c_: float(np.sum(a[:, None] + b[:, None] * P + c_[:, None] * P ** 2))
    net = np.zeros(S.HOURS)
    viol = [np.max(pmin[:, None] - P), np.max(P - S.P_MAX[:, None]), np.max(-A), np.max(A - R),
            np.max(S.RESERVE * D - np.sum(S.P_MAX[:, None] - P, axis=0)),
            np.max(np.abs(np.diff(P, axis=1)) - S.RAMP[:, None])]
    sim = 0.0
    if storage:
        p_s, e_max = storage
        c, d = v['c'].value, v['d'].value
        net = d - c
        soc = 0.5 * e_max + np.cumsum(ETA * c - d / ETA)
        viol += [np.max(-c), np.max(-d), np.max(c - p_s), np.max(d - p_s), np.max(-soc), np.max(soc - e_max),
                 0.5 * e_max - soc[-1]]
        sim = float(np.max(np.minimum(c, d)))
    viol.append(np.max(np.abs(P.sum(axis=0) + A + net - D)))
    return {'cost': quad(ca, cb, cc), 'emission': quad(ea, eb, ec), 'curtailment': float(np.sum(R - A)),
            'max_violation': float(max(viol)), 'simultaneous': sim}


def storage_pattern(S, pen, storage, thermal_total):
    """Charge/discharge flags that minimise curtailment for a fixed hourly thermal output (mixed-integer LP, HiGHS)."""
    D, R, T = S.demand(), S.re_avail(pen), S.HOURS
    p_s, e_max = storage
    A, c, d, E, u = cp.Variable(T), cp.Variable(T), cp.Variable(T), cp.Variable(T), cp.Variable(T, boolean=True)
    cons = [thermal_total + A + d - c == D, A >= -1e-6, A <= R + 1e-6, c >= 0, d >= 0, c <= p_s * u, d <= p_s * (1 - u),
            E == cp.hstack([0.5 * e_max, E[:-1]]) + ETA * c - d / ETA, E >= 0, E <= e_max, E[-1] >= 0.5 * e_max]
    cp.Problem(cp.Minimize(cp.sum(R - A)), cons).solve(solver=cp.HIGHS)
    return u.value


def solve_one(S, pen, storage, pmin_scale, target, cost_bound=None, p_least_cost=None):
    """
    Solve one objective. With storage, escalate until charge and discharge do not overlap:
    plain -> throughput penalty -> least throughput at the same objective value -> net sign -> binary flag.
    The reported solution is always a convex solve; fixed flags only switch charging or discharging off per hour.
    """
    failed = lambda level, status: {'simultaneous': float('inf'), 'status': status, 'method': level}

    def attempt(level, value, plain):
        flag = None
        if level == 'net sign':
            flag = (plain['s'] < 0).astype(float)
        if level == 'binary':
            if target == 'curtailment' and cost_bound is not None:
                flag = storage_pattern(S, pen, storage, p_least_cost.sum(axis=0))
            else:
                v, cons, f, _, _ = build(S, pen, storage, pmin_scale, flag='var')
                solver = ({'solver': cp.HIGHS} if target == 'curtailment'
                          else {'solver': cp.SCIP, 'scip_params': {'limits/time': 300}})
                try:
                    cp.Problem(cp.Minimize(f[target]), cons).solve(**solver)
                except cp.error.SolverError:
                    return failed(level, 'mixed-integer solver failed')
                flag = v['u'].value
            if flag is None:
                return failed(level, 'no mixed-integer solution')
            flag = np.round(flag)
        v, cons, f, throughput, data = build(S, pen, storage, pmin_scale, flag=flag)
        if cost_bound is not None:
            cons = cons + [f['cost'] / cost_bound <= 1 + COST_SLACK]
        obj = f[target]
        if level == 'penalty':
            obj = obj + PENALTY * throughput
        if level == 'least throughput':
            scale = max(1.0, abs(value))
            cons = cons + [f[target] / scale <= value / scale + COST_SLACK]
            obj = throughput
        prob = cp.Problem(cp.Minimize(obj), cons)
        tight = {'tol_gap_abs': 1e-11, 'tol_gap_rel': 1e-11, 'tol_feas': 1e-11} if level == 'least throughput' else {}
        try:
            prob.solve(solver=cp.CLARABEL, **tight)
        except cp.error.SolverError:
            return failed(level, 'solver failed')
        if v['P'].value is None:
            return failed(level, prob.status)
        r = verify(S, v, data, storage)
        r.update(status=prob.status, method=level, P=v['P'].value,
                 s=(v['d'].value - v['c'].value) if storage else None)
        return r

    if not storage:
        levels = ['plain']
    elif target == 'curtailment':
        levels = ['plain', 'penalty', 'least throughput', 'binary']
    else:
        levels = ['plain', 'penalty', 'least throughput', 'net sign', 'binary']
    trail, value, plain, best = {}, None, None, None
    for level in levels:
        r = attempt(level, value, plain)
        if level == 'plain':
            value, plain = r[target], r
        trail[level] = r['simultaneous']
        if r['simultaneous'] <= SIM_TOL:
            # for cost and emission the plain solve is a lower bound: a fixed-flag solution within 1e-6 of it is optimal
            r['above_relaxed_bound'] = (r[target] - value) / max(1.0, abs(value))
            if best is None or r[target] < best[target]:
                best = r
            if target == 'curtailment' or r['above_relaxed_bound'] <= 1e-6:
                break
    r = best if best is not None else r
    r['simultaneous_by_method'] = trail
    r.setdefault('P', None), r.setdefault('s', None)
    return r


def solve_case(S, pen, storage=None, pmin_scale=1.0):
    out = {t: solve_one(S, pen, storage, pmin_scale, t) for t in OBJECTIVES}
    out['least_cost_curtailment'] = solve_one(S, pen, storage, pmin_scale, 'curtailment',
                                              cost_bound=out['cost']['cost'], p_least_cost=out['cost']['P'])
    for r in out.values():
        r.pop('P'), r.pop('s')
    return out


def cases_for(S):
    peak = S.demand().max()
    cases = [('no storage', None, 1.0, 0.0, 0.0)]
    for frac in POWER_FRACTIONS:
        for h in DURATIONS:
            p_s = frac * peak
            cases.append((f'storage {int(frac * 100)}% / {h} h', (p_s, p_s * h), 1.0, p_s, p_s * h))
    for sc in PMIN_SCALES:
        cases.append((f'Pmin x {sc}', None, sc, 0.0, 0.0))
    return cases


def main():
    os.makedirs(OUT, exist_ok=True)
    rows, raw = [], {}
    cache = os.path.join(OUT, 'exact_results.json')
    if os.path.exists(cache):
        with open(cache) as fh:
            raw = json.load(fh)
    for key, S in SYSTEMS.items():
        D = S.demand()
        for pen in PENETRATIONS:
            R = S.re_avail(pen)
            base = None
            for name, storage, sc, p_s, e_max in cases_for(S):
                tag = f'{key}|{pen}|{name}'
                if tag not in raw:
                    raw[tag] = solve_case(S, pen, storage, sc)
                    with open(cache, 'w') as fh:
                        json.dump(raw, fh, indent=1)
                res = raw[tag]
                base = base or res
                floor, cost = res['curtailment']['curtailment'], res['cost']['cost']
                floor0, cost0 = base['curtailment']['curtailment'], base['cost']['cost']
                eq9 = float(np.maximum(R - D + sc * S.TOTAL_PMIN, 0).sum())
                row = {'system': S.name, 'RE%': pen, 'case': name, 'P_s (MW)': p_s, 'E_max (MWh)': e_max,
                       'floor (MWh/day)': floor, 'floor reduction (MWh)': floor0 - floor,
                       'floor reduction (%)': 100 * (floor0 - floor) / floor0 if floor0 > 1e-6 else float('nan'),
                       'least-cost ($)': cost, 'cost saving ($)': cost0 - cost,
                       'cost saving (%)': 100 * (cost0 - cost) / cost0,
                       'curtailment of least-cost schedule (MWh)': res['least_cost_curtailment']['curtailment'],
                       'min emission (t)': res['emission']['emission'],
                       'simultaneous c/d max (MW)': max(res[k]['simultaneous'] for k in res),
                       'method (floor/cost/emission/least-cost curt.)': '/'.join(
                           res[k]['method'] for k in OBJECTIVES + ['least_cost_curtailment']),
                       'eq. 9 floor (MWh)': eq9 if storage is None else float('nan'),
                       'cost above relaxed bound (relative)': res['cost'].get('above_relaxed_bound', 0.0),
                       'max violation': max(res[k].get('max_violation', float('nan')) for k in res),
                       'status': ','.join(sorted({res[k]['status'] for k in res}))}
                rows.append(row)
                print(f"{S.name:12s} {pen}% {name:20s} floor {floor:10.3f}  cost {cost:14.2f}  "
                      f"lc-curt {row['curtailment of least-cost schedule (MWh)']:10.3f}  "
                      f"sim {row['simultaneous c/d max (MW)']:.1e}  {row['method (floor/cost/emission/least-cost curt.)']}"
                      f"  viol {row['max violation']:.1e}  {row['status']}", flush=True)

    cols = list(rows[0])
    with open(os.path.join(OUT, 'exact_table.csv'), 'w', newline='') as fh:
        w = csv.DictWriter(fh, fieldnames=cols)
        w.writeheader()
        w.writerows(rows)

    def fmt(x):
        if isinstance(x, float):
            return '-' if np.isnan(x) else (f'{x:.1e}' if 0 < abs(x) < 1e-3 else f'{x:,.2f}')
        return str(x)

    notes = [
        '# Exact model with storage and must-run sensitivity (pilot)', '',
        'Assumptions (none of these are measured data):', '',
        f'- Battery round-trip efficiency 90% (charge and discharge efficiency {ETA:.4f} each).',
        '- Battery power P_s = 5%, 10%, 20% of peak demand; energy E_max = P_s x 2 h or 4 h. Sizes are assumed, not taken from a real project.',
        '- State of charge starts at 50% of E_max and must end at or above it.',
        '- Spinning reserve is provided by thermal units only (conservative: the battery adds no reserve).',
        '- Deterministic mode only. Storage has no cost, emission or degradation term.',
        '- "Pmin x k" scales every unit\'s minimum output by k, without storage; ramp limits are unchanged.',
        '- A curtailment value is reported only from a solution with no simultaneous charge and discharge (max below 1e-3 MW).',
        '  Method per solve: plain = no fix needed; penalty = 1e-6 x throughput added to the objective; least throughput = second solve that keeps the objective value and minimises throughput;',
        '  net sign (cost and emission only) = each hour allowed only the direction of its net storage power, accepted when the result stays within 1e-6 of the plain solve, which is a lower bound;',
        '  binary = charge/discharge flag from a mixed-integer solve (HiGHS; for the least-cost schedule the hourly thermal output is fixed at the least-cost dispatch), then a convex re-solve with the flag fixed.',
        '']
    with open(os.path.join(OUT, 'exact_table.md'), 'w', encoding='utf-8') as fh:
        fh.write('\n'.join(notes) + '\n')
        fh.write('| ' + ' | '.join(cols) + ' |\n|' + '---|' * len(cols) + '\n')
        for r in rows:
            fh.write('| ' + ' | '.join(fmt(r[c]) for c in cols) + ' |\n')

    marginal = []
    for key, S in SYSTEMS.items():
        for pen in PENETRATIONS:
            sel = {r['case']: r for r in rows if r['system'] == S.name and r['RE%'] == pen}
            for h in DURATIONS:
                prev = sel['no storage']
                for frac in POWER_FRACTIONS:
                    cur = sel[f'storage {int(frac * 100)}% / {h} h']
                    de = cur['E_max (MWh)'] - prev['E_max (MWh)']
                    marginal.append({
                        'system': S.name, 'RE%': pen, 'duration (h)': h, 'step': f"{prev['case']} -> {cur['case']}",
                        'added E_max (MWh)': de,
                        'curtailment avoided per MWh of storage (step)': (prev['floor (MWh/day)'] - cur['floor (MWh/day)']) / de,
                        '$ saved per MWh of storage (step)': (prev['least-cost ($)'] - cur['least-cost ($)']) / de,
                        'curtailment avoided per MWh of storage (average)': cur['floor reduction (MWh)'] / cur['E_max (MWh)'],
                        '$ saved per MWh of storage (average)': cur['cost saving ($)'] / cur['E_max (MWh)']})
                    prev = cur
    mcols = list(marginal[0])
    with open(os.path.join(OUT, 'marginal_value.csv'), 'w', newline='') as fh:
        w = csv.DictWriter(fh, fieldnames=mcols)
        w.writeheader()
        w.writerows(marginal)
    with open(os.path.join(OUT, 'marginal_value.md'), 'w', encoding='utf-8') as fh:
        fh.write('# Marginal value of storage energy (per day, exact model)\n\n')
        fh.write('| ' + ' | '.join(mcols) + ' |\n|' + '---|' * len(mcols) + '\n')
        for r in marginal:
            fh.write('| ' + ' | '.join(fmt(r[c]) for c in mcols) + ' |\n')

    fig, axes = plt.subplots(2, 2, figsize=(10, 7))
    colors = {30: '#2a78d6', 50: '#eb6834', 70: '#1baa7c'}
    for j, (key, S) in enumerate(SYSTEMS.items()):
        for pen in PENETRATIONS:
            sel = [r for r in rows if r['system'] == S.name and r['RE%'] == pen and 'Pmin' not in r['case']]
            for h, ls, mk in zip(DURATIONS, ['-', '--'], ['o', 's']):
                pts = [sel[0]] + [r for r in sel if r['case'].endswith(f'/ {h} h')]
                x = [p['E_max (MWh)'] for p in pts]
                axes[0, j].plot(x, [p['floor reduction (MWh)'] for p in pts], ls, marker=mk, color=colors[pen],
                                label=f'{pen}% RE, {h} h')
                axes[1, j].plot(x, [p['cost saving ($)'] for p in pts], ls, marker=mk, color=colors[pen],
                                label=f'{pen}% RE, {h} h')
        axes[0, j].set_title(S.name)
        axes[0, j].set_ylabel('Curtailment floor reduction (MWh/day)')
        axes[1, j].set_ylabel('Least-cost saving ($/day)')
        axes[1, j].set_xlabel('Storage energy E_max (MWh)')
        for ax in axes[:, j]:
            ax.grid(alpha=0.3)
        axes[0, j].legend(fontsize=7)
    fig.tight_layout()
    fig.savefig(os.path.join(OUT, 'flex_curve.png'), dpi=200)
    print(f'Saved {OUT}')


if __name__ == '__main__':
    main()
