# Price encoding: IEEE 30-bus, Deterministic mode, 30 seeds

Same seeds (runs 0-29) and budget as the saved v2 Deterministic runs of the main study (original encoding).
Emission scale s = 9539.54 $/t, from the coefficients only.
HV: frame of the main study (reference point 1.1). IGD+: exact front of results/igd_plus_30.json.
Tests: two-sided Mann-Whitney U, n = 30 per sample, Holm correction within each table block; Cliff's delta.

## Low (30%)|Deterministic

Exact optimum: cost 12,241.42, emission 2.925, curtailment floor 0.00.

### Medians over 30 seeds

| Algorithm | Encoding | cost gap (%) | emission gap (%) | curtailment above floor (MWh) | HV | IGD+ | Archive | Evaluations | Time (s) | Feasible runs | Infeasible archive points |
|---|---|---|---|---|---|---|---|---|---|---|---|
| HADE-NS | price | 1.70 | 2.51 | 0.00 | 0.906 | 0.038 | 160 | 16132 | 14 | 30/30 | 0 |
| HADE-NS | original | 8.97 | 5.69 | 13.51 | 0.689 | 0.213 | 54 | 16132 | 18 | 30/30 | 0 |
| NSGA-II | price | 4.95 | 5.08 | 57.52 | 0.568 | 0.149 | 160 | 16080 | 16 | 30/30 | 0 |
| NSGA-II | original | 9.97 | 8.84 | 6.05 | 0.639 | 0.240 | 88 | 16080 | 16 | 30/30 | 0 |
| MOPSO | price | 2.39 | 3.98 | 0.00 | 0.837 | 0.057 | 160 | 16080 | 13 | 30/30 | 0 |
| MOPSO | original | 8.83 | 2.56 | 3.03 | 0.779 | 0.207 | 71 | 16080 | 18 | 30/30 | 0 |
| MOEA/D | price | 3.01 | 7.06 | 0.00 | 0.813 | 0.063 | 160 | 16068 | 180 | 30/30 | 0 |
| MOEA/D | original | 8.40 | 5.93 | 4.95 | 0.747 | 0.185 | 160 | 16068 | 120 | 30/30 | 0 |
| Random search | price | 8.54 | 8.85 | 124.64 | 0.194 | 0.318 | 21 | 16080 | 5 | 30/30 | 0 |
| Random search | original | 15.32 | 20.93 | 330.98 | 0.000 | 0.678 | 7 | 16080 | 5 | 30/30 | 0 |

### Ranking of the four algorithms (best first, by median)

| Metric | Price encoding | Original encoding |
|---|---|---|
| cost gap (%) | HADE-NS > MOPSO > MOEA/D > NSGA-II | MOEA/D > MOPSO > HADE-NS > NSGA-II |
| emission gap (%) | HADE-NS > MOPSO > NSGA-II > MOEA/D | MOPSO > HADE-NS > MOEA/D > NSGA-II |
| curtailment above floor (MWh) | HADE-NS > MOPSO > MOEA/D > NSGA-II | MOPSO > MOEA/D > NSGA-II > HADE-NS |
| HV | HADE-NS > MOPSO > MOEA/D > NSGA-II | MOPSO > MOEA/D > HADE-NS > NSGA-II |
| IGD+ | HADE-NS > MOPSO > MOEA/D > NSGA-II | MOEA/D > MOPSO > HADE-NS > NSGA-II |

### Price against original encoding, same algorithm and seeds (Holm over the 4 algorithms)

