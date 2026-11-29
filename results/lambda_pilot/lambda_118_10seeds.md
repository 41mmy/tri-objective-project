# Price encoding on NREL-118, 10 seeds, deterministic

Same seeds (runs 0-9) and budget as the saved v2 runs of the main study, which use the original 1,296-variable encoding.
Emission scale s = 138.16 $/t, from the coefficients only (no exact solution).
HV: frame of the main study (results/compare_118_variants.json, reference point 1.1). No IGD+: the exact NREL-118 front is essentially one point.
Tests: two-sided Mann-Whitney U, n = 10 per sample, Holm correction within each table block; Cliff's delta.

## Low (30%)|Deterministic

Exact optimum: cost 10,144,132, emission 91,941.3, curtailment floor 749.7.

### Medians over 10 seeds

| Algorithm | Encoding | cost gap (%) | emission gap (%) | curtailment above floor (MWh) | HV | Archive | Evaluations | Time (s) | Feasible runs | Infeasible archive points |
|---|---|---|---|---|---|---|---|---|---|---|
| HADE-NS | price | 0.21 | 0.14 | 0.00 | 1.278 | 15 | 25180 | 45 | 10/10 | 0 |
| HADE-NS | original | 6.35 | 4.35 | 453.92 | 0.135 | 22 | 25180 | 38 | 10/10 | 0 |
| NSGA-II | price | 1.92 | 1.50 | 1604.01 | 0.408 | 16 | 25100 | 44 | 10/10 | 0 |
| NSGA-II | original | 8.16 | 4.74 | 445.80 | 0.088 | 44 | 25100 | 45 | 10/10 | 0 |
| MOPSO | price | 4.13 | 2.84 | 1517.78 | 0.229 | 8 | 25100 | 34 | 10/10 | 0 |
| MOPSO | original | 5.25 | 3.41 | 109.71 | 0.322 | 14 | 25100 | 37 | 10/10 | 0 |
| MOEA/D | price | 0.41 | 0.28 | 0.00 | 1.227 | 16 | 25095 | 460 | 10/10 | 0 |
| MOEA/D | original | 7.86 | 4.55 | 258.44 | 0.114 | 188 | 25095 | 216 | 10/10 | 0 |
| Random search | price | 7.70 | 6.82 | 9393.39 | 0.000 | 2 | 25100 | 24 | 10/10 | 0 |
| Random search | original | 13.22 | 10.85 | 16169.35 | 0.000 | 4 | 25100 | 25 | 10/10 | 0 |

### Ranking of the four algorithms (best first, by median)

| Metric | Price encoding | Original encoding |
|---|---|---|
| cost gap (%) | HADE-NS > MOEA/D > NSGA-II > MOPSO | MOPSO > HADE-NS > MOEA/D > NSGA-II |
| emission gap (%) | HADE-NS > MOEA/D > NSGA-II > MOPSO | MOPSO > HADE-NS > MOEA/D > NSGA-II |
| curtailment above floor (MWh) | HADE-NS > MOEA/D > MOPSO > NSGA-II | MOPSO > MOEA/D > NSGA-II > HADE-NS |
| HV | HADE-NS > MOEA/D > NSGA-II > MOPSO | MOPSO > HADE-NS > MOEA/D > NSGA-II |

### Price against original encoding, same algorithm and seeds (Holm over the 4 algorithms)

