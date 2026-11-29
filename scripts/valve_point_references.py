#!/usr/bin/env python3
"""
Reference values for the valve-point (non-convex) IEEE 30-bus variant ('30vpe').
With the valve-point term the cost is no longer convex, so there is no exact optimum
or exact Pareto front. This script computes, per penetration level (Deterministic):

  LOWER BOUND     convex QP optimum of the quadratic cost. The valve-point term is >= 0,
                  so this is a valid lower bound on the valve-point cost.
  UPPER BOUND 1   the QP solution re-evaluated with the valve-point cost (it is feasible).
  UPPER BOUND 2   multistart local search (SLSQP, analytic gradient, same linear
                  constraints) on the valve-point cost: the QP solution plus random
                  repaired feasible points; best feasible local optimum kept.
  Emission minimum and curtailment floor: exact (those objectives are unchanged).
  Epsilon-constraint QP points (convex front) re-evaluated with the valve-point cost:
  feasible points used later in the APPROXIMATE reference front.

Coefficients are synthetic (simulation/valve_point_data.py).
Output: results/valve_point_pilot/references_30.json
Usage:  python scripts/valve_point_references.py [n_starts=20] [n_eps=50]
"""
import json
import os
import sys
import time

import cvxpy as cp
import numpy as np
from scipy.optimize import minimize

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'simulation'))
from moeld_systems import FEAS_TOL, SYSTEMS  # noqa: E402

OUT_DIR = os.path.join(ROOT, 'results', 'valve_point_pilot')
SCENARIOS = {'Low (30%)': 30, 'High (50%)': 50, 'Ultra-High (70%)': 70}


def linear_constraints(S, D, re):
    """A x >= b for x = P flattened unit-major (unit 0 hours 0..23, unit 1 ...)."""
    N, T = S.N_GEN, S.HOURS
    rows, rhs = [], []
    for t in range(T):
        a = np.zeros(N * T)
        a[t::T] = 1.0
        rows += [a, -a, -a]              # thermal >= D - RE ; thermal <= D ; reserve
        rhs += [D[t] - re[t], -D[t], -(S.P_MAX.sum() - S.RESERVE * D[t])]
    for i in range(N):
        for t in range(1, T):
            a = np.zeros(N * T)
            a[i * T + t], a[i * T + t - 1] = 1.0, -1.0
            rows += [-a, a]
            rhs += [-S.RAMP[i], -S.RAMP[i]]
    return np.array(rows), np.array(rhs)


def local_search(V, x0, D, re, A, b):
    """One SLSQP run on the valve-point cost; returns (objectives, cv) of the result."""
    T = V.HOURS
    a_, b_, c_ = (np.repeat(np.asarray(v, dtype=float), T) for v in V.COST)
    e, f = (np.repeat(v, T) for v in V.valve_point)
    pmin = np.repeat(V.P_MIN, T)
    scale = 1.0 / max(abs(V.evaluate(x0, D, re, False, 0)[0][0, 0]), 1e-9)

    def fun(x):
        return scale * float(np.sum(a_ + b_ * x + c_ * x * x + e * np.abs(np.sin(f * (pmin - x)))))

    def jac(x):
        u = f * (pmin - x)
        return scale * (b_ + 2 * c_ * x - e * f * np.sign(np.sin(u)) * np.cos(u))

    res = minimize(fun, x0, jac=jac, method='SLSQP', bounds=list(zip(V.LOWER, V.UPPER)),
                   constraints=[{'type': 'ineq', 'fun': lambda x: A @ x - b, 'jac': lambda x: A}],
                   options={'maxiter': 1000, 'ftol': 1e-12})
    x = np.clip(res.x, V.LOWER, V.UPPER)
    obj, cv = V.evaluate(x, D, re, False, 0)
    if cv[0] > FEAS_TOL:                 # tiny constraint slack left by the solver
        x = V.repair(x, D, re)[0]
        obj, cv = V.evaluate(x, D, re, False, 0)
    return obj[0], float(cv[0])


