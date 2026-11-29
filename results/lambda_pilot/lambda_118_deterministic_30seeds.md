# Price encoding: NREL-118, Deterministic mode, 30 seeds

Same seeds (runs 0-29) and budget as the saved v2 Deterministic runs of the main study (original encoding).
Emission scale s = 138.16 $/t, from the coefficients only.
HV: frame of the main study (reference point 1.1). No IGD+ for this system.
Tests: two-sided Mann-Whitney U, n = 30 per sample, Holm correction within each table block; Cliff's delta.

## Low (30%)|Deterministic

Exact optimum: cost 10,144,132.48, emission 91,941.311, curtailment floor 749.69.

### Medians over 30 seeds

| Algorithm | Encoding | cost gap (%) | emission gap (%) | curtailment above floor (MWh) | HV | Archive | Evaluations | Time (s) | Feasible runs | Infeasible archive points |
|---|---|---|---|---|---|---|---|---|---|---|
| HADE-NS | price | 0.28 | 0.20 | 0.00 | 1.259 | 14 | 25180 | 37 | 30/30 | 0 |
| HADE-NS | original | 6.33 | 4.36 | 439.59 | 0.134 | 20 | 25180 | 36 | 30/30 | 0 |
| NSGA-II | price | 1.49 | 1.19 | 1446.93 | 0.447 | 11 | 25100 | 40 | 30/30 | 0 |
| NSGA-II | original | 8.17 | 4.75 | 434.74 | 0.087 | 41 | 25100 | 43 | 30/30 | 0 |
| MOPSO | price | 3.89 | 2.77 | 841.07 | 0.368 | 10 | 25100 | 33 | 30/30 | 0 |
| MOPSO | original | 5.46 | 3.60 | 81.19 | 0.296 | 14 | 25100 | 38 | 30/30 | 0 |
| MOEA/D | price | 0.43 | 0.28 | 0.00 | 1.226 | 16 | 25095 | 275 | 30/30 | 0 |
| MOEA/D | original | 7.84 | 4.55 | 189.15 | 0.114 | 189 | 25095 | 214 | 30/30 | 0 |
| Random search | price | 7.54 | 6.65 | 9296.23 | 0.000 | 2 | 25100 | 25 | 30/30 | 0 |
| Random search | original | 13.17 | 10.85 | 16169.35 | 0.000 | 4 | 25100 | 25 | 30/30 | 0 |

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
| cost gap (%) | HADE-NS | 0.28 | 6.33 | 0.0000 | 0.0000 | yes | -1.00 (large) | price |
| cost gap (%) | NSGA-II | 1.49 | 8.17 | 0.0000 | 0.0000 | yes | -1.00 (large) | price |
| cost gap (%) | MOPSO | 3.89 | 5.46 | 0.0000 | 0.0000 | yes | -0.98 (large) | price |
| cost gap (%) | MOEA/D | 0.43 | 7.84 | 0.0000 | 0.0000 | yes | -1.00 (large) | price |
| emission gap (%) | HADE-NS | 0.20 | 4.36 | 0.0000 | 0.0000 | yes | -1.00 (large) | price |
| emission gap (%) | NSGA-II | 1.19 | 4.75 | 0.0000 | 0.0000 | yes | -1.00 (large) | price |
| emission gap (%) | MOPSO | 2.77 | 3.60 | 0.0000 | 0.0000 | yes | -0.92 (large) | price |
| emission gap (%) | MOEA/D | 0.28 | 4.55 | 0.0000 | 0.0000 | yes | -1.00 (large) | price |
| curtailment above floor (MWh) | HADE-NS | 0.00 | 439.59 | 0.0000 | 0.0000 | yes | -1.00 (large) | price |
| curtailment above floor (MWh) | NSGA-II | 1446.93 | 434.74 | 0.0004 | 0.0008 | yes | +0.53 (large) | original |
| curtailment above floor (MWh) | MOPSO | 841.07 | 81.19 | 0.0080 | 0.0080 | yes | +0.40 (medium) | original |
| curtailment above floor (MWh) | MOEA/D | 0.00 | 189.15 | 0.0000 | 0.0000 | yes | -0.87 (large) | price |
| HV | HADE-NS | 1.259 | 0.134 | 0.0000 | 0.0000 | yes | +1.00 (large) | price |
| HV | NSGA-II | 0.447 | 0.087 | 0.0000 | 0.0000 | yes | +0.67 (large) | price |
| HV | MOPSO | 0.368 | 0.296 | 0.1154 | 0.1154 | no | +0.24 (small) | price |
| HV | MOEA/D | 1.226 | 0.114 | 0.0000 | 0.0000 | yes | +1.00 (large) | price |