| Metric | Algorithm | Median price | Median original | p | p (Holm) | Significant | Cliff's delta | Better |
|---|---|---|---|---|---|---|---|---|
| cost gap (%) | HADE-NS | 1.70 | 8.97 | 0.0000 | 0.0000 | yes | -1.00 (large) | price |
| cost gap (%) | NSGA-II | 4.95 | 9.97 | 0.0000 | 0.0000 | yes | -1.00 (large) | price |
| cost gap (%) | MOPSO | 2.39 | 8.83 | 0.0000 | 0.0000 | yes | -1.00 (large) | price |
| cost gap (%) | MOEA/D | 3.01 | 8.40 | 0.0000 | 0.0000 | yes | -1.00 (large) | price |
| emission gap (%) | HADE-NS | 2.51 | 5.69 | 0.0000 | 0.0000 | yes | -1.00 (large) | price |
| emission gap (%) | NSGA-II | 5.08 | 8.84 | 0.0000 | 0.0000 | yes | -1.00 (large) | price |
| emission gap (%) | MOPSO | 3.98 | 2.56 | 0.0000 | 0.0000 | yes | +0.97 (large) | original |
| emission gap (%) | MOEA/D | 7.06 | 5.93 | 0.0000 | 0.0000 | yes | +0.63 (large) | original |
| curtailment above floor (MWh) | HADE-NS | 0.00 | 13.51 | 0.0000 | 0.0000 | yes | -1.00 (large) | price |
| curtailment above floor (MWh) | NSGA-II | 57.52 | 6.05 | 0.0000 | 0.0000 | yes | +0.73 (large) | original |
| curtailment above floor (MWh) | MOPSO | 0.00 | 3.03 | 0.0000 | 0.0000 | yes | -0.67 (large) | price |
| curtailment above floor (MWh) | MOEA/D | 0.00 | 4.95 | 0.0270 | 0.0270 | yes | -0.33 (medium) | price |
| HV | HADE-NS | 0.906 | 0.689 | 0.0000 | 0.0000 | yes | +1.00 (large) | price |
| HV | NSGA-II | 0.568 | 0.639 | 0.0615 | 0.0615 | no | -0.28 (small) | original |
| HV | MOPSO | 0.837 | 0.779 | 0.0000 | 0.0000 | yes | +0.65 (large) | price |
| HV | MOEA/D | 0.813 | 0.747 | 0.0083 | 0.0166 | yes | +0.40 (medium) | price |
| IGD+ | HADE-NS | 0.038 | 0.213 | 0.0000 | 0.0000 | yes | -1.00 (large) | price |
| IGD+ | NSGA-II | 0.149 | 0.240 | 0.0000 | 0.0000 | yes | -0.85 (large) | price |
| IGD+ | MOPSO | 0.057 | 0.207 | 0.0000 | 0.0000 | yes | -1.00 (large) | price |
| IGD+ | MOEA/D | 0.063 | 0.185 | 0.0000 | 0.0000 | yes | -1.00 (large) | price |

### Algorithm against algorithm, price encoding (Holm over the 6 pairs)