| Metric | Algorithm | Median price | Median original | p | p (Holm) | Significant | Cliff's delta | Better |
|---|---|---|---|---|---|---|---|---|
| cost gap (%) | HADE-NS | 0.21 | 6.35 | 0.0002 | 0.0007 | yes | -1.00 (large) | price |
| cost gap (%) | NSGA-II | 1.92 | 8.16 | 0.0002 | 0.0007 | yes | -1.00 (large) | price |
| cost gap (%) | MOPSO | 4.13 | 5.25 | 0.0004 | 0.0007 | yes | -0.94 (large) | price |
| cost gap (%) | MOEA/D | 0.41 | 7.86 | 0.0002 | 0.0007 | yes | -1.00 (large) | price |
| emission gap (%) | HADE-NS | 0.14 | 4.35 | 0.0002 | 0.0007 | yes | -1.00 (large) | price |
| emission gap (%) | NSGA-II | 1.50 | 4.74 | 0.0002 | 0.0007 | yes | -1.00 (large) | price |
| emission gap (%) | MOPSO | 2.84 | 3.41 | 0.0028 | 0.0028 | yes | -0.80 (large) | price |
| emission gap (%) | MOEA/D | 0.28 | 4.55 | 0.0002 | 0.0007 | yes | -1.00 (large) | price |
| curtailment above floor (MWh) | HADE-NS | 0.00 | 453.92 | 0.0001 | 0.0004 | yes | -1.00 (large) | price |
| curtailment above floor (MWh) | NSGA-II | 1604.01 | 445.80 | 0.0028 | 0.0085 | yes | +0.80 (large) | original |
| curtailment above floor (MWh) | MOPSO | 1517.78 | 109.71 | 0.1405 | 0.1405 | no | +0.40 (medium) | original |
| curtailment above floor (MWh) | MOEA/D | 0.00 | 258.44 | 0.0028 | 0.0085 | yes | -0.80 (large) | price |
| HV | HADE-NS | 1.278 | 0.135 | 0.0002 | 0.0007 | yes | +1.00 (large) | price |
| HV | NSGA-II | 0.408 | 0.088 | 0.1405 | 0.2809 | no | +0.40 (medium) | price |
| HV | MOPSO | 0.229 | 0.322 | 0.9698 | 0.9698 | no | -0.02 (negligible) | original |
| HV | MOEA/D | 1.227 | 0.114 | 0.0002 | 0.0007 | yes | +1.00 (large) | price |

### Algorithm against algorithm, price encoding (Holm over the 6 pairs)

| Metric | Pair | p | p (Holm) | Significant | Cliff's delta | Favours |
|---|---|---|---|---|---|---|
| cost gap (%) | HADE-NS vs NSGA-II | 0.0002 | 0.0011 | yes | -1.00 (large) | HADE-NS |
| cost gap (%) | HADE-NS vs MOPSO | 0.0002 | 0.0011 | yes | -1.00 (large) | HADE-NS |
| cost gap (%) | HADE-NS vs MOEA/D | 0.0073 | 0.0073 | yes | -0.72 (large) | HADE-NS |
| cost gap (%) | NSGA-II vs MOPSO | 0.0002 | 0.0011 | yes | -1.00 (large) | NSGA-II |
| cost gap (%) | NSGA-II vs MOEA/D | 0.0002 | 0.0011 | yes | +1.00 (large) | MOEA/D |
| cost gap (%) | MOPSO vs MOEA/D | 0.0002 | 0.0011 | yes | +1.00 (large) | MOEA/D |
| emission gap (%) | HADE-NS vs NSGA-II | 0.0002 | 0.0011 | yes | -1.00 (large) | HADE-NS |
| emission gap (%) | HADE-NS vs MOPSO | 0.0002 | 0.0011 | yes | -1.00 (large) | HADE-NS |
| emission gap (%) | HADE-NS vs MOEA/D | 0.0036 | 0.0036 | yes | -0.78 (large) | HADE-NS |
| emission gap (%) | NSGA-II vs MOPSO | 0.0002 | 0.0011 | yes | -0.98 (large) | NSGA-II |
| emission gap (%) | NSGA-II vs MOEA/D | 0.0002 | 0.0011 | yes | +0.98 (large) | MOEA/D |
| emission gap (%) | MOPSO vs MOEA/D | 0.0002 | 0.0011 | yes | +1.00 (large) | MOEA/D |
| curtailment above floor (MWh) | HADE-NS vs NSGA-II | 0.0001 | 0.0007 | yes | -0.99 (large) | HADE-NS |
| curtailment above floor (MWh) | HADE-NS vs MOPSO | 0.0001 | 0.0007 | yes | -1.00 (large) | HADE-NS |
| curtailment above floor (MWh) | HADE-NS vs MOEA/D | 0.0002 | 0.0007 | yes | -0.97 (large) | HADE-NS |
| curtailment above floor (MWh) | NSGA-II vs MOPSO | 0.7337 | 0.7337 | no | +0.10 (negligible) | MOPSO |
| curtailment above floor (MWh) | NSGA-II vs MOEA/D | 0.0019 | 0.0058 | yes | +0.83 (large) | MOEA/D |
| curtailment above floor (MWh) | MOPSO vs MOEA/D | 0.0058 | 0.0116 | yes | +0.74 (large) | MOEA/D |
| HV | HADE-NS vs NSGA-II | 0.0002 | 0.0011 | yes | +1.00 (large) | HADE-NS |
| HV | HADE-NS vs MOPSO | 0.0002 | 0.0011 | yes | +1.00 (large) | HADE-NS |
| HV | HADE-NS vs MOEA/D | 0.0036 | 0.0072 | yes | +0.78 (large) | HADE-NS |
| HV | NSGA-II vs MOPSO | 0.5702 | 0.5702 | no | +0.16 (small) | NSGA-II |
| HV | NSGA-II vs MOEA/D | 0.0002 | 0.0011 | yes | -0.98 (large) | MOEA/D |
| HV | MOPSO vs MOEA/D | 0.0002 | 0.0011 | yes | -1.00 (large) | MOEA/D |

