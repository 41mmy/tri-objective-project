# Price encoding in Robust mode: IEEE 30-bus, 10 seeds

Same seeds (runs 0-9) and budget as the saved v2 Robust runs of the main study (original encoding).
Emission scale s = 9539.54 $/t, from the coefficients only.
HV: frame of the main study (reference point 1.1). IGD+: exact front of results/igd_plus_30.json.
Tests: two-sided Mann-Whitney U, n = 10 per sample, Holm correction within each table block; Cliff's delta.

## Low (30%)|Robust

Exact optimum: cost 12,344.83, emission 2.937, curtailment floor 0.00.

### Medians over 10 seeds

| Algorithm | Encoding | cost gap (%) | emission gap (%) | curtailment above floor (MWh) | HV | IGD+ | Archive | Evaluations | Time (s) | Feasible runs | Infeasible archive points |
|---|---|---|---|---|---|---|---|---|---|---|---|
| HADE-NS | price | 1.62 | 2.50 | 0.00 | 0.875 | 0.037 | 160 | 16132 | 16 | 10/10 | 0 |
| HADE-NS | original | 9.01 | 5.67 | 12.72 | 0.643 | 0.215 | 51 | 16132 | 18 | 10/10 | 0 |
| NSGA-II | price | 5.17 | 5.00 | 45.87 | 0.484 | 0.163 | 160 | 16080 | 15 | 10/10 | 0 |
| NSGA-II | original | 10.11 | 9.39 | 5.97 | 0.599 | 0.243 | 92 | 16080 | 19 | 10/10 | 0 |
| MOPSO | price | 2.41 | 4.09 | 0.00 | 0.796 | 0.059 | 160 | 16080 | 13 | 10/10 | 0 |
| MOPSO | original | 8.50 | 2.26 | 1.72 | 0.745 | 0.207 | 71 | 16080 | 19 | 10/10 | 0 |
| MOEA/D | price | 3.12 | 6.74 | 0.00 | 0.806 | 0.064 | 160 | 16068 | 257 | 10/10 | 0 |
| MOEA/D | original | 8.84 | 6.27 | 5.00 | 0.705 | 0.199 | 160 | 16068 | 163 | 10/10 | 0 |
| Random search | price | 8.31 | 8.78 | 103.38 | 0.181 | 0.304 | 20 | 16080 | 5 | 10/10 | 0 |
| Random search | original | 15.07 | 21.10 | 319.73 | 0.000 | 0.665 | 10 | 16080 | 4 | 10/10 | 0 |

### Ranking of the four algorithms (best first, by median)

| Metric | Price encoding | Original encoding |
|---|---|---|
| cost gap (%) | HADE-NS > MOPSO > MOEA/D > NSGA-II | MOPSO > MOEA/D > HADE-NS > NSGA-II |
| emission gap (%) | HADE-NS > MOPSO > NSGA-II > MOEA/D | MOPSO > HADE-NS > MOEA/D > NSGA-II |
| curtailment above floor (MWh) | HADE-NS > MOEA/D > MOPSO > NSGA-II | MOPSO > MOEA/D > NSGA-II > HADE-NS |
| HV | HADE-NS > MOEA/D > MOPSO > NSGA-II | MOPSO > MOEA/D > HADE-NS > NSGA-II |
| IGD+ | HADE-NS > MOPSO > MOEA/D > NSGA-II | MOEA/D > MOPSO > HADE-NS > NSGA-II |

### Price against original encoding, same algorithm and seeds (Holm over the 4 algorithms)