### Algorithm against algorithm, price encoding (Holm over the 6 pairs)

| Metric | Pair | p | p (Holm) | Significant | Cliff's delta | Favours |
|---|---|---|---|---|---|---|
| cost gap (%) | HADE-NS vs NSGA-II | 0.0000 | 0.0000 | yes | -1.00 (large) | HADE-NS |
| cost gap (%) | HADE-NS vs MOPSO | 0.0000 | 0.0000 | yes | -1.00 (large) | HADE-NS |
| cost gap (%) | HADE-NS vs MOEA/D | 0.0008 | 0.0008 | yes | -0.50 (large) | HADE-NS |
| cost gap (%) | NSGA-II vs MOPSO | 0.0000 | 0.0000 | yes | -0.99 (large) | NSGA-II |
| cost gap (%) | NSGA-II vs MOEA/D | 0.0000 | 0.0000 | yes | +0.98 (large) | MOEA/D |
| cost gap (%) | MOPSO vs MOEA/D | 0.0000 | 0.0000 | yes | +1.00 (large) | MOEA/D |
| emission gap (%) | HADE-NS vs NSGA-II | 0.0000 | 0.0000 | yes | -1.00 (large) | HADE-NS |
| emission gap (%) | HADE-NS vs MOPSO | 0.0000 | 0.0000 | yes | -1.00 (large) | HADE-NS |
| emission gap (%) | HADE-NS vs MOEA/D | 0.0006 | 0.0006 | yes | -0.52 (large) | HADE-NS |
| emission gap (%) | NSGA-II vs MOPSO | 0.0000 | 0.0000 | yes | -0.98 (large) | NSGA-II |
| emission gap (%) | NSGA-II vs MOEA/D | 0.0000 | 0.0000 | yes | +0.98 (large) | MOEA/D |
| emission gap (%) | MOPSO vs MOEA/D | 0.0000 | 0.0000 | yes | +1.00 (large) | MOEA/D |
| curtailment above floor (MWh) | HADE-NS vs NSGA-II | 0.0000 | 0.0000 | yes | -0.98 (large) | HADE-NS |
| curtailment above floor (MWh) | HADE-NS vs MOPSO | 0.0000 | 0.0000 | yes | -1.00 (large) | HADE-NS |
| curtailment above floor (MWh) | HADE-NS vs MOEA/D | 0.0000 | 0.0000 | yes | -0.99 (large) | HADE-NS |
| curtailment above floor (MWh) | NSGA-II vs MOPSO | 0.3710 | 0.3710 | no | +0.14 (negligible) | MOPSO |
| curtailment above floor (MWh) | NSGA-II vs MOEA/D | 0.0000 | 0.0000 | yes | +0.69 (large) | MOEA/D |
| curtailment above floor (MWh) | MOPSO vs MOEA/D | 0.0000 | 0.0000 | yes | +0.82 (large) | MOEA/D |
| HV | HADE-NS vs NSGA-II | 0.0000 | 0.0000 | yes | +1.00 (large) | HADE-NS |
| HV | HADE-NS vs MOPSO | 0.0000 | 0.0000 | yes | +1.00 (large) | HADE-NS |
| HV | HADE-NS vs MOEA/D | 0.0006 | 0.0012 | yes | +0.52 (large) | HADE-NS |
| HV | NSGA-II vs MOPSO | 0.0724 | 0.0724 | no | +0.27 (small) | NSGA-II |
| HV | NSGA-II vs MOEA/D | 0.0000 | 0.0000 | yes | -0.95 (large) | MOEA/D |
| HV | MOPSO vs MOEA/D | 0.0000 | 0.0000 | yes | -1.00 (large) | MOEA/D |

## High (50%)|Deterministic

Exact optimum: cost 9,507,397.89, emission 85,865.504, curtailment floor 4,067.69.

### Medians over 30 seeds

