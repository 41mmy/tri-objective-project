# Price encoding: IEEE 30-bus, Robust mode, 30 seeds

Same seeds (runs 0-29) and budget as the saved v2 Robust runs of the main study (original encoding).
Emission scale s = 9539.54 $/t, from the coefficients only.
HV: frame of the main study (reference point 1.1). IGD+: exact front of results/igd_plus_30.json.
Tests: two-sided Mann-Whitney U, n = 30 per sample, Holm correction within each table block; Cliff's delta.

## Low (30%)|Robust

Exact optimum: cost 12,344.83, emission 2.937, curtailment floor 0.00.

### Medians over 30 seeds

| Algorithm | Encoding | cost gap (%) | emission gap (%) | curtailment above floor (MWh) | HV | IGD+ | Archive | Evaluations | Time (s) | Feasible runs | Infeasible archive points |
|---|---|---|---|---|---|---|---|---|---|---|---|
| HADE-NS | price | 1.69 | 2.50 | 0.00 | 0.877 | 0.038 | 160 | 16132 | 13 | 30/30 | 0 |
| HADE-NS | original | 8.76 | 5.61 | 11.81 | 0.654 | 0.207 | 54 | 16132 | 18 | 30/30 | 0 |
| NSGA-II | price | 4.77 | 4.89 | 61.44 | 0.453 | 0.160 | 160 | 16080 | 14 | 30/30 | 0 |
| NSGA-II | original | 10.10 | 9.11 | 5.23 | 0.609 | 0.243 | 88 | 16080 | 17 | 30/30 | 0 |
| MOPSO | price | 2.20 | 4.18 | 0.00 | 0.806 | 0.053 | 160 | 16080 | 12 | 30/30 | 0 |
| MOPSO | original | 9.04 | 2.50 | 1.95 | 0.741 | 0.215 | 70 | 16080 | 18 | 30/30 | 0 |
| MOEA/D | price | 3.06 | 6.61 | 0.00 | 0.810 | 0.060 | 160 | 16068 | 181 | 30/30 | 0 |
| MOEA/D | original | 8.48 | 5.61 | 5.00 | 0.728 | 0.190 | 160 | 16068 | 165 | 30/30 | 0 |
| Random search | price | 8.26 | 8.79 | 101.46 | 0.180 | 0.301 | 21 | 16080 | 5 | 30/30 | 0 |
| Random search | original | 14.99 | 21.17 | 315.75 | 0.000 | 0.664 | 10 | 16080 | 5 | 30/30 | 0 |

### Ranking of the four algorithms (best first, by median)

| Metric | Price encoding | Original encoding |
|---|---|---|
| cost gap (%) | HADE-NS > MOPSO > MOEA/D > NSGA-II | MOEA/D > HADE-NS > MOPSO > NSGA-II |
| emission gap (%) | HADE-NS > MOPSO > NSGA-II > MOEA/D | MOPSO > MOEA/D > HADE-NS > NSGA-II |
| curtailment above floor (MWh) | HADE-NS > MOPSO > MOEA/D > NSGA-II | MOPSO > MOEA/D > NSGA-II > HADE-NS |
| HV | HADE-NS > MOEA/D > MOPSO > NSGA-II | MOPSO > MOEA/D > HADE-NS > NSGA-II |
| IGD+ | HADE-NS > MOPSO > MOEA/D > NSGA-II | MOEA/D > HADE-NS > MOPSO > NSGA-II |

### Price against original encoding, same algorithm and seeds (Holm over the 4 algorithms)

