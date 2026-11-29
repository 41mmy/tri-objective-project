#!/usr/bin/env python3
"""
Exact reference for the IEEE 30-bus model with the DC network (losses and line limits): each objective, and the
cost-emission front by epsilon constraint. Losses enter the power balance by successive linearisation, so every
reported solution satisfies the nonlinear balance (residual reported).
Usage: python scripts/network_exact.py
"""
import json
import os
import sys
import warnings

import cvxpy as cp
import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'simulation'))
import moeld_systems as ms

RE_BUS = (21, 21)            # wind and solar at one hub, bus 22 (0-based 21): a generator site in MATPOWER case30
SCENARIO = {30: 'Low (30%)', 50: 'High (50%)', 70: 'Ultra-High (70%)'}
OUT = os.path.join(ROOT, 'results', 'network_pilot')


def network_system(decoder=None):
    base = ms.SYSTEMS['30']
    return ms.System(base.name + ' (DC network)', base._mod, base.pop_size, base.n_gen, decoder=decoder,
                     network={'re_bus': RE_BUS})


class Model:
    """One compiled problem per objective; losses are linearised around the previous iterate through parameters."""

    def __init__(self, S, pen, robust):
        warnings.filterwarnings('ignore')
        self.S, self.pen, self.robust = S, pen, robust
        self.D, T = S.demand(), S.HOURS
        self.re_eff = S.effective_re(S.re_avail(pen), robust, ms.GAMMA if robust else 0)
        (ca, cb, cc), (ea, eb, ec) = S.COST, S.EMIT
        self.P, self.A = cp.Variable((S.N_GEN, T)), cp.Variable(T)
        self.W, self.k0 = cp.Parameter((len(S.RATE), T)), cp.Parameter(T)
        self.eps = cp.Parameter(nonneg=True)
        flow = S.H_GEN @ self.P - np.outer(S.H_LOAD, self.D) + cp.multiply(S.H_RE, cp.reshape(self.A, (1, T), order='C'))
        self.F = {'cost': T * ca.sum() + cp.sum(cb @ self.P) + cp.sum(cp.multiply(cc[:, None], cp.square(self.P))),
                  'emission': T * ea.sum() + cp.sum(eb @ self.P) + cp.sum(cp.multiply(ec[:, None], cp.square(self.P))),
                  'curtailment': cp.sum(self.re_eff - self.A)}
        cons = [self.P >= S.P_MIN[:, None], self.P <= S.P_MAX[:, None], self.A >= 0, self.A <= self.re_eff,
                cp.sum(S.P_MAX[:, None] - self.P, axis=0) >= S.RESERVE * self.D,
                cp.abs(self.P[:, 1:] - self.P[:, :-1]) <= S.RAMP[:, None], cp.abs(flow) <= S.RATE[:, None],
                cp.sum(self.P, axis=0) + self.A == self.D + cp.sum(cp.multiply(self.W, flow), axis=0) - self.k0]
        self.prob = {t: cp.Problem(cp.Minimize(self.F[t]), cons) for t in self.F}
        self.prob_eps = cp.Problem(cp.Minimize(self.F['cost']), cons + [self.F['emission'] <= self.eps])

    def flows(self, p, a):
        S = self.S
        return S.H_GEN @ p - np.outer(S.H_LOAD, self.D) + S.H_RE * a[None, :]

    def solve(self, target, eps=None, max_iter=60):
        S = self.S
        prob = self.prob[target] if eps is None else self.prob_eps
        if eps is not None:
            self.eps.value = eps
        p_k = np.tile(((S.P_MIN + S.P_MAX) / 2)[:, None], (1, S.HOURS))
        a_k = np.minimum(self.re_eff, self.D)
        for it in range(max_iter):
            f_k = self.flows(p_k, a_k)
            self.W.value = 2 * S.LOSS_COEF[:, None] * f_k
            self.k0.value = np.sum(S.LOSS_COEF[:, None] * f_k ** 2, axis=0)
            prob.solve(solver=cp.CLARABEL)
            if self.P.value is None:
                return None
            step = max(np.abs(self.P.value - p_k).max(), np.abs(self.A.value - a_k).max())
            p_k, a_k = self.P.value.copy(), self.A.value.copy()
            if step < 1e-6:
                break
        f = self.flows(p_k, a_k)
        loss = np.sum(S.LOSS_COEF[:, None] * f ** 2, axis=0)
        obj, cv = S.evaluate(p_k.reshape(1, -1), self.D, S.re_avail(self.pen), self.robust, ms.GAMMA if self.robust else 0)
        return {'status': prob.status, 'iterations': it + 1, 'cost': float(self.F['cost'].value),
                'emission': float(self.F['emission'].value), 'curtailment': float(self.F['curtailment'].value),
                'losses_mwh': float(loss.sum()), 'balance_residual': float(np.abs(p_k.sum(0) + a_k - self.D - loss).max()),
                'binding_line_hours': int(np.sum(np.abs(f) > S.RATE[:, None] - 1e-3)),
                'evaluate': obj[0].tolist(), 'evaluate_cv': float(cv[0]), 'P': p_k.tolist()}


def main():
    os.makedirs(OUT, exist_ok=True)
    S = network_system()
    out = {'re_bus': [b + 1 for b in RE_BUS], 'groups': {}}
    for pen, sc in SCENARIO.items():
        for mode in ('Deterministic',):
            robust = mode == 'Robust'
            M = Model(S, pen, robust)
            g = {t: M.solve(t) for t in ('cost', 'emission', 'curtailment')}
            lo, hi = g['emission']['emission'], g['cost']['emission']
            front = []
            for e in np.linspace(lo, hi, 50):
                r = M.solve('cost', eps=e + 1e-9)
                if r and r['evaluate_cv'] <= ms.FEAS_TOL:
                    front.append(r['evaluate'])
            for v in g.values():
                v.pop('P')
            g['front'] = front
            out['groups'][f'{sc}|{mode}'] = g
            c, e, k = g['cost'], g['emission'], g['curtailment']
            print(f"{sc}: min cost {c['cost']:.2f} (losses {c['losses_mwh']:.1f} MWh, binding line-hours {c['binding_line_hours']}, "
                  f"balance residual {c['balance_residual']:.1e}, evaluate cost {c['evaluate'][0]:.2f} cv {c['evaluate_cv']:.1e}) | "
                  f"min emission {e['emission']:.4f} | curtailment floor {k['curtailment']:.3f} (evaluate {k['evaluate'][2]:.3f}) | "
                  f"front {len(front)} points", flush=True)
    with open(os.path.join(OUT, 'exact_network.json'), 'w') as fh:
        json.dump(out, fh, indent=1)


if __name__ == '__main__':
    main()