| Metric | Algorithm | Median price | Median original | p | p (Holm) | Significant | Cliff's delta | Better |
|---|---|---|---|---|---|---|---|---|
| cost gap (%) | HADE-NS | 1.62 | 9.01 | 0.0002 | 0.0007 | yes | -1.00 (large) | price |
| cost gap (%) | NSGA-II | 5.17 | 10.11 | 0.0002 | 0.0007 | yes | -1.00 (large) | price |
| cost gap (%) | MOPSO | 2.41 | 8.50 | 0.0002 | 0.0007 | yes | -1.00 (large) | price |
| cost gap (%) | MOEA/D | 3.12 | 8.84 | 0.0002 | 0.0007 | yes | -1.00 (large) | price |
| emission gap (%) | HADE-NS | 2.50 | 5.67 | 0.0002 | 0.0007 | yes | -1.00 (large) | price |
| emission gap (%) | NSGA-II | 5.00 | 9.39 | 0.0002 | 0.0007 | yes | -1.00 (large) | price |
| emission gap (%) | MOPSO | 4.09 | 2.26 | 0.0002 | 0.0007 | yes | +1.00 (large) | original |
| emission gap (%) | MOEA/D | 6.74 | 6.27 | 0.2730 | 0.2730 | no | +0.30 (small) | original |
| curtailment above floor (MWh) | HADE-NS | 0.00 | 12.72 | 0.0002 | 0.0007 | yes | -1.00 (large) | price |
| curtailment above floor (MWh) | NSGA-II | 45.87 | 5.97 | 0.0028 | 0.0085 | yes | +0.80 (large) | original |
| curtailment above floor (MWh) | MOPSO | 0.00 | 1.72 | 0.4725 | 0.4725 | no | -0.20 (small) | price |
| curtailment above floor (MWh) | MOEA/D | 0.00 | 5.00 | 0.1402 | 0.2803 | no | -0.40 (medium) | price |
| HV | HADE-NS | 0.875 | 0.643 | 0.0002 | 0.0007 | yes | +1.00 (large) | price |
| HV | NSGA-II | 0.484 | 0.599 | 0.1405 | 0.2809 | no | -0.40 (medium) | original |
| HV | MOPSO | 0.796 | 0.745 | 0.4274 | 0.4274 | no | +0.22 (small) | price |
| HV | MOEA/D | 0.806 | 0.705 | 0.0640 | 0.1921 | no | +0.50 (large) | price |
| IGD+ | HADE-NS | 0.037 | 0.215 | 0.0002 | 0.0007 | yes | -1.00 (large) | price |
| IGD+ | NSGA-II | 0.163 | 0.243 | 0.0211 | 0.0211 | yes | -0.62 (large) | price |
| IGD+ | MOPSO | 0.059 | 0.207 | 0.0002 | 0.0007 | yes | -1.00 (large) | price |
| IGD+ | MOEA/D | 0.064 | 0.199 | 0.0002 | 0.0007 | yes | -1.00 (large) | price |

### Algorithm against algorithm, price encoding (Holm over the 6 pairs)