| Algorithm | Encoding | cost gap (%) | emission gap (%) | curtailment above floor (MWh) | HV | Archive | Evaluations | Time (s) | Feasible runs | Infeasible archive points |
|---|---|---|---|---|---|---|---|---|---|---|
| HADE-NS | price | 0.19 | 0.13 | 0.00 | 1.270 | 12 | 25180 | 36 | 30/30 | 0 |
| HADE-NS | original | 4.71 | 3.40 | 570.68 | 0.141 | 21 | 25180 | 37 | 30/30 | 0 |
| NSGA-II | price | 1.40 | 1.07 | 1115.25 | 0.528 | 11 | 25100 | 38 | 30/30 | 0 |
| NSGA-II | original | 6.46 | 3.87 | 760.92 | 0.068 | 39 | 25100 | 41 | 30/30 | 0 |
| MOPSO | price | 3.42 | 2.47 | 1117.17 | 0.251 | 9 | 25100 | 34 | 30/30 | 0 |
| MOPSO | original | 3.96 | 2.67 | 90.29 | 0.351 | 14 | 25100 | 37 | 30/30 | 0 |
| MOEA/D | price | 0.24 | 0.17 | 0.00 | 1.254 | 11 | 25095 | 261 | 30/30 | 0 |
| MOEA/D | original | 6.31 | 3.65 | 294.23 | 0.103 | 148 | 25095 | 219 | 30/30 | 0 |
| Random search | price | 9.13 | 8.19 | 14453.44 | 0.000 | 1 | 25100 | 26 | 30/30 | 0 |
| Random search | original | 19.48 | 17.34 | 31814.13 | 0.000 | 2 | 25100 | 25 | 30/30 | 0 |

### Ranking of the four algorithms (best first, by median)

| Metric | Price encoding | Original encoding |
|---|---|---|
| cost gap (%) | HADE-NS > MOEA/D > NSGA-II > MOPSO | MOPSO > HADE-NS > MOEA/D > NSGA-II |
| emission gap (%) | HADE-NS > MOEA/D > NSGA-II > MOPSO | MOPSO > HADE-NS > MOEA/D > NSGA-II |
| curtailment above floor (MWh) | HADE-NS > MOEA/D > NSGA-II > MOPSO | MOPSO > MOEA/D > HADE-NS > NSGA-II |
| HV | HADE-NS > MOEA/D > NSGA-II > MOPSO | MOPSO > HADE-NS > MOEA/D > NSGA-II |

### Price against original encoding, same algorithm and seeds (Holm over the 4 algorithms)

| Metric | Algorithm | Median price | Median original | p | p (Holm) | Significant | Cliff's delta | Better |
|---|---|---|---|---|---|---|---|---|
| cost gap (%) | HADE-NS | 0.19 | 4.71 | 0.0000 | 0.0000 | yes | -1.00 (large) | price |
| cost gap (%) | NSGA-II | 1.40 | 6.46 | 0.0000 | 0.0000 | yes | -1.00 (large) | price |
| cost gap (%) | MOPSO | 3.42 | 3.96 | 0.0029 | 0.0029 | yes | -0.45 (medium) | price |
| cost gap (%) | MOEA/D | 0.24 | 6.31 | 0.0000 | 0.0000 | yes | -1.00 (large) | price |
| emission gap (%) | HADE-NS | 0.13 | 3.40 | 0.0000 | 0.0000 | yes | -1.00 (large) | price |
| emission gap (%) | NSGA-II | 1.07 | 3.87 | 0.0000 | 0.0000 | yes | -1.00 (large) | price |
| emission gap (%) | MOPSO | 2.47 | 2.67 | 0.0748 | 0.0748 | no | -0.27 (small) | price |
| emission gap (%) | MOEA/D | 0.17 | 3.65 | 0.0000 | 0.0000 | yes | -1.00 (large) | price |
| curtailment above floor (MWh) | HADE-NS | 0.00 | 570.68 | 0.0000 | 0.0000 | yes | -1.00 (large) | price |
| curtailment above floor (MWh) | NSGA-II | 1115.25 | 760.92 | 0.0000 | 0.0000 | yes | +0.65 (large) | original |
| curtailment above floor (MWh) | MOPSO | 1117.17 | 90.29 | 0.3790 | 0.3790 | no | +0.13 (negligible) | original |
| curtailment above floor (MWh) | MOEA/D | 0.00 | 294.23 | 0.0000 | 0.0000 | yes | -0.93 (large) | price |
| HV | HADE-NS | 1.270 | 0.141 | 0.0000 | 0.0000 | yes | +1.00 (large) | price |
| HV | NSGA-II | 0.528 | 0.068 | 0.0011 | 0.0022 | yes | +0.49 (large) | price |
| HV | MOPSO | 0.251 | 0.351 | 0.5890 | 0.5890 | no | -0.08 (negligible) | original |
| HV | MOEA/D | 1.254 | 0.103 | 0.0000 | 0.0000 | yes | +0.93 (large) | price |