## High (50%)|Deterministic

Exact optimum: cost 9,507,398, emission 85,865.5, curtailment floor 4,067.7.

### Medians over 10 seeds

| Algorithm | Encoding | cost gap (%) | emission gap (%) | curtailment above floor (MWh) | HV | Archive | Evaluations | Time (s) | Feasible runs | Infeasible archive points |
|---|---|---|---|---|---|---|---|---|---|---|
| HADE-NS | price | 0.20 | 0.14 | 0.00 | 1.268 | 14 | 25180 | 47 | 10/10 | 0 |
| HADE-NS | original | 4.68 | 3.42 | 520.17 | 0.137 | 22 | 25180 | 38 | 10/10 | 0 |
| NSGA-II | price | 1.41 | 1.09 | 1450.65 | 0.428 | 12 | 25100 | 38 | 10/10 | 0 |
| NSGA-II | original | 6.42 | 3.88 | 740.66 | 0.068 | 46 | 25100 | 44 | 10/10 | 0 |
| MOPSO | price | 3.22 | 2.32 | 559.55 | 0.344 | 9 | 25100 | 35 | 10/10 | 0 |
| MOPSO | original | 3.96 | 2.72 | 83.15 | 0.322 | 18 | 25100 | 38 | 10/10 | 0 |
| MOEA/D | price | 0.22 | 0.15 | 0.00 | 1.261 | 11 | 25095 | 290 | 10/10 | 0 |
| MOEA/D | original | 6.32 | 3.66 | 288.13 | 0.100 | 148 | 25095 | 214 | 10/10 | 0 |
| Random search | price | 8.86 | 8.18 | 13561.78 | 0.000 | 1 | 25100 | 23 | 10/10 | 0 |
| Random search | original | 19.45 | 17.34 | 31827.35 | 0.000 | 3 | 25100 | 25 | 10/10 | 0 |

### Ranking of the four algorithms (best first, by median)