| Metric | Pair | p | p (Holm) | Significant | Cliff's delta | Favours |
|---|---|---|---|---|---|---|
| cost gap (%) | HADE-NS vs NSGA-II | 0.0002 | 0.0011 | yes | -1.00 (large) | HADE-NS |
| cost gap (%) | HADE-NS vs MOPSO | 0.0004 | 0.0013 | yes | -0.94 (large) | HADE-NS |
| cost gap (%) | HADE-NS vs MOEA/D | 0.0002 | 0.0011 | yes | -1.00 (large) | HADE-NS |
| cost gap (%) | NSGA-II vs MOPSO | 0.0002 | 0.0011 | yes | +0.98 (large) | MOPSO |
| cost gap (%) | NSGA-II vs MOEA/D | 0.0008 | 0.0015 | yes | +0.90 (large) | MOEA/D |
| cost gap (%) | MOPSO vs MOEA/D | 0.2413 | 0.2413 | no | -0.32 (small) | MOPSO |
| emission gap (%) | HADE-NS vs NSGA-II | 0.0002 | 0.0011 | yes | -1.00 (large) | HADE-NS |
| emission gap (%) | HADE-NS vs MOPSO | 0.0002 | 0.0011 | yes | -1.00 (large) | HADE-NS |
| emission gap (%) | HADE-NS vs MOEA/D | 0.0002 | 0.0011 | yes | -1.00 (large) | HADE-NS |
| emission gap (%) | NSGA-II vs MOPSO | 0.1212 | 0.1212 | no | +0.42 (medium) | MOPSO |
| emission gap (%) | NSGA-II vs MOEA/D | 0.0017 | 0.0034 | yes | -0.84 (large) | NSGA-II |
| emission gap (%) | MOPSO vs MOEA/D | 0.0002 | 0.0011 | yes | -1.00 (large) | MOPSO |
| curtailment above floor (MWh) | HADE-NS vs NSGA-II | 0.0002 | 0.0011 | yes | -1.00 (large) | HADE-NS |
| curtailment above floor (MWh) | HADE-NS vs MOPSO | 0.0024 | 0.0085 | yes | -0.81 (large) | HADE-NS |
| curtailment above floor (MWh) | HADE-NS vs MOEA/D | 0.0021 | 0.0085 | yes | -0.82 (large) | HADE-NS |
| curtailment above floor (MWh) | NSGA-II vs MOPSO | 0.0036 | 0.0085 | yes | +0.78 (large) | MOPSO |
| curtailment above floor (MWh) | NSGA-II vs MOEA/D | 0.0017 | 0.0085 | yes | +0.84 (large) | MOEA/D |
| curtailment above floor (MWh) | MOPSO vs MOEA/D | 0.8199 | 0.8199 | no | +0.07 (negligible) | MOEA/D |
| HV | HADE-NS vs NSGA-II | 0.0002 | 0.0011 | yes | +1.00 (large) | HADE-NS |
| HV | HADE-NS vs MOPSO | 0.0002 | 0.0011 | yes | +1.00 (large) | HADE-NS |
| HV | HADE-NS vs MOEA/D | 0.0002 | 0.0011 | yes | +1.00 (large) | HADE-NS |
| HV | NSGA-II vs MOPSO | 0.0058 | 0.0116 | yes | -0.74 (large) | MOPSO |
| HV | NSGA-II vs MOEA/D | 0.0036 | 0.0108 | yes | -0.78 (large) | MOEA/D |
| HV | MOPSO vs MOEA/D | 0.6232 | 0.6232 | no | -0.14 (negligible) | MOEA/D |
| IGD+ | HADE-NS vs NSGA-II | 0.0002 | 0.0011 | yes | -1.00 (large) | HADE-NS |
| IGD+ | HADE-NS vs MOPSO | 0.0002 | 0.0011 | yes | -1.00 (large) | HADE-NS |
| IGD+ | HADE-NS vs MOEA/D | 0.0002 | 0.0011 | yes | -1.00 (large) | HADE-NS |
| IGD+ | NSGA-II vs MOPSO | 0.0006 | 0.0017 | yes | +0.92 (large) | MOPSO |
| IGD+ | NSGA-II vs MOEA/D | 0.0010 | 0.0020 | yes | +0.88 (large) | MOEA/D |
| IGD+ | MOPSO vs MOEA/D | 0.8501 | 0.8501 | no | +0.06 (negligible) | MOEA/D |

## High (50%)|Robust

Exact optimum: cost 11,023.40, emission 2.814, curtailment floor 5.29.

### Medians over 10 seeds