| Metric | Algorithm | Median price | Median original | p | p (Holm) | Significant | Cliff's delta | Better |
|---|---|---|---|---|---|---|---|---|
| cost gap (%) | HADE-NS | 1.69 | 8.76 | 0.0000 | 0.0000 | yes | -1.00 (large) | price |
| cost gap (%) | NSGA-II | 4.77 | 10.10 | 0.0000 | 0.0000 | yes | -1.00 (large) | price |
| cost gap (%) | MOPSO | 2.20 | 9.04 | 0.0000 | 0.0000 | yes | -1.00 (large) | price |
| cost gap (%) | MOEA/D | 3.06 | 8.48 | 0.0000 | 0.0000 | yes | -1.00 (large) | price |
| emission gap (%) | HADE-NS | 2.50 | 5.61 | 0.0000 | 0.0000 | yes | -1.00 (large) | price |
| emission gap (%) | NSGA-II | 4.89 | 9.11 | 0.0000 | 0.0000 | yes | -1.00 (large) | price |
| emission gap (%) | MOPSO | 4.18 | 2.50 | 0.0000 | 0.0000 | yes | +0.91 (large) | original |
| emission gap (%) | MOEA/D | 6.61 | 5.61 | 0.0005 | 0.0005 | yes | +0.52 (large) | original |
| curtailment above floor (MWh) | HADE-NS | 0.00 | 11.81 | 0.0000 | 0.0000 | yes | -1.00 (large) | price |
| curtailment above floor (MWh) | NSGA-II | 61.44 | 5.23 | 0.0000 | 0.0000 | yes | +0.87 (large) | original |
| curtailment above floor (MWh) | MOPSO | 0.00 | 1.95 | 0.0001 | 0.0001 | yes | -0.60 (large) | price |
| curtailment above floor (MWh) | MOEA/D | 0.00 | 5.00 | 0.0004 | 0.0004 | yes | -0.53 (large) | price |
| HV | HADE-NS | 0.877 | 0.654 | 0.0000 | 0.0000 | yes | +1.00 (large) | price |
| HV | NSGA-II | 0.453 | 0.609 | 0.0076 | 0.0076 | yes | -0.40 (medium) | original |
| HV | MOPSO | 0.806 | 0.741 | 0.0001 | 0.0002 | yes | +0.59 (large) | price |
| HV | MOEA/D | 0.810 | 0.728 | 0.0001 | 0.0002 | yes | +0.59 (large) | price |
| IGD+ | HADE-NS | 0.038 | 0.207 | 0.0000 | 0.0000 | yes | -1.00 (large) | price |
| IGD+ | NSGA-II | 0.160 | 0.243 | 0.0000 | 0.0000 | yes | -0.65 (large) | price |
| IGD+ | MOPSO | 0.053 | 0.215 | 0.0000 | 0.0000 | yes | -1.00 (large) | price |
| IGD+ | MOEA/D | 0.060 | 0.190 | 0.0000 | 0.0000 | yes | -1.00 (large) | price |

### Algorithm against algorithm, price encoding (Holm over the 6 pairs)

