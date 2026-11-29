#!/usr/bin/env python3
"""DC power flow on the IEEE 30-bus network: PTDF (slack bus 1, tap ratios ignored), line limits and quadratic losses."""
import numpy as np

import network_data_30 as nd

N_BUS = len(nd.BUS_PD)
FROM, TO = nd.BRANCH[:, 0].astype(int) - 1, nd.BRANCH[:, 1].astype(int) - 1
R_PU, X_PU, RATE = nd.BRANCH[:, 2], nd.BRANCH[:, 3], nd.BRANCH[:, 4]
GEN_BUS = nd.GEN_BUS - 1
LOAD_SHARE = nd.BUS_PD / nd.BUS_PD.sum()


def ptdf():
    """Line flow (MW) per MW injected at each bus and withdrawn at the slack (bus 1)."""
    n_br = len(FROM)
    A = np.zeros((n_br, N_BUS))
    A[np.arange(n_br), FROM], A[np.arange(n_br), TO] = 1.0, -1.0
    Bf = A / X_PU[:, None]
    Bbus = A.T @ Bf
    H = np.zeros((n_br, N_BUS))
    H[:, 1:] = Bf[:, 1:] @ np.linalg.inv(Bbus[1:, 1:])
    return H


PTDF = ptdf()
LOSS_COEF = R_PU / nd.BASE_MVA          # loss (MW) of a line = LOSS_COEF * flow(MW)^2