| Algorithm | Encoding | cost gap (%) | emission gap (%) | curtailment above floor (MWh) | HV | IGD+ | Archive | Evaluations | Time (s) | Feasible runs | Infeasible archive points |
|---|---|---|---|---|---|---|---|---|---|---|---|
| HADE-NS | price | 1.78 | 2.62 | -0.00 | 0.830 | 0.040 | 160 | 16132 | 14 | 10/10 | 0 |
| HADE-NS | original | 8.50 | 5.20 | 14.69 | 0.606 | 0.208 | 54 | 16132 | 11 | 10/10 | 0 |
| NSGA-II | price | 6.70 | 5.97 | 104.48 | 0.274 | 0.226 | 160 | 16080 | 15 | 10/10 | 0 |
| NSGA-II | original | 9.19 | 7.83 | 9.92 | 0.566 | 0.228 | 82 | 16080 | 19 | 10/10 | 0 |
| MOPSO | price | 2.32 | 4.68 | -0.00 | 0.717 | 0.059 | 160 | 16080 | 12 | 10/10 | 0 |
| MOPSO | original | 8.44 | 2.30 | 2.66 | 0.738 | 0.200 | 80 | 16080 | 14 | 10/10 | 0 |
| MOEA/D | price | 3.14 | 7.72 | -0.00 | 0.682 | 0.076 | 160 | 16068 | 217 | 10/10 | 0 |
| MOEA/D | original | 8.18 | 4.69 | 7.27 | 0.692 | 0.191 | 160 | 16068 | 171 | 10/10 | 0 |
| Random search | price | 11.13 | 10.67 | 189.69 | 0.010 | 0.393 | 11 | 16080 | 6 | 10/10 | 0 |
| Random search | original | 24.13 | 23.10 | 602.64 | 0.000 | 1.015 | 4 | 16080 | 4 | 10/10 | 0 |

### Ranking of the four algorithms (best first, by median)

| Metric | Price encoding | Original encoding |
|---|---|---|
| cost gap (%) | HADE-NS > MOPSO > MOEA/D > NSGA-II | MOEA/D > MOPSO > HADE-NS > NSGA-II |
| emission gap (%) | HADE-NS > MOPSO > NSGA-II > MOEA/D | MOPSO > MOEA/D > HADE-NS > NSGA-II |
| curtailment above floor (MWh) | HADE-NS > MOPSO > MOEA/D > NSGA-II | MOPSO > MOEA/D > NSGA-II > HADE-NS |
| HV | HADE-NS > MOPSO > MOEA/D > NSGA-II | MOPSO > MOEA/D > HADE-NS > NSGA-II |
| IGD+ | HADE-NS > MOPSO > MOEA/D > NSGA-II | MOEA/D > MOPSO > HADE-NS > NSGA-II |

### Price against original encoding, same algorithm and seeds (Holm over the 4 algorithms)

| Metric | Algorithm | Median price | Median original | p | p (Holm) | Significant | Cliff's delta | Better |
|---|---|---|---|---|---|---|---|---|
| cost gap (%) | HADE-NS | 1.78 | 8.50 | 0.0002 | 0.0007 | yes | -1.00 (large) | price |
| cost gap (%) | NSGA-II | 6.70 | 9.19 | 0.0211 | 0.0211 | yes | -0.62 (large) | price |
| cost gap (%) | MOPSO | 2.32 | 8.44 | 0.0002 | 0.0007 | yes | -1.00 (large) | price |
| cost gap (%) | MOEA/D | 3.14 | 8.18 | 0.0002 | 0.0007 | yes | -1.00 (large) | price |
| emission gap (%) | HADE-NS | 2.62 | 5.20 | 0.0003 | 0.0007 | yes | -0.96 (large) | price |
| emission gap (%) | NSGA-II | 5.97 | 7.83 | 0.0022 | 0.0022 | yes | -0.82 (large) | price |
| emission gap (%) | MOPSO | 4.68 | 2.30 | 0.0002 | 0.0007 | yes | +0.98 (large) | original |
| emission gap (%) | MOEA/D | 7.72 | 4.69 | 0.0002 | 0.0007 | yes | +1.00 (large) | original |
| curtailment above floor (MWh) | HADE-NS | -0.00 | 14.69 | 0.0001 | 0.0006 | yes | -1.00 (large) | price |
| curtailment above floor (MWh) | NSGA-II | 104.48 | 9.92 | 0.0257 | 0.0257 | yes | +0.60 (large) | original |
| curtailment above floor (MWh) | MOPSO | -0.00 | 2.66 | 0.0027 | 0.0080 | yes | -0.80 (large) | price |
| curtailment above floor (MWh) | MOEA/D | -0.00 | 7.27 | 0.0027 | 0.0080 | yes | -0.80 (large) | price |
| HV | HADE-NS | 0.830 | 0.606 | 0.0002 | 0.0007 | yes | +1.00 (large) | price |
| HV | NSGA-II | 0.274 | 0.566 | 0.0257 | 0.0772 | no | -0.60 (large) | original |
| HV | MOPSO | 0.717 | 0.738 | 0.0376 | 0.0772 | no | -0.56 (large) | original |
| HV | MOEA/D | 0.682 | 0.692 | 0.4274 | 0.4274 | no | -0.22 (small) | original |
| IGD+ | HADE-NS | 0.040 | 0.208 | 0.0002 | 0.0007 | yes | -1.00 (large) | price |
| IGD+ | NSGA-II | 0.226 | 0.228 | 0.9698 | 0.9698 | no | +0.02 (negligible) | original |
| IGD+ | MOPSO | 0.059 | 0.200 | 0.0002 | 0.0007 | yes | -1.00 (large) | price |
| IGD+ | MOEA/D | 0.076 | 0.191 | 0.0002 | 0.0007 | yes | -1.00 (large) | price |