### Algorithm against algorithm, price encoding (Holm over the 6 pairs)

| Metric | Pair | p | p (Holm) | Significant | Cliff's delta | Favours |
|---|---|---|---|---|---|---|
| cost gap (%) | HADE-NS vs NSGA-II | 0.0000 | 0.0000 | yes | -1.00 (large) | HADE-NS |
| cost gap (%) | HADE-NS vs MOPSO | 0.0000 | 0.0000 | yes | -1.00 (large) | HADE-NS |
| cost gap (%) | HADE-NS vs MOEA/D | 0.0207 | 0.0207 | yes | -0.35 (medium) | HADE-NS |
| cost gap (%) | NSGA-II vs MOPSO | 0.0000 | 0.0000 | yes | -1.00 (large) | NSGA-II |
| cost gap (%) | NSGA-II vs MOEA/D | 0.0000 | 0.0000 | yes | +0.94 (large) | MOEA/D |
| cost gap (%) | MOPSO vs MOEA/D | 0.0000 | 0.0000 | yes | +1.00 (large) | MOEA/D |
| emission gap (%) | HADE-NS vs NSGA-II | 0.0000 | 0.0000 | yes | -1.00 (large) | HADE-NS |
| emission gap (%) | HADE-NS vs MOPSO | 0.0000 | 0.0000 | yes | -1.00 (large) | HADE-NS |
| emission gap (%) | HADE-NS vs MOEA/D | 0.0150 | 0.0150 | yes | -0.37 (medium) | HADE-NS |
| emission gap (%) | NSGA-II vs MOPSO | 0.0000 | 0.0000 | yes | -0.97 (large) | NSGA-II |
| emission gap (%) | NSGA-II vs MOEA/D | 0.0000 | 0.0000 | yes | +0.94 (large) | MOEA/D |
| emission gap (%) | MOPSO vs MOEA/D | 0.0000 | 0.0000 | yes | +0.99 (large) | MOEA/D |
| curtailment above floor (MWh) | HADE-NS vs NSGA-II | 0.0000 | 0.0000 | yes | -1.00 (large) | HADE-NS |
| curtailment above floor (MWh) | HADE-NS vs MOPSO | 0.0000 | 0.0000 | yes | -1.00 (large) | HADE-NS |
| curtailment above floor (MWh) | HADE-NS vs MOEA/D | 0.0000 | 0.0000 | yes | -0.95 (large) | HADE-NS |
| curtailment above floor (MWh) | NSGA-II vs MOPSO | 0.9528 | 0.9528 | no | +0.01 (negligible) | MOPSO |
| curtailment above floor (MWh) | NSGA-II vs MOEA/D | 0.0000 | 0.0000 | yes | +0.74 (large) | MOEA/D |
| curtailment above floor (MWh) | MOPSO vs MOEA/D | 0.0000 | 0.0000 | yes | +0.75 (large) | MOEA/D |
| HV | HADE-NS vs NSGA-II | 0.0000 | 0.0000 | yes | +1.00 (large) | HADE-NS |
| HV | HADE-NS vs MOPSO | 0.0000 | 0.0000 | yes | +1.00 (large) | HADE-NS |
| HV | HADE-NS vs MOEA/D | 0.0170 | 0.0317 | yes | +0.36 (medium) | HADE-NS |
| HV | NSGA-II vs MOPSO | 0.0159 | 0.0317 | yes | +0.36 (medium) | NSGA-II |
| HV | NSGA-II vs MOEA/D | 0.0000 | 0.0000 | yes | -0.94 (large) | MOEA/D |
| HV | MOPSO vs MOEA/D | 0.0000 | 0.0000 | yes | -0.94 (large) | MOEA/D |

## Ultra-High (70%)|Deterministic

Exact optimum: cost 8,969,488.75, emission 80,736.895, curtailment floor 9,587.90.

### Medians over 30 seeds

