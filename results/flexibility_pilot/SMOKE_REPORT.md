# Storage / flexibility extension: smoke test

Branch `flexibility-pilot`. Deterministic mode only. Nothing here is a full study: Stage A is the exact model, Stage B is 3 seeds on one case.

## Recommendation: ADJUST, then go to 10 seeds

Storage clearly works in the exact model, and the metaheuristics stay feasible with it, but in this first encoding they do not use it well: with a storage variable per hour, their cost gap grows from about 7-9% to about 9-11%, and five of six runs end with a higher lowest cost than the same seed without storage, although the true optimum is $165 lower. One change to the shared initialisation should be tested on 3 seeds before any 10-seed run (see answer 5).

## Assumptions (none are measured data)

- Battery round-trip efficiency 90% (0.9487 on each side).
- Battery power 5%, 10%, 20% of peak demand; energy = power x 2 h or 4 h. Sizes are assumed.
- State of charge starts at 50% and must end at or above 50%.
- Reserve is thermal-only (conservative: the battery provides no reserve).
- Storage has no cost, emission or degradation term, so every cost saving below is an upper bound.
- Must-run sensitivity scales every unit's Pmin by 0.75 or 0.5; ramp limits unchanged.

## Checks before the results

- Storage disabled (default): three saved v2 runs were repeated from their seeds, before and after the code change, and are identical to the saved fronts (30-bus HADE-NS 70%, 30-bus MOPSO 50%, NREL-118 MOPSO 70%). The saved files hold objective values only, not decision vectors, so the runs were repeated rather than re-evaluated.
- No existing results file was modified; everything new is in `results/flexibility_pilot/`.
- The storage version of `System.evaluate` returns the same cost, emission and curtailment as the exact model on exact solutions (cv below 1e-6), and `repair` leaves those solutions unchanged.
- Worst constraint violation over all exact solutions: 1.4e-5 (MW or MWh).

## 1. Does storage lower the floor, by how much per MWh, and do returns diminish?

Yes. Full table: `exact_table.md`; marginal values: `marginal_value.md`; figure: `flex_curve.png`.

| System | RE | Floor, no storage (MWh/day) | 5% / 2 h | 10% / 4 h | 20% / 4 h | Least-cost saving at 10% / 4 h |
|---|---|---|---|---|---|---|
| IEEE 30-bus | 30% | 0 | 0 | 0 | 0 | $15 (0.12%) |
| IEEE 30-bus | 50% | 5.29 | 0 (-100%) | 0 (-100%) | 0 (-100%) | $28 (0.25%) |
| IEEE 30-bus | 70% | 64.56 | 34.28 (-47%) | 0 (-100%) | 0 (-100%) | $165 (1.70%) |
| NREL-118 | 30% | 749.7 | 0 (-100%) | 0 (-100%) | 0 (-100%) | $36,834 (0.36%) |
| NREL-118 | 50% | 4,067.7 | 3,081.0 (-24%) | 1,057.3 (-74%) | 0 (-100%) | $91,673 (0.96%) |
| NREL-118 | 70% | 9,587.9 | 8,401.5 (-12%) | 6,305.0 (-34%) | 3,605.0 (-62%) | $91,193 (1.02%) |

- Per MWh of storage energy, the first step avoids 0.6 to 1.1 MWh of curtailment per day where there is a sizeable floor to remove (0.2 on the IEEE 30-bus system at 50%, where the floor is only 5 MWh).
- Returns diminish sharply on the IEEE 30-bus system: at 70% the value falls from 1.07 to 0.09 MWh per MWh once the floor is nearly gone (113 MWh of storage removes it completely).
- On NREL-118 at 50% and 70% returns diminish only mildly up to 5,125 MWh (0.9 -> 0.6 -> 0.5 MWh per MWh at 70%), because the floor is far from removed.
- Cost: about $2.5 per MWh of storage per day on the 30-bus system at 70%, and $15-24 on NREL-118, falling to almost nothing once the floor is gone. The saving never exceeds 1.9% of the daily cost.
- For equal energy, the 2 h (higher power) battery is as good as or slightly better than the 4 h one, so power is the binding limit in the surplus hours.
- The curtailment of the least-cost schedule equals the floor in every case (within 6.4 MWh on NREL-118), as without storage.
- Minimum emission falls by up to 2.0%.

## 2. Was simultaneous charge and discharge an issue, and how was it handled?

Yes, a large one. In 81 of 144 storage solves the plain solution charged and discharged in the same hour (up to 2,421 MW), which burns surplus as losses.

| Fix | Solves it resolved |
|---|---|
| None needed | 63 |
| (i) penalty 1e-6 x throughput | 4 |
| Least throughput at the same objective value (second convex solve) | 22 |
| Net sign: each hour limited to the direction of its net storage power (cost and emission only) | 22 |
| (ii) binary charge/discharge flag (HiGHS), then convex re-solve with the flag fixed | 33 |

