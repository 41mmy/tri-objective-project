# Price encoding in Robust mode: NREL-118, 10 seeds

Same seeds (runs 0-9) and budget as the saved v2 Robust runs of the main study (original encoding).
Emission scale s = 138.16 $/t, from the coefficients only.
HV: frame of the main study (reference point 1.1). No IGD+ for this system.
Tests: two-sided Mann-Whitney U, n = 10 per sample, Holm correction within each table block; Cliff's delta.

## Low (30%)|Robust

Exact optimum: cost 10,200,149.71, emission 92,476.433, curtailment floor 749.69.

### Medians over 10 seeds

| Algorithm | Encoding | cost gap (%) | emission gap (%) | curtailment above floor (MWh) | HV | Archive | Evaluations | Time (s) | Feasible runs | Infeasible archive points |
|---|---|---|---|---|---|---|---|---|---|---|
| HADE-NS | price | 0.31 | 0.21 | 0.00 | 1.254 | 16 | 25180 | 43 | 10/10 | 0 |
| HADE-NS | original | 6.48 | 4.49 | 495.63 | 0.127 | 20 | 25180 | 39 | 10/10 | 0 |
| NSGA-II | price | 1.52 | 1.17 | 1265.35 | 0.570 | 11 | 25100 | 54 | 10/10 | 0 |
| NSGA-II | original | 8.20 | 4.72 | 444.63 | 0.093 | 50 | 25100 | 44 | 10/10 | 0 |
| MOPSO | price | 3.43 | 2.32 | 0.00 | 0.603 | 12 | 25100 | 49 | 10/10 | 0 |
| MOPSO | original | 5.65 | 3.68 | 122.41 | 0.283 | 14 | 25100 | 38 | 10/10 | 0 |
| MOEA/D | price | 0.36 | 0.24 | 0.00 | 1.242 | 10 | 25095 | 334 | 10/10 | 0 |
| MOEA/D | original | 7.85 | 4.56 | 184.30 | 0.123 | 168 | 25095 | 217 | 10/10 | 0 |
| Random search | price | 7.63 | 6.63 | 8662.64 | 0.000 | 2 | 25100 | 37 | 10/10 | 0 |
| Random search | original | 12.84 | 10.48 | 15434.92 | 0.000 | 3 | 25100 | 38 | 10/10 | 0 |

### Ranking of the four algorithms (best first, by median)

| Metric | Price encoding | Original encoding |
|---|---|---|
| cost gap (%) | HADE-NS > MOEA/D > NSGA-II > MOPSO | MOPSO > HADE-NS > MOEA/D > NSGA-II |
| emission gap (%) | HADE-NS > MOEA/D > NSGA-II > MOPSO | MOPSO > HADE-NS > MOEA/D > NSGA-II |
| curtailment above floor (MWh) | HADE-NS > MOEA/D > MOPSO > NSGA-II | MOPSO > MOEA/D > NSGA-II > HADE-NS |
| HV | HADE-NS > MOEA/D > MOPSO > NSGA-II | MOPSO > HADE-NS > MOEA/D > NSGA-II |

### Price against original encoding, same algorithm and seeds (Holm over the 4 algorithms)