| Metric | Pair | p | p (Holm) | Significant | Cliff's delta | Favours |
|---|---|---|---|---|---|---|
| cost gap (%) | HADE-NS vs NSGA-II | 0.0000 | 0.0000 | yes | -1.00 (large) | HADE-NS |
| cost gap (%) | HADE-NS vs MOPSO | 0.0000 | 0.0000 | yes | -0.99 (large) | HADE-NS |
| cost gap (%) | HADE-NS vs MOEA/D | 0.0000 | 0.0000 | yes | -0.97 (large) | HADE-NS |
| cost gap (%) | NSGA-II vs MOPSO | 0.0000 | 0.0000 | yes | +0.93 (large) | MOPSO |
| cost gap (%) | NSGA-II vs MOEA/D | 0.0000 | 0.0000 | yes | +0.79 (large) | MOEA/D |
| cost gap (%) | MOPSO vs MOEA/D | 0.0009 | 0.0009 | yes | -0.50 (large) | MOPSO |
| emission gap (%) | HADE-NS vs NSGA-II | 0.0000 | 0.0000 | yes | -0.98 (large) | HADE-NS |
| emission gap (%) | HADE-NS vs MOPSO | 0.0000 | 0.0000 | yes | -0.97 (large) | HADE-NS |
| emission gap (%) | HADE-NS vs MOEA/D | 0.0000 | 0.0000 | yes | -1.00 (large) | HADE-NS |
| emission gap (%) | NSGA-II vs MOPSO | 0.0000 | 0.0000 | yes | +0.62 (large) | MOPSO |
| emission gap (%) | NSGA-II vs MOEA/D | 0.0000 | 0.0000 | yes | -0.88 (large) | NSGA-II |
| emission gap (%) | MOPSO vs MOEA/D | 0.0000 | 0.0000 | yes | -0.99 (large) | MOPSO |
| curtailment above floor (MWh) | HADE-NS vs NSGA-II | 0.0000 | 0.0000 | yes | -0.94 (large) | HADE-NS |
| curtailment above floor (MWh) | HADE-NS vs MOPSO | 0.0001 | 0.0004 | yes | -0.57 (large) | HADE-NS |
| curtailment above floor (MWh) | HADE-NS vs MOEA/D | 0.0006 | 0.0013 | yes | -0.51 (large) | HADE-NS |
| curtailment above floor (MWh) | NSGA-II vs MOPSO | 0.0000 | 0.0000 | yes | +0.83 (large) | MOPSO |
| curtailment above floor (MWh) | NSGA-II vs MOEA/D | 0.0000 | 0.0000 | yes | +0.80 (large) | MOEA/D |
| curtailment above floor (MWh) | MOPSO vs MOEA/D | 0.9172 | 0.9172 | no | -0.02 (negligible) | MOPSO |
| HV | HADE-NS vs NSGA-II | 0.0000 | 0.0000 | yes | +1.00 (large) | HADE-NS |
| HV | HADE-NS vs MOPSO | 0.0000 | 0.0000 | yes | +1.00 (large) | HADE-NS |
| HV | HADE-NS vs MOEA/D | 0.0000 | 0.0000 | yes | +1.00 (large) | HADE-NS |
| HV | NSGA-II vs MOPSO | 0.0000 | 0.0000 | yes | -0.86 (large) | MOPSO |
| HV | NSGA-II vs MOEA/D | 0.0000 | 0.0000 | yes | -0.79 (large) | MOEA/D |
| HV | MOPSO vs MOEA/D | 0.0327 | 0.0327 | yes | +0.32 (small) | MOPSO |
| IGD+ | HADE-NS vs NSGA-II | 0.0000 | 0.0000 | yes | -1.00 (large) | HADE-NS |
| IGD+ | HADE-NS vs MOPSO | 0.0000 | 0.0000 | yes | -1.00 (large) | HADE-NS |
| IGD+ | HADE-NS vs MOEA/D | 0.0000 | 0.0000 | yes | -0.97 (large) | HADE-NS |
| IGD+ | NSGA-II vs MOPSO | 0.0000 | 0.0000 | yes | +0.90 (large) | MOPSO |
| IGD+ | NSGA-II vs MOEA/D | 0.0000 | 0.0000 | yes | +0.88 (large) | MOEA/D |
| IGD+ | MOPSO vs MOEA/D | 0.4035 | 0.4035 | no | -0.13 (negligible) | MOPSO |

## High (50%)|Deterministic

Exact optimum: cost 10,858.91, emission 2.797, curtailment floor 5.29.

### Medians over 30 seeds

