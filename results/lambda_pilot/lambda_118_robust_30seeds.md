# Price encoding: NREL-118, Robust mode, 30 seeds

Same seeds (runs 0-29) and budget as the saved v2 Robust runs of the main study (original encoding).
Emission scale s = 138.16 $/t, from the coefficients only.
HV: frame of the main study (reference point 1.1). No IGD+ for this system.
Tests: two-sided Mann-Whitney U, n = 30 per sample, Holm correction within each table block; Cliff's delta.

## Low (30%)|Robust

Exact optimum: cost 10,200,149.71, emission 92,476.433, curtailment floor 749.69.

### Medians over 30 seeds

| Algorithm | Encoding | cost gap (%) | emission gap (%) | curtailment above floor (MWh) | HV | Archive | Evaluations | Time (s) | Feasible runs | Infeasible archive points |
|---|---|---|---|---|---|---|---|---|---|---|
| HADE-NS | price | 0.30 | 0.20 | 0.00 | 1.258 | 15 | 25180 | 37 | 30/30 | 0 |
| HADE-NS | original | 6.49 | 4.41 | 487.35 | 0.139 | 20 | 25180 | 37 | 30/30 | 0 |
| NSGA-II | price | 1.40 | 1.07 | 876.94 | 0.662 | 12 | 25100 | 39 | 30/30 | 0 |
| NSGA-II | original | 8.24 | 4.77 | 443.00 | 0.091 | 44 | 25100 | 42 | 30/30 | 0 |
| MOPSO | price | 3.55 | 2.37 | 0.00 | 0.494 | 11 | 25100 | 34 | 30/30 | 0 |
| MOPSO | original | 5.61 | 3.61 | 111.22 | 0.299 | 13 | 25100 | 38 | 30/30 | 0 |
| MOEA/D | price | 0.36 | 0.24 | 0.00 | 1.242 | 12 | 25095 | 282 | 30/30 | 0 |
| MOEA/D | original | 7.86 | 4.57 | 199.28 | 0.121 | 171 | 25095 | 216 | 30/30 | 0 |
| Random search | price | 7.61 | 6.59 | 8876.60 | 0.000 | 3 | 25100 | 27 | 30/30 | 0 |
| Random search | original | 12.89 | 10.48 | 15219.98 | 0.000 | 3 | 25100 | 26 | 30/30 | 0 |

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
| cost gap (%) | HADE-NS | 0.30 | 6.49 | 0.0000 | 0.0000 | yes | -1.00 (large) | price |
| cost gap (%) | NSGA-II | 1.40 | 8.24 | 0.0000 | 0.0000 | yes | -1.00 (large) | price |
| cost gap (%) | MOPSO | 3.55 | 5.61 | 0.0000 | 0.0000 | yes | -0.98 (large) | price |
| cost gap (%) | MOEA/D | 0.36 | 7.86 | 0.0000 | 0.0000 | yes | -1.00 (large) | price |
| emission gap (%) | HADE-NS | 0.20 | 4.41 | 0.0000 | 0.0000 | yes | -1.00 (large) | price |
| emission gap (%) | NSGA-II | 1.07 | 4.77 | 0.0000 | 0.0000 | yes | -1.00 (large) | price |
| emission gap (%) | MOPSO | 2.37 | 3.61 | 0.0000 | 0.0000 | yes | -0.96 (large) | price |
| emission gap (%) | MOEA/D | 0.24 | 4.57 | 0.0000 | 0.0000 | yes | -1.00 (large) | price |
| curtailment above floor (MWh) | HADE-NS | 0.00 | 487.35 | 0.0000 | 0.0000 | yes | -1.00 (large) | price |
| curtailment above floor (MWh) | NSGA-II | 876.94 | 443.00 | 0.0001 | 0.0001 | yes | +0.60 (large) | original |
| curtailment above floor (MWh) | MOPSO | 0.00 | 111.22 | 0.6626 | 0.6626 | no | -0.07 (negligible) | price |
| curtailment above floor (MWh) | MOEA/D | 0.00 | 199.28 | 0.0000 | 0.0000 | yes | -0.80 (large) | price |
| HV | HADE-NS | 1.258 | 0.139 | 0.0000 | 0.0000 | yes | +1.00 (large) | price |
| HV | NSGA-II | 0.662 | 0.091 | 0.0000 | 0.0000 | yes | +0.67 (large) | price |
| HV | MOPSO | 0.494 | 0.299 | 0.0000 | 0.0000 | yes | +0.68 (large) | price |
| HV | MOEA/D | 1.242 | 0.121 | 0.0000 | 0.0000 | yes | +1.00 (large) | price |