| Metric | Algorithm | Median price | Median original | p | p (Holm) | Significant | Cliff's delta | Better |
|---|---|---|---|---|---|---|---|---|
| cost gap (%) | HADE-NS | 0.31 | 6.48 | 0.0002 | 0.0007 | yes | -1.00 (large) | price |
| cost gap (%) | NSGA-II | 1.52 | 8.20 | 0.0002 | 0.0007 | yes | -1.00 (large) | price |
| cost gap (%) | MOPSO | 3.43 | 5.65 | 0.0002 | 0.0007 | yes | -1.00 (large) | price |
| cost gap (%) | MOEA/D | 0.36 | 7.85 | 0.0002 | 0.0007 | yes | -1.00 (large) | price |
| emission gap (%) | HADE-NS | 0.21 | 4.49 | 0.0002 | 0.0007 | yes | -1.00 (large) | price |
| emission gap (%) | NSGA-II | 1.17 | 4.72 | 0.0002 | 0.0007 | yes | -1.00 (large) | price |
| emission gap (%) | MOPSO | 2.32 | 3.68 | 0.0002 | 0.0007 | yes | -1.00 (large) | price |
| emission gap (%) | MOEA/D | 0.24 | 4.56 | 0.0002 | 0.0007 | yes | -1.00 (large) | price |
| curtailment above floor (MWh) | HADE-NS | 0.00 | 495.63 | 0.0001 | 0.0003 | yes | -1.00 (large) | price |
| curtailment above floor (MWh) | NSGA-II | 1265.35 | 444.63 | 0.0028 | 0.0085 | yes | +0.80 (large) | original |
| curtailment above floor (MWh) | MOPSO | 0.00 | 122.41 | 0.1399 | 0.1399 | no | -0.40 (medium) | price |
| curtailment above floor (MWh) | MOEA/D | 0.00 | 184.30 | 0.0028 | 0.0085 | yes | -0.80 (large) | price |
| HV | HADE-NS | 1.254 | 0.127 | 0.0002 | 0.0007 | yes | +1.00 (large) | price |
| HV | NSGA-II | 0.570 | 0.093 | 0.0257 | 0.0257 | yes | +0.60 (large) | price |
| HV | MOPSO | 0.603 | 0.283 | 0.0036 | 0.0072 | yes | +0.78 (large) | price |
| HV | MOEA/D | 1.242 | 0.123 | 0.0002 | 0.0007 | yes | +1.00 (large) | price |

### Algorithm against algorithm, price encoding (Holm over the 6 pairs)

| Metric | Pair | p | p (Holm) | Significant | Cliff's delta | Favours |
|---|---|---|---|---|---|---|
| cost gap (%) | HADE-NS vs NSGA-II | 0.0002 | 0.0011 | yes | -1.00 (large) | HADE-NS |
| cost gap (%) | HADE-NS vs MOPSO | 0.0002 | 0.0011 | yes | -1.00 (large) | HADE-NS |
| cost gap (%) | HADE-NS vs MOEA/D | 0.3847 | 0.3847 | no | -0.24 (small) | HADE-NS |
| cost gap (%) | NSGA-II vs MOPSO | 0.0008 | 0.0015 | yes | -0.90 (large) | NSGA-II |
| cost gap (%) | NSGA-II vs MOEA/D | 0.0002 | 0.0011 | yes | +1.00 (large) | MOEA/D |
| cost gap (%) | MOPSO vs MOEA/D | 0.0002 | 0.0011 | yes | +1.00 (large) | MOEA/D |
| emission gap (%) | HADE-NS vs NSGA-II | 0.0002 | 0.0011 | yes | -1.00 (large) | HADE-NS |
| emission gap (%) | HADE-NS vs MOPSO | 0.0002 | 0.0011 | yes | -1.00 (large) | HADE-NS |
| emission gap (%) | HADE-NS vs MOEA/D | 0.3847 | 0.3847 | no | -0.24 (small) | HADE-NS |
| emission gap (%) | NSGA-II vs MOPSO | 0.0091 | 0.0182 | yes | -0.70 (large) | NSGA-II |
| emission gap (%) | NSGA-II vs MOEA/D | 0.0002 | 0.0011 | yes | +1.00 (large) | MOEA/D |
| emission gap (%) | MOPSO vs MOEA/D | 0.0002 | 0.0011 | yes | +1.00 (large) | MOEA/D |
| curtailment above floor (MWh) | HADE-NS vs NSGA-II | 0.0002 | 0.0009 | yes | -0.90 (large) | HADE-NS |
| curtailment above floor (MWh) | HADE-NS vs MOPSO | 0.0001 | 0.0004 | yes | -1.00 (large) | HADE-NS |
| curtailment above floor (MWh) | HADE-NS vs MOEA/D | 0.0001 | 0.0004 | yes | -1.00 (large) | HADE-NS |
| curtailment above floor (MWh) | NSGA-II vs MOPSO | 0.0310 | 0.0619 | no | +0.58 (large) | MOPSO |
| curtailment above floor (MWh) | NSGA-II vs MOEA/D | 0.0058 | 0.0174 | yes | +0.74 (large) | MOEA/D |
| curtailment above floor (MWh) | MOPSO vs MOEA/D | 0.3836 | 0.3836 | no | +0.24 (small) | MOEA/D |
| HV | HADE-NS vs NSGA-II | 0.0002 | 0.0011 | yes | +1.00 (large) | HADE-NS |
| HV | HADE-NS vs MOPSO | 0.0002 | 0.0011 | yes | +1.00 (large) | HADE-NS |
| HV | HADE-NS vs MOEA/D | 0.3847 | 0.7693 | no | +0.24 (small) | HADE-NS |
| HV | NSGA-II vs MOPSO | 0.9097 | 0.9097 | no | -0.04 (negligible) | MOPSO |
| HV | NSGA-II vs MOEA/D | 0.0004 | 0.0013 | yes | -0.94 (large) | MOEA/D |
| HV | MOPSO vs MOEA/D | 0.0003 | 0.0013 | yes | -0.96 (large) | MOEA/D |