| Algorithm | Encoding | cost gap (%) | emission gap (%) | curtailment above floor (MWh) | HV | IGD+ | Archive | Evaluations | Time (s) | Feasible runs | Infeasible archive points |
|---|---|---|---|---|---|---|---|---|---|---|---|
| HADE-NS | price | 1.67 | 2.76 | -0.00 | 0.834 | 0.041 | 160 | 16132 | 14 | 30/30 | 0 |
| HADE-NS | original | 8.26 | 5.14 | 16.47 | 0.632 | 0.201 | 49 | 16132 | 16 | 30/30 | 0 |
| NSGA-II | price | 6.34 | 6.14 | 81.27 | 0.344 | 0.189 | 160 | 16080 | 13 | 30/30 | 0 |
| NSGA-II | original | 9.18 | 7.41 | 11.30 | 0.570 | 0.229 | 76 | 16080 | 15 | 30/30 | 0 |
| MOPSO | price | 2.48 | 4.48 | -0.00 | 0.719 | 0.064 | 160 | 16080 | 13 | 30/30 | 0 |
| MOPSO | original | 8.66 | 2.49 | 1.87 | 0.752 | 0.206 | 68 | 16080 | 17 | 30/30 | 0 |
| MOEA/D | price | 2.92 | 7.20 | -0.00 | 0.700 | 0.066 | 160 | 16068 | 171 | 30/30 | 0 |
| MOEA/D | original | 8.49 | 5.08 | 7.23 | 0.685 | 0.200 | 160 | 16068 | 165 | 30/30 | 0 |
| Random search | price | 11.86 | 11.03 | 209.21 | 0.000 | 0.415 | 10 | 16080 | 6 | 30/30 | 0 |
| Random search | original | 25.36 | 23.88 | 646.94 | 0.000 | 1.077 | 4 | 16080 | 4 | 30/30 | 0 |

### Ranking of the four algorithms (best first, by median)

| Metric | Price encoding | Original encoding |
|---|---|---|
| cost gap (%) | HADE-NS > MOPSO > MOEA/D > NSGA-II | HADE-NS > MOEA/D > MOPSO > NSGA-II |
| emission gap (%) | HADE-NS > MOPSO > NSGA-II > MOEA/D | MOPSO > MOEA/D > HADE-NS > NSGA-II |
| curtailment above floor (MWh) | HADE-NS > MOEA/D > MOPSO > NSGA-II | MOPSO > MOEA/D > NSGA-II > HADE-NS |
| HV | HADE-NS > MOPSO > MOEA/D > NSGA-II | MOPSO > MOEA/D > HADE-NS > NSGA-II |
| IGD+ | HADE-NS > MOPSO > MOEA/D > NSGA-II | MOEA/D > HADE-NS > MOPSO > NSGA-II |

### Price against original encoding, same algorithm and seeds (Holm over the 4 algorithms)

| Metric | Algorithm | Median price | Median original | p | p (Holm) | Significant | Cliff's delta | Better |
|---|---|---|---|---|---|---|---|---|
| cost gap (%) | HADE-NS | 1.67 | 8.26 | 0.0000 | 0.0000 | yes | -1.00 (large) | price |
| cost gap (%) | NSGA-II | 6.34 | 9.18 | 0.0000 | 0.0000 | yes | -0.86 (large) | price |
| cost gap (%) | MOPSO | 2.48 | 8.66 | 0.0000 | 0.0000 | yes | -1.00 (large) | price |
| cost gap (%) | MOEA/D | 2.92 | 8.49 | 0.0000 | 0.0000 | yes | -1.00 (large) | price |
| emission gap (%) | HADE-NS | 2.76 | 5.14 | 0.0000 | 0.0000 | yes | -1.00 (large) | price |
| emission gap (%) | NSGA-II | 6.14 | 7.41 | 0.0002 | 0.0002 | yes | -0.56 (large) | price |
| emission gap (%) | MOPSO | 4.48 | 2.49 | 0.0000 | 0.0000 | yes | +0.99 (large) | original |
| emission gap (%) | MOEA/D | 7.20 | 5.08 | 0.0000 | 0.0000 | yes | +0.92 (large) | original |
| curtailment above floor (MWh) | HADE-NS | -0.00 | 16.47 | 0.0000 | 0.0000 | yes | -1.00 (large) | price |
| curtailment above floor (MWh) | NSGA-II | 81.27 | 11.30 | 0.0000 | 0.0000 | yes | +0.73 (large) | original |
| curtailment above floor (MWh) | MOPSO | -0.00 | 1.87 | 0.0004 | 0.0008 | yes | -0.53 (large) | price |
| curtailment above floor (MWh) | MOEA/D | -0.00 | 7.23 | 0.0019 | 0.0019 | yes | -0.47 (medium) | price |
| HV | HADE-NS | 0.834 | 0.632 | 0.0000 | 0.0000 | yes | +1.00 (large) | price |
| HV | NSGA-II | 0.344 | 0.570 | 0.0000 | 0.0000 | yes | -0.67 (large) | original |
| HV | MOPSO | 0.719 | 0.752 | 0.0001 | 0.0002 | yes | -0.59 (large) | original |
| HV | MOEA/D | 0.700 | 0.685 | 0.5201 | 0.5201 | no | +0.10 (negligible) | price |
| IGD+ | HADE-NS | 0.041 | 0.201 | 0.0000 | 0.0000 | yes | -1.00 (large) | price |
| IGD+ | NSGA-II | 0.189 | 0.229 | 0.1260 | 0.1260 | no | -0.23 (small) | price |
| IGD+ | MOPSO | 0.064 | 0.206 | 0.0000 | 0.0000 | yes | -1.00 (large) | price |
| IGD+ | MOEA/D | 0.066 | 0.200 | 0.0000 | 0.0000 | yes | -1.00 (large) | price |

