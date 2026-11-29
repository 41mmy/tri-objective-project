# Price encoding on the valve-point variant: IEEE 30-bus, deterministic, 10 seeds

Valve-point coefficients are SYNTHETIC (simulation/valve_point_data.py). The decoder uses the quadratic cost and emission coefficients only; the valve-point term is added by evaluate(), so the decoder no longer gives the least-cost output of each hour.
Compared with the valve-point pilot runs in the original encoding on the same seeds (results/valve_point_pilot_30.json).
Emission scale s = 9539.5 $/t, from the coefficients only.

References: there is no exact optimum for this variant. Lower bound = convex QP optimum (the valve-point term is not negative). Best known cost = the lowest of the pilot's multistart local search and every run of either encoding.
HV: frame of the valve-point pilot (ideal = lower bound, exact minimum emission, exact curtailment floor; nadir = worst point of the pilot runs; reference point 1.1), so the original-encoding values equal the pilot's.
IGD+: against the best-known front = nondominated points of both sets of runs, the pilot's epsilon-constraint points and its local-search points. This front is larger than the pilot's, so IGD+ values differ from the pilot report.
Tests: two-sided Mann-Whitney U, n = 10 per sample, Holm correction within each table block; Cliff's delta.

## Low (30%)|Deterministic

Lower bound 12,241.4; pilot local search 12,761.1; lowest cost of any price-encoding run 13,484.5; lowest cost of any original-encoding run 14,018.5. Best known cost 12,761.1 (pilot local search); bracket to the lower bound 4.25%. Price-encoding runs below the local-search cost: 0 of 40.

### Medians over 10 seeds

| Algorithm | Encoding | cost above lower bound (%) | cost above best known (%) | emission gap (%) | curtailment above floor (MWh) | HV | IGD+ | Archive | Evaluations | Time (s) | Feasible runs | Infeasible archive points |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| HADE-NS | price | 11.08 | 6.55 | 2.42 | 0.00 | 0.642 | 0.016 | 160 | 16132 | 15 | 10/10 | 0 |
| HADE-NS | original | 17.55 | 12.76 | 5.77 | 17.34 | 0.438 | 0.147 | 49 | 16132 | 13 | 10/10 | 0 |
| NSGA-II | price | 14.52 | 9.85 | 5.29 | 54.69 | 0.387 | 0.122 | 160 | 16080 | 15 | 10/10 | 0 |
| NSGA-II | original | 18.80 | 13.96 | 8.76 | 6.87 | 0.421 | 0.156 | 81 | 16080 | 12 | 10/10 | 0 |
| MOPSO | price | 11.91 | 7.35 | 4.05 | 0.00 | 0.585 | 0.030 | 158 | 16080 | 12 | 10/10 | 0 |
| MOPSO | original | 17.03 | 12.26 | 2.27 | 2.76 | 0.510 | 0.134 | 62 | 16080 | 10 | 10/10 | 0 |
| MOEA/D | price | 12.57 | 7.98 | 7.11 | 0.00 | 0.562 | 0.032 | 160 | 16068 | 188 | 10/10 | 0 |
| MOEA/D | original | 17.45 | 12.66 | 6.10 | 9.00 | 0.481 | 0.120 | 160 | 16068 | 137 | 10/10 | 0 |

### Ranking of the four algorithms (best first, by median)

| Metric | Price encoding | Original encoding |
|---|---|---|
| cost above lower bound (%) | HADE-NS > MOPSO > MOEA/D > NSGA-II | MOPSO > MOEA/D > HADE-NS > NSGA-II |
| cost above best known (%) | HADE-NS > MOPSO > MOEA/D > NSGA-II | MOPSO > MOEA/D > HADE-NS > NSGA-II |
| emission gap (%) | HADE-NS > MOPSO > NSGA-II > MOEA/D | MOPSO > HADE-NS > MOEA/D > NSGA-II |
| curtailment above floor (MWh) | HADE-NS > MOPSO > MOEA/D > NSGA-II | MOPSO > NSGA-II > MOEA/D > HADE-NS |
| HV | HADE-NS > MOPSO > MOEA/D > NSGA-II | MOPSO > MOEA/D > HADE-NS > NSGA-II |
| IGD+ | HADE-NS > MOPSO > MOEA/D > NSGA-II | MOEA/D > MOPSO > HADE-NS > NSGA-II |

### Price against original encoding, same algorithm and seeds (Holm over the 4 algorithms)