| Metric | Pair | p | p (Holm) | Significant | Cliff's delta | Favours |
|---|---|---|---|---|---|---|
| cost gap (%) | HADE-NS vs NSGA-II | 0.0000 | 0.0000 | yes | -1.00 (large) | HADE-NS |
| cost gap (%) | HADE-NS vs MOPSO | 0.0000 | 0.0000 | yes | -0.86 (large) | HADE-NS |
| cost gap (%) | HADE-NS vs MOEA/D | 0.0000 | 0.0000 | yes | -0.98 (large) | HADE-NS |
| cost gap (%) | NSGA-II vs MOPSO | 0.0000 | 0.0000 | yes | +0.98 (large) | MOPSO |
| cost gap (%) | NSGA-II vs MOEA/D | 0.0000 | 0.0000 | yes | +0.87 (large) | MOEA/D |
| cost gap (%) | MOPSO vs MOEA/D | 0.0000 | 0.0000 | yes | -0.62 (large) | MOPSO |
| emission gap (%) | HADE-NS vs NSGA-II | 0.0000 | 0.0000 | yes | -0.94 (large) | HADE-NS |
| emission gap (%) | HADE-NS vs MOPSO | 0.0000 | 0.0000 | yes | -0.96 (large) | HADE-NS |
| emission gap (%) | HADE-NS vs MOEA/D | 0.0000 | 0.0000 | yes | -1.00 (large) | HADE-NS |
| emission gap (%) | NSGA-II vs MOPSO | 0.0051 | 0.0051 | yes | +0.42 (medium) | MOPSO |
| emission gap (%) | NSGA-II vs MOEA/D | 0.0000 | 0.0000 | yes | -0.87 (large) | NSGA-II |
| emission gap (%) | MOPSO vs MOEA/D | 0.0000 | 0.0000 | yes | -1.00 (large) | MOPSO |
| curtailment above floor (MWh) | HADE-NS vs NSGA-II | 0.0000 | 0.0000 | yes | -1.00 (large) | HADE-NS |
| curtailment above floor (MWh) | HADE-NS vs MOPSO | 0.0022 | 0.0043 | yes | -0.46 (medium) | HADE-NS |
| curtailment above floor (MWh) | HADE-NS vs MOEA/D | 0.0001 | 0.0002 | yes | -0.60 (large) | HADE-NS |
| curtailment above floor (MWh) | NSGA-II vs MOPSO | 0.0000 | 0.0000 | yes | +0.91 (large) | MOPSO |
| curtailment above floor (MWh) | NSGA-II vs MOEA/D | 0.0000 | 0.0000 | yes | +0.91 (large) | MOEA/D |
| curtailment above floor (MWh) | MOPSO vs MOEA/D | 0.2848 | 0.2848 | no | -0.16 (small) | MOPSO |
| HV | HADE-NS vs NSGA-II | 0.0000 | 0.0000 | yes | +1.00 (large) | HADE-NS |
| HV | HADE-NS vs MOPSO | 0.0000 | 0.0000 | yes | +1.00 (large) | HADE-NS |
| HV | HADE-NS vs MOEA/D | 0.0000 | 0.0000 | yes | +1.00 (large) | HADE-NS |
| HV | NSGA-II vs MOPSO | 0.0000 | 0.0000 | yes | -0.86 (large) | MOPSO |
| HV | NSGA-II vs MOEA/D | 0.0000 | 0.0000 | yes | -0.88 (large) | MOEA/D |
| HV | MOPSO vs MOEA/D | 0.3329 | 0.3329 | no | -0.15 (negligible) | MOEA/D |
| IGD+ | HADE-NS vs NSGA-II | 0.0000 | 0.0000 | yes | -1.00 (large) | HADE-NS |
| IGD+ | HADE-NS vs MOPSO | 0.0000 | 0.0000 | yes | -1.00 (large) | HADE-NS |
| IGD+ | HADE-NS vs MOEA/D | 0.0000 | 0.0000 | yes | -0.97 (large) | HADE-NS |
| IGD+ | NSGA-II vs MOPSO | 0.0000 | 0.0000 | yes | +0.97 (large) | MOPSO |
| IGD+ | NSGA-II vs MOEA/D | 0.0000 | 0.0000 | yes | +0.95 (large) | MOEA/D |
| IGD+ | MOPSO vs MOEA/D | 0.1120 | 0.1120 | no | -0.24 (small) | MOPSO |

## High (50%)|Robust

Exact optimum: cost 11,023.40, emission 2.814, curtailment floor 5.29.

### Medians over 30 seeds