- The 1e-6 penalty is too small against a cost of about 9 million on NREL-118, and for the curtailment objective burning genuinely lowers the objective, so no small penalty can remove it.
- Two steps were added between (i) and (ii) because SCIP on NREL-118 was slow (30-200 s per solve), returned one solution that exceeded the cost bound by 7e-5, and once returned nothing. The net-sign result is accepted only when it is within 1e-6 of the plain solve, which is a lower bound, so it is proven optimal (worst case 9.9e-7).
- For the least-cost schedule, the flag pattern is found with the hourly thermal output fixed at the least-cost dispatch.
- Every reported value comes from a solution with no overlap: the largest remaining value is 2.7e-4 MW.

## 3. Does the Pmin sensitivity match eq. 9?

Yes, to solver precision. Over all 18 no-storage cases (Pmin x 1, 0.75, 0.5) the largest difference between the solver floor and eq. 9 is 2.3e-4 MWh, on a floor of 9,587.9 MWh.

- Pmin x 0.75 removes the floor everywhere except NREL-118 at 70% (9,587.9 -> 867.7 MWh, both solver and eq. 9).
- Pmin x 0.5 removes it everywhere.
- Lower must-run is far more effective than the battery sizes tested, and it also cuts the least cost by 0.9% to 7.3%.

## 4. Do the metaheuristics handle the storage variables?

Case: IEEE 30-bus, 70% RE, storage 10% of peak / 4 h (28.3 MW, 113.4 MWh). Several cases tie at 100% floor reduction; this one has the largest floor as a share of renewable energy. Exact optimum with storage: cost $9,499.34, floor 0. Without storage: $9,664.06, floor 64.56. Details: `metaheuristic_check.md`.

| Algorithm | Seed | Feasible | Archive | Lowest cost ($) | Gap to new optimum | Curtailment above new floor (MWh) | Time (s) | No storage: lowest cost ($) | No storage: gap | No storage: lowest curtailment (MWh) |
|---|---|---|---|---|---|---|---|---|---|---|
| HADE-NS | 700 | yes | 46 | 10,407 | 9.6% | 56.5 | 18 | 10,354 | 7.1% | 87.4 |
| HADE-NS | 1700 | yes | 34 | 10,538 | 10.9% | 58.0 | 18 | 10,335 | 6.9% | 79.8 |
| HADE-NS | 2700 | yes | 20 | 10,394 | 9.4% | 40.6 | 18 | 10,350 | 7.1% | 80.3 |
| MOPSO | 700 | yes | 57 | 10,451 | 10.0% | 33.5 | 18 | 10,507 | 8.7% | 65.0 |
| MOPSO | 1700 | yes | 41 | 10,570 | 11.3% | 36.3 | 17 | 10,317 | 6.8% | 65.6 |
| MOPSO | 2700 | yes | 42 | 10,506 | 10.6% | 27.2 | 18 | 10,419 | 7.8% | 65.6 |

- Feasible: yes, all six runs. The repair makes 98% of random vectors feasible.
- No change was needed inside the four algorithms. One line in the shared `init_population` helper had to change, because it wrote the thermal schedule into a vector that is now 24 entries longer; with storage off it behaves exactly as before.
- Curtailment: both algorithms get below the old floor of 64.56 MWh (27-58 MWh), so they do use the battery, but they stay far from the new floor of 0. MOPSO, which sat within 1 MWh of the floor without storage, is now 27-36 MWh above it.
- Cost: gaps are 9.4-11.3%, against 6.8-8.7% for the same seeds without storage. The lowest cost is higher than without storage in five of six runs.
- Runtime is unchanged for HADE-NS and about 50% higher for MOPSO.
- Three seeds are indicative only.

Deviation from the task text: the repair clips the storage power first and then repairs the thermal units against demand minus storage. Doing the thermal repair first, as written in the task, would break the power balance as soon as the storage power is clipped.

## 5. Recommendation

ADJUST, with numbers:

- **Exact model: ready.** It can be reported as it stands. It extends eq. 9 with storage and must-run flexibility, on both systems.
- **Metaheuristics: one adjustment, then 3 seeds again.** The initial population draws storage power uniformly in [-P_s, +P_s], so every starting solution carries a random battery schedule and none starts from "battery idle". Proposed change, shared by all four algorithms: start half of the population with zero storage power. The test passes if the lowest cost is no worse than the no-storage run of the same seed and the gap to the new optimum is no larger than the 7-9% seen without storage.
- **If that passes, 10 seeds on three cases at 10% / 4 h:** IEEE 30-bus 70%, NREL-118 50% and NREL-118 70%. The two NREL-118 cases are the informative ones, because the floor is only partly removed there (74% and 34%), so the curtailment objective still has room to separate the algorithms. IEEE 30-bus at 30% and 50% and NREL-118 at 30% add little: the floor is zero or removed by the smallest battery.
- **Do not go to 10 seeds as configured.** The runs would be valid but would mostly show that the algorithms ignore the battery.
- **Limits to state in the thesis:** storage is free in this model, reserve is thermal-only, and all sizes and the efficiency are assumptions.