### Algorithm against algorithm, price encoding (Holm over the 6 pairs)

| Metric | Pair | p | p (Holm) | Significant | Cliff's delta | Favours |
|---|---|---|---|---|---|---|
| cost gap (%) | HADE-NS vs NSGA-II | 0.0000 | 0.0000 | yes | -1.00 (large) | HADE-NS |
| cost gap (%) | HADE-NS vs MOPSO | 0.0000 | 0.0000 | yes | -0.94 (large) | HADE-NS |
| cost gap (%) | HADE-NS vs MOEA/D | 0.0000 | 0.0000 | yes | -0.94 (large) | HADE-NS |
| cost gap (%) | NSGA-II vs MOPSO | 0.0000 | 0.0000 | yes | +0.95 (large) | MOPSO |
| cost gap (%) | NSGA-II vs MOEA/D | 0.0000 | 0.0000 | yes | +0.95 (large) | MOEA/D |
| cost gap (%) | MOPSO vs MOEA/D | 0.3790 | 0.3790 | no | -0.13 (negligible) | MOPSO |
| emission gap (%) | HADE-NS vs NSGA-II | 0.0000 | 0.0000 | yes | -0.99 (large) | HADE-NS |
| emission gap (%) | HADE-NS vs MOPSO | 0.0000 | 0.0000 | yes | -0.95 (large) | HADE-NS |
| emission gap (%) | HADE-NS vs MOEA/D | 0.0000 | 0.0000 | yes | -1.00 (large) | HADE-NS |
| emission gap (%) | NSGA-II vs MOPSO | 0.0000 | 0.0000 | yes | +0.81 (large) | MOPSO |
| emission gap (%) | NSGA-II vs MOEA/D | 0.0103 | 0.0103 | yes | -0.39 (medium) | NSGA-II |
| emission gap (%) | MOPSO vs MOEA/D | 0.0000 | 0.0000 | yes | -0.98 (large) | MOPSO |
| curtailment above floor (MWh) | HADE-NS vs NSGA-II | 0.0000 | 0.0000 | yes | -0.88 (large) | HADE-NS |
| curtailment above floor (MWh) | HADE-NS vs MOPSO | 0.0000 | 0.0000 | yes | -0.63 (large) | HADE-NS |
| curtailment above floor (MWh) | HADE-NS vs MOEA/D | 0.0000 | 0.0000 | yes | -0.64 (large) | HADE-NS |
| curtailment above floor (MWh) | NSGA-II vs MOPSO | 0.0000 | 0.0000 | yes | +0.73 (large) | MOPSO |
| curtailment above floor (MWh) | NSGA-II vs MOEA/D | 0.0000 | 0.0000 | yes | +0.74 (large) | MOEA/D |
| curtailment above floor (MWh) | MOPSO vs MOEA/D | 0.8225 | 0.8225 | no | +0.03 (negligible) | MOEA/D |
| HV | HADE-NS vs NSGA-II | 0.0000 | 0.0000 | yes | +1.00 (large) | HADE-NS |
| HV | HADE-NS vs MOPSO | 0.0000 | 0.0000 | yes | +1.00 (large) | HADE-NS |
| HV | HADE-NS vs MOEA/D | 0.0000 | 0.0000 | yes | +1.00 (large) | HADE-NS |
| HV | NSGA-II vs MOPSO | 0.0000 | 0.0000 | yes | -0.85 (large) | MOPSO |
| HV | NSGA-II vs MOEA/D | 0.0000 | 0.0000 | yes | -0.84 (large) | MOEA/D |
| HV | MOPSO vs MOEA/D | 0.4464 | 0.4464 | no | +0.12 (negligible) | MOPSO |
| IGD+ | HADE-NS vs NSGA-II | 0.0000 | 0.0000 | yes | -1.00 (large) | HADE-NS |
| IGD+ | HADE-NS vs MOPSO | 0.0000 | 0.0000 | yes | -1.00 (large) | HADE-NS |
| IGD+ | HADE-NS vs MOEA/D | 0.0000 | 0.0000 | yes | -0.98 (large) | HADE-NS |
| IGD+ | NSGA-II vs MOPSO | 0.0000 | 0.0000 | yes | +0.90 (large) | MOPSO |
| IGD+ | NSGA-II vs MOEA/D | 0.0000 | 0.0000 | yes | +0.91 (large) | MOEA/D |
| IGD+ | MOPSO vs MOEA/D | 0.5895 | 0.5895 | no | +0.08 (negligible) | MOEA/D |