### Algorithm against algorithm, price encoding (Holm over the 6 pairs)

| Metric | Pair | p | p (Holm) | Significant | Cliff's delta | Favours |
|---|---|---|---|---|---|---|
| cost gap (%) | HADE-NS vs NSGA-II | 0.0002 | 0.0011 | yes | -1.00 (large) | HADE-NS |
| cost gap (%) | HADE-NS vs MOPSO | 0.0046 | 0.0092 | yes | -0.76 (large) | HADE-NS |
| cost gap (%) | HADE-NS vs MOEA/D | 0.0002 | 0.0011 | yes | -1.00 (large) | HADE-NS |
| cost gap (%) | NSGA-II vs MOPSO | 0.0002 | 0.0011 | yes | +1.00 (large) | MOPSO |
| cost gap (%) | NSGA-II vs MOEA/D | 0.0013 | 0.0039 | yes | +0.86 (large) | MOEA/D |
| cost gap (%) | MOPSO vs MOEA/D | 0.0113 | 0.0113 | yes | -0.68 (large) | MOPSO |
| emission gap (%) | HADE-NS vs NSGA-II | 0.0006 | 0.0017 | yes | -0.92 (large) | HADE-NS |
| emission gap (%) | HADE-NS vs MOPSO | 0.0003 | 0.0013 | yes | -0.96 (large) | HADE-NS |
| emission gap (%) | HADE-NS vs MOEA/D | 0.0002 | 0.0011 | yes | -1.00 (large) | HADE-NS |
| emission gap (%) | NSGA-II vs MOPSO | 0.3075 | 0.3075 | no | +0.28 (small) | MOPSO |
| emission gap (%) | NSGA-II vs MOEA/D | 0.0010 | 0.0020 | yes | -0.88 (large) | NSGA-II |
| emission gap (%) | MOPSO vs MOEA/D | 0.0002 | 0.0011 | yes | -1.00 (large) | MOPSO |
| curtailment above floor (MWh) | HADE-NS vs NSGA-II | 0.0025 | 0.0150 | yes | -0.79 (large) | HADE-NS |
| curtailment above floor (MWh) | HADE-NS vs MOPSO | 0.3940 | 0.7879 | no | -0.22 (small) | HADE-NS |
| curtailment above floor (MWh) | HADE-NS vs MOEA/D | 0.0667 | 0.2000 | no | -0.46 (medium) | HADE-NS |
| curtailment above floor (MWh) | NSGA-II vs MOPSO | 0.0059 | 0.0295 | yes | +0.73 (large) | MOPSO |
| curtailment above floor (MWh) | NSGA-II vs MOEA/D | 0.0085 | 0.0339 | yes | +0.70 (large) | MOEA/D |
| curtailment above floor (MWh) | MOPSO vs MOEA/D | 0.4550 | 0.7879 | no | -0.20 (small) | MOPSO |
| HV | HADE-NS vs NSGA-II | 0.0002 | 0.0011 | yes | +1.00 (large) | HADE-NS |
| HV | HADE-NS vs MOPSO | 0.0002 | 0.0011 | yes | +1.00 (large) | HADE-NS |
| HV | HADE-NS vs MOEA/D | 0.0002 | 0.0011 | yes | +1.00 (large) | HADE-NS |
| HV | NSGA-II vs MOPSO | 0.0006 | 0.0017 | yes | -0.92 (large) | MOPSO |
| HV | NSGA-II vs MOEA/D | 0.0046 | 0.0092 | yes | -0.76 (large) | MOEA/D |
| HV | MOPSO vs MOEA/D | 0.1405 | 0.1405 | no | +0.40 (medium) | MOPSO |
| IGD+ | HADE-NS vs NSGA-II | 0.0002 | 0.0011 | yes | -1.00 (large) | HADE-NS |
| IGD+ | HADE-NS vs MOPSO | 0.0002 | 0.0011 | yes | -1.00 (large) | HADE-NS |
| IGD+ | HADE-NS vs MOEA/D | 0.0002 | 0.0011 | yes | -1.00 (large) | HADE-NS |
| IGD+ | NSGA-II vs MOPSO | 0.0003 | 0.0011 | yes | +0.96 (large) | MOPSO |
| IGD+ | NSGA-II vs MOEA/D | 0.0017 | 0.0034 | yes | +0.84 (large) | MOEA/D |
| IGD+ | MOPSO vs MOEA/D | 0.1212 | 0.1212 | no | -0.42 (medium) | MOPSO |

