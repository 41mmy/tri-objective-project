# Parameter check for MOPSO and NSGA-II with the price encoding

Branch `param-check` (from `lambda-storage-pilot`). 420 runs: MOPSO 6 settings and NSGA-II 8 settings, 10 seeds each, deterministic, on IEEE 30-bus 70%, NREL-118 70% and IEEE 30-bus 70% with the battery. Full grid and tests: `param_check.md`; fronts: `fronts_param_check.json`.

## Checks

- NSGA-II's mutation probability was a fixed 1/D in the code; it is now a parameter with default 1/D. A saved main-study NSGA-II run still reproduces bit-for-bit.
- The default settings reproduce the earlier MOPSO and NSGA-II runs bit-for-bit in all three cases.
- All 420 runs are feasible.

## Best settings (highest median HV) against default HADE-NS

| Case | Algorithm | Best setting | Cost gap: best / its default / HADE-NS | HV: best / its default / HADE-NS | Curtailment above floor (MWh): best / HADE-NS |
|---|---|---|---|---|---|
| IEEE 30-bus 70% | NSGA-II | eta_c 20, eta_m 5, pm 0.1 | 1.76% / 6.71% / 1.68% | 0.803 / 0.143 / 0.768 | 0.00 / 0.00 |
| IEEE 30-bus 70% | MOPSO | vmax 0.05, mut 0.3 | 2.18% / 2.48% / 1.68% | 0.705 / 0.660 / 0.768 | 0.00 / 0.00 |
| NREL-118 70% | NSGA-II | eta_c 5, eta_m 5, pm 1/D | 0.08% / 0.83% / 0.01% | 1.294 / 0.523 / 1.325 | 0.00 / 0.00 |
| NREL-118 70% | MOPSO | default (vmax 0.2, mut 0.1) | 2.37% / 2.37% / 0.01% | 0.269 / 0.269 / 1.325 | 859 / 0.00 |
| IEEE 30-bus 70% + battery | NSGA-II | eta_c 20, eta_m 5, pm 0.1 | 3.21% / 10.63% / 2.41% | 0.744 / 0.025 / 0.820 | 0.00 / 0.00 |
| IEEE 30-bus 70% + battery | MOPSO | vmax 0.05, mut 0.3 | 3.43% / 3.28% / 2.41% | 0.655 / 0.641 / 0.820 | 2.83 / 0.00 |

Significance (two-sided Mann-Whitney U, n = 10, Holm over the two algorithms):

- **Best NSGA-II against HADE-NS:** on IEEE 30-bus 70% not significant on cost gap or HV (NSGA-II has the higher median HV, 0.803 against 0.768); HADE-NS significantly better on curtailment. On NREL-118 70% and with the battery, HADE-NS is significantly better on cost gap and HV.
- **Best MOPSO against HADE-NS:** HADE-NS significantly better on cost gap, HV and curtailment in all three cases (9 of 9 tests).
- **Tuning effect:** NSGA-II's best setting is significantly better than its default on every metric in every case. MOPSO's best setting is not significantly better than its default anywhere.

## Findings

1. **NSGA-II's weak results with the price encoding were a parameter effect.** The cause is the mutation distribution index. With eta_m = 20 (the default) its cost gap is 3.7-6.7% on IEEE 30-bus 70%, 0.5-1.2% on NREL-118 70% and 5.3-10.6% with the battery; with eta_m = 5 it is 1.8-2.0%, 0.08-0.22% and 3.0-4.2%, whatever the other two parameters. A smaller index gives larger mutation steps, which the 25-variable encoding needs.
2. **Tuned NSGA-II matches HADE-NS on IEEE 30-bus 70%** (no significant difference on cost gap or HV) and comes close on NREL-118 70% and with the battery, where HADE-NS stays significantly ahead.
3. **MOPSO's results are not a parameter effect.** None of its six settings comes close to HADE-NS; on NREL-118 the default is its best setting and it stays 2.4% from the optimum.
4. **HADE-NS was not tuned either.** Its DE parameters adapt during the run; that self-adaptation is part of why the default works in 25 variables.
5. **Selection bias:** the best setting was chosen on the same 10 seeds it is tested on, which favours NSGA-II and MOPSO. NSGA-II's tie with HADE-NS on IEEE 30-bus 70% should be confirmed on fresh seeds before it is stated as a tie.

## What changes in the thesis claims

- The ranking "HADE-NS > MOPSO > MOEA/D > NSGA-II" with the price encoding holds at default parameters. With tuned parameters NSGA-II moves up to second place on cost gap in all three cases, has the highest median HV on IEEE 30-bus 70% (not significantly above HADE-NS), and ties HADE-NS there on cost gap.
- Defensible claim: "With the price encoding, HADE-NS at its default settings is the best of the four algorithms at their default settings. A tuned NSGA-II (smaller mutation index) comes close to it and matches it on IEEE 30-bus 70%; tuning does not help MOPSO."
- NSGA-II's last place in the 30-seed price-encoding tables should be reported as a consequence of its default mutation index, not of the algorithm.