## Ultra-High (70%)|Deterministic

Exact optimum: cost 9,664.06, emission 2.701, curtailment floor 64.56.

### Medians over 30 seeds

| Algorithm | Encoding | cost gap (%) | emission gap (%) | curtailment above floor (MWh) | HV | IGD+ | Archive | Evaluations | Time (s) | Feasible runs | Infeasible archive points |
|---|---|---|---|---|---|---|---|---|---|---|---|
| HADE-NS | price | 1.69 | 3.44 | 0.00 | 0.772 | 0.049 | 160 | 16132 | 16 | 30/30 | 0 |
| HADE-NS | original | 7.10 | 4.47 | 16.14 | 0.593 | 0.203 | 46 | 16132 | 15 | 30/30 | 0 |
| NSGA-II | price | 6.73 | 7.79 | 126.92 | 0.102 | 0.263 | 160 | 16080 | 14 | 30/30 | 0 |
| NSGA-II | original | 7.93 | 6.01 | 12.36 | 0.533 | 0.237 | 58 | 16080 | 15 | 30/30 | 0 |
| MOPSO | price | 2.66 | 4.30 | 0.00 | 0.639 | 0.084 | 160 | 16080 | 12 | 30/30 | 0 |
| MOPSO | original | 7.24 | 2.11 | 0.57 | 0.753 | 0.201 | 66 | 16080 | 15 | 30/30 | 0 |
| MOEA/D | price | 3.03 | 6.29 | 0.00 | 0.652 | 0.086 | 160 | 16068 | 170 | 30/30 | 0 |
| MOEA/D | original | 7.76 | 4.63 | 5.69 | 0.654 | 0.219 | 160 | 16068 | 159 | 30/30 | 0 |
| Random search | price | 14.30 | 12.53 | 298.46 | 0.000 | 0.598 | 6 | 16080 | 6 | 30/30 | 0 |
| Random search | original | 38.58 | 27.17 | 996.93 | 0.000 | 1.883 | 4 | 16080 | 4 | 30/30 | 0 |

### Ranking of the four algorithms (best first, by median)

| Metric | Price encoding | Original encoding |
|---|---|---|
| cost gap (%) | HADE-NS > MOPSO > MOEA/D > NSGA-II | HADE-NS > MOPSO > MOEA/D > NSGA-II |
| emission gap (%) | HADE-NS > MOPSO > MOEA/D > NSGA-II | MOPSO > HADE-NS > MOEA/D > NSGA-II |
| curtailment above floor (MWh) | HADE-NS > MOPSO > MOEA/D > NSGA-II | MOPSO > MOEA/D > NSGA-II > HADE-NS |
| HV | HADE-NS > MOEA/D > MOPSO > NSGA-II | MOPSO > MOEA/D > HADE-NS > NSGA-II |
| IGD+ | HADE-NS > MOPSO > MOEA/D > NSGA-II | MOPSO > HADE-NS > MOEA/D > NSGA-II |