## High (50%)|Robust

Exact optimum: cost 9,594,980.48, emission 86,702.031, curtailment floor 4,067.69.

### Medians over 10 seeds

| Algorithm | Encoding | cost gap (%) | emission gap (%) | curtailment above floor (MWh) | HV | Archive | Evaluations | Time (s) | Feasible runs | Infeasible archive points |
|---|---|---|---|---|---|---|---|---|---|---|
| HADE-NS | price | 0.20 | 0.14 | 0.00 | 1.269 | 14 | 25180 | 46 | 10/10 | 0 |
| HADE-NS | original | 4.98 | 3.54 | 536.41 | 0.138 | 20 | 25180 | 37 | 10/10 | 0 |
| NSGA-II | price | 1.72 | 1.49 | 1944.97 | 0.240 | 12 | 25100 | 63 | 10/10 | 0 |
| NSGA-II | original | 6.75 | 4.04 | 767.88 | 0.067 | 47 | 25100 | 45 | 10/10 | 0 |
| MOPSO | price | 3.94 | 2.87 | 1779.93 | 0.132 | 9 | 25100 | 51 | 10/10 | 0 |
| MOPSO | original | 4.43 | 2.87 | 89.62 | 0.308 | 14 | 25100 | 38 | 10/10 | 0 |
| MOEA/D | price | 0.28 | 0.19 | 0.00 | 1.246 | 12 | 25095 | 405 | 10/10 | 0 |
| MOEA/D | original | 6.60 | 3.79 | 242.15 | 0.106 | 182 | 25095 | 221 | 10/10 | 0 |
| Random search | price | 8.95 | 8.13 | 14506.45 | 0.000 | 2 | 25100 | 33 | 10/10 | 0 |
| Random search | original | 18.44 | 16.23 | 29281.19 | 0.000 | 3 | 25100 | 38 | 10/10 | 0 |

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
| cost gap (%) | HADE-NS | 0.20 | 4.98 | 0.0002 | 0.0007 | yes | -1.00 (large) | price |
| cost gap (%) | NSGA-II | 1.72 | 6.75 | 0.0002 | 0.0007 | yes | -1.00 (large) | price |
| cost gap (%) | MOPSO | 3.94 | 4.43 | 0.1405 | 0.1405 | no | -0.40 (medium) | price |
| cost gap (%) | MOEA/D | 0.28 | 6.60 | 0.0002 | 0.0007 | yes | -1.00 (large) | price |
| emission gap (%) | HADE-NS | 0.14 | 3.54 | 0.0002 | 0.0007 | yes | -1.00 (large) | price |
| emission gap (%) | NSGA-II | 1.49 | 4.04 | 0.0002 | 0.0007 | yes | -1.00 (large) | price |
| emission gap (%) | MOPSO | 2.87 | 2.87 | 0.9698 | 0.9698 | no | -0.02 (negligible) | price |
| emission gap (%) | MOEA/D | 0.19 | 3.79 | 0.0002 | 0.0007 | yes | -1.00 (large) | price |
| curtailment above floor (MWh) | HADE-NS | 0.00 | 536.41 | 0.0001 | 0.0005 | yes | -1.00 (large) | price |
| curtailment above floor (MWh) | NSGA-II | 1944.97 | 767.88 | 0.0028 | 0.0057 | yes | +0.80 (large) | original |
| curtailment above floor (MWh) | MOPSO | 1779.93 | 89.62 | 0.0028 | 0.0057 | yes | +0.80 (large) | original |
| curtailment above floor (MWh) | MOEA/D | 0.00 | 242.15 | 0.0002 | 0.0005 | yes | -1.00 (large) | price |
| HV | HADE-NS | 1.269 | 0.138 | 0.0002 | 0.0007 | yes | +1.00 (large) | price |
| HV | NSGA-II | 0.240 | 0.067 | 0.4720 | 0.4720 | no | +0.20 (small) | price |
| HV | MOPSO | 0.132 | 0.308 | 0.0538 | 0.1076 | no | -0.52 (large) | original |
| HV | MOEA/D | 1.246 | 0.106 | 0.0002 | 0.0007 | yes | +1.00 (large) | price |