| Metric | Algorithm | Median price | Median original | p | p (Holm) | Significant | Cliff's delta | Better |
|---|---|---|---|---|---|---|---|---|
| cost above lower bound (%) | HADE-NS | 11.08 | 17.55 | 0.0002 | 0.0007 | yes | -1.00 (large) | price |
| cost above lower bound (%) | NSGA-II | 14.52 | 18.80 | 0.0002 | 0.0007 | yes | -0.98 (large) | price |
| cost above lower bound (%) | MOPSO | 11.91 | 17.03 | 0.0002 | 0.0007 | yes | -1.00 (large) | price |
| cost above lower bound (%) | MOEA/D | 12.57 | 17.45 | 0.0002 | 0.0007 | yes | -0.98 (large) | price |
| cost above best known (%) | HADE-NS | 6.55 | 12.76 | 0.0002 | 0.0007 | yes | -1.00 (large) | price |
| cost above best known (%) | NSGA-II | 9.85 | 13.96 | 0.0002 | 0.0007 | yes | -0.98 (large) | price |
| cost above best known (%) | MOPSO | 7.35 | 12.26 | 0.0002 | 0.0007 | yes | -1.00 (large) | price |
| cost above best known (%) | MOEA/D | 7.98 | 12.66 | 0.0002 | 0.0007 | yes | -0.98 (large) | price |
| emission gap (%) | HADE-NS | 2.42 | 5.77 | 0.0002 | 0.0007 | yes | -1.00 (large) | price |
| emission gap (%) | NSGA-II | 5.29 | 8.76 | 0.0002 | 0.0007 | yes | -1.00 (large) | price |
| emission gap (%) | MOPSO | 4.05 | 2.27 | 0.0002 | 0.0007 | yes | +1.00 (large) | original |
| emission gap (%) | MOEA/D | 7.11 | 6.10 | 0.0757 | 0.0757 | no | +0.48 (large) | original |
| curtailment above floor (MWh) | HADE-NS | 0.00 | 17.34 | 0.0002 | 0.0007 | yes | -1.00 (large) | price |
| curtailment above floor (MWh) | NSGA-II | 54.69 | 6.87 | 0.0028 | 0.0085 | yes | +0.80 (large) | original |
| curtailment above floor (MWh) | MOPSO | 0.00 | 2.76 | 0.0256 | 0.0513 | no | -0.60 (large) | price |
| curtailment above floor (MWh) | MOEA/D | 0.00 | 9.00 | 0.4725 | 0.4725 | no | -0.20 (small) | price |
| HV | HADE-NS | 0.642 | 0.438 | 0.0002 | 0.0007 | yes | +1.00 (large) | price |
| HV | NSGA-II | 0.387 | 0.421 | 0.1212 | 0.1212 | no | -0.42 (medium) | original |
| HV | MOPSO | 0.585 | 0.510 | 0.0046 | 0.0138 | yes | +0.76 (large) | price |
| HV | MOEA/D | 0.562 | 0.481 | 0.0539 | 0.1078 | no | +0.52 (large) | price |
| IGD+ | HADE-NS | 0.016 | 0.147 | 0.0002 | 0.0007 | yes | -1.00 (large) | price |
| IGD+ | NSGA-II | 0.122 | 0.156 | 0.3075 | 0.3075 | no | -0.28 (small) | price |
| IGD+ | MOPSO | 0.030 | 0.134 | 0.0002 | 0.0007 | yes | -1.00 (large) | price |
| IGD+ | MOEA/D | 0.032 | 0.120 | 0.0008 | 0.0015 | yes | -0.90 (large) | price |

### Algorithm against algorithm, price encoding (Holm over the 6 pairs)