### Algorithm against algorithm, price encoding (Holm over the 6 pairs)

| Metric | Pair | p | p (Holm) | Significant | Cliff's delta | Favours |
|---|---|---|---|---|---|---|
| cost gap (%) | HADE-NS vs NSGA-II | 0.0000 | 0.0000 | yes | -1.00 (large) | HADE-NS |
| cost gap (%) | HADE-NS vs MOPSO | 0.0000 | 0.0000 | yes | -1.00 (large) | HADE-NS |
| cost gap (%) | HADE-NS vs MOEA/D | 0.1154 | 0.1154 | no | -0.24 (small) | HADE-NS |
| cost gap (%) | NSGA-II vs MOPSO | 0.0000 | 0.0000 | yes | -0.95 (large) | NSGA-II |
| cost gap (%) | NSGA-II vs MOEA/D | 0.0000 | 0.0000 | yes | +0.97 (large) | MOEA/D |
| cost gap (%) | MOPSO vs MOEA/D | 0.0000 | 0.0000 | yes | +1.00 (large) | MOEA/D |
| emission gap (%) | HADE-NS vs NSGA-II | 0.0000 | 0.0000 | yes | -1.00 (large) | HADE-NS |
| emission gap (%) | HADE-NS vs MOPSO | 0.0000 | 0.0000 | yes | -1.00 (large) | HADE-NS |
| emission gap (%) | HADE-NS vs MOEA/D | 0.1413 | 0.1413 | no | -0.22 (small) | HADE-NS |
| emission gap (%) | NSGA-II vs MOPSO | 0.0000 | 0.0000 | yes | -0.83 (large) | NSGA-II |
| emission gap (%) | NSGA-II vs MOEA/D | 0.0000 | 0.0000 | yes | +0.98 (large) | MOEA/D |
| emission gap (%) | MOPSO vs MOEA/D | 0.0000 | 0.0000 | yes | +1.00 (large) | MOEA/D |
| curtailment above floor (MWh) | HADE-NS vs NSGA-II | 0.0000 | 0.0000 | yes | -0.96 (large) | HADE-NS |
| curtailment above floor (MWh) | HADE-NS vs MOPSO | 0.0000 | 0.0000 | yes | -1.00 (large) | HADE-NS |
| curtailment above floor (MWh) | HADE-NS vs MOEA/D | 0.0000 | 0.0000 | yes | -1.00 (large) | HADE-NS |
| curtailment above floor (MWh) | NSGA-II vs MOPSO | 0.0655 | 0.0655 | no | +0.28 (small) | MOPSO |
| curtailment above floor (MWh) | NSGA-II vs MOEA/D | 0.0001 | 0.0002 | yes | +0.60 (large) | MOEA/D |
| curtailment above floor (MWh) | MOPSO vs MOEA/D | 0.0254 | 0.0508 | no | +0.34 (medium) | MOEA/D |
| HV | HADE-NS vs NSGA-II | 0.0000 | 0.0000 | yes | +1.00 (large) | HADE-NS |
| HV | HADE-NS vs MOPSO | 0.0000 | 0.0000 | yes | +1.00 (large) | HADE-NS |
| HV | HADE-NS vs MOEA/D | 0.1297 | 0.1297 | no | +0.23 (small) | HADE-NS |
| HV | NSGA-II vs MOPSO | 0.0501 | 0.1002 | no | +0.30 (small) | NSGA-II |
| HV | NSGA-II vs MOEA/D | 0.0000 | 0.0000 | yes | -0.93 (large) | MOEA/D |
| HV | MOPSO vs MOEA/D | 0.0000 | 0.0000 | yes | -0.99 (large) | MOEA/D |