### Algorithm against algorithm, price encoding (Holm over the 6 pairs)

| Metric | Pair | p | p (Holm) | Significant | Cliff's delta | Favours |
|---|---|---|---|---|---|---|
| cost gap (%) | HADE-NS vs NSGA-II | 0.0002 | 0.0011 | yes | -1.00 (large) | HADE-NS |
| cost gap (%) | HADE-NS vs MOPSO | 0.0002 | 0.0011 | yes | -1.00 (large) | HADE-NS |
| cost gap (%) | HADE-NS vs MOEA/D | 0.1859 | 0.1859 | no | -0.36 (medium) | HADE-NS |
| cost gap (%) | NSGA-II vs MOPSO | 0.0002 | 0.0011 | yes | -1.00 (large) | NSGA-II |
| cost gap (%) | NSGA-II vs MOEA/D | 0.0002 | 0.0011 | yes | +1.00 (large) | MOEA/D |
| cost gap (%) | MOPSO vs MOEA/D | 0.0002 | 0.0011 | yes | +1.00 (large) | MOEA/D |
| emission gap (%) | HADE-NS vs NSGA-II | 0.0002 | 0.0011 | yes | -1.00 (large) | HADE-NS |
| emission gap (%) | HADE-NS vs MOPSO | 0.0002 | 0.0011 | yes | -1.00 (large) | HADE-NS |
| emission gap (%) | HADE-NS vs MOEA/D | 0.1620 | 0.1620 | no | -0.38 (medium) | HADE-NS |
| emission gap (%) | NSGA-II vs MOPSO | 0.0017 | 0.0034 | yes | -0.84 (large) | NSGA-II |
| emission gap (%) | NSGA-II vs MOEA/D | 0.0002 | 0.0011 | yes | +1.00 (large) | MOEA/D |
| emission gap (%) | MOPSO vs MOEA/D | 0.0002 | 0.0011 | yes | +1.00 (large) | MOEA/D |
| curtailment above floor (MWh) | HADE-NS vs NSGA-II | 0.0003 | 0.0015 | yes | -0.93 (large) | HADE-NS |
| curtailment above floor (MWh) | HADE-NS vs MOPSO | 0.0001 | 0.0008 | yes | -1.00 (large) | HADE-NS |
| curtailment above floor (MWh) | HADE-NS vs MOEA/D | 0.0003 | 0.0015 | yes | -0.93 (large) | HADE-NS |
| curtailment above floor (MWh) | NSGA-II vs MOPSO | 0.7913 | 0.7913 | no | +0.08 (negligible) | MOPSO |
| curtailment above floor (MWh) | NSGA-II vs MOEA/D | 0.0024 | 0.0048 | yes | +0.81 (large) | MOEA/D |
| curtailment above floor (MWh) | MOPSO vs MOEA/D | 0.0003 | 0.0015 | yes | +0.96 (large) | MOEA/D |
| HV | HADE-NS vs NSGA-II | 0.0002 | 0.0011 | yes | +1.00 (large) | HADE-NS |
| HV | HADE-NS vs MOPSO | 0.0002 | 0.0011 | yes | +1.00 (large) | HADE-NS |
| HV | HADE-NS vs MOEA/D | 0.1620 | 0.3239 | no | +0.38 (medium) | HADE-NS |
| HV | NSGA-II vs MOPSO | 0.6205 | 0.6205 | no | +0.14 (negligible) | NSGA-II |
| HV | NSGA-II vs MOEA/D | 0.0002 | 0.0011 | yes | -1.00 (large) | MOEA/D |
| HV | MOPSO vs MOEA/D | 0.0002 | 0.0011 | yes | -1.00 (large) | MOEA/D |

## Ultra-High (70%)|Robust

Exact optimum: cost 9,084,016.60, emission 81,828.903, curtailment floor 9,587.90.

### Medians over 10 seeds