| Metric | Pair | p | p (Holm) | Significant | Cliff's delta | Favours |
|---|---|---|---|---|---|---|
| cost above lower bound (%) | HADE-NS vs NSGA-II | 0.0002 | 0.0011 | yes | -1.00 (large) | HADE-NS |
| cost above lower bound (%) | HADE-NS vs MOPSO | 0.0017 | 0.0051 | yes | -0.84 (large) | HADE-NS |
| cost above lower bound (%) | HADE-NS vs MOEA/D | 0.0002 | 0.0011 | yes | -1.00 (large) | HADE-NS |
| cost above lower bound (%) | NSGA-II vs MOPSO | 0.0003 | 0.0013 | yes | +0.96 (large) | MOPSO |
| cost above lower bound (%) | NSGA-II vs MOEA/D | 0.0022 | 0.0051 | yes | +0.82 (large) | MOEA/D |
| cost above lower bound (%) | MOPSO vs MOEA/D | 0.0113 | 0.0113 | yes | -0.68 (large) | MOPSO |
| cost above best known (%) | HADE-NS vs NSGA-II | 0.0002 | 0.0011 | yes | -1.00 (large) | HADE-NS |
| cost above best known (%) | HADE-NS vs MOPSO | 0.0017 | 0.0051 | yes | -0.84 (large) | HADE-NS |
| cost above best known (%) | HADE-NS vs MOEA/D | 0.0002 | 0.0011 | yes | -1.00 (large) | HADE-NS |
| cost above best known (%) | NSGA-II vs MOPSO | 0.0003 | 0.0013 | yes | +0.96 (large) | MOPSO |
| cost above best known (%) | NSGA-II vs MOEA/D | 0.0022 | 0.0051 | yes | +0.82 (large) | MOEA/D |
| cost above best known (%) | MOPSO vs MOEA/D | 0.0113 | 0.0113 | yes | -0.68 (large) | MOPSO |
| emission gap (%) | HADE-NS vs NSGA-II | 0.0002 | 0.0011 | yes | -0.98 (large) | HADE-NS |
| emission gap (%) | HADE-NS vs MOPSO | 0.0002 | 0.0011 | yes | -1.00 (large) | HADE-NS |
| emission gap (%) | HADE-NS vs MOEA/D | 0.0002 | 0.0011 | yes | -1.00 (large) | HADE-NS |
| emission gap (%) | NSGA-II vs MOPSO | 0.0376 | 0.0376 | yes | +0.56 (large) | MOPSO |
| emission gap (%) | NSGA-II vs MOEA/D | 0.0046 | 0.0092 | yes | -0.76 (large) | NSGA-II |
| emission gap (%) | MOPSO vs MOEA/D | 0.0010 | 0.0030 | yes | -0.88 (large) | MOPSO |
| curtailment above floor (MWh) | HADE-NS vs NSGA-II | 0.0002 | 0.0010 | yes | -1.00 (large) | HADE-NS |
| curtailment above floor (MWh) | HADE-NS vs MOPSO | 0.7892 | 0.7892 | no | -0.08 (negligible) | HADE-NS |
| curtailment above floor (MWh) | HADE-NS vs MOEA/D | 0.0274 | 0.0823 | no | -0.59 (large) | HADE-NS |
| curtailment above floor (MWh) | NSGA-II vs MOPSO | 0.0006 | 0.0029 | yes | +0.92 (large) | MOPSO |
| curtailment above floor (MWh) | NSGA-II vs MOEA/D | 0.0058 | 0.0231 | yes | +0.74 (large) | MOEA/D |
| curtailment above floor (MWh) | MOPSO vs MOEA/D | 0.1499 | 0.2997 | no | -0.39 (medium) | MOPSO |
| HV | HADE-NS vs NSGA-II | 0.0002 | 0.0011 | yes | +1.00 (large) | HADE-NS |
| HV | HADE-NS vs MOPSO | 0.0002 | 0.0011 | yes | +1.00 (large) | HADE-NS |
| HV | HADE-NS vs MOEA/D | 0.0002 | 0.0011 | yes | +1.00 (large) | HADE-NS |
| HV | NSGA-II vs MOPSO | 0.0006 | 0.0017 | yes | -0.92 (large) | MOPSO |
| HV | NSGA-II vs MOEA/D | 0.0013 | 0.0026 | yes | -0.86 (large) | MOEA/D |
| HV | MOPSO vs MOEA/D | 0.2730 | 0.2730 | no | +0.30 (small) | MOPSO |
| IGD+ | HADE-NS vs NSGA-II | 0.0002 | 0.0011 | yes | -1.00 (large) | HADE-NS |
| IGD+ | HADE-NS vs MOPSO | 0.0002 | 0.0011 | yes | -1.00 (large) | HADE-NS |
| IGD+ | HADE-NS vs MOEA/D | 0.0003 | 0.0013 | yes | -0.96 (large) | HADE-NS |
| IGD+ | NSGA-II vs MOPSO | 0.0004 | 0.0013 | yes | +0.94 (large) | MOPSO |
| IGD+ | NSGA-II vs MOEA/D | 0.0017 | 0.0034 | yes | +0.84 (large) | MOEA/D |
| IGD+ | MOPSO vs MOEA/D | 0.8501 | 0.8501 | no | +0.06 (negligible) | MOEA/D |

## High (50%)|Deterministic

Lower bound 10,858.9; pilot local search 11,384.0; lowest cost of any price-encoding run 11,856.6; lowest cost of any original-encoding run 12,553.0. Best known cost 11,384.0 (pilot local search); bracket to the lower bound 4.84%. Price-encoding runs below the local-search cost: 0 of 40.

### Medians over 10 seeds