## High (50%)|Robust

Exact optimum: cost 9,594,980.48, emission 86,702.031, curtailment floor 4,067.69.

### Medians over 30 seeds

| Algorithm | Encoding | cost gap (%) | emission gap (%) | curtailment above floor (MWh) | HV | Archive | Evaluations | Time (s) | Feasible runs | Infeasible archive points |
|---|---|---|---|---|---|---|---|---|---|---|
| HADE-NS | price | 0.20 | 0.14 | 0.00 | 1.269 | 13 | 25180 | 36 | 30/30 | 0 |
| HADE-NS | original | 4.89 | 3.54 | 528.60 | 0.143 | 20 | 25180 | 37 | 30/30 | 0 |
| NSGA-II | price | 1.60 | 1.43 | 1841.85 | 0.271 | 11 | 25100 | 38 | 30/30 | 0 |
| NSGA-II | original | 6.77 | 4.03 | 763.97 | 0.066 | 38 | 25100 | 42 | 30/30 | 0 |
| MOPSO | price | 3.87 | 2.80 | 1899.09 | 0.121 | 10 | 25100 | 36 | 30/30 | 0 |
| MOPSO | original | 4.29 | 2.84 | 89.18 | 0.329 | 12 | 25100 | 37 | 30/30 | 0 |
| MOEA/D | price | 0.27 | 0.20 | 0.00 | 1.240 | 12 | 25095 | 269 | 30/30 | 0 |
| MOEA/D | original | 6.56 | 3.80 | 259.07 | 0.105 | 192 | 25095 | 218 | 30/30 | 0 |
| Random search | price | 8.92 | 8.08 | 13991.90 | 0.000 | 1 | 25100 | 27 | 30/30 | 0 |
| Random search | original | 18.44 | 16.22 | 29287.89 | 0.000 | 2 | 25100 | 27 | 30/30 | 0 |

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
| cost gap (%) | HADE-NS | 0.20 | 4.89 | 0.0000 | 0.0000 | yes | -1.00 (large) | price |
| cost gap (%) | NSGA-II | 1.60 | 6.77 | 0.0000 | 0.0000 | yes | -1.00 (large) | price |
| cost gap (%) | MOPSO | 3.87 | 4.29 | 0.0635 | 0.0635 | no | -0.28 (small) | price |
| cost gap (%) | MOEA/D | 0.27 | 6.56 | 0.0000 | 0.0000 | yes | -1.00 (large) | price |
| emission gap (%) | HADE-NS | 0.14 | 3.54 | 0.0000 | 0.0000 | yes | -1.00 (large) | price |
| emission gap (%) | NSGA-II | 1.43 | 4.03 | 0.0000 | 0.0000 | yes | -0.93 (large) | price |
| emission gap (%) | MOPSO | 2.80 | 2.84 | 0.9000 | 0.9000 | no | -0.02 (negligible) | price |
| emission gap (%) | MOEA/D | 0.20 | 3.80 | 0.0000 | 0.0000 | yes | -1.00 (large) | price |
| curtailment above floor (MWh) | HADE-NS | 0.00 | 528.60 | 0.0000 | 0.0000 | yes | -1.00 (large) | price |
| curtailment above floor (MWh) | NSGA-II | 1841.85 | 763.97 | 0.0001 | 0.0001 | yes | +0.58 (large) | original |
| curtailment above floor (MWh) | MOPSO | 1899.09 | 89.18 | 0.0001 | 0.0001 | yes | +0.60 (large) | original |
| curtailment above floor (MWh) | MOEA/D | 0.00 | 259.07 | 0.0000 | 0.0000 | yes | -0.94 (large) | price |
| HV | HADE-NS | 1.269 | 0.143 | 0.0000 | 0.0000 | yes | +1.00 (large) | price |
| HV | NSGA-II | 0.271 | 0.066 | 0.1844 | 0.1844 | no | +0.20 (small) | price |
| HV | MOPSO | 0.121 | 0.329 | 0.0019 | 0.0038 | yes | -0.47 (medium) | original |
| HV | MOEA/D | 1.240 | 0.105 | 0.0000 | 0.0000 | yes | +1.00 (large) | price |