| Metric | Price encoding | Original encoding |
|---|---|---|
| cost gap (%) | HADE-NS > MOEA/D > NSGA-II > MOPSO | MOPSO > HADE-NS > MOEA/D > NSGA-II |
| emission gap (%) | HADE-NS > MOEA/D > NSGA-II > MOPSO | MOPSO > HADE-NS > MOEA/D > NSGA-II |
| curtailment above floor (MWh) | HADE-NS > MOEA/D > MOPSO > NSGA-II | MOPSO > MOEA/D > HADE-NS > NSGA-II |
| HV | HADE-NS > MOEA/D > NSGA-II > MOPSO | MOPSO > HADE-NS > MOEA/D > NSGA-II |

### Price against original encoding, same algorithm and seeds (Holm over the 4 algorithms)

| Metric | Algorithm | Median price | Median original | p | p (Holm) | Significant | Cliff's delta | Better |
|---|---|---|---|---|---|---|---|---|
| cost gap (%) | HADE-NS | 0.20 | 4.68 | 0.0002 | 0.0007 | yes | -1.00 (large) | price |
| cost gap (%) | NSGA-II | 1.41 | 6.42 | 0.0002 | 0.0007 | yes | -1.00 (large) | price |
| cost gap (%) | MOPSO | 3.22 | 3.96 | 0.0008 | 0.0008 | yes | -0.90 (large) | price |
| cost gap (%) | MOEA/D | 0.22 | 6.32 | 0.0002 | 0.0007 | yes | -1.00 (large) | price |
| emission gap (%) | HADE-NS | 0.14 | 3.42 | 0.0002 | 0.0007 | yes | -1.00 (large) | price |
| emission gap (%) | NSGA-II | 1.09 | 3.88 | 0.0002 | 0.0007 | yes | -1.00 (large) | price |
| emission gap (%) | MOPSO | 2.32 | 2.72 | 0.0058 | 0.0058 | yes | -0.74 (large) | price |
| emission gap (%) | MOEA/D | 0.15 | 3.66 | 0.0002 | 0.0007 | yes | -1.00 (large) | price |
| curtailment above floor (MWh) | HADE-NS | 0.00 | 520.17 | 0.0001 | 0.0005 | yes | -1.00 (large) | price |
| curtailment above floor (MWh) | NSGA-II | 1450.65 | 740.66 | 0.0036 | 0.0084 | yes | +0.78 (large) | original |
| curtailment above floor (MWh) | MOPSO | 559.55 | 83.15 | 1.0000 | 1.0000 | no | +0.00 (negligible) | tie |
| curtailment above floor (MWh) | MOEA/D | 0.00 | 288.13 | 0.0028 | 0.0084 | yes | -0.80 (large) | price |
| HV | HADE-NS | 1.268 | 0.137 | 0.0002 | 0.0007 | yes | +1.00 (large) | price |
| HV | NSGA-II | 0.428 | 0.068 | 0.3845 | 0.7690 | no | +0.24 (small) | price |
| HV | MOPSO | 0.344 | 0.322 | 0.7913 | 0.7913 | no | +0.08 (negligible) | price |
| HV | MOEA/D | 1.261 | 0.100 | 0.0028 | 0.0085 | yes | +0.80 (large) | price |

### Algorithm against algorithm, price encoding (Holm over the 6 pairs)