## Follow-up: battery-idle start (3 seeds, same case)

Change tested: every second solution of the initial population starts with zero storage power (shared by all four algorithms; no effect when storage is off, and the three saved runs still reproduce exactly). Details: `metaheuristic_check_idle_start.md`.

| Algorithm | Seed | Lowest cost ($) | Gap to new optimum | Gap before the change | Curtailment above new floor (MWh) | No storage: lowest cost ($) | No storage: gap |
|---|---|---|---|---|---|---|---|
| HADE-NS | 700 | 10,408 | 9.6% | 9.6% | 54.7 | 10,354 | 7.1% |
| HADE-NS | 1700 | 10,318 | 8.6% | 10.9% | 51.7 | 10,335 | 6.9% |
| HADE-NS | 2700 | 10,440 | 9.9% | 9.4% | 40.3 | 10,350 | 7.1% |
| MOPSO | 700 | 10,495 | 10.5% | 10.0% | 32.8 | 10,507 | 8.7% |
| MOPSO | 1700 | 10,530 | 10.9% | 11.3% | 31.6 | 10,317 | 6.8% |
| MOPSO | 2700 | 10,474 | 10.3% | 10.6% | 24.8 | 10,419 | 7.8% |

Result: the test is not passed. The gap is 8.6-10.9% (9.4-11.3% before), still above the 6.8-8.7% without storage, and the lowest cost beats the no-storage run of the same seed in only two of six runs. The starting point of the battery is not the cause.

What this means: the battery is worth 1.7% of the cost in the exact model, while the algorithms are 7-9% from the optimum even without it. The 24 extra variables enlarge the search space by 17%, and the benefit they offer is smaller than the gap the algorithms already have, so it is lost in it.

Revised recommendation:

- Use the exact-model results (Stage A) in the thesis. They stand on their own.
- Do not tune the metaheuristics further for storage. A repair that charges the battery in surplus hours would close the gap, but it would put the answer into the repair rather than test the algorithms.
- A 10-seed run on IEEE 30-bus 70% and NREL-118 50% / 70% would be valid as a fair comparison, and would be expected to show that the gap to the optimum widens when storage is added. Run it only if that finding is wanted in the thesis.

## 10-seed run (idle-start change removed)

IEEE 30-bus, 70% RE, deterministic, battery 10% / 4 h, all four algorithms, seeds 0-9, against the same seeds without storage. Full tables and tests: `storage_30_70_10seeds.md`; fronts: `fronts_storage_30_70_10seeds.json`. The idle-start lines were removed first; the only difference from `main` in the algorithm file is the one-line slice in `init_population`, and the three saved runs reproduce exactly.

| Algorithm | Cost gap, storage | Cost gap, none | Curtailment above floor, storage (MWh) | none | HV own frame, storage | HV common frame, storage | none |
|---|---|---|---|---|---|---|---|
| HADE-NS | 10.30% | 7.05% | 56.7 | 15.8 | 0.377 | 0.416 | 0.401 |
| NSGA-II | 11.18% | 7.85% | 59.8 | 13.5 | 0.322 | 0.359 | 0.370 |
| MOPSO | 10.73% | 7.69% | 27.7 | 0.7 | 0.514 | 0.563 | 0.496 |
| MOEA/D | 9.26% | 7.40% | 36.2 | 5.7 | 0.500 | 0.540 | 0.442 |

- All 40 runs are feasible.
- Relative to its own optimum, every algorithm is worse with storage on cost gap and on curtailment above the floor (Holm p = 0.0007 for all eight tests).
- In absolute terms the lowest curtailment falls for every algorithm (27.7-59.8 MWh with storage, against 65.2-80.3 MWh without), while the median lowest cost does not improve: it rises by 1.0-1.3% for HADE-NS, NSGA-II and MOPSO and is unchanged for MOEA/D ($10,379 in both), although the exact optimum is 1.7% lower.
- Hypervolume in a common frame rises significantly for MOPSO and MOEA/D, and not for HADE-NS and NSGA-II.
- Ranking with storage: HV MOPSO > MOEA/D > HADE-NS > NSGA-II (unchanged); cost gap MOEA/D > HADE-NS > MOPSO > NSGA-II (HADE-NS led without storage). MOEA/D is significantly better on cost than each of the other three; MOPSO and MOEA/D are tied on HV and curtailment and both beat HADE-NS and NSGA-II.