| Algorithm | Encoding | cost gap (%) | emission gap (%) | curtailment above floor (MWh) | HV | Archive | Evaluations | Time (s) | Feasible runs | Infeasible archive points |
|---|---|---|---|---|---|---|---|---|---|---|
| HADE-NS | price | 0.02 | 0.01 | 0.00 | 1.325 | 8 | 25180 | 45 | 10/10 | 0 |
| HADE-NS | original | 3.36 | 2.62 | 852.92 | 0.139 | 18 | 25180 | 38 | 10/10 | 0 |
| NSGA-II | price | 1.05 | 0.91 | 1311.91 | 0.376 | 10 | 25100 | 68 | 10/10 | 0 |
| NSGA-II | original | 5.07 | 3.19 | 1280.01 | 0.034 | 34 | 25100 | 41 | 10/10 | 0 |
| MOPSO | price | 2.46 | 1.68 | 0.00 | 0.523 | 6 | 25100 | 54 | 10/10 | 0 |
| MOPSO | original | 2.40 | 1.74 | 54.86 | 0.500 | 11 | 25100 | 36 | 10/10 | 0 |
| MOEA/D | price | 0.07 | 0.05 | 0.00 | 1.302 | 8 | 25095 | 381 | 10/10 | 0 |
| MOEA/D | original | 4.92 | 2.83 | 402.79 | 0.111 | 195 | 25095 | 217 | 10/10 | 0 |
| Random search | price | 10.00 | 9.52 | 17911.15 | 0.000 | 1 | 25100 | 39 | 10/10 | 0 |
| Random search | original | 24.93 | 22.97 | 44441.35 | 0.000 | 2 | 25100 | 32 | 10/10 | 0 |

### Ranking of the four algorithms (best first, by median)

| Metric | Price encoding | Original encoding |
|---|---|---|
| cost gap (%) | HADE-NS > MOEA/D > NSGA-II > MOPSO | MOPSO > HADE-NS > MOEA/D > NSGA-II |
| emission gap (%) | HADE-NS > MOEA/D > NSGA-II > MOPSO | MOPSO > HADE-NS > MOEA/D > NSGA-II |
| curtailment above floor (MWh) | HADE-NS > MOPSO > MOEA/D > NSGA-II | MOPSO > MOEA/D > HADE-NS > NSGA-II |
| HV | HADE-NS > MOEA/D > MOPSO > NSGA-II | MOPSO > HADE-NS > MOEA/D > NSGA-II |

### Price against original encoding, same algorithm and seeds (Holm over the 4 algorithms)

| Metric | Algorithm | Median price | Median original | p | p (Holm) | Significant | Cliff's delta | Better |
|---|---|---|---|---|---|---|---|---|
| cost gap (%) | HADE-NS | 0.02 | 3.36 | 0.0002 | 0.0007 | yes | -1.00 (large) | price |
| cost gap (%) | NSGA-II | 1.05 | 5.07 | 0.0002 | 0.0007 | yes | -1.00 (large) | price |
| cost gap (%) | MOPSO | 2.46 | 2.40 | 0.5205 | 0.5205 | no | +0.18 (small) | original |
| cost gap (%) | MOEA/D | 0.07 | 4.92 | 0.0002 | 0.0007 | yes | -1.00 (large) | price |
| emission gap (%) | HADE-NS | 0.01 | 2.62 | 0.0002 | 0.0007 | yes | -1.00 (large) | price |
| emission gap (%) | NSGA-II | 0.91 | 3.19 | 0.0002 | 0.0007 | yes | -1.00 (large) | price |
| emission gap (%) | MOPSO | 1.68 | 1.74 | 0.9097 | 0.9097 | no | -0.04 (negligible) | price |
| emission gap (%) | MOEA/D | 0.05 | 2.83 | 0.0002 | 0.0007 | yes | -1.00 (large) | price |
| curtailment above floor (MWh) | HADE-NS | 0.00 | 852.92 | 0.0001 | 0.0004 | yes | -1.00 (large) | price |
| curtailment above floor (MWh) | NSGA-II | 1311.91 | 1280.01 | 1.0000 | 1.0000 | no | +0.00 (negligible) | tie |
| curtailment above floor (MWh) | MOPSO | 0.00 | 54.86 | 0.4668 | 0.9335 | no | -0.20 (small) | price |
| curtailment above floor (MWh) | MOEA/D | 0.00 | 402.79 | 0.0002 | 0.0005 | yes | -1.00 (large) | price |
| HV | HADE-NS | 1.325 | 0.139 | 0.0002 | 0.0007 | yes | +1.00 (large) | price |
| HV | NSGA-II | 0.376 | 0.034 | 0.1399 | 0.2797 | no | +0.40 (medium) | price |
| HV | MOPSO | 0.523 | 0.500 | 0.9097 | 0.9097 | no | +0.04 (negligible) | price |
| HV | MOEA/D | 1.302 | 0.111 | 0.0002 | 0.0007 | yes | +1.00 (large) | price |