| Metric | Pair | p | p (Holm) | Significant | Cliff's delta | Favours |
|---|---|---|---|---|---|---|
| cost gap (%) | HADE-NS vs NSGA-II | 0.0002 | 0.0011 | yes | -1.00 (large) | HADE-NS |
| cost gap (%) | HADE-NS vs MOPSO | 0.0002 | 0.0011 | yes | -1.00 (large) | HADE-NS |
| cost gap (%) | HADE-NS vs MOEA/D | 0.3075 | 0.3075 | no | -0.28 (small) | HADE-NS |
| cost gap (%) | NSGA-II vs MOPSO | 0.0002 | 0.0011 | yes | -1.00 (large) | NSGA-II |
| cost gap (%) | NSGA-II vs MOEA/D | 0.0017 | 0.0034 | yes | +0.84 (large) | MOEA/D |
| cost gap (%) | MOPSO vs MOEA/D | 0.0002 | 0.0011 | yes | +1.00 (large) | MOEA/D |
| emission gap (%) | HADE-NS vs NSGA-II | 0.0002 | 0.0011 | yes | -1.00 (large) | HADE-NS |
| emission gap (%) | HADE-NS vs MOPSO | 0.0002 | 0.0011 | yes | -1.00 (large) | HADE-NS |
| emission gap (%) | HADE-NS vs MOEA/D | 0.3847 | 0.3847 | no | -0.24 (small) | HADE-NS |
| emission gap (%) | NSGA-II vs MOPSO | 0.0002 | 0.0011 | yes | -1.00 (large) | NSGA-II |
| emission gap (%) | NSGA-II vs MOEA/D | 0.0028 | 0.0057 | yes | +0.80 (large) | MOEA/D |
| emission gap (%) | MOPSO vs MOEA/D | 0.0002 | 0.0011 | yes | +0.98 (large) | MOEA/D |
| curtailment above floor (MWh) | HADE-NS vs NSGA-II | 0.0001 | 0.0008 | yes | -1.00 (large) | HADE-NS |
| curtailment above floor (MWh) | HADE-NS vs MOPSO | 0.0001 | 0.0008 | yes | -1.00 (large) | HADE-NS |
| curtailment above floor (MWh) | HADE-NS vs MOEA/D | 0.0001 | 0.0008 | yes | -1.00 (large) | HADE-NS |
| curtailment above floor (MWh) | NSGA-II vs MOPSO | 0.2123 | 0.2123 | no | +0.34 (medium) | MOPSO |
| curtailment above floor (MWh) | NSGA-II vs MOEA/D | 0.0138 | 0.0415 | yes | +0.66 (large) | MOEA/D |
| curtailment above floor (MWh) | MOPSO vs MOEA/D | 0.0308 | 0.0615 | no | +0.58 (large) | MOEA/D |
| HV | HADE-NS vs NSGA-II | 0.0002 | 0.0011 | yes | +1.00 (large) | HADE-NS |
| HV | HADE-NS vs MOPSO | 0.0002 | 0.0011 | yes | +1.00 (large) | HADE-NS |
| HV | HADE-NS vs MOEA/D | 0.3447 | 0.6894 | no | +0.26 (small) | HADE-NS |
| HV | NSGA-II vs MOPSO | 1.0000 | 1.0000 | no | +0.00 (negligible) | tie |
| HV | NSGA-II vs MOEA/D | 0.0022 | 0.0087 | yes | -0.82 (large) | MOEA/D |
| HV | MOPSO vs MOEA/D | 0.0025 | 0.0087 | yes | -0.81 (large) | MOEA/D |

## Ultra-High (70%)|Deterministic

Exact optimum: cost 8,969,489, emission 80,736.9, curtailment floor 9,587.9.

### Medians over 10 seeds

| Algorithm | Encoding | cost gap (%) | emission gap (%) | curtailment above floor (MWh) | HV | Archive | Evaluations | Time (s) | Feasible runs | Infeasible archive points |
|---|---|---|---|---|---|---|---|---|---|---|
| HADE-NS | price | 0.01 | 0.01 | 0.00 | 1.325 | 8 | 25180 | 41 | 10/10 | 0 |
| HADE-NS | original | 2.93 | 2.30 | 990.62 | 0.156 | 16 | 25180 | 37 | 10/10 | 0 |
| NSGA-II | price | 0.83 | 0.70 | 1117.17 | 0.523 | 6 | 25100 | 39 | 10/10 | 0 |
| NSGA-II | original | 4.58 | 2.97 | 1373.87 | 0.031 | 35 | 25100 | 41 | 10/10 | 0 |
| MOPSO | price | 2.37 | 1.77 | 859.01 | 0.269 | 7 | 25100 | 36 | 10/10 | 0 |
| MOPSO | original | 1.83 | 1.42 | 20.76 | 0.584 | 9 | 25100 | 38 | 10/10 | 0 |
| MOEA/D | price | 0.09 | 0.07 | 0.00 | 1.289 | 12 | 25095 | 306 | 10/10 | 0 |
| MOEA/D | original | 4.40 | 2.51 | 355.34 | 0.119 | 198 | 25095 | 209 | 10/10 | 0 |
| Random search | price | 10.58 | 10.45 | 21025.60 | 0.000 | 2 | 25100 | 24 | 10/10 | 0 |
| Random search | original | 26.55 | 24.72 | 48112.53 | 0.000 | 3 | 25100 | 30 | 10/10 | 0 |

