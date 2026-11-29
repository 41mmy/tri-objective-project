# HADE-NS-LS smoke test: comparison on the same seeds (IEEE 30-bus, deterministic)

HV: frame of the main study (results/compare_30_variants.json, reference point 1.1). IGD+: exact front and normalisation of results/igd_plus_30.json. Gaps: relative to the exact optimum.

## Low (30%)|Deterministic: medians over 3 seeds

| Algorithm | cost gap (%) | emission gap (%) | curtailment above floor (MWh) | HV | IGD+ | archive size | evaluations | runtime (s) |
|---|---|---|---|---|---|---|---|---|
| HADE-NS-LS A (tchebycheff, K=15, m=3, S=3) | 9.33 | 4.51 | 0.00 | 0.787 | 0.206 | 55.00 | 16,029.00 | 7.95 |
| HADE-NS-LS B (weighted sum, K=15, m=3, S=3) | 10.06 | 3.67 | 0.00 | 0.791 | 0.227 | 53.00 | 16,020.00 | 11.44 |
| HADE-NS-LS C (weighted sum, K=15, m=3, S=3, pure extremes S=6) | 9.75 | 2.61 | 0.00 | 0.807 | 0.222 | 44.00 | 16,032.00 | 6.70 |
| HADE-NS (saved) | 8.97 | 4.74 | 12.79 | 0.703 | 0.214 | 53.00 | 16,132.00 | 17.86 |
| MOPSO (saved) | 8.69 | 2.36 | 5.43 | 0.773 | 0.205 | 69.00 | 16,080.00 | 20.28 |

### Low (30%)|Deterministic: every run

| Algorithm | Seed | Cost gap (%) | Emission gap (%) | Curtailment above floor | HV | IGD+ | Lowest cost ($) | Points below $13,000 | Archive | Infeasible in archive | Evaluations | DE | Local search | Generations | Time (s) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| HADE-NS-LS A (tchebycheff, K=15, m=3, S=3) | 300 | 9.19 | 4.51 | 0.00 | 0.789 | 0.202 | 13,366 | 0 | 55 | 0 | 16027 | 10320 | 5707 (36%) | 128 | 8 |
| HADE-NS-LS A (tchebycheff, K=15, m=3, S=3) | 1300 | 9.33 | 4.32 | 0.00 | 0.787 | 0.206 | 13,384 | 0 | 55 | 0 | 16056 | 10640 | 5416 (34%) | 132 | 8 |
| HADE-NS-LS A (tchebycheff, K=15, m=3, S=3) | 2300 | 9.84 | 4.54 | 0.00 | 0.776 | 0.219 | 13,446 | 0 | 47 | 0 | 16029 | 11200 | 4829 (30%) | 139 | 8 |
| HADE-NS-LS B (weighted sum, K=15, m=3, S=3) | 300 | 9.53 | 3.67 | 0.00 | 0.796 | 0.210 | 13,408 | 0 | 53 | 0 | 16008 | 9600 | 6408 (40%) | 119 | 11 |
| HADE-NS-LS B (weighted sum, K=15, m=3, S=3) | 1300 | 10.06 | 3.31 | 0.00 | 0.791 | 0.227 | 13,473 | 0 | 76 | 0 | 16047 | 8480 | 7567 (47%) | 105 | 11 |
| HADE-NS-LS B (weighted sum, K=15, m=3, S=3) | 2300 | 10.41 | 3.89 | 0.00 | 0.772 | 0.236 | 13,516 | 0 | 44 | 0 | 16020 | 9760 | 6260 (39%) | 121 | 11 |
| HADE-NS-LS C (weighted sum, K=15, m=3, S=3, pure extremes S=6) | 300 | 9.73 | 2.61 | 0.00 | 0.805 | 0.222 | 13,432 | 0 | 64 | 0 | 16071 | 8800 | 7271 (45%) | 109 | 7 |
| HADE-NS-LS C (weighted sum, K=15, m=3, S=3, pure extremes S=6) | 1300 | 9.94 | 2.27 | 0.00 | 0.807 | 0.228 | 13,459 | 0 | 44 | 0 | 16032 | 8480 | 7552 (47%) | 105 | 7 |
| HADE-NS-LS C (weighted sum, K=15, m=3, S=3, pure extremes S=6) | 2300 | 9.75 | 2.75 | 0.00 | 0.807 | 0.216 | 13,435 | 0 | 42 | 0 | 16024 | 8320 | 7704 (48%) | 103 | 7 |
| HADE-NS (saved) | 300 | 8.97 | 5.93 | 11.99 | 0.688 | 0.214 | 13,340 | 0 | 53 | 0 | 16132 | - | - | 200 | 18 |
| HADE-NS (saved) | 1300 | 8.73 | 4.74 | 16.85 | 0.703 | 0.203 | 13,311 | 0 | 50 | 0 | 16132 | - | - | 200 | 18 |
| HADE-NS (saved) | 2300 | 9.21 | 4.62 | 12.79 | 0.713 | 0.219 | 13,369 | 0 | 68 | 0 | 16132 | - | - | 200 | 18 |
| MOPSO (saved) | 300 | 8.69 | 1.83 | 11.79 | 0.759 | 0.205 | 13,306 | 0 | 83 | 0 | 16080 | - | - | 200 | 25 |
| MOPSO (saved) | 1300 | 8.88 | 2.36 | 2.12 | 0.786 | 0.209 | 13,329 | 0 | 61 | 0 | 16080 | - | - | 200 | 15 |
| MOPSO (saved) | 2300 | 8.48 | 2.67 | 5.43 | 0.773 | 0.201 | 13,279 | 0 | 69 | 0 | 16080 | - | - | 200 | 20 |

