#!/usr/bin/env python3
"""
Valve-point effect (VPE) coefficients for the IEEE 30-bus six-unit fleet.

    cost += sum_{i,t} e_i * | sin( f_i * (Pmin_i - P_it) ) |        (cost objective only)

*** THESE COEFFICIENTS ARE SYNTHETIC. They are NOT taken from a published dataset. ***

Why synthetic
  The project's cost data is the convex Alsac-Stott set (a = 0; b = 2, 1.75, 1, 3.25, 3, 3;
  c = 0.00375, 0.0175, 0.0625, 0.00834, 0.025, 0.025). The valve-point case published for
  the IEEE 30-bus system does not match it: it gives valve-point terms for units 1 and 2
  only, and with different quadratic coefficients for those two units:
      unit 1: a = 150, b = 2.00, c = 0.0016, d = 50, e = 0.0630
      unit 2: a = 25,  b = 2.50, c = 0.0100, d = 40, e = 0.0980
  (read in: A. Barzegar, A. Sadollah, R. Su, "A Novel Fully Informed Water Cycle Algorithm
  for Solving Optimal Power Flow Problems in Electric Grids", arXiv:1909.08800, Appendix
  Table XIV, Case 4, which attributes the data to A. I. Selvakumar and K. Thanushkodi,
  IEEE Trans. Power Syst. 22(1):42-51, 2007, and the formulation to M. Abido, Int. J.
  Electr. Power Energy Syst. 24(7):563-571, 2002. Table XII of the same paper lists the
  convex coefficients used in this project.)
  Because b and c differ and four units have no data, that set is not used.

Construction (all six units)
  f_i = 4.8 * K / (Pmax_i - Pmin_i)   K = 2  ->  4.8 K / pi = 3.06 ripples over each unit's range
  e_i = S * (Pmax_i - Pmin_i)         S = 0.25 $/h per MW of range
  S was chosen so that the valve-point term is 5-10% of the daily cost at the convex QP
  optimum (Deterministic): 6.3% / 7.8% / 7.5% at 30 / 50 / 70% penetration
  (scripts/valve_point_references.py prints these shares).
  For scale only: unit 1 gets e = 37.5 $/h, f = 0.064 rad/MW, the same order as the
  published unit-1 values above (50, 0.063).
"""
import numpy as np

K_RIPPLES = 2
S_AMPLITUDE = 0.25            # $/h per MW of unit range

P_MIN_30 = np.array([50.0, 20.0, 15.0, 10.0, 10.0, 12.0])
P_MAX_30 = np.array([200.0, 80.0, 50.0, 35.0, 30.0, 40.0])
_RANGE = P_MAX_30 - P_MIN_30

VALVE_POINT_30 = {
    'e': S_AMPLITUDE * _RANGE,            # $/h:    37.5, 15, 8.75, 6.25, 5, 7
    'f': 4.8 * K_RIPPLES / _RANGE,        # rad/MW: 0.064, 0.16, 0.2743, 0.384, 0.48, 0.3429
    'synthetic': True,
}
