#!/usr/bin/env python3
"""Test systems (IEEE 30-bus, NREL-118) with one shared evaluate() and ramp-aware repair()."""
import numpy as np

import system_data_118 as _m118
import system_data_30 as _m30

FEAS_TOL = 1e-2
UNCERTAINTY = 0.15  # robust mode: downside derating of the Gamma highest-renewable hours
GAMMA = 6


class System:
    def __init__(self, name, mod, pop_size, n_gen, decoder=None, storage=None, network=None, valve_point=None):
        self.name = name
        self._mod = mod
        self.N_GEN, self.HOURS = mod.N_GEN, mod.HOURS
        self.DIM = self.N_GEN * self.HOURS
        self.P_MIN, self.P_MAX = mod.P_MIN.astype(float), mod.P_MAX.astype(float)
        self.TOTAL_PMIN, self.TOTAL_PMAX = self.P_MIN.sum(), self.P_MAX.sum()
        self.LOWER, self.UPPER = np.repeat(self.P_MIN, self.HOURS), np.repeat(self.P_MAX, self.HOURS)
        self.COST = (mod.COST_A, mod.COST_B, mod.COST_C)
        self.EMIT = (mod.EMIT_A, mod.EMIT_B, mod.EMIT_C)
        self.RAMP = mod.RAMP_RATE.astype(float)
        self.RESERVE = mod.RESERVE_FACTOR
        self.pop_size, self.n_gen = pop_size, n_gen
        self.budget = pop_size * (n_gen + 1)
        self.decoder = decoder
        self.valve_point = None if valve_point is None else (
            np.asarray(valve_point['e'], dtype=float), np.asarray(valve_point['f'], dtype=float))
        if decoder:
            self.DIM = self.HOURS + 1
            self.LOWER, self.UPPER = np.zeros(self.DIM), np.ones(self.DIM)
        self.storage = storage
        self.N_CORE = self.DIM
        self.network = network
        if network:
            self._setup_network(network)
        if storage:
            self.DIM += self.HOURS
            self.LOWER = np.concatenate([self.LOWER, np.full(self.HOURS, -storage['p_s'])])
            self.UPPER = np.concatenate([self.UPPER, np.full(self.HOURS, storage['p_s'])])

    def demand(self):
        return self._mod.generate_load_profile()

    def re_avail(self, penetration_pct):
        return self._mod.get_re_profiles(penetration_pct)

    @staticmethod
    def effective_re(re_avail, robust, gamma=GAMMA):
        re_eff = re_avail.copy()
        if robust and gamma > 0:
            unc = UNCERTAINTY * re_avail
            worst = np.argsort(-unc)[:gamma]
            re_eff[worst] -= unc[worst]
            re_eff = np.clip(re_eff, 0, None)
        return re_eff

    def decode(self, X, pf=None):
        """Price encoding: x = [u_1..u_H, w]. Hourly price lambda_t = lo(w) + u_t (hi(w) - lo(w)); each unit runs at its equal-incremental-cost output for the blended cost w*cost + (1-w)*s*emission."""
        X = np.atleast_2d(X)
        H, w = self.HOURS, X[:, -1:]
        b = w * self.COST[1][None, :] + (1 - w) * self.decoder['s'] * self.EMIT[1][None, :]
        c = np.maximum(w * self.COST[2][None, :] + (1 - w) * self.decoder['s'] * self.EMIT[2][None, :], 1e-12)
        lo = b.min(axis=1, keepdims=True)
        hi = (b + 2 * c * self.P_MAX[None, :]).max(axis=1, keepdims=True)
        lam = lo + X[:, :H] * (hi - lo)
        price = lam[:, None, :] if pf is None else lam[:, None, :] / pf                 # pf: loss penalty factors (n, units, hours)
        P = np.clip((price - b[:, :, None]) / (2 * c[:, :, None]), self.P_MIN[None, :, None], self.P_MAX[None, :, None])
        return P.reshape(X.shape[0], self.N_GEN * H)

    def evaluate(self, X, demand, re_avail, robust, gamma=GAMMA):
        X = np.atleast_2d(X)
        if self.network:
            return self._evaluate_network(X, demand, re_avail, robust, gamma)
        if self.storage:
            return self._evaluate_storage(X, demand, re_avail, robust, gamma)
        if self.decoder:
            X = self._repair_thermal(self.decode(X), demand, self.effective_re(re_avail, robust, gamma))
        n, G, H = X.shape[0], self.N_GEN, self.HOURS
        P = np.clip(X.reshape(n, G, H), self.P_MIN[None, :, None], self.P_MAX[None, :, None])
        re_eff = self.effective_re(re_avail, robust, gamma)

        def quad(coef):
            a, b, c = (np.asarray(v).reshape(1, G, 1) for v in coef)
            return np.sum(a + b * P + c * P ** 2, axis=(1, 2))

        thermal = P.sum(axis=1)
        accepted = np.clip(demand[None, :] - thermal, 0, re_eff[None, :])
        curtailment = np.sum(np.maximum(re_eff[None, :] - accepted, 0), axis=1)
        cv_balance = np.sum(np.abs(thermal + accepted - demand[None, :]), axis=1)
        cv_excess = np.sum(np.maximum(thermal - demand[None, :], 0), axis=1)
        cv_ramp = np.sum(np.maximum(np.abs(np.diff(P, axis=2)) - self.RAMP[None, :, None], 0), axis=(1, 2))
        reserve = np.sum(self.P_MAX[None, :, None] - P, axis=1)
        cv_reserve = np.sum(np.maximum(self.RESERVE * demand[None, :] - reserve, 0), axis=1)
        cost = quad(self.COST)
        if self.valve_point is not None:
            e, f = (v[None, :, None] for v in self.valve_point)
            cost = cost + np.sum(e * np.abs(np.sin(f * (self.P_MIN[None, :, None] - P))), axis=(1, 2))
        obj = np.column_stack([cost, quad(self.EMIT), curtailment])
        return obj, cv_balance + cv_excess + cv_ramp + cv_reserve

    def repair(self, X, demand, re_eff):
        if self.network:
            X = np.atleast_2d(X)
            return np.clip(X, self.LOWER, self.UPPER) if self.decoder else self._repair_network(X, demand, re_eff)
        if self.storage:
            return self._repair_storage(X, demand, re_eff)
        if self.decoder:
            return np.clip(np.atleast_2d(X), self.LOWER, self.UPPER)
        return self._repair_thermal(X, demand, re_eff)

    def _repair_thermal(self, X, demand, re_eff):
        X = np.atleast_2d(X)
        n, G, H = X.shape[0], self.N_GEN, self.HOURS
        P = X.reshape(n, G, H).copy()
        pmin = np.broadcast_to(self.P_MIN[None, :], (n, G))
        pmax = np.broadcast_to(self.P_MAX[None, :], (n, G))
        ramp = self.RAMP[None, :]
        for t in range(H):
            if t == 0:
                lo, hi = pmin, pmax
            else:
                lo = np.maximum(pmin, P[:, :, t - 1] - ramp)
                hi = np.minimum(pmax, P[:, :, t - 1] + ramp)
            P[:, :, t] = np.clip(P[:, :, t], lo, hi)
            target_min = max(demand[t] - re_eff[t], self.TOTAL_PMIN)
            target_max = demand[t]
            total = P[:, :, t].sum(axis=1)
            low = total < target_min - 0.1
            if np.any(low):
                room = hi[low] - P[low, :, t]
                scale = np.minimum((target_min - total[low])[:, None] / np.maximum(room.sum(1, keepdims=True), 1e-6), 1.0)
                P[low, :, t] += room * scale
            high = total > target_max + 0.1
            if np.any(high):
                room = P[high, :, t] - lo[high]
                scale = np.minimum((total[high] - target_max)[:, None] / np.maximum(room.sum(1, keepdims=True), 1e-6), 1.0)
                P[high, :, t] -= room * scale
            P[:, :, t] = np.clip(P[:, :, t], lo, hi)
        return P.reshape(n, G * H)


    def _soc(self, s):
        st = self.storage
        return 0.5 * st['e_max'] + np.cumsum(st['eta'] * np.maximum(-s, 0) - np.maximum(s, 0) / st['eta'], axis=1)

    def _storage_sweep(self, s, demand, re_eff):
        """Clip net storage power hour by hour so the state of charge stays in range and can return to its start."""
        st = self.storage
        p_s, e_max, eta, e0 = st['p_s'], st['e_max'], st['eta'], 0.5 * st['e_max']
        s = np.clip(s, -p_s, p_s)
        E = np.full(s.shape[0], e0)
        for t in range(self.HOURS):
            floor = max(0.0, e0 - eta * p_s * (self.HOURS - 1 - t))
            head = max(self.TOTAL_PMAX - self.RESERVE * demand[t] + re_eff[t] - demand[t], 0.0)
            s_max = np.where(E >= floor, np.minimum(p_s, (E - floor) * eta), -(floor - E) / eta)
            s_max = np.minimum(s_max, max(demand[t] - self.TOTAL_PMIN, 0.0))
            s_min = np.maximum(np.maximum(-p_s, -(e_max - E) / eta), -head)
            s[:, t] = np.clip(s[:, t], np.minimum(s_min, s_max), s_max)
            E = E + eta * np.maximum(-s[:, t], 0) - np.maximum(s[:, t], 0) / eta
        return s

    def _repair_thermal_net(self, X, net, re_eff):
        """Ramp-aware thermal repair against an hourly net demand per solution (demand minus storage power)."""
        n, G, H = X.shape[0], self.N_GEN, self.HOURS
        P = X.reshape(n, G, H).copy()
        pmin = np.broadcast_to(self.P_MIN[None, :], (n, G))
        pmax = np.broadcast_to(self.P_MAX[None, :], (n, G))
        ramp = self.RAMP[None, :]
        for t in range(H):
            if t == 0:
                lo, hi = pmin, pmax
            else:
                lo = np.maximum(pmin, P[:, :, t - 1] - ramp)
                hi = np.minimum(pmax, P[:, :, t - 1] + ramp)
            P[:, :, t] = np.clip(P[:, :, t], lo, hi)
            target_min = np.maximum(net[:, t] - (re_eff[:, t] if re_eff.ndim == 2 else re_eff[t]), self.TOTAL_PMIN)
            total = P[:, :, t].sum(axis=1)
            low = total < target_min - 0.1
            if np.any(low):
                room = hi[low] - P[low, :, t]
                scale = np.minimum((target_min[low] - total[low])[:, None] / np.maximum(room.sum(1, keepdims=True), 1e-6), 1.0)
                P[low, :, t] += room * scale
            high = total > net[:, t] + 0.1
            if np.any(high):
                room = P[high, :, t] - lo[high]
                scale = np.minimum((total[high] - net[high, t])[:, None] / np.maximum(room.sum(1, keepdims=True), 1e-6), 1.0)
                P[high, :, t] -= room * scale
            P[:, :, t] = np.clip(P[:, :, t], lo, hi)
        return P.reshape(n, G * H)

    def _repair_storage(self, X, demand, re_eff):
        X = np.atleast_2d(X)
        s = self._storage_sweep(X[:, self.N_CORE:].copy(), demand, re_eff)
        if self.decoder:
            core = np.clip(X[:, :self.N_CORE], self.LOWER[:self.N_CORE], self.UPPER[:self.N_CORE])
        else:
            core = self._repair_thermal_net(X[:, :self.N_CORE], demand[None, :] - s, re_eff)
        return np.hstack([core, s])

    def _evaluate_storage(self, X, demand, re_avail, robust, gamma):
        n, G, H, st = X.shape[0], self.N_GEN, self.HOURS, self.storage
        re_eff = self.effective_re(re_avail, robust, gamma)
        s = np.clip(X[:, self.N_CORE:], -st['p_s'], st['p_s'])           # net storage power, positive = discharge
        core = X[:, :self.N_CORE]
        if self.decoder:
            core = self._repair_thermal_net(self.decode(core), demand[None, :] - s, re_eff)
        P = np.clip(core.reshape(n, G, H), self.P_MIN[None, :, None], self.P_MAX[None, :, None])

        def quad(coef):
            a, b, c = (np.asarray(v).reshape(1, G, 1) for v in coef)
            return np.sum(a + b * P + c * P ** 2, axis=(1, 2))

        supply = P.sum(axis=1) + s
        accepted = np.clip(demand[None, :] - supply, 0, re_eff[None, :])
        curtailment = np.sum(np.maximum(re_eff[None, :] - accepted, 0), axis=1)
        cv_balance = np.sum(np.abs(supply + accepted - demand[None, :]), axis=1)
        cv_excess = np.sum(np.maximum(supply - demand[None, :], 0), axis=1)
        cv_ramp = np.sum(np.maximum(np.abs(np.diff(P, axis=2)) - self.RAMP[None, :, None], 0), axis=(1, 2))
        reserve = np.sum(self.P_MAX[None, :, None] - P, axis=1)
        cv_reserve = np.sum(np.maximum(self.RESERVE * demand[None, :] - reserve, 0), axis=1)
        E = self._soc(s)
        cv_soc = (np.sum(np.maximum(-E, 0) + np.maximum(E - st['e_max'], 0), axis=1)
                  + np.maximum(0.5 * st['e_max'] - E[:, -1], 0))
        obj = np.column_stack([quad(self.COST), quad(self.EMIT), curtailment])
        return obj, cv_balance + cv_excess + cv_ramp + cv_reserve + cv_soc


    def _setup_network(self, network):
        """DC network: units at their buses, demand spread by the IEEE bus-load shares, wind and solar at network['re_bus']."""
        import network30 as nw
        self._nw = nw
        tot = self._mod.BASE_DEMAND
        wind, solar = self._mod.generate_wind_profile(0.6 * tot), self._mod.generate_solar_profile(0.4 * tot)
        share = wind / (wind + solar)                                    # independent of the penetration level
        G = np.zeros((nw.N_BUS, self.N_GEN))
        G[nw.GEN_BUS, np.arange(self.N_GEN)] = 1.0
        bw, bs = network['re_bus']
        self.H_GEN = nw.PTDF @ G
        self.H_LOAD = nw.PTDF @ nw.LOAD_SHARE
        self.H_RE = nw.PTDF[:, [bw]] * share[None, :] + nw.PTDF[:, [bs]] * (1 - share[None, :])
        self.LOSS_COEF, self.RATE = nw.LOSS_COEF, nw.RATE

    def network_cap(self, P, demand, re_eff):
        """Largest renewable injection (n, hours) that keeps every line within its limit for thermal output P."""
        base = np.einsum('lg,ngh->nlh', self.H_GEN, P) - self.H_LOAD[None, :, None] * demand[None, None, :]
        h = self.H_RE[None]
        rate = self.RATE[None, :, None]
        with np.errstate(divide='ignore', invalid='ignore'):
            up = np.where(h > 1e-12, (rate - base) / h, np.where(h < -1e-12, (-rate - base) / h, np.inf))
        return np.clip(np.min(up, axis=1), 0, re_eff[None, :]), base

    def network_state(self, P, demand, re_eff, iters=8):
        """Accepted renewable power, losses and line flows for thermal output P (n, units, hours). The hub is curtailed
        when demand is covered or when its injection would overload a line."""
        thermal = P.sum(axis=1)
        cap, base = self.network_cap(P, demand, re_eff)
        A = np.clip(demand[None, :] - thermal, 0, cap)
        for _ in range(iters):
            f = base + self.H_RE[None] * A[:, None, :]
            L = np.sum(self.LOSS_COEF[None, :, None] * f ** 2, axis=1)
            A = np.clip(demand[None, :] + L - thermal, 0, cap)
        f = base + self.H_RE[None] * A[:, None, :]
        L = np.sum(self.LOSS_COEF[None, :, None] * f ** 2, axis=1)
        return A, L, f

    def _repair_network(self, X, demand, re_eff, passes=3):
        """Thermal repair against demand plus losses, with the losses updated between passes."""
        n = X.shape[0]
        P = X.reshape(n, self.N_GEN, self.HOURS)
        for _ in range(passes):
            _, L, _ = self.network_state(P, demand, re_eff)
            cap, _ = self.network_cap(P, demand, re_eff)
            P = self._repair_thermal_net(P.reshape(n, -1), demand[None, :] + L, cap).reshape(n, self.N_GEN, self.HOURS)
        return P.reshape(n, -1)

    def _decode_network(self, X, demand, re_eff, iters=3):
        """Price decoding with loss penalty factors 1 / (1 - dLoss/dP_i), updated from the decoded dispatch."""
        n = X.shape[0]
        pf = None
        for _ in range(iters):
            P = self.decode(X, pf).reshape(n, self.N_GEN, self.HOURS)
            _, _, f = self.network_state(P, demand, re_eff)
            dL = 2 * np.einsum('l,nlh,lg->ngh', self.LOSS_COEF, f, self.H_GEN)
            pf = 1.0 / np.clip(1 - dL, 0.5, 1.5)
        return self._repair_network(self.decode(X, pf), demand, re_eff)

    def _evaluate_network(self, X, demand, re_avail, robust, gamma):
        n, G, H = X.shape[0], self.N_GEN, self.HOURS
        re_eff = self.effective_re(re_avail, robust, gamma)
        core = self._decode_network(X, demand, re_eff) if self.decoder else X
        P = np.clip(core.reshape(n, G, H), self.P_MIN[None, :, None], self.P_MAX[None, :, None])

        def quad(coef):
            a, b, c = (np.asarray(v).reshape(1, G, 1) for v in coef)
            return np.sum(a + b * P + c * P ** 2, axis=(1, 2))

        A, L, f = self.network_state(P, demand, re_eff)
        thermal = P.sum(axis=1)
        curtailment = np.sum(re_eff[None, :] - A, axis=1)
        cv_balance = np.sum(np.abs(thermal + A - demand[None, :] - L), axis=1)
        cv_line = np.sum(np.maximum(np.abs(f) - self.RATE[None, :, None], 0), axis=(1, 2))
        cv_ramp = np.sum(np.maximum(np.abs(np.diff(P, axis=2)) - self.RAMP[None, :, None], 0), axis=(1, 2))
        reserve = np.sum(self.P_MAX[None, :, None] - P, axis=1)
        cv_reserve = np.sum(np.maximum(self.RESERVE * demand[None, :] - reserve, 0), axis=1)
        obj = np.column_stack([quad(self.COST), quad(self.EMIT), curtailment])
        return obj, cv_balance + cv_line + cv_ramp + cv_reserve


SYSTEMS = {
    '30': System('IEEE 30-bus', _m30, pop_size=80, n_gen=200),
    '118': System('NREL-118', _m118, pop_size=100, n_gen=250),
}