## Ultra-High (70%)|Deterministic: medians over 3 seeds

| Algorithm | cost gap (%) | emission gap (%) | curtailment above floor (MWh) | HV | IGD+ | archive size | evaluations | runtime (s) |
|---|---|---|---|---|---|---|---|---|
| HADE-NS-LS A (tchebycheff, K=15, m=3, S=3) | 7.63 | 3.55 | 0.00 | 0.730 | 0.212 | 41.00 | 16,034.00 | 7.39 |
| HADE-NS-LS B (weighted sum, K=15, m=3, S=3) | 8.01 | 3.33 | 0.00 | 0.730 | 0.219 | 56.00 | 16,035.00 | 10.34 |
| HADE-NS-LS C (weighted sum, K=15, m=3, S=3, pure extremes S=6) | 7.80 | 2.73 | 1.20 | 0.734 | 0.216 | 40.00 | 16,067.00 | 6.20 |
| HADE-NS (saved) | 7.10 | 4.45 | 15.73 | 0.605 | 0.202 | 51.00 | 16,132.00 | 18.54 |
| MOPSO (saved) | 7.81 | 1.81 | 1.06 | 0.745 | 0.218 | 65.00 | 16,080.00 | 10.83 |

### Ultra-High (70%)|Deterministic: every run

| Algorithm | Seed | Cost gap (%) | Emission gap (%) | Curtailment above floor | HV | IGD+ | Lowest cost ($) | Points below $13,000 | Archive | Infeasible in archive | Evaluations | DE | Local search | Generations | Time (s) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| HADE-NS-LS A (tchebycheff, K=15, m=3, S=3) | 700 | 7.74 | 3.35 | 0.00 | 0.736 | 0.212 | 10,412 | 39 | 39 | 0 | 16029 | 11200 | 4829 (30%) | 139 | 7 |
| HADE-NS-LS A (tchebycheff, K=15, m=3, S=3) | 1700 | 7.29 | 3.55 | 0.00 | 0.730 | 0.199 | 10,369 | 41 | 41 | 0 | 16034 | 10480 | 5554 (35%) | 130 | 7 |
| HADE-NS-LS A (tchebycheff, K=15, m=3, S=3) | 2700 | 7.63 | 3.74 | 0.51 | 0.709 | 0.212 | 10,402 | 43 | 43 | 0 | 16073 | 10800 | 5273 (33%) | 134 | 7 |
| HADE-NS-LS B (weighted sum, K=15, m=3, S=3) | 700 | 8.01 | 2.68 | 0.00 | 0.764 | 0.219 | 10,438 | 67 | 67 | 0 | 16013 | 8880 | 7133 (45%) | 110 | 8 |
| HADE-NS-LS B (weighted sum, K=15, m=3, S=3) | 1700 | 8.11 | 3.33 | 0.00 | 0.722 | 0.228 | 10,448 | 56 | 56 | 0 | 16050 | 9360 | 6690 (42%) | 116 | 11 |
| HADE-NS-LS B (weighted sum, K=15, m=3, S=3) | 2700 | 7.65 | 3.38 | 0.00 | 0.730 | 0.211 | 10,403 | 40 | 40 | 0 | 16035 | 9920 | 6115 (38%) | 123 | 10 |
| HADE-NS-LS C (weighted sum, K=15, m=3, S=3, pure extremes S=6) | 700 | 7.61 | 3.02 | 1.20 | 0.734 | 0.208 | 10,399 | 40 | 40 | 0 | 16072 | 10960 | 5112 (32%) | 136 | 6 |
| HADE-NS-LS C (weighted sum, K=15, m=3, S=3, pure extremes S=6) | 1700 | 7.80 | 2.70 | 0.00 | 0.752 | 0.216 | 10,418 | 38 | 38 | 0 | 16067 | 8800 | 7267 (45%) | 109 | 6 |
| HADE-NS-LS C (weighted sum, K=15, m=3, S=3, pure extremes S=6) | 2700 | 8.06 | 2.73 | 3.14 | 0.734 | 0.224 | 10,443 | 47 | 47 | 0 | 16063 | 8800 | 7263 (45%) | 109 | 6 |
| HADE-NS (saved) | 700 | 7.14 | 4.67 | 22.79 | 0.559 | 0.208 | 10,354 | 48 | 48 | 0 | 16132 | - | - | 200 | 20 |
| HADE-NS (saved) | 1700 | 6.94 | 4.30 | 15.26 | 0.609 | 0.198 | 10,335 | 52 | 52 | 0 | 16132 | - | - | 200 | 17 |
| HADE-NS (saved) | 2700 | 7.10 | 4.45 | 15.73 | 0.605 | 0.202 | 10,350 | 51 | 51 | 0 | 16132 | - | - | 200 | 19 |
| MOPSO (saved) | 700 | 8.72 | 1.79 | 0.46 | 0.745 | 0.248 | 10,507 | 62 | 62 | 0 | 16080 | - | - | 200 | 11 |
| MOPSO (saved) | 1700 | 6.75 | 2.80 | 1.07 | 0.738 | 0.188 | 10,317 | 65 | 65 | 0 | 16080 | - | - | 200 | 14 |
| MOPSO (saved) | 2700 | 7.81 | 1.81 | 1.06 | 0.756 | 0.218 | 10,419 | 68 | 68 | 0 | 16080 | - | - | 200 | 11 |

