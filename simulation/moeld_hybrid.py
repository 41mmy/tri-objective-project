#!/usr/bin/env python3
"""HADE-NS-LS: HADE-NS with its Gaussian local search replaced by a black-box finite-difference gradient search."""
import time

import numpy as np

import moeld_algorithms as algs
from moeld_systems import FEAS_TOL

FD_STEP = 1e-4


def _min_norm(G, iters=200):
    """Smallest-norm point of the convex hull of the rows of G (Frank-Wolfe): a common descent direction."""
    lam = np.full(len(G), 1.0 / len(G))
    for _ in range(iters):
        v = lam @ G
        j = int(np.argmin(G @ v))
        d = G[j] - v
        dd = d @ d
        if dd < 1e-18:
            break
        step = np.clip(-(v @ d) / dd, 0.0, 1.0)
        if step <= 0:
            break
        lam *= 1 - step
        lam[j] += step
    return lam @ G


def _scalar(f, w, z, span, kind):
    t = (f - z) / span
    return float(np.max(w * t)) if kind == 'tchebycheff' else float(np.sum(w * t))


def gradient_search(prob, x, f, lo, hi, kind, n_steps, pure=None):
    """
    A few projected-gradient steps on one scalarised objective, using prob.evaluate and prob.repair only.
    lo, hi: objective range of the current archive; pure = index of a single objective to minimise instead. Returns every evaluated point, the final point and the accepted steps.
    """
    S = prob.S
    width = S.UPPER - S.LOWER
    span = np.where(hi - lo > 0, hi - lo, np.maximum(np.abs(lo), 1.0))
    z = lo - 0.1 * span
    w = 1.0 / ((f - lo) / span + 0.1)
    w /= w.sum()
    if pure is not None:
        w, kind = np.eye(3)[pure], 'weighted_sum'
    seen_x, seen_f, seen_c = [], [], []
    g, cx, accepted = _scalar(f, w, z, span, kind), 0.0, 0
    for _ in range(n_steps):
        sign = np.where(x + FD_STEP * width > S.UPPER, -1.0, 1.0)
        F_fd, c_fd = prob.evaluate(x[None, :] + np.diag(sign * FD_STEP * width))
        seen_x.append(x[None, :] + np.diag(sign * FD_STEP * width)), seen_f.append(F_fd), seen_c.append(c_fd)
        J = ((F_fd - f[None, :]) / span[None, :]).T / (sign * FD_STEP)[None, :]
        if kind == 'tchebycheff':
            terms = w * (f - z) / span
            active = terms >= terms.max() - 0.05 * abs(terms.max())
            direction = -_min_norm((w[:, None] * J)[active])
        else:
            direction = -(w @ J)
        peak = np.max(np.abs(direction))
        if peak < 1e-14:
            break
        direction /= peak
        moved = False
        for alpha in (0.05, 0.05 / 3, 0.05 / 9):
            cand = prob.repair(np.clip(x + alpha * direction * width, S.LOWER, S.UPPER))
            c_f, c_c = prob.evaluate(cand)
            seen_x.append(cand), seen_f.append(c_f), seen_c.append(c_c)
            g_new = _scalar(c_f[0], w, z, span, kind)
            if c_c[0] <= FEAS_TOL and g_new < g:
                x, f, cx, g, moved = cand[0], c_f[0], c_c[0], g_new, True
                accepted += 1
                break
        if not moved:
            break
    return np.vstack(seen_x), np.vstack(seen_f), np.concatenate(seen_c), x, f, cx, accepted