## Ultra-High (70%)|Robust

Exact optimum: cost 9,883.07, emission 2.717, curtailment floor 64.56.

### Medians over 10 seeds

| Algorithm | Encoding | cost gap (%) | emission gap (%) | curtailment above floor (MWh) | HV | IGD+ | Archive | Evaluations | Time (s) | Feasible runs | Infeasible archive points |
|---|---|---|---|---|---|---|---|---|---|---|---|
| HADE-NS | price | 1.83 | 3.11 | -0.00 | 0.764 | 0.047 | 160 | 16132 | 14 | 10/10 | 0 |
| HADE-NS | original | 7.27 | 4.71 | 15.97 | 0.603 | 0.197 | 51 | 16132 | 17 | 10/10 | 0 |
| NSGA-II | price | 6.97 | 7.08 | 101.16 | 0.187 | 0.247 | 160 | 16080 | 14 | 10/10 | 0 |
| NSGA-II | original | 8.20 | 6.13 | 14.60 | 0.528 | 0.234 | 56 | 16080 | 16 | 10/10 | 0 |
| MOPSO | price | 3.37 | 5.05 | 20.85 | 0.550 | 0.103 | 160 | 16080 | 12 | 10/10 | 0 |
| MOPSO | original | 7.77 | 2.03 | 0.03 | 0.750 | 0.204 | 74 | 16080 | 15 | 10/10 | 0 |
| MOEA/D | price | 3.58 | 6.91 | 41.48 | 0.445 | 0.123 | 160 | 16068 | 196 | 10/10 | 0 |
| MOEA/D | original | 7.84 | 4.75 | 4.99 | 0.651 | 0.209 | 160 | 16068 | 162 | 10/10 | 0 |
| Random search | price | 13.28 | 12.82 | 253.19 | 0.000 | 0.521 | 6 | 16080 | 5 | 10/10 | 0 |
| Random search | original | 35.43 | 26.52 | 920.97 | 0.000 | 1.656 | 4 | 16080 | 3 | 10/10 | 0 |

### Ranking of the four algorithms (best first, by median)

| Metric | Price encoding | Original encoding |
|---|---|---|
| cost gap (%) | HADE-NS > MOPSO > MOEA/D > NSGA-II | HADE-NS > MOPSO > MOEA/D > NSGA-II |
| emission gap (%) | HADE-NS > MOPSO > MOEA/D > NSGA-II | MOPSO > HADE-NS > MOEA/D > NSGA-II |
| curtailment above floor (MWh) | HADE-NS > MOPSO > MOEA/D > NSGA-II | MOPSO > MOEA/D > NSGA-II > HADE-NS |
| HV | HADE-NS > MOPSO > MOEA/D > NSGA-II | MOPSO > MOEA/D > HADE-NS > NSGA-II |
| IGD+ | HADE-NS > MOPSO > MOEA/D > NSGA-II | HADE-NS > MOPSO > MOEA/D > NSGA-II |