| Algorithm | Encoding | cost above lower bound (%) | cost above best known (%) | emission gap (%) | curtailment above floor (MWh) | HV | IGD+ | Archive | Evaluations | Time (s) | Feasible runs | Infeasible archive points |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| HADE-NS | price | 9.89 | 4.82 | 2.46 | -0.00 | 0.534 | 0.022 | 160 | 16132 | 15 | 10/10 | 0 |
| HADE-NS | original | 18.50 | 13.03 | 4.83 | 17.16 | 0.358 | 0.217 | 42 | 16132 | 11 | 10/10 | 0 |
| NSGA-II | price | 16.89 | 11.50 | 5.90 | 108.24 | 0.124 | 0.225 | 160 | 16080 | 14 | 10/10 | 0 |
| NSGA-II | original | 18.13 | 12.68 | 7.22 | 9.59 | 0.350 | 0.197 | 70 | 16080 | 12 | 10/10 | 0 |
| MOPSO | price | 11.71 | 6.56 | 4.53 | -0.00 | 0.453 | 0.046 | 160 | 16080 | 10 | 10/10 | 0 |
| MOPSO | original | 17.61 | 12.18 | 1.98 | 2.77 | 0.480 | 0.171 | 66 | 16080 | 8 | 10/10 | 0 |
| MOEA/D | price | 11.79 | 6.63 | 8.06 | -0.00 | 0.434 | 0.048 | 160 | 16068 | 199 | 10/10 | 0 |
| MOEA/D | original | 17.33 | 11.92 | 5.37 | 8.35 | 0.423 | 0.159 | 136 | 16068 | 112 | 10/10 | 0 |

### Ranking of the four algorithms (best first, by median)

| Metric | Price encoding | Original encoding |
|---|---|---|
| cost above lower bound (%) | HADE-NS > MOPSO > MOEA/D > NSGA-II | MOEA/D > MOPSO > NSGA-II > HADE-NS |
| cost above best known (%) | HADE-NS > MOPSO > MOEA/D > NSGA-II | MOEA/D > MOPSO > NSGA-II > HADE-NS |
| emission gap (%) | HADE-NS > MOPSO > NSGA-II > MOEA/D | MOPSO > HADE-NS > MOEA/D > NSGA-II |
| curtailment above floor (MWh) | HADE-NS > MOPSO > MOEA/D > NSGA-II | MOPSO > MOEA/D > NSGA-II > HADE-NS |
| HV | HADE-NS > MOPSO > MOEA/D > NSGA-II | MOPSO > MOEA/D > HADE-NS > NSGA-II |
| IGD+ | HADE-NS > MOPSO > MOEA/D > NSGA-II | MOEA/D > MOPSO > NSGA-II > HADE-NS |

### Price against original encoding, same algorithm and seeds (Holm over the 4 algorithms)

| Metric | Algorithm | Median price | Median original | p | p (Holm) | Significant | Cliff's delta | Better |
|---|---|---|---|---|---|---|---|---|
| cost above lower bound (%) | HADE-NS | 9.89 | 18.50 | 0.0002 | 0.0007 | yes | -1.00 (large) | price |
| cost above lower bound (%) | NSGA-II | 16.89 | 18.13 | 0.0211 | 0.0211 | yes | -0.62 (large) | price |
| cost above lower bound (%) | MOPSO | 11.71 | 17.61 | 0.0002 | 0.0007 | yes | -1.00 (large) | price |
| cost above lower bound (%) | MOEA/D | 11.79 | 17.33 | 0.0003 | 0.0007 | yes | -0.96 (large) | price |
| cost above best known (%) | HADE-NS | 4.82 | 13.03 | 0.0002 | 0.0007 | yes | -1.00 (large) | price |
| cost above best known (%) | NSGA-II | 11.50 | 12.68 | 0.0211 | 0.0211 | yes | -0.62 (large) | price |
| cost above best known (%) | MOPSO | 6.56 | 12.18 | 0.0002 | 0.0007 | yes | -1.00 (large) | price |
| cost above best known (%) | MOEA/D | 6.63 | 11.92 | 0.0003 | 0.0007 | yes | -0.96 (large) | price |
| emission gap (%) | HADE-NS | 2.46 | 4.83 | 0.0002 | 0.0007 | yes | -1.00 (large) | price |
| emission gap (%) | NSGA-II | 5.90 | 7.22 | 0.0073 | 0.0073 | yes | -0.72 (large) | price |
| emission gap (%) | MOPSO | 4.53 | 1.98 | 0.0002 | 0.0007 | yes | +1.00 (large) | original |
| emission gap (%) | MOEA/D | 8.06 | 5.37 | 0.0002 | 0.0007 | yes | +0.98 (large) | original |
| curtailment above floor (MWh) | HADE-NS | -0.00 | 17.16 | 0.0002 | 0.0007 | yes | -1.00 (large) | price |
| curtailment above floor (MWh) | NSGA-II | 108.24 | 9.59 | 0.0002 | 0.0007 | yes | +1.00 (large) | original |
| curtailment above floor (MWh) | MOPSO | -0.00 | 2.77 | 0.1375 | 0.2749 | no | -0.40 (medium) | price |
| curtailment above floor (MWh) | MOEA/D | -0.00 | 8.35 | 0.4718 | 0.4718 | no | -0.20 (small) | price |
| HV | HADE-NS | 0.534 | 0.358 | 0.0002 | 0.0007 | yes | +1.00 (large) | price |
| HV | NSGA-II | 0.124 | 0.350 | 0.0002 | 0.0007 | yes | -1.00 (large) | original |
| HV | MOPSO | 0.453 | 0.480 | 0.0002 | 0.0007 | yes | -1.00 (large) | original |
| HV | MOEA/D | 0.434 | 0.423 | 0.6776 | 0.6776 | no | -0.12 (negligible) | original |
| IGD+ | HADE-NS | 0.022 | 0.217 | 0.0002 | 0.0007 | yes | -1.00 (large) | price |
| IGD+ | NSGA-II | 0.225 | 0.197 | 0.1212 | 0.1212 | no | +0.42 (medium) | original |
| IGD+ | MOPSO | 0.046 | 0.171 | 0.0002 | 0.0007 | yes | -0.98 (large) | price |
| IGD+ | MOEA/D | 0.048 | 0.159 | 0.0013 | 0.0026 | yes | -0.86 (large) | price |