| Algorithm | Encoding | cost gap (%) | emission gap (%) | curtailment above floor (MWh) | HV | IGD+ | Archive | Evaluations | Time (s) | Feasible runs | Infeasible archive points |
|---|---|---|---|---|---|---|---|---|---|---|---|
| HADE-NS | price | 1.63 | 2.76 | -0.00 | 0.825 | 0.039 | 160 | 16132 | 13 | 30/30 | 0 |
| HADE-NS | original | 8.30 | 5.11 | 14.91 | 0.628 | 0.201 | 52 | 16132 | 15 | 30/30 | 0 |
| NSGA-II | price | 6.19 | 6.06 | 87.73 | 0.327 | 0.197 | 160 | 16080 | 14 | 30/30 | 0 |
| NSGA-II | original | 9.27 | 7.34 | 9.98 | 0.568 | 0.232 | 80 | 16080 | 20 | 30/30 | 0 |
| MOPSO | price | 2.36 | 4.45 | -0.00 | 0.719 | 0.059 | 160 | 16080 | 12 | 30/30 | 0 |
| MOPSO | original | 8.38 | 2.34 | 1.39 | 0.743 | 0.198 | 76 | 16080 | 14 | 30/30 | 0 |
| MOEA/D | price | 3.03 | 7.09 | -0.00 | 0.706 | 0.062 | 160 | 16068 | 176 | 30/30 | 0 |
| MOEA/D | original | 8.52 | 5.08 | 5.74 | 0.683 | 0.201 | 160 | 16068 | 166 | 30/30 | 0 |
| Random search | price | 11.18 | 10.96 | 191.60 | 0.009 | 0.395 | 10 | 16080 | 5 | 30/30 | 0 |
| Random search | original | 24.13 | 23.37 | 605.22 | 0.000 | 1.024 | 5 | 16080 | 4 | 30/30 | 0 |

### Ranking of the four algorithms (best first, by median)

| Metric | Price encoding | Original encoding |
|---|---|---|
| cost gap (%) | HADE-NS > MOPSO > MOEA/D > NSGA-II | HADE-NS > MOPSO > MOEA/D > NSGA-II |
| emission gap (%) | HADE-NS > MOPSO > NSGA-II > MOEA/D | MOPSO > MOEA/D > HADE-NS > NSGA-II |
| curtailment above floor (MWh) | HADE-NS > MOPSO > MOEA/D > NSGA-II | MOPSO > MOEA/D > NSGA-II > HADE-NS |
| HV | HADE-NS > MOPSO > MOEA/D > NSGA-II | MOPSO > MOEA/D > HADE-NS > NSGA-II |
| IGD+ | HADE-NS > MOPSO > MOEA/D > NSGA-II | MOPSO > MOEA/D > HADE-NS > NSGA-II |

### Price against original encoding, same algorithm and seeds (Holm over the 4 algorithms)

| Metric | Algorithm | Median price | Median original | p | p (Holm) | Significant | Cliff's delta | Better |
|---|---|---|---|---|---|---|---|---|
| cost gap (%) | HADE-NS | 1.63 | 8.30 | 0.0000 | 0.0000 | yes | -1.00 (large) | price |
| cost gap (%) | NSGA-II | 6.19 | 9.27 | 0.0000 | 0.0000 | yes | -0.85 (large) | price |
| cost gap (%) | MOPSO | 2.36 | 8.38 | 0.0000 | 0.0000 | yes | -1.00 (large) | price |
| cost gap (%) | MOEA/D | 3.03 | 8.52 | 0.0000 | 0.0000 | yes | -1.00 (large) | price |
| emission gap (%) | HADE-NS | 2.76 | 5.11 | 0.0000 | 0.0000 | yes | -0.99 (large) | price |
| emission gap (%) | NSGA-II | 6.06 | 7.34 | 0.0000 | 0.0000 | yes | -0.70 (large) | price |
| emission gap (%) | MOPSO | 4.45 | 2.34 | 0.0000 | 0.0000 | yes | +0.98 (large) | original |
| emission gap (%) | MOEA/D | 7.09 | 5.08 | 0.0000 | 0.0000 | yes | +0.93 (large) | original |
| curtailment above floor (MWh) | HADE-NS | -0.00 | 14.91 | 0.0000 | 0.0000 | yes | -1.00 (large) | price |
| curtailment above floor (MWh) | NSGA-II | 87.73 | 9.98 | 0.0000 | 0.0000 | yes | +0.67 (large) | original |
| curtailment above floor (MWh) | MOPSO | -0.00 | 1.39 | 0.0000 | 0.0000 | yes | -0.73 (large) | price |
| curtailment above floor (MWh) | MOEA/D | -0.00 | 5.74 | 0.0000 | 0.0000 | yes | -0.67 (large) | price |
| HV | HADE-NS | 0.825 | 0.628 | 0.0000 | 0.0000 | yes | +1.00 (large) | price |
| HV | NSGA-II | 0.327 | 0.568 | 0.0000 | 0.0000 | yes | -0.67 (large) | original |
| HV | MOPSO | 0.719 | 0.743 | 0.0019 | 0.0037 | yes | -0.47 (medium) | original |
| HV | MOEA/D | 0.706 | 0.683 | 0.1453 | 0.1453 | no | +0.22 (small) | price |
| IGD+ | HADE-NS | 0.039 | 0.201 | 0.0000 | 0.0000 | yes | -1.00 (large) | price |
| IGD+ | NSGA-II | 0.197 | 0.232 | 0.0501 | 0.0501 | no | -0.30 (small) | price |
| IGD+ | MOPSO | 0.059 | 0.198 | 0.0000 | 0.0000 | yes | -1.00 (large) | price |
| IGD+ | MOEA/D | 0.062 | 0.201 | 0.0000 | 0.0000 | yes | -1.00 (large) | price |