def main():
    n_starts = int(sys.argv[1]) if len(sys.argv) > 1 else 20
    n_eps = int(sys.argv[2]) if len(sys.argv) > 2 else 50
    S, V = SYSTEMS['30'], SYSTEMS['30vpe']
    N, T = S.N_GEN, S.HOURS
    D = S.demand()
    a, bq, c = S.COST
    ea, eb, ec = S.EMIT
    out = {'system': '30vpe', 'coefficients': 'SYNTHETIC (simulation/valve_point_data.py)',
           'valve_point': {'e': V.valve_point[0].tolist(), 'f': V.valve_point[1].tolist()},
           'n_starts': n_starts, 'n_eps': n_eps, 'groups': {}}
    os.makedirs(OUT_DIR, exist_ok=True)

    for name, pen in SCENARIOS.items():
        t0 = time.time()
        re = S.re_avail(pen)                      # Deterministic: effective RE = available RE
        P = cp.Variable((N, T))
        acc = D - cp.sum(P, axis=0)
        cons = [P >= S.P_MIN[:, None], P <= S.P_MAX[:, None], acc >= 0, acc <= re,
                cp.sum(S.P_MAX[:, None] - P, axis=0) >= S.RESERVE * D,
                cp.abs(P[:, 1:] - P[:, :-1]) <= S.RAMP[:, None]]
        cost = T * a.sum() + cp.sum(bq @ P) + cp.sum(cp.multiply(c[:, None], cp.square(P)))
        emis = T * ea.sum() + cp.sum(eb @ P) + cp.sum(cp.multiply(ec[:, None], cp.square(P)))

        def solve(objective, extra=()):
            cp.Problem(cp.Minimize(objective), cons + list(extra)).solve(solver=cp.CLARABEL)
            return np.clip(P.value, S.P_MIN[:, None], S.P_MAX[:, None]).reshape(-1)

        x_qp = solve(cost)
        conv, cv_qp = S.evaluate(x_qp, D, re, False, 0)
        vpe_at_qp, _ = V.evaluate(x_qp, D, re, False, 0)
        lb, ub_qp = float(conv[0, 0]), float(vpe_at_qp[0, 0])
        e_hi = float(conv[0, 1])
        x_em = solve(emis)
        e_lo = float(S.evaluate(x_em, D, re, False, 0)[0][0, 1])
        k_floor = float(S.evaluate(solve(cp.sum(re - acc)), D, re, False, 0)[0][0, 2])

        # epsilon-constraint points of the convex front, re-evaluated with the valve-point cost
        eps_pts = []
        for eps in np.linspace(e_lo, e_hi, n_eps):
            x = solve(cost, [emis <= eps + 1e-9])
            o, cv = V.evaluate(x, D, re, False, 0)
            if cv[0] <= FEAS_TOL:
                eps_pts.append(o[0].tolist())

        # multistart local search on the valve-point cost
        A, b = linear_constraints(S, D, re)
        rng = np.random.RandomState(1000 + pen)
        starts = [x_qp] + [V.repair(rng.uniform(V.LOWER, V.UPPER), D, re)[0] for _ in range(n_starts - 1)]
        local = []
        for x0 in starts:
            o, cv = local_search(V, x0, D, re, A, b)
            local.append({'objectives': o.tolist(), 'cv': cv, 'feasible': cv <= FEAS_TOL})
        feas = [r for r in local if r['feasible']]
        ub_local = min(r['objectives'][0] for r in feas) if feas else None
        best = min(x for x in (ub_qp, ub_local) if x is not None)

        out['groups'][f"{name}|Deterministic"] = {
            'lower_bound_cost': lb, 'qp_solution_cv': float(cv_qp[0]),
            'upper_bound_qp_vpe': ub_qp, 'vpe_share_at_qp_pct': 100 * (ub_qp - lb) / ub_qp,
            'upper_bound_local_search': ub_local,
            'local_search_from_qp_start': local[0]['objectives'][0] if local[0]['feasible'] else None,
            'local_search_feasible': len(feas), 'local_search_costs': sorted(r['objectives'][0] for r in feas),
            'best_upper_bound_no_pilot': best, 'bracket_pct_no_pilot': 100 * (best - lb) / lb,
            'min_emission': e_lo, 'curtailment_floor': k_floor, 're_energy': float(re.sum()),
            'eps_points_vpe': eps_pts, 'local_points_vpe': [r['objectives'] for r in feas],
        }
        g = out['groups'][f"{name}|Deterministic"]
        print(f"{name:<17} LB {lb:,.1f} | QP solution with valve-point {ub_qp:,.1f} (valve-point share "
              f"{g['vpe_share_at_qp_pct']:.1f}%) | local search best {ub_local:,.1f} "
              f"({len(feas)}/{n_starts} feasible; from QP start {g['local_search_from_qp_start']:,.1f}) | "
              f"bracket [LB, UB] = {g['bracket_pct_no_pilot']:.2f}% | {time.time() - t0:.0f}s", flush=True)

    with open(os.path.join(OUT_DIR, 'references_30.json'), 'w') as f:
        json.dump(out, f, indent=1)
    print(f"Saved {os.path.join('results', 'valve_point_pilot', 'references_30.json')}")


if __name__ == '__main__':
    main()