### Price against original encoding, same algorithm and seeds (Holm over the 4 algorithms)

| Metric | Algorithm | Median price | Median original | p | p (Holm) | Significant | Cliff's delta | Better |
|---|---|---|---|---|---|---|---|---|
| cost gap (%) | HADE-NS | 1.69 | 7.10 | 0.0000 | 0.0000 | yes | -1.00 (large) | price |
| cost gap (%) | NSGA-II | 6.73 | 7.93 | 0.1335 | 0.1335 | no | -0.23 (small) | price |
| cost gap (%) | MOPSO | 2.66 | 7.24 | 0.0000 | 0.0000 | yes | -1.00 (large) | price |
| cost gap (%) | MOEA/D | 3.03 | 7.76 | 0.0000 | 0.0000 | yes | -0.97 (large) | price |
| emission gap (%) | HADE-NS | 3.44 | 4.47 | 0.0000 | 0.0000 | yes | -0.72 (large) | price |
| emission gap (%) | NSGA-II | 7.79 | 6.01 | 0.0000 | 0.0000 | yes | +0.67 (large) | original |
| emission gap (%) | MOPSO | 4.30 | 2.11 | 0.0000 | 0.0000 | yes | +1.00 (large) | original |
| emission gap (%) | MOEA/D | 6.29 | 4.63 | 0.0000 | 0.0000 | yes | +0.95 (large) | original |
| curtailment above floor (MWh) | HADE-NS | 0.00 | 16.14 | 0.0000 | 0.0000 | yes | -1.00 (large) | price |
| curtailment above floor (MWh) | NSGA-II | 126.92 | 12.36 | 0.0000 | 0.0000 | yes | +0.80 (large) | original |
| curtailment above floor (MWh) | MOPSO | 0.00 | 0.57 | 0.0756 | 0.0756 | no | -0.27 (small) | price |
| curtailment above floor (MWh) | MOEA/D | 0.00 | 5.69 | 0.0268 | 0.0536 | no | -0.33 (medium) | price |
| HV | HADE-NS | 0.772 | 0.593 | 0.0000 | 0.0000 | yes | +1.00 (large) | price |
| HV | NSGA-II | 0.102 | 0.533 | 0.0000 | 0.0000 | yes | -0.85 (large) | original |
| HV | MOPSO | 0.639 | 0.753 | 0.0000 | 0.0000 | yes | -0.92 (large) | original |
| HV | MOEA/D | 0.652 | 0.654 | 0.7506 | 0.7506 | no | -0.05 (negligible) | original |
| IGD+ | HADE-NS | 0.049 | 0.203 | 0.0000 | 0.0000 | yes | -1.00 (large) | price |
| IGD+ | NSGA-II | 0.263 | 0.237 | 0.0351 | 0.0351 | yes | +0.32 (small) | original |
| IGD+ | MOPSO | 0.084 | 0.201 | 0.0000 | 0.0000 | yes | -0.82 (large) | price |
| IGD+ | MOEA/D | 0.086 | 0.219 | 0.0000 | 0.0000 | yes | -0.88 (large) | price |

### Algorithm against algorithm, price encoding (Holm over the 6 pairs)