### Algorithm against algorithm, price encoding (Holm over the 6 pairs)

| Metric | Pair | p | p (Holm) | Significant | Cliff's delta | Favours |
|---|---|---|---|---|---|---|
| cost gap (%) | HADE-NS vs NSGA-II | 0.0000 | 0.0000 | yes | -1.00 (large) | HADE-NS |
| cost gap (%) | HADE-NS vs MOPSO | 0.0000 | 0.0000 | yes | -0.91 (large) | HADE-NS |
| cost gap (%) | HADE-NS vs MOEA/D | 0.0000 | 0.0000 | yes | -0.96 (large) | HADE-NS |
| cost gap (%) | NSGA-II vs MOPSO | 0.0000 | 0.0000 | yes | +0.95 (large) | MOPSO |
| cost gap (%) | NSGA-II vs MOEA/D | 0.0000 | 0.0000 | yes | +0.87 (large) | MOEA/D |
| cost gap (%) | MOPSO vs MOEA/D | 0.0032 | 0.0032 | yes | -0.44 (medium) | MOPSO |
| emission gap (%) | HADE-NS vs NSGA-II | 0.0000 | 0.0000 | yes | -0.99 (large) | HADE-NS |
| emission gap (%) | HADE-NS vs MOPSO | 0.0000 | 0.0000 | yes | -0.93 (large) | HADE-NS |
| emission gap (%) | HADE-NS vs MOEA/D | 0.0000 | 0.0000 | yes | -1.00 (large) | HADE-NS |
| emission gap (%) | NSGA-II vs MOPSO | 0.0000 | 0.0001 | yes | +0.63 (large) | MOPSO |
| emission gap (%) | NSGA-II vs MOEA/D | 0.0000 | 0.0001 | yes | -0.61 (large) | NSGA-II |
| emission gap (%) | MOPSO vs MOEA/D | 0.0000 | 0.0000 | yes | -1.00 (large) | MOPSO |
| curtailment above floor (MWh) | HADE-NS vs NSGA-II | 0.0000 | 0.0000 | yes | -0.90 (large) | HADE-NS |
| curtailment above floor (MWh) | HADE-NS vs MOPSO | 0.0031 | 0.0092 | yes | -0.41 (medium) | HADE-NS |
| curtailment above floor (MWh) | HADE-NS vs MOEA/D | 0.0302 | 0.0604 | no | -0.31 (small) | HADE-NS |
| curtailment above floor (MWh) | NSGA-II vs MOPSO | 0.0000 | 0.0000 | yes | +0.81 (large) | MOPSO |
| curtailment above floor (MWh) | NSGA-II vs MOEA/D | 0.0000 | 0.0000 | yes | +0.82 (large) | MOEA/D |
| curtailment above floor (MWh) | MOPSO vs MOEA/D | 0.7146 | 0.7146 | no | +0.05 (negligible) | MOEA/D |
| HV | HADE-NS vs NSGA-II | 0.0000 | 0.0000 | yes | +1.00 (large) | HADE-NS |
| HV | HADE-NS vs MOPSO | 0.0000 | 0.0000 | yes | +1.00 (large) | HADE-NS |
| HV | HADE-NS vs MOEA/D | 0.0000 | 0.0000 | yes | +1.00 (large) | HADE-NS |
| HV | NSGA-II vs MOPSO | 0.0000 | 0.0000 | yes | -0.82 (large) | MOPSO |
| HV | NSGA-II vs MOEA/D | 0.0000 | 0.0000 | yes | -0.78 (large) | MOEA/D |
| HV | MOPSO vs MOEA/D | 0.4553 | 0.4553 | no | +0.11 (negligible) | MOPSO |
| IGD+ | HADE-NS vs NSGA-II | 0.0000 | 0.0000 | yes | -1.00 (large) | HADE-NS |
| IGD+ | HADE-NS vs MOPSO | 0.0000 | 0.0000 | yes | -1.00 (large) | HADE-NS |
| IGD+ | HADE-NS vs MOEA/D | 0.0000 | 0.0000 | yes | -0.98 (large) | HADE-NS |
| IGD+ | NSGA-II vs MOPSO | 0.0000 | 0.0000 | yes | +0.86 (large) | MOPSO |
| IGD+ | NSGA-II vs MOEA/D | 0.0000 | 0.0000 | yes | +0.85 (large) | MOEA/D |
| IGD+ | MOPSO vs MOEA/D | 0.4825 | 0.4825 | no | -0.11 (negligible) | MOPSO |