def hade_ns_ls(prob, seed, c=0.1, ls_every=15, ls_points=3, ls_steps=3, scalarisation='tchebycheff', extreme_steps=None):
    """
    Same DE generation as hade_ns; total evaluations capped at the main-study budget, local search included.
    extreme_steps: if set, the lowest-cost and lowest-emission start points minimise that objective alone, with this many steps.
    """
    S, rng, t0 = prob.S, np.random.RandomState(seed), time.time()
    N, D, budget = S.pop_size, S.DIM, S.budget
    ls_max = (ls_points * ls_steps if extreme_steps is None else 2 * extreme_steps + (ls_points - 2) * ls_steps) * (D + 3)
    pop = algs.init_population(prob, N, rng)
    obj, cv = prob.evaluate(pop)
    scale = np.maximum(np.abs(obj).max(axis=0), 1e-9)
    arch = algs.archive_update(algs.empty_archive(D), pop, obj, cv, prob.cap, scale)
    mu_f, mu_cr = 0.5, 0.5
    gen, ls_evals, ls_events, ls_improved, ls_starts, ls_accepted = 0, 0, 0, 0, 0, 0

    while prob.nfe + N <= budget:
        F = np.clip(mu_f + 0.1 * rng.standard_cauchy(N), 0.1, 1.0)
        CR = np.clip(rng.normal(mu_cr, 0.1, N), 0.1, 0.9)
        trial = np.empty_like(pop)
        for i in range(N):
            r = rng.choice(N - 1, 3, replace=False)
            r[r >= i] += 1
            mutant = pop[r[0]] + F[i] * (pop[r[1]] - pop[r[2]])
            mask = rng.rand(D) < CR[i]
            mask[rng.randint(D)] = True
            trial[i] = np.clip(np.where(mask, mutant, pop[i]), S.LOWER, S.UPPER)
        trial = prob.repair(trial)
        t_obj, t_cv = prob.evaluate(trial)

        m_pop, m_obj, m_cv = np.vstack([pop, trial]), np.vstack([obj, t_obj]), np.concatenate([cv, t_cv])
        sel = algs.select_survivors(m_obj, m_cv, N)
        won = sel[sel >= N] - N
        if len(won):
            mu_f = (1 - c) * mu_f + c * np.sum(F[won] ** 2) / np.sum(F[won])
            mu_cr = (1 - c) * mu_cr + c * np.mean(CR[won])
        pop, obj, cv = m_pop[sel], m_obj[sel], m_cv[sel]
        arch = algs.archive_update(arch, trial, t_obj, t_cv, prob.cap, scale)
        gen += 1

        if gen % ls_every == 0 and len(arch[1]) and prob.nfe + ls_max + N <= budget:
            AX, AF = arch[0], arch[1]
            lo, hi = AF.min(axis=0), AF.max(axis=0)
            starts = [int(np.argmin(AF[:, 0])), int(np.argmin(AF[:, 1]))][:ls_points]
            while len(starts) < ls_points:
                starts.append(int(rng.randint(len(AF))))
            before = prob.nfe
            new_x, new_f, new_c = [], [], []
            for k, idx in enumerate(starts):
                pure = k if extreme_steps is not None and k < 2 else None
                x0, f0 = AX[idx].copy(), AF[idx].copy()
                sx, sf, sc, x1, f1, c1, n_acc = gradient_search(prob, x0, f0, lo, hi, scalarisation,
                                                                ls_steps if pure is None else extreme_steps, pure)
                ls_accepted += n_acc
                new_x.append(sx), new_f.append(sf), new_c.append(sc)
                ls_starts += 1
                if np.all(f1 <= f0) and np.any(f1 < f0):
                    ls_improved += 1
                    same = np.where(np.all(np.isclose(obj, f0[None, :], rtol=1e-12, atol=0), axis=1))[0]
                    if not len(same):
                        same = np.where((cv <= FEAS_TOL) & np.all(f1[None, :] <= obj, axis=1)
                                        & np.any(f1[None, :] < obj, axis=1))[0]
                    if len(same):
                        pop[same[0]], obj[same[0]], cv[same[0]] = x1, f1, c1
            arch = algs.archive_update(arch, np.vstack(new_x), np.vstack(new_f), np.concatenate(new_c), prob.cap, scale)
            ls_evals += prob.nfe - before
            ls_events += 1

    out = algs._result(arch, t0, prob, gen)
    out.update(de_evals=prob.nfe - ls_evals, ls_evals=ls_evals, ls_events=ls_events, ls_starts=ls_starts,
               ls_starts_improved=ls_improved, ls_steps_accepted=ls_accepted)
    return out


algs.ALGORITHMS['HADE-NS-LS'] = hade_ns_ls
