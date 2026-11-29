#!/usr/bin/env python3
"""Random-search baseline: uniform random vectors, repaired and evaluated, same archive rule and budget as the algorithms."""
import time

import numpy as np

import moeld_algorithms as algs


def random_search(prob, seed):
    S, rng, t0 = prob.S, np.random.RandomState(seed), time.time()
    N = S.pop_size
    arch, scale = algs.empty_archive(S.DIM), None
    for _ in range(S.budget // N):
        X = prob.repair(rng.uniform(S.LOWER, S.UPPER, (N, S.DIM)))
        obj, cv = prob.evaluate(X)
        if scale is None:
            scale = np.maximum(np.abs(obj).max(axis=0), 1e-9)
        arch = algs.archive_update(arch, X, obj, cv, prob.cap, scale)
    return algs._result(arch, t0, prob, S.budget // N - 1)


algs.ALGORITHMS['Random search'] = random_search