## Ultra-High (70%)|Robust

Exact optimum: cost 9,883.07, emission 2.717, curtailment floor 64.56.

### Medians over 30 seeds

| Algorithm | Encoding | cost gap (%) | emission gap (%) | curtailment above floor (MWh) | HV | IGD+ | Archive | Evaluations | Time (s) | Feasible runs | Infeasible archive points |
|---|---|---|---|---|---|---|---|---|---|---|---|
| HADE-NS | price | 1.71 | 3.12 | -0.00 | 0.768 | 0.046 | 160 | 16132 | 13 | 30/30 | 0 |
| HADE-NS | original | 7.28 | 4.70 | 16.55 | 0.593 | 0.198 | 48 | 16132 | 14 | 30/30 | 0 |
| NSGA-II | price | 6.53 | 7.50 | 109.85 | 0.173 | 0.231 | 160 | 16080 | 13 | 30/30 | 0 |
| NSGA-II | original | 8.17 | 6.06 | 13.66 | 0.537 | 0.232 | 60 | 16080 | 15 | 30/30 | 0 |
| MOPSO | price | 3.32 | 4.37 | 20.40 | 0.544 | 0.101 | 160 | 16080 | 12 | 30/30 | 0 |
| MOPSO | original | 7.78 | 2.08 | 0.23 | 0.745 | 0.204 | 72 | 16080 | 15 | 30/30 | 0 |
| MOEA/D | price | 3.55 | 6.73 | -0.00 | 0.582 | 0.108 | 160 | 16068 | 168 | 30/30 | 0 |
| MOEA/D | original | 8.02 | 4.74 | 5.01 | 0.646 | 0.214 | 160 | 16068 | 162 | 30/30 | 0 |
| Random search | price | 13.67 | 12.67 | 282.61 | 0.000 | 0.559 | 6 | 16080 | 5 | 30/30 | 0 |
| Random search | original | 35.78 | 26.52 | 930.43 | 0.000 | 1.672 | 4 | 16080 | 5 | 30/30 | 0 |

### Ranking of the four algorithms (best first, by median)

| Metric | Price encoding | Original encoding |
|---|---|---|
| cost gap (%) | HADE-NS > MOPSO > MOEA/D > NSGA-II | HADE-NS > MOPSO > MOEA/D > NSGA-II |
| emission gap (%) | HADE-NS > MOPSO > MOEA/D > NSGA-II | MOPSO > HADE-NS > MOEA/D > NSGA-II |
| curtailment above floor (MWh) | HADE-NS > MOEA/D > MOPSO > NSGA-II | MOPSO > MOEA/D > NSGA-II > HADE-NS |
| HV | HADE-NS > MOEA/D > MOPSO > NSGA-II | MOPSO > MOEA/D > HADE-NS > NSGA-II |
| IGD+ | HADE-NS > MOPSO > MOEA/D > NSGA-II | HADE-NS > MOPSO > MOEA/D > NSGA-II |