### Algorithm against algorithm, price encoding (Holm over the 6 pairs)

| Metric | Pair | p | p (Holm) | Significant | Cliff's delta | Favours |
|---|---|---|---|---|---|---|
| cost gap (%) | HADE-NS vs NSGA-II | 0.0000 | 0.0000 | yes | -1.00 (large) | HADE-NS |
| cost gap (%) | HADE-NS vs MOPSO | 0.0000 | 0.0000 | yes | -1.00 (large) | HADE-NS |
| cost gap (%) | HADE-NS vs MOEA/D | 0.0303 | 0.0303 | yes | -0.33 (small) | HADE-NS |
| cost gap (%) | NSGA-II vs MOPSO | 0.0000 | 0.0000 | yes | -0.91 (large) | NSGA-II |
| cost gap (%) | NSGA-II vs MOEA/D | 0.0000 | 0.0000 | yes | +1.00 (large) | MOEA/D |
| cost gap (%) | MOPSO vs MOEA/D | 0.0000 | 0.0000 | yes | +1.00 (large) | MOEA/D |
| emission gap (%) | HADE-NS vs NSGA-II | 0.0000 | 0.0000 | yes | -1.00 (large) | HADE-NS |
| emission gap (%) | HADE-NS vs MOPSO | 0.0000 | 0.0000 | yes | -1.00 (large) | HADE-NS |
| emission gap (%) | HADE-NS vs MOEA/D | 0.0133 | 0.0133 | yes | -0.37 (medium) | HADE-NS |
| emission gap (%) | NSGA-II vs MOPSO | 0.0000 | 0.0000 | yes | -0.72 (large) | NSGA-II |
| emission gap (%) | NSGA-II vs MOEA/D | 0.0000 | 0.0000 | yes | +1.00 (large) | MOEA/D |
| emission gap (%) | MOPSO vs MOEA/D | 0.0000 | 0.0000 | yes | +1.00 (large) | MOEA/D |
| curtailment above floor (MWh) | HADE-NS vs NSGA-II | 0.0000 | 0.0000 | yes | -0.98 (large) | HADE-NS |
| curtailment above floor (MWh) | HADE-NS vs MOPSO | 0.0000 | 0.0000 | yes | -1.00 (large) | HADE-NS |
| curtailment above floor (MWh) | HADE-NS vs MOEA/D | 0.0000 | 0.0000 | yes | -0.86 (large) | HADE-NS |
| curtailment above floor (MWh) | NSGA-II vs MOPSO | 0.9646 | 0.9646 | no | +0.01 (negligible) | MOPSO |
| curtailment above floor (MWh) | NSGA-II vs MOEA/D | 0.0000 | 0.0000 | yes | +0.86 (large) | MOEA/D |
| curtailment above floor (MWh) | MOPSO vs MOEA/D | 0.0000 | 0.0000 | yes | +0.90 (large) | MOEA/D |
| HV | HADE-NS vs NSGA-II | 0.0000 | 0.0000 | yes | +1.00 (large) | HADE-NS |
| HV | HADE-NS vs MOPSO | 0.0000 | 0.0000 | yes | +1.00 (large) | HADE-NS |
| HV | HADE-NS vs MOEA/D | 0.0112 | 0.0225 | yes | +0.38 (medium) | HADE-NS |
| HV | NSGA-II vs MOPSO | 0.1849 | 0.1849 | no | +0.20 (small) | NSGA-II |
| HV | NSGA-II vs MOEA/D | 0.0000 | 0.0000 | yes | -1.00 (large) | MOEA/D |
| HV | MOPSO vs MOEA/D | 0.0000 | 0.0000 | yes | -1.00 (large) | MOEA/D |

