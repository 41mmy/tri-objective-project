# Final analysis: all results, fact-checked (updated 2026-10-23 with the full 30-seed runs)

Every number below was re-read from the result files by one script. Branches (local, unpushed): `main` (conference study), `flexibility-pilot`, `hybrid-pilot`, `lambda-pilot`, `lambda-vpe-pilot`, `lambda-storage-pilot`, `param-check`, `network-pilot` (this file; it contains the price-encoding, storage, parameter-check, closing-check and network results).

## 1. Data integrity

| Result set | Runs re-scanned | Runs with an infeasible point or empty archive |
|---|---|---|
| Main study, original encoding (both systems, 30 seeds) | 1,440 | 0 |
| Price encoding, 30 seeds (both systems, both modes) | 2,160 | 0 |
| Price + battery, parameter check, closing checks, network | 860 | 0 |
| Original + battery (IEEE 30-bus), valve-point with price encoding | 160 | 0 |
| Full 30-seed runs C, B, A (1,160 new; 400 reused runs counted above) | 1,160 | 0 |
| **Total** | **5,780** | **0** |

No run of any set is below its exact optimum. Every extension reproduced earlier saved runs bit-for-bit before it was run.

## 2. Results side by side

### Baseline: conference study (original encoding, 30 seeds)

| | IEEE 30-bus | NREL-118 |
|---|---|---|
| Median cost gap to the exact optimum (range over 6 groups, all algorithms) | 7.10-10.10% | 1.85-8.24% |
| HV ranking, all 6 groups | MOPSO > MOEA/D > HADE-NS > NSGA-II | MOPSO > HADE-NS > MOEA/D > NSGA-II |
| 16x the budget (IEEE 30-bus, 5 seeds) | 4.61-8.20% left | - |

### Extensions

| # | Extension | Seeds | Key verified numbers | Verdict |
|---|---|---|---|---|
| 1 | **Price encoding**, both systems and modes | 30 | HADE-NS cost gap 1.63-1.71% (IEEE 30-bus) and 0.01-0.30% (NREL-118); first in 12 of 12 groups; significant wins 54/54 and 34/36 | Main contribution |
| 2 | Representability of the price encoding | exact | Exact least-cost solution representable (IEEE 30-bus 0.000%, NREL-118 at most 0.035%; emission at most 0.12%) | Residual gaps are the search's |
| 3 | Emission-scale sensitivity (16-fold range) | 10 | Significant effect in 4 of 40 cases (all MOPSO); conclusions unchanged | Robust; coefficient-based scale used |
| 4 | **Exact storage and must-run** | exact | Battery 10%/4 h: floor -100% (IEEE 30-bus 50-70%), -74% / -34% (NREL-118 50% / 70%), cost saving at most 1.9%; must-run x0.75 (50-70% RE): floor -91 to -100%, cost saving 1.3-4.9% | Sound and new |
| 5 | Storage in the metaheuristics (70% RE, both systems) | 30 | Price encoding: HADE-NS uses the battery for cost and curtailment on both systems (IEEE 30-bus 9,827 -> 9,724 $/day and 65 -> 0 MWh; NREL-118 8,970,606 -> 8,939,637 $/day and 9,588 -> 6,347 MWh), capturing 62% / 34% of the battery's value. Original encoding: curtailment falls, but cost rises on IEEE 30-bus (10,350 -> 10,468) and falls only 0.13% for HADE-NS on NREL-118 | Battery value is captured mainly in the price encoding |
| 6 | Gradient local search (HADE-NS-LS) | 3 | Cost gap 9.33-10.06% against 8.97% (30%), 7.63-8.01% against 7.10% (70%) | Failed; one paragraph |
| 7 | Valve-point cost with price encoding (synthetic) | 10 | HADE-NS 12.5-13.0% -> 4.8-6.6% above best known; 0 of 120 runs below the local search | Robustness note only |
| 8 | Parameter check, then tuned NSGA-II as a full baseline (all 12 groups) | 30 | IEEE 30-bus: tuned NSGA-II ties default HADE-NS on cost gap and IGD+ (6/6 not significant) and has a significantly higher HV (6/6). NREL-118: default HADE-NS significantly better on cost gap and HV (12/12). Tuning does not help MOPSO | HADE-NS is the most reliable across systems; a tuned NSGA-II matches it on IEEE 30-bus and leads on HV there |
| 9 | **DC network** (losses, line limits, hub at bus 22), deterministic | 30 | HADE-NS 8.2-9.8% -> 1.8-2.4% of the exact network optimum (significant at all levels, also for MOPSO and MOEA/D); 27 of 27 significant wins; original-encoding leader becomes MOEA/D | Encoding generalises; ranking also depends on the model |
| 10 | Best-compromise solution and run times | 30 | Price encoding improves the compromise point for HADE-NS and MOEA/D everywhere; MOEA/D best mid-front on copper-plate IEEE 30-bus; exact QP 0.09 / 0.43 s against 12-270 s per run | Standard tables added |