| Algorithm | Encoding | cost gap (%) | emission gap (%) | curtailment above floor (MWh) | HV | Archive | Evaluations | Time (s) | Feasible runs | Infeasible archive points |
|---|---|---|---|---|---|---|---|---|---|---|
| HADE-NS | price | 0.01 | 0.01 | 0.00 | 1.325 | 9 | 25180 | 36 | 30/30 | 0 |
| HADE-NS | original | 2.91 | 2.30 | 939.96 | 0.159 | 17 | 25180 | 36 | 30/30 | 0 |
| NSGA-II | price | 0.85 | 0.66 | 876.94 | 0.625 | 7 | 25100 | 38 | 30/30 | 0 |
| NSGA-II | original | 4.56 | 2.96 | 1426.33 | 0.032 | 33 | 25100 | 41 | 30/30 | 0 |
| MOPSO | price | 2.37 | 1.76 | 876.94 | 0.262 | 6 | 25100 | 33 | 30/30 | 0 |
| MOPSO | original | 1.85 | 1.46 | 34.77 | 0.560 | 10 | 25100 | 37 | 30/30 | 0 |
| MOEA/D | price | 0.07 | 0.05 | 0.00 | 1.300 | 9 | 25095 | 250 | 30/30 | 0 |
| MOEA/D | original | 4.31 | 2.51 | 332.33 | 0.121 | 162 | 25095 | 208 | 30/30 | 0 |
| Random search | price | 10.30 | 10.11 | 19008.58 | 0.000 | 1 | 25100 | 25 | 30/30 | 0 |
| Random search | original | 26.53 | 24.75 | 48211.50 | 0.000 | 2 | 25100 | 26 | 30/30 | 0 |

### Ranking of the four algorithms (best first, by median)

| Metric | Price encoding | Original encoding |
|---|---|---|
| cost gap (%) | HADE-NS > MOEA/D > NSGA-II > MOPSO | MOPSO > HADE-NS > MOEA/D > NSGA-II |
| emission gap (%) | HADE-NS > MOEA/D > NSGA-II > MOPSO | MOPSO > HADE-NS > MOEA/D > NSGA-II |
| curtailment above floor (MWh) | HADE-NS > MOEA/D > NSGA-II > MOPSO | MOPSO > MOEA/D > HADE-NS > NSGA-II |
| HV | HADE-NS > MOEA/D > NSGA-II > MOPSO | MOPSO > HADE-NS > MOEA/D > NSGA-II |

### Price against original encoding, same algorithm and seeds (Holm over the 4 algorithms)

| Metric | Algorithm | Median price | Median original | p | p (Holm) | Significant | Cliff's delta | Better |
|---|---|---|---|---|---|---|---|---|
| cost gap (%) | HADE-NS | 0.01 | 2.91 | 0.0000 | 0.0000 | yes | -1.00 (large) | price |
| cost gap (%) | NSGA-II | 0.85 | 4.56 | 0.0000 | 0.0000 | yes | -1.00 (large) | price |
| cost gap (%) | MOPSO | 2.37 | 1.85 | 0.0002 | 0.0002 | yes | +0.56 (large) | original |
| cost gap (%) | MOEA/D | 0.07 | 4.31 | 0.0000 | 0.0000 | yes | -1.00 (large) | price |
| emission gap (%) | HADE-NS | 0.01 | 2.30 | 0.0000 | 0.0000 | yes | -1.00 (large) | price |
| emission gap (%) | NSGA-II | 0.66 | 2.96 | 0.0000 | 0.0000 | yes | -1.00 (large) | price |
| emission gap (%) | MOPSO | 1.76 | 1.46 | 0.0012 | 0.0012 | yes | +0.49 (large) | original |
| emission gap (%) | MOEA/D | 0.05 | 2.51 | 0.0000 | 0.0000 | yes | -1.00 (large) | price |
| curtailment above floor (MWh) | HADE-NS | 0.00 | 939.96 | 0.0000 | 0.0000 | yes | -1.00 (large) | price |
| curtailment above floor (MWh) | NSGA-II | 876.94 | 1426.33 | 0.0241 | 0.0241 | yes | -0.34 (medium) | price |
| curtailment above floor (MWh) | MOPSO | 876.94 | 34.77 | 0.0019 | 0.0039 | yes | +0.47 (medium) | original |
| curtailment above floor (MWh) | MOEA/D | 0.00 | 332.33 | 0.0000 | 0.0000 | yes | -0.93 (large) | price |
| HV | HADE-NS | 1.325 | 0.159 | 0.0000 | 0.0000 | yes | +1.00 (large) | price |
| HV | NSGA-II | 0.625 | 0.032 | 0.0001 | 0.0001 | yes | +0.60 (large) | price |
| HV | MOPSO | 0.262 | 0.560 | 0.0001 | 0.0001 | yes | -0.58 (large) | original |
| HV | MOEA/D | 1.300 | 0.121 | 0.0000 | 0.0000 | yes | +1.00 (large) | price |