### Algorithm against algorithm, price encoding (Holm over the 6 pairs)

| Metric | Pair | p | p (Holm) | Significant | Cliff's delta | Favours |
|---|---|---|---|---|---|---|
| cost above lower bound (%) | HADE-NS vs NSGA-II | 0.0002 | 0.0011 | yes | -1.00 (large) | HADE-NS |
| cost above lower bound (%) | HADE-NS vs MOPSO | 0.0002 | 0.0011 | yes | -1.00 (large) | HADE-NS |
| cost above lower bound (%) | HADE-NS vs MOEA/D | 0.0003 | 0.0013 | yes | -0.96 (large) | HADE-NS |
| cost above lower bound (%) | NSGA-II vs MOPSO | 0.0003 | 0.0013 | yes | +0.96 (large) | MOPSO |
| cost above lower bound (%) | NSGA-II vs MOEA/D | 0.0022 | 0.0044 | yes | +0.82 (large) | MOEA/D |
| cost above lower bound (%) | MOPSO vs MOEA/D | 0.6232 | 0.6232 | no | -0.14 (negligible) | MOPSO |
| cost above best known (%) | HADE-NS vs NSGA-II | 0.0002 | 0.0011 | yes | -1.00 (large) | HADE-NS |
| cost above best known (%) | HADE-NS vs MOPSO | 0.0002 | 0.0011 | yes | -1.00 (large) | HADE-NS |
| cost above best known (%) | HADE-NS vs MOEA/D | 0.0003 | 0.0013 | yes | -0.96 (large) | HADE-NS |
| cost above best known (%) | NSGA-II vs MOPSO | 0.0003 | 0.0013 | yes | +0.96 (large) | MOPSO |
| cost above best known (%) | NSGA-II vs MOEA/D | 0.0022 | 0.0044 | yes | +0.82 (large) | MOEA/D |
| cost above best known (%) | MOPSO vs MOEA/D | 0.6232 | 0.6232 | no | -0.14 (negligible) | MOPSO |
| emission gap (%) | HADE-NS vs NSGA-II | 0.0002 | 0.0011 | yes | -1.00 (large) | HADE-NS |
| emission gap (%) | HADE-NS vs MOPSO | 0.0002 | 0.0011 | yes | -1.00 (large) | HADE-NS |
| emission gap (%) | HADE-NS vs MOEA/D | 0.0002 | 0.0011 | yes | -1.00 (large) | HADE-NS |
| emission gap (%) | NSGA-II vs MOPSO | 0.0046 | 0.0072 | yes | +0.76 (large) | MOPSO |
| emission gap (%) | NSGA-II vs MOEA/D | 0.0036 | 0.0072 | yes | -0.78 (large) | NSGA-II |
| emission gap (%) | MOPSO vs MOEA/D | 0.0002 | 0.0011 | yes | -1.00 (large) | MOPSO |
| curtailment above floor (MWh) | HADE-NS vs NSGA-II | 0.0002 | 0.0010 | yes | -1.00 (large) | HADE-NS |
| curtailment above floor (MWh) | HADE-NS vs MOPSO | 0.4320 | 0.4320 | no | -0.21 (small) | HADE-NS |
| curtailment above floor (MWh) | HADE-NS vs MOEA/D | 0.0042 | 0.0125 | yes | -0.76 (large) | HADE-NS |
| curtailment above floor (MWh) | NSGA-II vs MOPSO | 0.0004 | 0.0020 | yes | +0.94 (large) | MOPSO |
| curtailment above floor (MWh) | NSGA-II vs MOEA/D | 0.0008 | 0.0030 | yes | +0.90 (large) | MOEA/D |
| curtailment above floor (MWh) | MOPSO vs MOEA/D | 0.0467 | 0.0935 | no | -0.53 (large) | MOPSO |
| HV | HADE-NS vs NSGA-II | 0.0002 | 0.0011 | yes | +1.00 (large) | HADE-NS |
| HV | HADE-NS vs MOPSO | 0.0002 | 0.0011 | yes | +1.00 (large) | HADE-NS |
| HV | HADE-NS vs MOEA/D | 0.0002 | 0.0011 | yes | +1.00 (large) | HADE-NS |
| HV | NSGA-II vs MOPSO | 0.0002 | 0.0011 | yes | -0.98 (large) | MOPSO |
| HV | NSGA-II vs MOEA/D | 0.0010 | 0.0020 | yes | -0.88 (large) | MOEA/D |
| HV | MOPSO vs MOEA/D | 0.1859 | 0.1859 | no | +0.36 (medium) | MOPSO |
| IGD+ | HADE-NS vs NSGA-II | 0.0002 | 0.0011 | yes | -1.00 (large) | HADE-NS |
| IGD+ | HADE-NS vs MOPSO | 0.0002 | 0.0011 | yes | -1.00 (large) | HADE-NS |
| IGD+ | HADE-NS vs MOEA/D | 0.0452 | 0.0903 | no | -0.54 (large) | HADE-NS |
| IGD+ | NSGA-II vs MOPSO | 0.0002 | 0.0011 | yes | +0.98 (large) | MOPSO |
| IGD+ | NSGA-II vs MOEA/D | 0.0006 | 0.0017 | yes | +0.92 (large) | MOEA/D |
| IGD+ | MOPSO vs MOEA/D | 0.6776 | 0.6776 | no | +0.12 (negligible) | MOEA/D |