## 3. What changed compared with the conference results

| Question | Conference answer | Final answer |
|---|---|---|
| How far from the optimum? | 2-10% for all four algorithms | Same in the original encoding; 0.01-2.5% for HADE-NS with the price encoding (copper plate and network) |
| Budget problem? | Largely not | Confirmed: the encoding at 1x beats 16x budget in the original encoding |
| Encoding's limit? | Not asked | No: the optimum is representable |
| Best algorithm? | MOPSO (HV) | Depends on encoding and model: MOPSO (original, copper plate), MOEA/D (original, network), HADE-NS (price, both systems, both models) at default settings; a tuned NSGA-II matches HADE-NS on IEEE 30-bus (and leads on HV there), not on NREL-118 |
| What reduces curtailment? | Floor exists | Exact: lower must-run, then storage; congestion raises the floor sevenfold at 70% |
| Storage usable by metaheuristics? | Not asked | Mainly in the price encoding (62% / 34% of the battery value for HADE-NS); in the original encoding it lowers curtailment but not, or barely, cost |

## 4. Statements corrected during fact checking

1. Random search in the price encoding is comparable to the original-encoding algorithms at 30% (IEEE 30-bus), not better than all four.
2. MOPSO does not reach the curtailment floor on NREL-118 with the price encoding.
3. HADE-NS against MOEA/D on NREL-118 is significant in 34 of 36 tests only with 30 seeds.
4. "NSGA-II is last" with the price encoding is a default-parameter effect.
5. "MOEA/D fails on NREL-118" is not supported (bug in the old code, fixed).
6. Storage in the original encoding helps curtailment but not cost; it does not simply "hurt".
7. The emission scale at 50% RE is 2,590.0 $/t.

## 5. Limitations

1. The price encoding uses the cost and emission coefficients: not black-box, quadratic costs.
2. The convex model is solved exactly in 0.1-0.4 s; the study concerns how encoding and model drive metaheuristic results, not a need for metaheuristics.
3. Rankings depend on encoding, model and parameter settings; HADE-NS's lead holds at default settings.
4. NREL-118's exact front is essentially one point (HV measures convergence; no IGD+).
5. Network: DC approximation, taps ignored, hub location assumed, deterministic only, IEEE 30-bus only (30 seeds since the full runs of 2026-10-23).
6. Valve-point: synthetic coefficients, no exact reference. Hybrid: 3 seeds. Storage: free battery, thermal-only reserve, assumed size.
7. The conference paper covers the original encoding only; it stays true for that encoding.

## 6. Recommended thesis structure and claims

1. Baseline (conference study, exact references, budget test).
2. Price encoding (30 seeds, both systems and modes) with representability, emission-scale sensitivity, parameter check and fresh-seed confirmation.
3. Network extension (losses and congestion).
4. Flexibility: exact storage and must-run analysis; storage in both encodings.
5. Appendix: valve-point robustness (synthetic), failed local search, best-compromise and runtime tables.

Central claim: "In the original encoding all four metaheuristics stay 2-10% above the exact optimum. The gap is mainly an encoding effect: with an economics-informed price encoding at the same budget, the algorithms come much closer, and HADE-NS at default settings is the most reliable of the four, on both systems and with network losses and congestion. Algorithm rankings depend on the encoding and the model."

## 7. Full 30-seed runs added on 2026-10-23 (`results/full_runs/`, `results/network_pilot/network_30seeds.md`)

- **C, tuned NSGA-II baseline (360 runs):** on IEEE 30-bus it ties default HADE-NS on cost gap (1.74-1.79% against 1.63-1.71%) and IGD+, and its HV is significantly higher in all six groups (for example 0.820 against 0.772 at 70% deterministic); on NREL-118 default HADE-NS is significantly better on cost gap and HV in all six groups (0.01-0.30% against 0.10-0.48%). Overall: HADE-NS better in 12 tests, tuned NSGA-II in 6, no difference in 12.
- **B, battery at 70% (320 new runs):** the 10-seed findings hold. One change: on NREL-118 HADE-NS in the original encoding also lowers its cost slightly with the battery (9,230,191 -> 9,218,009 $/day, significant), so "the original encoding cannot use the battery for cost" is too strong; the safe statement is "the price encoding captures much more of the battery's value". With price + battery HADE-NS is significantly better than each other algorithm on cost gap, curtailment and HV on both systems (18/18).
- **A, network (480 new runs):** the 10-seed findings hold and strengthen: HADE-NS significantly better than each other algorithm in 27 of 27 tests; the price encoding lowers the cost gap significantly for HADE-NS, MOPSO and MOEA/D at all three RE levels.
- All 1,160 new runs are feasible; no archive point is below its exact optimum.