### Price against original encoding, same algorithm and seeds (Holm over the 4 algorithms)

| Metric | Algorithm | Median price | Median original | p | p (Holm) | Significant | Cliff's delta | Better |
|---|---|---|---|---|---|---|---|---|
| cost gap (%) | HADE-NS | 1.71 | 7.28 | 0.0000 | 0.0000 | yes | -1.00 (large) | price |
| cost gap (%) | NSGA-II | 6.53 | 8.17 | 0.0001 | 0.0001 | yes | -0.58 (large) | price |
| cost gap (%) | MOPSO | 3.32 | 7.78 | 0.0000 | 0.0000 | yes | -1.00 (large) | price |
| cost gap (%) | MOEA/D | 3.55 | 8.02 | 0.0000 | 0.0000 | yes | -1.00 (large) | price |
| emission gap (%) | HADE-NS | 3.12 | 4.70 | 0.0000 | 0.0000 | yes | -0.89 (large) | price |
| emission gap (%) | NSGA-II | 7.50 | 6.06 | 0.0001 | 0.0001 | yes | +0.59 (large) | original |
| emission gap (%) | MOPSO | 4.37 | 2.08 | 0.0000 | 0.0000 | yes | +0.99 (large) | original |
| emission gap (%) | MOEA/D | 6.73 | 4.74 | 0.0000 | 0.0000 | yes | +0.98 (large) | original |
| curtailment above floor (MWh) | HADE-NS | -0.00 | 16.55 | 0.0000 | 0.0000 | yes | -1.00 (large) | price |
| curtailment above floor (MWh) | NSGA-II | 109.85 | 13.66 | 0.0000 | 0.0000 | yes | +0.80 (large) | original |
| curtailment above floor (MWh) | MOPSO | 20.40 | 0.23 | 1.0000 | 1.0000 | no | +0.00 (negligible) | tie |
| curtailment above floor (MWh) | MOEA/D | -0.00 | 5.01 | 0.3766 | 0.7532 | no | -0.13 (negligible) | price |
| HV | HADE-NS | 0.768 | 0.593 | 0.0000 | 0.0000 | yes | +1.00 (large) | price |
| HV | NSGA-II | 0.173 | 0.537 | 0.0000 | 0.0000 | yes | -0.84 (large) | original |
| HV | MOPSO | 0.544 | 0.745 | 0.0000 | 0.0000 | yes | -0.97 (large) | original |
| HV | MOEA/D | 0.582 | 0.646 | 0.0095 | 0.0095 | yes | -0.39 (medium) | original |
| IGD+ | HADE-NS | 0.046 | 0.198 | 0.0000 | 0.0000 | yes | -1.00 (large) | price |
| IGD+ | NSGA-II | 0.231 | 0.232 | 0.7283 | 0.7283 | no | +0.05 (negligible) | original |
| IGD+ | MOPSO | 0.101 | 0.204 | 0.0000 | 0.0000 | yes | -0.80 (large) | price |
| IGD+ | MOEA/D | 0.108 | 0.214 | 0.0000 | 0.0000 | yes | -1.00 (large) | price |

### Algorithm against algorithm, price encoding (Holm over the 6 pairs)