## Ultra-High (70%)|Robust

Exact optimum: cost 9,084,016.60, emission 81,828.903, curtailment floor 9,587.90.

### Medians over 30 seeds

| Algorithm | Encoding | cost gap (%) | emission gap (%) | curtailment above floor (MWh) | HV | Archive | Evaluations | Time (s) | Feasible runs | Infeasible archive points |
|---|---|---|---|---|---|---|---|---|---|---|
| HADE-NS | price | 0.02 | 0.01 | 0.00 | 1.322 | 10 | 25180 | 37 | 30/30 | 0 |
| HADE-NS | original | 3.37 | 2.58 | 836.17 | 0.143 | 19 | 25180 | 37 | 30/30 | 0 |
| NSGA-II | price | 0.89 | 0.73 | 876.94 | 0.581 | 9 | 25100 | 41 | 30/30 | 0 |
| NSGA-II | original | 5.07 | 3.20 | 1287.80 | 0.034 | 34 | 25100 | 41 | 30/30 | 0 |
| MOPSO | price | 2.67 | 1.93 | 978.16 | 0.282 | 6 | 25100 | 33 | 30/30 | 0 |
| MOPSO | original | 2.35 | 1.73 | 50.19 | 0.513 | 10 | 25100 | 36 | 30/30 | 0 |
| MOEA/D | price | 0.08 | 0.05 | 0.00 | 1.300 | 9 | 25095 | 271 | 30/30 | 0 |
| MOEA/D | original | 4.93 | 2.87 | 352.23 | 0.110 | 182 | 25095 | 211 | 30/30 | 0 |
| Random search | price | 10.00 | 9.61 | 18279.05 | 0.000 | 1 | 25100 | 26 | 30/30 | 0 |
| Random search | original | 24.98 | 23.07 | 44606.43 | 0.000 | 2 | 25100 | 25 | 30/30 | 0 |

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
| cost gap (%) | HADE-NS | 0.02 | 3.37 | 0.0000 | 0.0000 | yes | -1.00 (large) | price |
| cost gap (%) | NSGA-II | 0.89 | 5.07 | 0.0000 | 0.0000 | yes | -1.00 (large) | price |
| cost gap (%) | MOPSO | 2.67 | 2.35 | 0.0575 | 0.0575 | no | +0.29 (small) | original |
| cost gap (%) | MOEA/D | 0.08 | 4.93 | 0.0000 | 0.0000 | yes | -1.00 (large) | price |
| emission gap (%) | HADE-NS | 0.01 | 2.58 | 0.0000 | 0.0000 | yes | -1.00 (large) | price |
| emission gap (%) | NSGA-II | 0.73 | 3.20 | 0.0000 | 0.0000 | yes | -0.87 (large) | price |
| emission gap (%) | MOPSO | 1.93 | 1.73 | 0.2340 | 0.2340 | no | +0.18 (small) | original |
| emission gap (%) | MOEA/D | 0.05 | 2.87 | 0.0000 | 0.0000 | yes | -1.00 (large) | price |
| curtailment above floor (MWh) | HADE-NS | 0.00 | 836.17 | 0.0000 | 0.0000 | yes | -1.00 (large) | price |
| curtailment above floor (MWh) | NSGA-II | 876.94 | 1287.80 | 0.0338 | 0.0676 | no | -0.32 (small) | price |
| curtailment above floor (MWh) | MOPSO | 978.16 | 50.19 | 0.3766 | 0.3766 | no | +0.13 (negligible) | original |
| curtailment above floor (MWh) | MOEA/D | 0.00 | 352.23 | 0.0000 | 0.0000 | yes | -0.93 (large) | price |
| HV | HADE-NS | 1.322 | 0.143 | 0.0000 | 0.0000 | yes | +1.00 (large) | price |
| HV | NSGA-II | 0.581 | 0.034 | 0.0000 | 0.0000 | yes | +0.67 (large) | price |
| HV | MOPSO | 0.282 | 0.513 | 0.0533 | 0.0533 | no | -0.29 (small) | original |
| HV | MOEA/D | 1.300 | 0.110 | 0.0000 | 0.0000 | yes | +0.93 (large) | price |