### Algorithm against algorithm, price encoding (Holm over the 6 pairs)

| Metric | Pair | p | p (Holm) | Significant | Cliff's delta | Favours |
|---|---|---|---|---|---|---|
| cost gap (%) | HADE-NS vs NSGA-II | 0.0002 | 0.0011 | yes | -1.00 (large) | HADE-NS |
| cost gap (%) | HADE-NS vs MOPSO | 0.0002 | 0.0011 | yes | -1.00 (large) | HADE-NS |
| cost gap (%) | HADE-NS vs MOEA/D | 0.1620 | 0.1620 | no | -0.38 (medium) | HADE-NS |
| cost gap (%) | NSGA-II vs MOPSO | 0.0002 | 0.0011 | yes | -1.00 (large) | NSGA-II |
| cost gap (%) | NSGA-II vs MOEA/D | 0.0002 | 0.0011 | yes | +1.00 (large) | MOEA/D |
| cost gap (%) | MOPSO vs MOEA/D | 0.0002 | 0.0011 | yes | +1.00 (large) | MOEA/D |
| emission gap (%) | HADE-NS vs NSGA-II | 0.0002 | 0.0011 | yes | -1.00 (large) | HADE-NS |
| emission gap (%) | HADE-NS vs MOPSO | 0.0002 | 0.0011 | yes | -1.00 (large) | HADE-NS |
| emission gap (%) | HADE-NS vs MOEA/D | 0.2123 | 0.2123 | no | -0.34 (medium) | HADE-NS |
| emission gap (%) | NSGA-II vs MOPSO | 0.0091 | 0.0182 | yes | -0.70 (large) | NSGA-II |
| emission gap (%) | NSGA-II vs MOEA/D | 0.0002 | 0.0011 | yes | +1.00 (large) | MOEA/D |
| emission gap (%) | MOPSO vs MOEA/D | 0.0002 | 0.0011 | yes | +1.00 (large) | MOEA/D |
| curtailment above floor (MWh) | HADE-NS vs NSGA-II | 0.0003 | 0.0015 | yes | -0.94 (large) | HADE-NS |
| curtailment above floor (MWh) | HADE-NS vs MOPSO | 0.0004 | 0.0022 | yes | -0.88 (large) | HADE-NS |
| curtailment above floor (MWh) | HADE-NS vs MOEA/D | 0.0722 | 0.1444 | no | -0.42 (medium) | HADE-NS |
| curtailment above floor (MWh) | NSGA-II vs MOPSO | 0.5005 | 0.5005 | no | +0.18 (small) | MOPSO |
| curtailment above floor (MWh) | NSGA-II vs MOEA/D | 0.0022 | 0.0089 | yes | +0.79 (large) | MOEA/D |
| curtailment above floor (MWh) | MOPSO vs MOEA/D | 0.0178 | 0.0535 | no | +0.58 (large) | MOEA/D |
| HV | HADE-NS vs NSGA-II | 0.0002 | 0.0011 | yes | +1.00 (large) | HADE-NS |
| HV | HADE-NS vs MOPSO | 0.0002 | 0.0011 | yes | +1.00 (large) | HADE-NS |
| HV | HADE-NS vs MOEA/D | 0.1405 | 0.2809 | no | +0.40 (medium) | HADE-NS |
| HV | NSGA-II vs MOPSO | 0.9090 | 0.9090 | no | +0.04 (negligible) | NSGA-II |
| HV | NSGA-II vs MOEA/D | 0.0002 | 0.0011 | yes | -1.00 (large) | MOEA/D |
| HV | MOPSO vs MOEA/D | 0.0002 | 0.0011 | yes | -1.00 (large) | MOEA/D |