### Ranking of the four algorithms (best first, by median)

| Metric | Price encoding | Original encoding |
|---|---|---|
| cost gap (%) | HADE-NS > MOEA/D > NSGA-II > MOPSO | MOPSO > HADE-NS > MOEA/D > NSGA-II |
| emission gap (%) | HADE-NS > MOEA/D > NSGA-II > MOPSO | MOPSO > HADE-NS > MOEA/D > NSGA-II |
| curtailment above floor (MWh) | HADE-NS > MOEA/D > MOPSO > NSGA-II | MOPSO > MOEA/D > HADE-NS > NSGA-II |
| HV | HADE-NS > MOEA/D > NSGA-II > MOPSO | MOPSO > HADE-NS > MOEA/D > NSGA-II |

### Price against original encoding, same algorithm and seeds (Holm over the 4 algorithms)

| Metric | Algorithm | Median price | Median original | p | p (Holm) | Significant | Cliff's delta | Better |
|---|---|---|---|---|---|---|---|---|
| cost gap (%) | HADE-NS | 0.01 | 2.93 | 0.0002 | 0.0007 | yes | -1.00 (large) | price |
| cost gap (%) | NSGA-II | 0.83 | 4.58 | 0.0002 | 0.0007 | yes | -1.00 (large) | price |
| cost gap (%) | MOPSO | 2.37 | 1.83 | 0.0211 | 0.0211 | yes | +0.62 (large) | original |
| cost gap (%) | MOEA/D | 0.09 | 4.40 | 0.0002 | 0.0007 | yes | -1.00 (large) | price |
| emission gap (%) | HADE-NS | 0.01 | 2.30 | 0.0002 | 0.0007 | yes | -1.00 (large) | price |
| emission gap (%) | NSGA-II | 0.70 | 2.97 | 0.0002 | 0.0007 | yes | -1.00 (large) | price |
| emission gap (%) | MOPSO | 1.77 | 1.42 | 0.0890 | 0.0890 | no | +0.46 (medium) | original |
| emission gap (%) | MOEA/D | 0.07 | 2.51 | 0.0002 | 0.0007 | yes | -1.00 (large) | price |
| curtailment above floor (MWh) | HADE-NS | 0.00 | 990.62 | 0.0001 | 0.0003 | yes | -1.00 (large) | price |
| curtailment above floor (MWh) | NSGA-II | 1117.17 | 1373.87 | 0.3845 | 0.3845 | no | -0.24 (small) | price |
| curtailment above floor (MWh) | MOPSO | 859.01 | 20.76 | 0.1402 | 0.2803 | no | +0.40 (medium) | original |
| curtailment above floor (MWh) | MOEA/D | 0.00 | 355.34 | 0.0020 | 0.0061 | yes | -0.80 (large) | price |
| HV | HADE-NS | 1.325 | 0.156 | 0.0002 | 0.0007 | yes | +1.00 (large) | price |
| HV | NSGA-II | 0.523 | 0.031 | 0.0028 | 0.0057 | yes | +0.80 (large) | price |
| HV | MOPSO | 0.269 | 0.584 | 0.0171 | 0.0171 | yes | -0.64 (large) | original |
| HV | MOEA/D | 1.289 | 0.119 | 0.0002 | 0.0007 | yes | +1.00 (large) | price |