### Price against original encoding, same algorithm and seeds (Holm over the 4 algorithms)

| Metric | Algorithm | Median price | Median original | p | p (Holm) | Significant | Cliff's delta | Better |
|---|---|---|---|---|---|---|---|---|
| cost gap (%) | HADE-NS | 1.83 | 7.27 | 0.0002 | 0.0007 | yes | -1.00 (large) | price |
| cost gap (%) | NSGA-II | 6.97 | 8.20 | 0.1620 | 0.1620 | no | -0.38 (medium) | price |
| cost gap (%) | MOPSO | 3.37 | 7.77 | 0.0002 | 0.0007 | yes | -1.00 (large) | price |
| cost gap (%) | MOEA/D | 3.58 | 7.84 | 0.0002 | 0.0007 | yes | -1.00 (large) | price |
| emission gap (%) | HADE-NS | 3.11 | 4.71 | 0.0028 | 0.0057 | yes | -0.80 (large) | price |
| emission gap (%) | NSGA-II | 7.08 | 6.13 | 0.0452 | 0.0452 | yes | +0.54 (large) | original |
| emission gap (%) | MOPSO | 5.05 | 2.03 | 0.0002 | 0.0010 | yes | +0.98 (large) | original |
| emission gap (%) | MOEA/D | 6.91 | 4.75 | 0.0002 | 0.0010 | yes | +0.98 (large) | original |
| curtailment above floor (MWh) | HADE-NS | -0.00 | 15.97 | 0.0001 | 0.0003 | yes | -1.00 (large) | price |
| curtailment above floor (MWh) | NSGA-II | 101.16 | 14.60 | 0.0257 | 0.0772 | no | +0.60 (large) | original |
| curtailment above floor (MWh) | MOPSO | 20.85 | 0.03 | 1.0000 | 1.0000 | no | +0.00 (negligible) | tie |
| curtailment above floor (MWh) | MOEA/D | 41.48 | 4.99 | 0.4710 | 0.9420 | no | +0.20 (small) | original |
| HV | HADE-NS | 0.764 | 0.603 | 0.0002 | 0.0007 | yes | +1.00 (large) | price |
| HV | NSGA-II | 0.187 | 0.528 | 0.0113 | 0.0226 | yes | -0.68 (large) | original |
| HV | MOPSO | 0.550 | 0.750 | 0.0003 | 0.0010 | yes | -0.96 (large) | original |
| HV | MOEA/D | 0.445 | 0.651 | 0.0257 | 0.0257 | yes | -0.60 (large) | original |
| IGD+ | HADE-NS | 0.047 | 0.197 | 0.0002 | 0.0007 | yes | -1.00 (large) | price |
| IGD+ | NSGA-II | 0.247 | 0.234 | 0.8501 | 0.8501 | no | +0.06 (negligible) | original |
| IGD+ | MOPSO | 0.103 | 0.204 | 0.0022 | 0.0044 | yes | -0.82 (large) | price |
| IGD+ | MOEA/D | 0.123 | 0.209 | 0.0002 | 0.0007 | yes | -1.00 (large) | price |

### Algorithm against algorithm, price encoding (Holm over the 6 pairs)

