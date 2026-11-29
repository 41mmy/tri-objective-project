# Price encoding plus battery storage: IEEE 30-bus, 70% RE, deterministic, 10 seeds

Battery: 28.34 MW, 113.4 MWh (10% of peak demand, 4 h), 90% round trip, state of charge from 50% back to at least 50%, thermal-only reserve (as in the storage pilot). Emission scale s = 9539.5 $/t (coefficients only). Price + battery: 49 variables (24 prices, one weight, 24 storage powers).

Same seeds (runs 0-9) and budget in all four configurations. Gaps are measured against the optimum of the same configuration: without the battery cost 9,664.06, emission 2.7013, floor 64.56; with the battery cost 9,499.34, emission 2.6792, floor 0. HV uses one frame for all four configurations.

Checks before the runs: the convex default path, the price encoding without storage and the storage without price encoding each reproduce a saved run bit-for-bit. The exact optimum with the battery is representable in the 49 variables: a construction (prices matched to the optimum's hourly thermal totals, storage powers of the optimum) reaches cost 9,499.34 (exact 9,499.34), emission 2.6833 (exact 2.6792) and curtailment 0.0000 MWh.

Infeasible archive points or runs without a feasible point: 0.

## Medians over 10 seeds

| Algorithm | Configuration | cost gap (%) | lowest cost ($) | emission gap (%) | curtailment above floor (MWh) | lowest curtailment (MWh) | HV (common frame) |
|---|---|---|---|---|---|---|---|
| HADE-NS | original | 7.05 | 10,345 | 4.48 | 15.76 | 80.32 | 0.710 |
| HADE-NS | original + battery | 10.30 | 10,478 | 6.48 | 56.74 | 56.74 | 0.683 |
| HADE-NS | price | 1.68 | 9,826 | 3.25 | 0.00 | 64.56 | 0.839 |
| HADE-NS | price + battery | 2.41 | 9,728 | 3.03 | 0.00 | 0.00 | 1.026 |
| NSGA-II | original | 7.85 | 10,422 | 6.12 | 13.53 | 78.09 | 0.657 |
| NSGA-II | original + battery | 11.18 | 10,562 | 6.93 | 59.79 | 59.79 | 0.633 |
| NSGA-II | price | 6.71 | 10,312 | 7.85 | 109.42 | 173.98 | 0.489 |
| NSGA-II | price + battery | 10.63 | 10,509 | 9.35 | 210.37 | 210.37 | 0.385 |
| MOPSO | original | 7.69 | 10,407 | 1.80 | 0.68 | 65.25 | 0.792 |
| MOPSO | original + battery | 10.73 | 10,519 | 3.64 | 27.70 | 27.70 | 0.796 |
| MOPSO | price | 2.48 | 9,903 | 4.31 | 0.00 | 64.56 | 0.783 |
| MOPSO | price + battery | 3.28 | 9,811 | 4.81 | 0.00 | 0.00 | 0.910 |
| MOEA/D | original | 7.40 | 10,379 | 4.23 | 5.69 | 70.25 | 0.727 |
| MOEA/D | original + battery | 9.26 | 10,379 | 5.56 | 36.23 | 36.23 | 0.772 |
| MOEA/D | price | 2.78 | 9,933 | 5.91 | 0.00 | 64.56 | 0.773 |
| MOEA/D | price + battery | 4.37 | 9,914 | 8.15 | 0.00 | 0.00 | 0.814 |

## Battery effect under the price encoding: price + battery against price (two-sided Mann-Whitney U, Holm over the 4 algorithms)

| Metric | Algorithm | Median first | Median second | p (Holm) | Significant | Cliff's delta | Better |
|---|---|---|---|---|---|---|---|
| cost gap (%) | HADE-NS | 2.41 | 1.68 | 0.0007 | yes | +1.00 (large) | price |
| cost gap (%) | NSGA-II | 10.63 | 6.71 | 0.0026 | yes | +0.86 (large) | price |
| cost gap (%) | MOPSO | 3.28 | 2.48 | 0.0757 | no | +0.48 (large) | price |
| cost gap (%) | MOEA/D | 4.37 | 2.78 | 0.0023 | yes | +0.90 (large) | price |
| lowest cost ($) | HADE-NS | 9,728 | 9,826 | 0.0007 | yes | -1.00 (large) | price + battery |
| lowest cost ($) | NSGA-II | 10,509 | 10,312 | 0.0421 | yes | +0.66 (large) | price |
| lowest cost ($) | MOPSO | 9,811 | 9,903 | 0.0624 | no | -0.58 (large) | price + battery |
| lowest cost ($) | MOEA/D | 9,914 | 9,933 | 1.0000 | no | +0.00 (negligible) | tie |
| emission gap (%) | HADE-NS | 3.03 | 3.25 | 0.5708 | no | -0.16 (small) | price + battery |
| emission gap (%) | NSGA-II | 9.35 | 7.85 | 0.0634 | no | +0.62 (large) | price |
| emission gap (%) | MOPSO | 4.81 | 4.31 | 0.2082 | no | +0.44 (medium) | price |
| emission gap (%) | MOEA/D | 8.15 | 5.91 | 0.0068 | yes | +0.84 (large) | price |
| curtailment above floor (MWh) | HADE-NS | 0.00 | 0.00 | 0.1333 | no | +0.48 (large) | price |
| curtailment above floor (MWh) | NSGA-II | 210.37 | 109.42 | 0.0518 | no | +0.64 (large) | price |
| curtailment above floor (MWh) | MOPSO | 0.00 | 0.00 | 0.2092 | no | +0.34 (medium) | price |
| curtailment above floor (MWh) | MOEA/D | 0.00 | 0.00 | 0.0487 | yes | +0.67 (large) | price |
| lowest curtailment (MWh) | HADE-NS | 0.00 | 64.56 | 0.0005 | yes | -1.00 (large) | price + battery |
| lowest curtailment (MWh) | NSGA-II | 210.37 | 173.98 | 0.8505 | no | +0.22 (small) | price |
| lowest curtailment (MWh) | MOPSO | 0.00 | 64.56 | 0.0037 | yes | -0.86 (large) | price + battery |
| lowest curtailment (MWh) | MOEA/D | 0.00 | 64.56 | 0.8505 | no | -0.22 (small) | price + battery |
| HV (common frame) | HADE-NS | 1.026 | 0.839 | 0.0007 | yes | +1.00 (large) | price + battery |
| HV (common frame) | NSGA-II | 0.385 | 0.489 | 0.1513 | no | -0.48 (large) | price |
| HV (common frame) | MOPSO | 0.910 | 0.783 | 0.0936 | no | +0.58 (large) | price + battery |
| HV (common frame) | MOEA/D | 0.814 | 0.773 | 0.4727 | no | +0.20 (small) | price + battery |

## Encoding effect with the battery: price + battery against original + battery (two-sided Mann-Whitney U, Holm over the 4 algorithms)

| Metric | Algorithm | Median first | Median second | p (Holm) | Significant | Cliff's delta | Better |
|---|---|---|---|---|---|---|---|
| cost gap (%) | HADE-NS | 2.41 | 10.30 | 0.0007 | yes | -1.00 (large) | price + battery |
| cost gap (%) | NSGA-II | 10.63 | 11.18 | 0.8501 | no | -0.06 (negligible) | price + battery |
| cost gap (%) | MOPSO | 3.28 | 10.73 | 0.0007 | yes | -1.00 (large) | price + battery |
| cost gap (%) | MOEA/D | 4.37 | 9.26 | 0.0015 | yes | -0.90 (large) | price + battery |
| lowest cost ($) | HADE-NS | 9,728 | 10,478 | 0.0007 | yes | -1.00 (large) | price + battery |
| lowest cost ($) | NSGA-II | 10,509 | 10,562 | 0.8501 | no | -0.06 (negligible) | price + battery |
| lowest cost ($) | MOPSO | 9,811 | 10,519 | 0.0007 | yes | -1.00 (large) | price + battery |
| lowest cost ($) | MOEA/D | 9,914 | 10,379 | 0.0015 | yes | -0.90 (large) | price + battery |
| emission gap (%) | HADE-NS | 3.03 | 6.48 | 0.0007 | yes | -1.00 (large) | price + battery |
| emission gap (%) | NSGA-II | 9.35 | 6.93 | 0.0008 | yes | +0.90 (large) | original + battery |
| emission gap (%) | MOPSO | 4.81 | 3.64 | 0.0007 | yes | +1.00 (large) | original + battery |
| emission gap (%) | MOEA/D | 8.15 | 5.56 | 0.0007 | yes | +0.96 (large) | original + battery |
| curtailment above floor (MWh) | HADE-NS | 0.00 | 56.74 | 0.0007 | yes | -1.00 (large) | price + battery |
| curtailment above floor (MWh) | NSGA-II | 210.37 | 59.79 | 0.0007 | yes | +1.00 (large) | original + battery |
| curtailment above floor (MWh) | MOPSO | 0.00 | 27.70 | 0.2797 | no | -0.40 (medium) | price + battery |
| curtailment above floor (MWh) | MOEA/D | 0.00 | 36.23 | 0.4720 | no | -0.20 (small) | price + battery |
| lowest curtailment (MWh) | HADE-NS | 0.00 | 56.74 | 0.0007 | yes | -1.00 (large) | price + battery |
| lowest curtailment (MWh) | NSGA-II | 210.37 | 59.79 | 0.0007 | yes | +1.00 (large) | original + battery |
| lowest curtailment (MWh) | MOPSO | 0.00 | 27.70 | 0.2797 | no | -0.40 (medium) | price + battery |
| lowest curtailment (MWh) | MOEA/D | 0.00 | 36.23 | 0.4720 | no | -0.20 (small) | price + battery |
| HV (common frame) | HADE-NS | 1.026 | 0.683 | 0.0007 | yes | +1.00 (large) | price + battery |
| HV (common frame) | NSGA-II | 0.385 | 0.633 | 0.0007 | yes | -1.00 (large) | original + battery |
| HV (common frame) | MOPSO | 0.910 | 0.796 | 0.2809 | no | +0.40 (medium) | price + battery |
| HV (common frame) | MOEA/D | 0.814 | 0.772 | 0.6232 | no | +0.14 (negligible) | price + battery |

## Combined: price + battery against the original encoding without battery (two-sided Mann-Whitney U, Holm over the 4 algorithms)

| Metric | Algorithm | Median first | Median second | p (Holm) | Significant | Cliff's delta | Better |
|---|---|---|---|---|---|---|---|
| cost gap (%) | HADE-NS | 2.41 | 7.05 | 0.0007 | yes | -1.00 (large) | price + battery |
| cost gap (%) | NSGA-II | 10.63 | 7.85 | 0.0007 | yes | +1.00 (large) | original |
| cost gap (%) | MOPSO | 3.28 | 7.69 | 0.0007 | yes | -1.00 (large) | price + battery |
| cost gap (%) | MOEA/D | 4.37 | 7.40 | 0.0890 | no | -0.46 (medium) | price + battery |
| lowest cost ($) | HADE-NS | 9,728 | 10,345 | 0.0007 | yes | -1.00 (large) | price + battery |
| lowest cost ($) | NSGA-II | 10,509 | 10,422 | 0.0757 | no | +0.48 (large) | original |
| lowest cost ($) | MOPSO | 9,811 | 10,407 | 0.0007 | yes | -1.00 (large) | price + battery |
| lowest cost ($) | MOEA/D | 9,914 | 10,379 | 0.0015 | yes | -0.90 (large) | price + battery |
| emission gap (%) | HADE-NS | 3.03 | 4.48 | 0.0007 | yes | -0.98 (large) | price + battery |
| emission gap (%) | NSGA-II | 9.35 | 6.12 | 0.0007 | yes | +1.00 (large) | original |
| emission gap (%) | MOPSO | 4.81 | 1.80 | 0.0007 | yes | +1.00 (large) | original |
| emission gap (%) | MOEA/D | 8.15 | 4.23 | 0.0007 | yes | +1.00 (large) | original |
| curtailment above floor (MWh) | HADE-NS | 0.00 | 15.76 | 0.0007 | yes | -1.00 (large) | price + battery |
| curtailment above floor (MWh) | NSGA-II | 210.37 | 13.53 | 0.0007 | yes | +1.00 (large) | original |
| curtailment above floor (MWh) | MOPSO | 0.00 | 0.68 | 0.2797 | no | -0.40 (medium) | price + battery |
| curtailment above floor (MWh) | MOEA/D | 0.00 | 5.69 | 0.4720 | no | -0.20 (small) | price + battery |
| lowest curtailment (MWh) | HADE-NS | 0.00 | 80.32 | 0.0007 | yes | -1.00 (large) | price + battery |
| lowest curtailment (MWh) | NSGA-II | 210.37 | 78.09 | 0.0007 | yes | +1.00 (large) | original |
| lowest curtailment (MWh) | MOPSO | 0.00 | 65.25 | 0.0056 | yes | -0.80 (large) | price + battery |
| lowest curtailment (MWh) | MOEA/D | 0.00 | 70.25 | 0.4720 | no | -0.20 (small) | price + battery |
| HV (common frame) | HADE-NS | 1.026 | 0.710 | 0.0007 | yes | +1.00 (large) | price + battery |
| HV (common frame) | NSGA-II | 0.385 | 0.657 | 0.0007 | yes | -1.00 (large) | original |
| HV (common frame) | MOPSO | 0.910 | 0.792 | 0.2809 | no | +0.40 (medium) | price + battery |
| HV (common frame) | MOEA/D | 0.814 | 0.727 | 0.4727 | no | +0.20 (small) | price + battery |

## Ranking of the four algorithms (best first, by median)

| Metric | original | original + battery | price | price + battery |
|---|---|---|---|---|
| cost gap (%) | HADE-NS > MOEA/D > MOPSO > NSGA-II | MOEA/D > HADE-NS > MOPSO > NSGA-II | HADE-NS > MOPSO > MOEA/D > NSGA-II | HADE-NS > MOPSO > MOEA/D > NSGA-II |
| lowest cost ($) | HADE-NS > MOEA/D > MOPSO > NSGA-II | MOEA/D > HADE-NS > MOPSO > NSGA-II | HADE-NS > MOPSO > MOEA/D > NSGA-II | HADE-NS > MOPSO > MOEA/D > NSGA-II |
| emission gap (%) | MOPSO > MOEA/D > HADE-NS > NSGA-II | MOPSO > MOEA/D > HADE-NS > NSGA-II | HADE-NS > MOPSO > MOEA/D > NSGA-II | HADE-NS > MOPSO > MOEA/D > NSGA-II |
| curtailment above floor (MWh) | MOPSO > MOEA/D > NSGA-II > HADE-NS | MOPSO > MOEA/D > HADE-NS > NSGA-II | HADE-NS > MOPSO > MOEA/D > NSGA-II | HADE-NS > MOPSO > MOEA/D > NSGA-II |
| lowest curtailment (MWh) | MOPSO > MOEA/D > NSGA-II > HADE-NS | MOPSO > MOEA/D > HADE-NS > NSGA-II | HADE-NS > MOPSO > MOEA/D > NSGA-II | HADE-NS > MOPSO > MOEA/D > NSGA-II |
| HV (common frame) | MOPSO > MOEA/D > HADE-NS > NSGA-II | MOPSO > MOEA/D > HADE-NS > NSGA-II | HADE-NS > MOPSO > MOEA/D > NSGA-II | HADE-NS > MOPSO > MOEA/D > NSGA-II |

## Algorithm against algorithm, price + battery (Holm over the 6 pairs)

| Metric | Pair | p (Holm) | Significant | Cliff's delta | Favours |
|---|---|---|---|---|---|
| cost gap (%) | HADE-NS vs NSGA-II | 0.0011 | yes | -1.00 (large) | HADE-NS |
| cost gap (%) | HADE-NS vs MOPSO | 0.0011 | yes | -0.98 (large) | HADE-NS |
| cost gap (%) | HADE-NS vs MOEA/D | 0.0011 | yes | -1.00 (large) | HADE-NS |
| cost gap (%) | NSGA-II vs MOPSO | 0.0011 | yes | +1.00 (large) | MOPSO |
| cost gap (%) | NSGA-II vs MOEA/D | 0.0011 | yes | +0.96 (large) | MOEA/D |
| cost gap (%) | MOPSO vs MOEA/D | 0.0539 | no | -0.52 (large) | MOPSO |
| curtailment above floor (MWh) | HADE-NS vs NSGA-II | 0.0010 | yes | -1.00 (large) | HADE-NS |
| curtailment above floor (MWh) | HADE-NS vs MOPSO | 0.0012 | yes | -0.94 (large) | HADE-NS |
| curtailment above floor (MWh) | HADE-NS vs MOEA/D | 0.0010 | yes | -1.00 (large) | HADE-NS |
| curtailment above floor (MWh) | NSGA-II vs MOPSO | 0.0010 | yes | +1.00 (large) | MOPSO |
| curtailment above floor (MWh) | NSGA-II vs MOEA/D | 0.0012 | yes | +0.92 (large) | MOEA/D |
| curtailment above floor (MWh) | MOPSO vs MOEA/D | 0.0872 | no | -0.46 (medium) | MOPSO |
| HV (common frame) | HADE-NS vs NSGA-II | 0.0011 | yes | +1.00 (large) | HADE-NS |
| HV (common frame) | HADE-NS vs MOPSO | 0.0011 | yes | +1.00 (large) | HADE-NS |
| HV (common frame) | HADE-NS vs MOEA/D | 0.0011 | yes | +1.00 (large) | HADE-NS |
| HV (common frame) | NSGA-II vs MOPSO | 0.0011 | yes | -1.00 (large) | MOPSO |
| HV (common frame) | NSGA-II vs MOEA/D | 0.0011 | yes | -0.96 (large) | MOEA/D |
| HV (common frame) | MOPSO vs MOEA/D | 0.0257 | yes | +0.60 (large) | MOPSO |

Evaluations per run (price + battery): HADE-NS 16,132, NSGA-II 16,080, MOPSO 16,080, MOEA/D 16,068. Median time (s): HADE-NS 31, NSGA-II 26, MOPSO 16, MOEA/D 350.