| Metric | Pair | p | p (Holm) | Significant | Cliff's delta | Favours |
|---|---|---|---|---|---|---|
| cost gap (%) | HADE-NS vs NSGA-II | 0.0000 | 0.0000 | yes | -1.00 (large) | HADE-NS |
| cost gap (%) | HADE-NS vs MOPSO | 0.0000 | 0.0000 | yes | -0.96 (large) | HADE-NS |
| cost gap (%) | HADE-NS vs MOEA/D | 0.0000 | 0.0000 | yes | -0.96 (large) | HADE-NS |
| cost gap (%) | NSGA-II vs MOPSO | 0.0000 | 0.0000 | yes | +0.81 (large) | MOPSO |
| cost gap (%) | NSGA-II vs MOEA/D | 0.0000 | 0.0000 | yes | +0.88 (large) | MOEA/D |
| cost gap (%) | MOPSO vs MOEA/D | 0.7618 | 0.7618 | no | -0.05 (negligible) | MOPSO |
| emission gap (%) | HADE-NS vs NSGA-II | 0.0000 | 0.0000 | yes | -0.96 (large) | HADE-NS |
| emission gap (%) | HADE-NS vs MOPSO | 0.0000 | 0.0000 | yes | -0.72 (large) | HADE-NS |
| emission gap (%) | HADE-NS vs MOEA/D | 0.0000 | 0.0000 | yes | -1.00 (large) | HADE-NS |
| emission gap (%) | NSGA-II vs MOPSO | 0.0000 | 0.0000 | yes | +0.81 (large) | MOPSO |
| emission gap (%) | NSGA-II vs MOEA/D | 0.0303 | 0.0303 | yes | +0.33 (small) | MOEA/D |
| emission gap (%) | MOPSO vs MOEA/D | 0.0000 | 0.0000 | yes | -0.87 (large) | MOPSO |
| curtailment above floor (MWh) | HADE-NS vs NSGA-II | 0.0000 | 0.0000 | yes | -0.90 (large) | HADE-NS |
| curtailment above floor (MWh) | HADE-NS vs MOPSO | 0.0000 | 0.0000 | yes | -0.75 (large) | HADE-NS |
| curtailment above floor (MWh) | HADE-NS vs MOEA/D | 0.0001 | 0.0002 | yes | -0.50 (large) | HADE-NS |
| curtailment above floor (MWh) | NSGA-II vs MOPSO | 0.0000 | 0.0000 | yes | +0.65 (large) | MOPSO |
| curtailment above floor (MWh) | NSGA-II vs MOEA/D | 0.0000 | 0.0000 | yes | +0.79 (large) | MOEA/D |
| curtailment above floor (MWh) | MOPSO vs MOEA/D | 0.1449 | 0.1449 | no | +0.22 (small) | MOEA/D |
| HV | HADE-NS vs NSGA-II | 0.0000 | 0.0000 | yes | +1.00 (large) | HADE-NS |
| HV | HADE-NS vs MOPSO | 0.0000 | 0.0000 | yes | +0.96 (large) | HADE-NS |
| HV | HADE-NS vs MOEA/D | 0.0000 | 0.0000 | yes | +0.99 (large) | HADE-NS |
| HV | NSGA-II vs MOPSO | 0.0000 | 0.0000 | yes | -0.73 (large) | MOPSO |
| HV | NSGA-II vs MOEA/D | 0.0000 | 0.0000 | yes | -0.85 (large) | MOEA/D |
| HV | MOPSO vs MOEA/D | 0.9470 | 0.9470 | no | -0.01 (negligible) | MOEA/D |
| IGD+ | HADE-NS vs NSGA-II | 0.0000 | 0.0000 | yes | -1.00 (large) | HADE-NS |
| IGD+ | HADE-NS vs MOPSO | 0.0000 | 0.0000 | yes | -1.00 (large) | HADE-NS |
| IGD+ | HADE-NS vs MOEA/D | 0.0000 | 0.0000 | yes | -0.99 (large) | HADE-NS |
| IGD+ | NSGA-II vs MOPSO | 0.0000 | 0.0000 | yes | +0.75 (large) | MOPSO |
| IGD+ | NSGA-II vs MOEA/D | 0.0000 | 0.0000 | yes | +0.86 (large) | MOEA/D |
| IGD+ | MOPSO vs MOEA/D | 0.5106 | 0.5106 | no | +0.10 (negligible) | MOEA/D |