### Algorithm against algorithm, price encoding (Holm over the 6 pairs)

| Metric | Pair | p | p (Holm) | Significant | Cliff's delta | Favours |
|---|---|---|---|---|---|---|
| cost gap (%) | HADE-NS vs NSGA-II | 0.0002 | 0.0011 | yes | -1.00 (large) | HADE-NS |
| cost gap (%) | HADE-NS vs MOPSO | 0.0002 | 0.0011 | yes | -1.00 (large) | HADE-NS |
| cost gap (%) | HADE-NS vs MOEA/D | 0.0004 | 0.0011 | yes | -0.94 (large) | HADE-NS |
| cost gap (%) | NSGA-II vs MOPSO | 0.0006 | 0.0011 | yes | -0.92 (large) | NSGA-II |
| cost gap (%) | NSGA-II vs MOEA/D | 0.0003 | 0.0011 | yes | +0.96 (large) | MOEA/D |
| cost gap (%) | MOPSO vs MOEA/D | 0.0002 | 0.0011 | yes | +1.00 (large) | MOEA/D |
| emission gap (%) | HADE-NS vs NSGA-II | 0.0002 | 0.0011 | yes | -1.00 (large) | HADE-NS |
| emission gap (%) | HADE-NS vs MOPSO | 0.0002 | 0.0011 | yes | -1.00 (large) | HADE-NS |
| emission gap (%) | HADE-NS vs MOEA/D | 0.0004 | 0.0013 | yes | -0.94 (large) | HADE-NS |
| emission gap (%) | NSGA-II vs MOPSO | 0.0022 | 0.0022 | yes | -0.82 (large) | NSGA-II |
| emission gap (%) | NSGA-II vs MOEA/D | 0.0004 | 0.0013 | yes | +0.94 (large) | MOEA/D |
| emission gap (%) | MOPSO vs MOEA/D | 0.0002 | 0.0011 | yes | +1.00 (large) | MOEA/D |
| curtailment above floor (MWh) | HADE-NS vs NSGA-II | 0.0001 | 0.0005 | yes | -1.00 (large) | HADE-NS |
| curtailment above floor (MWh) | HADE-NS vs MOPSO | 0.0003 | 0.0014 | yes | -0.91 (large) | HADE-NS |
| curtailment above floor (MWh) | HADE-NS vs MOEA/D | 0.1007 | 0.2014 | no | -0.28 (small) | HADE-NS |
| curtailment above floor (MWh) | NSGA-II vs MOPSO | 0.8498 | 0.8498 | no | +0.06 (negligible) | MOPSO |
| curtailment above floor (MWh) | NSGA-II vs MOEA/D | 0.0003 | 0.0014 | yes | +0.93 (large) | MOEA/D |
| curtailment above floor (MWh) | MOPSO vs MOEA/D | 0.0017 | 0.0051 | yes | +0.80 (large) | MOEA/D |
| HV | HADE-NS vs NSGA-II | 0.0002 | 0.0011 | yes | +1.00 (large) | HADE-NS |
| HV | HADE-NS vs MOPSO | 0.0002 | 0.0011 | yes | +1.00 (large) | HADE-NS |
| HV | HADE-NS vs MOEA/D | 0.0004 | 0.0013 | yes | +0.94 (large) | HADE-NS |
| HV | NSGA-II vs MOPSO | 0.1111 | 0.1111 | no | +0.43 (medium) | NSGA-II |
| HV | NSGA-II vs MOEA/D | 0.0004 | 0.0013 | yes | -0.94 (large) | MOEA/D |
| HV | MOPSO vs MOEA/D | 0.0002 | 0.0011 | yes | -0.98 (large) | MOEA/D |