### Algorithm against algorithm, price encoding (Holm over the 6 pairs)

| Metric | Pair | p | p (Holm) | Significant | Cliff's delta | Favours |
|---|---|---|---|---|---|---|
| cost gap (%) | HADE-NS vs NSGA-II | 0.0000 | 0.0000 | yes | -1.00 (large) | HADE-NS |
| cost gap (%) | HADE-NS vs MOPSO | 0.0000 | 0.0000 | yes | -1.00 (large) | HADE-NS |
| cost gap (%) | HADE-NS vs MOEA/D | 0.0000 | 0.0000 | yes | -0.62 (large) | HADE-NS |
| cost gap (%) | NSGA-II vs MOPSO | 0.0000 | 0.0000 | yes | -0.89 (large) | NSGA-II |
| cost gap (%) | NSGA-II vs MOEA/D | 0.0000 | 0.0000 | yes | +0.94 (large) | MOEA/D |
| cost gap (%) | MOPSO vs MOEA/D | 0.0000 | 0.0000 | yes | +1.00 (large) | MOEA/D |
| emission gap (%) | HADE-NS vs NSGA-II | 0.0000 | 0.0000 | yes | -1.00 (large) | HADE-NS |
| emission gap (%) | HADE-NS vs MOPSO | 0.0000 | 0.0000 | yes | -1.00 (large) | HADE-NS |
| emission gap (%) | HADE-NS vs MOEA/D | 0.0001 | 0.0001 | yes | -0.60 (large) | HADE-NS |
| emission gap (%) | NSGA-II vs MOPSO | 0.0000 | 0.0000 | yes | -0.80 (large) | NSGA-II |
| emission gap (%) | NSGA-II vs MOEA/D | 0.0000 | 0.0000 | yes | +0.94 (large) | MOEA/D |
| emission gap (%) | MOPSO vs MOEA/D | 0.0000 | 0.0000 | yes | +0.98 (large) | MOEA/D |
| curtailment above floor (MWh) | HADE-NS vs NSGA-II | 0.0000 | 0.0000 | yes | -0.94 (large) | HADE-NS |
| curtailment above floor (MWh) | HADE-NS vs MOPSO | 0.0000 | 0.0000 | yes | -0.94 (large) | HADE-NS |
| curtailment above floor (MWh) | HADE-NS vs MOEA/D | 0.0000 | 0.0000 | yes | -0.63 (large) | HADE-NS |
| curtailment above floor (MWh) | NSGA-II vs MOPSO | 1.0000 | 1.0000 | no | +0.00 (negligible) | MOPSO |
| curtailment above floor (MWh) | NSGA-II vs MOEA/D | 0.0000 | 0.0000 | yes | +0.70 (large) | MOEA/D |
| curtailment above floor (MWh) | MOPSO vs MOEA/D | 0.0000 | 0.0001 | yes | +0.58 (large) | MOEA/D |
| HV | HADE-NS vs NSGA-II | 0.0000 | 0.0000 | yes | +1.00 (large) | HADE-NS |
| HV | HADE-NS vs MOPSO | 0.0000 | 0.0000 | yes | +1.00 (large) | HADE-NS |
| HV | HADE-NS vs MOEA/D | 0.0000 | 0.0001 | yes | +0.63 (large) | HADE-NS |
| HV | NSGA-II vs MOPSO | 0.0159 | 0.0159 | yes | +0.36 (medium) | NSGA-II |
| HV | NSGA-II vs MOEA/D | 0.0000 | 0.0000 | yes | -0.93 (large) | MOEA/D |
| HV | MOPSO vs MOEA/D | 0.0000 | 0.0000 | yes | -0.94 (large) | MOEA/D |