| Metric | Pair | p | p (Holm) | Significant | Cliff's delta | Favours |
|---|---|---|---|---|---|---|
| cost gap (%) | HADE-NS vs NSGA-II | 0.0002 | 0.0011 | yes | -1.00 (large) | HADE-NS |
| cost gap (%) | HADE-NS vs MOPSO | 0.0006 | 0.0023 | yes | -0.92 (large) | HADE-NS |
| cost gap (%) | HADE-NS vs MOEA/D | 0.0002 | 0.0011 | yes | -1.00 (large) | HADE-NS |
| cost gap (%) | NSGA-II vs MOPSO | 0.0046 | 0.0092 | yes | +0.76 (large) | MOPSO |
| cost gap (%) | NSGA-II vs MOEA/D | 0.0028 | 0.0085 | yes | +0.80 (large) | MOEA/D |
| cost gap (%) | MOPSO vs MOEA/D | 0.7337 | 0.7337 | no | -0.10 (negligible) | MOPSO |
| emission gap (%) | HADE-NS vs NSGA-II | 0.0003 | 0.0016 | yes | -0.96 (large) | HADE-NS |
| emission gap (%) | HADE-NS vs MOPSO | 0.0046 | 0.0092 | yes | -0.76 (large) | HADE-NS |
| emission gap (%) | HADE-NS vs MOEA/D | 0.0002 | 0.0011 | yes | -1.00 (large) | HADE-NS |
| emission gap (%) | NSGA-II vs MOPSO | 0.0022 | 0.0066 | yes | +0.82 (large) | MOPSO |
| emission gap (%) | NSGA-II vs MOEA/D | 0.6776 | 0.6776 | no | +0.12 (negligible) | MOEA/D |
| emission gap (%) | MOPSO vs MOEA/D | 0.0003 | 0.0016 | yes | -0.96 (large) | MOPSO |
| curtailment above floor (MWh) | HADE-NS vs NSGA-II | 0.0020 | 0.0119 | yes | -0.79 (large) | HADE-NS |
| curtailment above floor (MWh) | HADE-NS vs MOPSO | 0.0084 | 0.0419 | yes | -0.66 (large) | HADE-NS |
| curtailment above floor (MWh) | HADE-NS vs MOEA/D | 0.0147 | 0.0589 | no | -0.56 (large) | HADE-NS |
| curtailment above floor (MWh) | NSGA-II vs MOPSO | 0.0745 | 0.1489 | no | +0.48 (large) | MOPSO |
| curtailment above floor (MWh) | NSGA-II vs MOEA/D | 0.0369 | 0.1108 | no | +0.56 (large) | MOEA/D |
| curtailment above floor (MWh) | MOPSO vs MOEA/D | 0.8189 | 0.8189 | no | +0.07 (negligible) | MOEA/D |
| HV | HADE-NS vs NSGA-II | 0.0002 | 0.0011 | yes | +1.00 (large) | HADE-NS |
| HV | HADE-NS vs MOPSO | 0.0002 | 0.0011 | yes | +0.98 (large) | HADE-NS |
| HV | HADE-NS vs MOEA/D | 0.0002 | 0.0011 | yes | +1.00 (large) | HADE-NS |
| HV | NSGA-II vs MOPSO | 0.0140 | 0.0280 | yes | -0.66 (large) | MOPSO |
| HV | NSGA-II vs MOEA/D | 0.0091 | 0.0272 | yes | -0.70 (large) | MOEA/D |
| HV | MOPSO vs MOEA/D | 0.6776 | 0.6776 | no | +0.12 (negligible) | MOPSO |
| IGD+ | HADE-NS vs NSGA-II | 0.0002 | 0.0011 | yes | -1.00 (large) | HADE-NS |
| IGD+ | HADE-NS vs MOPSO | 0.0002 | 0.0011 | yes | -1.00 (large) | HADE-NS |
| IGD+ | HADE-NS vs MOEA/D | 0.0002 | 0.0011 | yes | -1.00 (large) | HADE-NS |
| IGD+ | NSGA-II vs MOPSO | 0.0091 | 0.0219 | yes | +0.70 (large) | MOPSO |
| IGD+ | NSGA-II vs MOEA/D | 0.0073 | 0.0219 | yes | +0.72 (large) | MOEA/D |
| IGD+ | MOPSO vs MOEA/D | 0.9698 | 0.9698 | no | -0.02 (negligible) | MOPSO |