## Ultra-High (70%)|Deterministic

Lower bound 9,664.1; pilot local search 10,113.6; lowest cost of any price-encoding run 10,625.3; lowest cost of any original-encoding run 11,044.2. Best known cost 10,113.6 (pilot local search); bracket to the lower bound 4.65%. Price-encoding runs below the local-search cost: 0 of 40.

### Medians over 10 seeds

| Algorithm | Encoding | cost above lower bound (%) | cost above best known (%) | emission gap (%) | curtailment above floor (MWh) | HV | IGD+ | Archive | Evaluations | Time (s) | Feasible runs | Infeasible archive points |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| HADE-NS | price | 10.51 | 5.60 | 3.06 | 0.00 | 0.468 | 0.052 | 160 | 16132 | 13 | 10/10 | 0 |
| HADE-NS | original | 17.76 | 12.53 | 4.41 | 17.34 | 0.321 | 0.273 | 32 | 16132 | 13 | 10/10 | 0 |
| NSGA-II | price | 16.43 | 11.25 | 7.59 | 111.35 | 0.064 | 0.333 | 160 | 16080 | 12 | 10/10 | 0 |
| NSGA-II | original | 16.86 | 11.66 | 5.66 | 12.63 | 0.313 | 0.230 | 40 | 16080 | 10 | 10/10 | 0 |
| MOPSO | price | 13.07 | 8.04 | 4.38 | 0.00 | 0.346 | 0.126 | 105 | 16080 | 11 | 10/10 | 0 |
| MOPSO | original | 15.65 | 10.51 | 2.00 | 1.26 | 0.501 | 0.166 | 59 | 16080 | 7 | 10/10 | 0 |
| MOEA/D | price | 14.39 | 9.31 | 6.14 | 44.54 | 0.262 | 0.158 | 80 | 16068 | 185 | 10/10 | 0 |
| MOEA/D | original | 16.60 | 11.41 | 4.18 | 5.35 | 0.411 | 0.209 | 90 | 16068 | 110 | 10/10 | 0 |

### Ranking of the four algorithms (best first, by median)

| Metric | Price encoding | Original encoding |
|---|---|---|
| cost above lower bound (%) | HADE-NS > MOPSO > MOEA/D > NSGA-II | MOPSO > MOEA/D > NSGA-II > HADE-NS |
| cost above best known (%) | HADE-NS > MOPSO > MOEA/D > NSGA-II | MOPSO > MOEA/D > NSGA-II > HADE-NS |
| emission gap (%) | HADE-NS > MOPSO > MOEA/D > NSGA-II | MOPSO > MOEA/D > HADE-NS > NSGA-II |
| curtailment above floor (MWh) | HADE-NS > MOPSO > MOEA/D > NSGA-II | MOPSO > MOEA/D > NSGA-II > HADE-NS |
| HV | HADE-NS > MOPSO > MOEA/D > NSGA-II | MOPSO > MOEA/D > HADE-NS > NSGA-II |
| IGD+ | HADE-NS > MOPSO > MOEA/D > NSGA-II | MOPSO > MOEA/D > NSGA-II > HADE-NS |