| Metric | Pair | p | p (Holm) | Significant | Cliff's delta | Favours |
|---|---|---|---|---|---|---|
| cost gap (%) | HADE-NS vs NSGA-II | 0.0000 | 0.0000 | yes | -1.00 (large) | HADE-NS |
| cost gap (%) | HADE-NS vs MOPSO | 0.0000 | 0.0000 | yes | -1.00 (large) | HADE-NS |
| cost gap (%) | HADE-NS vs MOEA/D | 0.0000 | 0.0000 | yes | -0.96 (large) | HADE-NS |
| cost gap (%) | NSGA-II vs MOPSO | 0.0000 | 0.0000 | yes | +0.90 (large) | MOPSO |
| cost gap (%) | NSGA-II vs MOEA/D | 0.0000 | 0.0000 | yes | +0.85 (large) | MOEA/D |
| cost gap (%) | MOPSO vs MOEA/D | 0.4825 | 0.4825 | no | -0.11 (negligible) | MOPSO |
| emission gap (%) | HADE-NS vs NSGA-II | 0.0000 | 0.0000 | yes | -0.99 (large) | HADE-NS |
| emission gap (%) | HADE-NS vs MOPSO | 0.0000 | 0.0000 | yes | -0.69 (large) | HADE-NS |
| emission gap (%) | HADE-NS vs MOEA/D | 0.0000 | 0.0000 | yes | -1.00 (large) | HADE-NS |
| emission gap (%) | NSGA-II vs MOPSO | 0.0000 | 0.0000 | yes | +0.94 (large) | MOPSO |
| emission gap (%) | NSGA-II vs MOEA/D | 0.0003 | 0.0003 | yes | +0.54 (large) | MOEA/D |
| emission gap (%) | MOPSO vs MOEA/D | 0.0000 | 0.0000 | yes | -0.86 (large) | MOPSO |
| curtailment above floor (MWh) | HADE-NS vs NSGA-II | 0.0000 | 0.0000 | yes | -0.93 (large) | HADE-NS |
| curtailment above floor (MWh) | HADE-NS vs MOPSO | 0.0000 | 0.0000 | yes | -0.65 (large) | HADE-NS |
| curtailment above floor (MWh) | HADE-NS vs MOEA/D | 0.0159 | 0.0318 | yes | -0.35 (medium) | HADE-NS |
| curtailment above floor (MWh) | NSGA-II vs MOPSO | 0.0000 | 0.0000 | yes | +0.79 (large) | MOPSO |
| curtailment above floor (MWh) | NSGA-II vs MOEA/D | 0.0000 | 0.0000 | yes | +0.83 (large) | MOEA/D |
| curtailment above floor (MWh) | MOPSO vs MOEA/D | 0.1108 | 0.1108 | no | +0.24 (small) | MOEA/D |
| HV | HADE-NS vs NSGA-II | 0.0000 | 0.0000 | yes | +1.00 (large) | HADE-NS |
| HV | HADE-NS vs MOPSO | 0.0000 | 0.0000 | yes | +0.98 (large) | HADE-NS |
| HV | HADE-NS vs MOEA/D | 0.0000 | 0.0000 | yes | +1.00 (large) | HADE-NS |
| HV | NSGA-II vs MOPSO | 0.0000 | 0.0000 | yes | -0.84 (large) | MOPSO |
| HV | NSGA-II vs MOEA/D | 0.0000 | 0.0000 | yes | -0.86 (large) | MOEA/D |
| HV | MOPSO vs MOEA/D | 0.6100 | 0.6100 | no | -0.08 (negligible) | MOEA/D |
| IGD+ | HADE-NS vs NSGA-II | 0.0000 | 0.0000 | yes | -1.00 (large) | HADE-NS |
| IGD+ | HADE-NS vs MOPSO | 0.0000 | 0.0000 | yes | -1.00 (large) | HADE-NS |
| IGD+ | HADE-NS vs MOEA/D | 0.0000 | 0.0000 | yes | -1.00 (large) | HADE-NS |
| IGD+ | NSGA-II vs MOPSO | 0.0000 | 0.0000 | yes | +0.84 (large) | MOPSO |
| IGD+ | NSGA-II vs MOEA/D | 0.0000 | 0.0000 | yes | +0.85 (large) | MOEA/D |
| IGD+ | MOPSO vs MOEA/D | 0.4290 | 0.4290 | no | +0.12 (negligible) | MOEA/D |