### Algorithm against algorithm, price encoding (Holm over the 6 pairs)

| Metric | Pair | p | p (Holm) | Significant | Cliff's delta | Favours |
|---|---|---|---|---|---|---|
| cost gap (%) | HADE-NS vs NSGA-II | 0.0000 | 0.0000 | yes | -1.00 (large) | HADE-NS |
| cost gap (%) | HADE-NS vs MOPSO | 0.0000 | 0.0000 | yes | -1.00 (large) | HADE-NS |
| cost gap (%) | HADE-NS vs MOEA/D | 0.0000 | 0.0000 | yes | -0.75 (large) | HADE-NS |
| cost gap (%) | NSGA-II vs MOPSO | 0.0000 | 0.0000 | yes | -0.87 (large) | NSGA-II |
| cost gap (%) | NSGA-II vs MOEA/D | 0.0000 | 0.0000 | yes | +0.97 (large) | MOEA/D |
| cost gap (%) | MOPSO vs MOEA/D | 0.0000 | 0.0000 | yes | +1.00 (large) | MOEA/D |
| emission gap (%) | HADE-NS vs NSGA-II | 0.0000 | 0.0000 | yes | -1.00 (large) | HADE-NS |
| emission gap (%) | HADE-NS vs MOPSO | 0.0000 | 0.0000 | yes | -1.00 (large) | HADE-NS |
| emission gap (%) | HADE-NS vs MOEA/D | 0.0000 | 0.0000 | yes | -0.75 (large) | HADE-NS |
| emission gap (%) | NSGA-II vs MOPSO | 0.0000 | 0.0000 | yes | -0.72 (large) | NSGA-II |
| emission gap (%) | NSGA-II vs MOEA/D | 0.0000 | 0.0000 | yes | +0.97 (large) | MOEA/D |
| emission gap (%) | MOPSO vs MOEA/D | 0.0000 | 0.0000 | yes | +1.00 (large) | MOEA/D |
| curtailment above floor (MWh) | HADE-NS vs NSGA-II | 0.0000 | 0.0000 | yes | -0.95 (large) | HADE-NS |
| curtailment above floor (MWh) | HADE-NS vs MOPSO | 0.0000 | 0.0000 | yes | -0.95 (large) | HADE-NS |
| curtailment above floor (MWh) | HADE-NS vs MOEA/D | 0.0000 | 0.0000 | yes | -0.57 (large) | HADE-NS |
| curtailment above floor (MWh) | NSGA-II vs MOPSO | 0.8299 | 0.8299 | no | -0.03 (negligible) | NSGA-II |
| curtailment above floor (MWh) | NSGA-II vs MOEA/D | 0.0000 | 0.0000 | yes | +0.82 (large) | MOEA/D |
| curtailment above floor (MWh) | MOPSO vs MOEA/D | 0.0000 | 0.0000 | yes | +0.81 (large) | MOEA/D |
| HV | HADE-NS vs NSGA-II | 0.0000 | 0.0000 | yes | +1.00 (large) | HADE-NS |
| HV | HADE-NS vs MOPSO | 0.0000 | 0.0000 | yes | +1.00 (large) | HADE-NS |
| HV | HADE-NS vs MOEA/D | 0.0000 | 0.0000 | yes | +0.75 (large) | HADE-NS |
| HV | NSGA-II vs MOPSO | 0.0091 | 0.0091 | yes | +0.39 (medium) | NSGA-II |
| HV | NSGA-II vs MOEA/D | 0.0000 | 0.0000 | yes | -0.97 (large) | MOEA/D |
| HV | MOPSO vs MOEA/D | 0.0000 | 0.0000 | yes | -1.00 (large) | MOEA/D |