### Price against original encoding, same algorithm and seeds (Holm over the 4 algorithms)

| Metric | Algorithm | Median price | Median original | p | p (Holm) | Significant | Cliff's delta | Better |
|---|---|---|---|---|---|---|---|---|
| cost above lower bound (%) | HADE-NS | 10.51 | 17.76 | 0.0002 | 0.0007 | yes | -1.00 (large) | price |
| cost above lower bound (%) | NSGA-II | 16.43 | 16.86 | 0.9097 | 0.9097 | no | -0.04 (negligible) | price |
| cost above lower bound (%) | MOPSO | 13.07 | 15.65 | 0.0046 | 0.0092 | yes | -0.76 (large) | price |
| cost above lower bound (%) | MOEA/D | 14.39 | 16.60 | 0.0003 | 0.0010 | yes | -0.96 (large) | price |
| cost above best known (%) | HADE-NS | 5.60 | 12.53 | 0.0002 | 0.0007 | yes | -1.00 (large) | price |
| cost above best known (%) | NSGA-II | 11.25 | 11.66 | 0.9097 | 0.9097 | no | -0.04 (negligible) | price |
| cost above best known (%) | MOPSO | 8.04 | 10.51 | 0.0046 | 0.0092 | yes | -0.76 (large) | price |
| cost above best known (%) | MOEA/D | 9.31 | 11.41 | 0.0003 | 0.0010 | yes | -0.96 (large) | price |
| emission gap (%) | HADE-NS | 3.06 | 4.41 | 0.0312 | 0.0312 | yes | -0.58 (large) | price |
| emission gap (%) | NSGA-II | 7.59 | 5.66 | 0.0002 | 0.0007 | yes | +1.00 (large) | original |
| emission gap (%) | MOPSO | 4.38 | 2.00 | 0.0002 | 0.0007 | yes | +0.98 (large) | original |
| emission gap (%) | MOEA/D | 6.14 | 4.18 | 0.0028 | 0.0057 | yes | +0.80 (large) | original |
| curtailment above floor (MWh) | HADE-NS | 0.00 | 17.34 | 0.0002 | 0.0006 | yes | -1.00 (large) | price |
| curtailment above floor (MWh) | NSGA-II | 111.35 | 12.63 | 0.0028 | 0.0085 | yes | +0.80 (large) | original |
| curtailment above floor (MWh) | MOPSO | 0.00 | 1.26 | 0.0246 | 0.0493 | yes | -0.60 (large) | price |
| curtailment above floor (MWh) | MOEA/D | 44.54 | 5.35 | 0.4718 | 0.4718 | no | +0.20 (small) | original |
| HV | HADE-NS | 0.468 | 0.321 | 0.0002 | 0.0007 | yes | +1.00 (large) | price |
| HV | NSGA-II | 0.064 | 0.313 | 0.0028 | 0.0057 | yes | -0.80 (large) | original |
| HV | MOPSO | 0.346 | 0.501 | 0.0002 | 0.0007 | yes | -1.00 (large) | original |
| HV | MOEA/D | 0.262 | 0.411 | 0.0211 | 0.0211 | yes | -0.62 (large) | original |
| IGD+ | HADE-NS | 0.052 | 0.273 | 0.0002 | 0.0007 | yes | -1.00 (large) | price |
| IGD+ | NSGA-II | 0.333 | 0.230 | 0.1041 | 0.2082 | no | +0.44 (medium) | original |
| IGD+ | MOPSO | 0.126 | 0.166 | 0.1041 | 0.2082 | no | -0.44 (medium) | price |
| IGD+ | MOEA/D | 0.158 | 0.209 | 0.0058 | 0.0174 | yes | -0.74 (large) | price |

### Algorithm against algorithm, price encoding (Holm over the 6 pairs)

| Metric | Pair | p | p (Holm) | Significant | Cliff's delta | Favours |
|---|---|---|---|---|---|---|
| cost above lower bound (%) | HADE-NS vs NSGA-II | 0.0002 | 0.0011 | yes | -1.00 (large) | HADE-NS |
| cost above lower bound (%) | HADE-NS vs MOPSO | 0.0002 | 0.0011 | yes | -1.00 (large) | HADE-NS |
| cost above lower bound (%) | HADE-NS vs MOEA/D | 0.0002 | 0.0011 | yes | -1.00 (large) | HADE-NS |
| cost above lower bound (%) | NSGA-II vs MOPSO | 0.0013 | 0.0039 | yes | +0.86 (large) | MOPSO |
| cost above lower bound (%) | NSGA-II vs MOEA/D | 0.0058 | 0.0116 | yes | +0.74 (large) | MOEA/D |
| cost above lower bound (%) | MOPSO vs MOEA/D | 0.0757 | 0.0757 | no | -0.48 (large) | MOPSO |
| cost above best known (%) | HADE-NS vs NSGA-II | 0.0002 | 0.0011 | yes | -1.00 (large) | HADE-NS |
| cost above best known (%) | HADE-NS vs MOPSO | 0.0002 | 0.0011 | yes | -1.00 (large) | HADE-NS |
| cost above best known (%) | HADE-NS vs MOEA/D | 0.0002 | 0.0011 | yes | -1.00 (large) | HADE-NS |
| cost above best known (%) | NSGA-II vs MOPSO | 0.0013 | 0.0039 | yes | +0.86 (large) | MOPSO |
| cost above best known (%) | NSGA-II vs MOEA/D | 0.0058 | 0.0116 | yes | +0.74 (large) | MOEA/D |
| cost above best known (%) | MOPSO vs MOEA/D | 0.0757 | 0.0757 | no | -0.48 (large) | MOPSO |
| emission gap (%) | HADE-NS vs NSGA-II | 0.0002 | 0.0011 | yes | -1.00 (large) | HADE-NS |
| emission gap (%) | HADE-NS vs MOPSO | 0.0757 | 0.0757 | no | -0.48 (large) | HADE-NS |
| emission gap (%) | HADE-NS vs MOEA/D | 0.0010 | 0.0040 | yes | -0.88 (large) | HADE-NS |
| emission gap (%) | NSGA-II vs MOPSO | 0.0002 | 0.0011 | yes | +1.00 (large) | MOPSO |
| emission gap (%) | NSGA-II vs MOEA/D | 0.0091 | 0.0182 | yes | +0.70 (large) | MOEA/D |
| emission gap (%) | MOPSO vs MOEA/D | 0.0022 | 0.0066 | yes | -0.82 (large) | MOPSO |
| curtailment above floor (MWh) | HADE-NS vs NSGA-II | 0.0012 | 0.0074 | yes | -0.85 (large) | HADE-NS |
| curtailment above floor (MWh) | HADE-NS vs MOPSO | 0.0621 | 0.1242 | no | -0.48 (large) | HADE-NS |
| curtailment above floor (MWh) | HADE-NS vs MOEA/D | 0.0048 | 0.0171 | yes | -0.73 (large) | HADE-NS |
| curtailment above floor (MWh) | NSGA-II vs MOPSO | 0.0043 | 0.0171 | yes | +0.76 (large) | MOPSO |
| curtailment above floor (MWh) | NSGA-II vs MOEA/D | 0.0031 | 0.0156 | yes | +0.79 (large) | MOEA/D |
| curtailment above floor (MWh) | MOPSO vs MOEA/D | 0.0954 | 0.1242 | no | -0.44 (medium) | MOPSO |
| HV | HADE-NS vs NSGA-II | 0.0002 | 0.0011 | yes | +1.00 (large) | HADE-NS |
| HV | HADE-NS vs MOPSO | 0.0002 | 0.0011 | yes | +0.98 (large) | HADE-NS |
| HV | HADE-NS vs MOEA/D | 0.0002 | 0.0011 | yes | +1.00 (large) | HADE-NS |
| HV | NSGA-II vs MOPSO | 0.0073 | 0.0146 | yes | -0.72 (large) | MOPSO |
| HV | NSGA-II vs MOEA/D | 0.0013 | 0.0039 | yes | -0.86 (large) | MOEA/D |
| HV | MOPSO vs MOEA/D | 0.9097 | 0.9097 | no | +0.04 (negligible) | MOPSO |
| IGD+ | HADE-NS vs NSGA-II | 0.0002 | 0.0011 | yes | -1.00 (large) | HADE-NS |
| IGD+ | HADE-NS vs MOPSO | 0.0002 | 0.0011 | yes | -1.00 (large) | HADE-NS |
| IGD+ | HADE-NS vs MOEA/D | 0.0002 | 0.0011 | yes | -0.98 (large) | HADE-NS |
| IGD+ | NSGA-II vs MOPSO | 0.0173 | 0.0345 | yes | +0.64 (large) | MOPSO |
| IGD+ | NSGA-II vs MOEA/D | 0.0010 | 0.0030 | yes | +0.88 (large) | MOEA/D |
| IGD+ | MOPSO vs MOEA/D | 0.9097 | 0.9097 | no | +0.04 (negligible) | MOEA/D |

