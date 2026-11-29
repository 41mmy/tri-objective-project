# HADE-NS-LS (gradient local search): smoke test

Branch `hybrid-pilot`. IEEE 30-bus, deterministic, 30% and 70% RE, seeds of runs 0-2. Two settings, 12 runs in total (the limit). Full tables: `smoke_table.md`; plot: `fronts_smoke.png`.

## Recommendation: ADJUST once, otherwise NO-GO

The cost target is not met: the cost gap does not fall by 3 percentage points, it rises by 0.4 to 1.1. The local search does make HADE-NS reach the curtailment floor and raises its hypervolume to MOPSO's level, and it moves the middle of the front closer to the exact front, but neither end of the front is extended. One specific change is worth a further 6-run test (answer 5); if that fails, stop.

## What was built

- `simulation/moeld_hybrid.py`: new function `hade_ns_ls`, registered as "HADE-NS-LS". `hade_ns` and `moeld_algorithms.py` are untouched, and the original HADE-NS reproduces the saved v2 run (30%, seed 300) bit-for-bit.
- Black-box only: the local search calls `prob.evaluate` and `prob.repair` and nothing else. Gradients are forward differences with step 1e-4 of each variable's range (backward at an upper bound); one pass gives the gradient of all three objectives.
- Every evaluation is counted, including each finite-difference point, and every evaluated feasible point goes to the archive (the v2 rule).
- Local search every K = 15 generations from m = 3 archive points (lowest cost, lowest emission, one random), at most S = 3 steps each, backtracking over three step lengths (5%, 1.7%, 0.6% of range), a step accepted only if it is feasible and lowers the scalarised objective. Repair after every step.
- Weights from the point's position: w_k proportional to 1 / (t_k + 0.1), with t_k the point's normalised objective in the archive range. Reference point: archive minimum minus 10% of the range.
- Setting A: Tchebycheff, with a common descent direction for the active terms. Setting B: weighted sum, same K, m, S.
- An improved point replaces its start point in the population if it dominates it; if the start point is no longer in the population, it replaces a member it dominates.
- The Gaussian local search of HADE-NS is removed. The run stops when fewer than 80 evaluations remain.

## 1. Is the evaluation budget equal?

Yes. Budget 16,080; every run is within 0.45% below it.

| Setting | Total evaluations | DE | Local search | Generations (HADE-NS: 200) |
|---|---|---|---|---|
| A (Tchebycheff) | 16,027-16,073 | 10,320-11,200 | 4,829-5,707 (30-36%) | 128-139 |
| B (weighted sum) | 16,008-16,050 | 8,480-9,920 | 6,115-7,567 (38-47%) | 105-123 |

For reference, the saved HADE-NS runs used 16,132 and MOPSO 16,080.

## 2. Median cost gap on the same seeds: does it drop by 3 points?

No.

| RE | HADE-NS-LS A | HADE-NS-LS B | HADE-NS | MOPSO |
|---|---|---|---|---|
| 30% | 9.33% | 10.06% | 8.97% | 8.69% |
| 70% | 7.63% | 8.01% | 7.10% | 7.81% |

- Against HADE-NS the median gap is 0.4 to 1.1 points higher, not 3 lower. Seed by seed it is higher in all 12 runs (0.2 to 1.3 points).
- The low-cost end is not reached: at 30% no run of any algorithm has a point below $13,000. The lowest costs are $13,366-13,446 (A) and $13,408-13,516 (B), against $13,311-13,369 for HADE-NS and $13,279-13,329 for MOPSO; the exact minimum is $12,241.

## 3. Do HV and IGD+ improve?

HV improves clearly over HADE-NS; IGD+ does not change. The gain is not at the cost extreme.

| RE | Metric | HADE-NS-LS A | HADE-NS-LS B | HADE-NS | MOPSO |
|---|---|---|---|---|---|
| 30% | HV | 0.787 | 0.791 | 0.703 | 0.773 |
| 30% | IGD+ | 0.206 | 0.227 | 0.214 | 0.205 |
| 30% | Emission gap | 4.51% | 3.67% | 4.74% | 2.36% |
| 30% | Curtailment above floor (MWh) | 0.00 | 0.00 | 12.79 | 5.43 |
| 70% | HV | 0.730 | 0.730 | 0.605 | 0.745 |
| 70% | IGD+ | 0.212 | 0.219 | 0.202 | 0.218 |
| 70% | Emission gap | 3.55% | 3.33% | 4.45% | 1.81% |
| 70% | Curtailment above floor (MWh) | 0.00 | 0.00 | 15.73 | 1.06 |

- The median HV rises by 0.08 to 0.13 over HADE-NS, to about MOPSO's level (above it at 30%, below it at 70%). Seed by seed the rise is 0.06 to 0.21, positive in all 12 runs.
- Most of that comes from curtailment: the gradient steps take HADE-NS to the curtailment floor, which it missed by 13-16 MWh.
- The median emission gap falls by 0.2 to 1.1 points against HADE-NS (seed by seed 0.1 to 2.3) and stays above MOPSO's.
- In the plot, the middle of the front lies closer to the exact front than HADE-NS or MOPSO, but the front is narrower at both ends. That is why IGD+ does not improve.
- Runtime is lower (7-11 s against 18 s), because there are fewer DE generations.
- Three seeds are indicative only.

## 4. Feasibility problems?

None. All 12 runs are feasible and no archive point exceeds the tolerance. Finite-difference points are evaluated without repair; their violation stays below the 0.01 tolerance, so they count as feasible and may enter the archive, where they differ from their base point by 1e-4 of one variable's range.

## 5. Recommendation

ADJUST, one test, then decide.

- **Why the cost end did not move.** The weights of the lowest-cost point are not pure cost. That point is also at the lowest curtailment, so about half of its weight goes to curtailment, and its steps go to the floor instead of down in cost. In addition, only one of three searches starts from the lowest-cost point, with at most 3 steps, and a single accepted step is worth about 0.3-0.5% of cost on a single test point.
- **Proposed adjustment (scalarisation and S, K and m unchanged):** pure-objective weights for the two extreme points (cost only for the lowest-cost point, emission only for the lowest-emission point), position weights for the random point, and S = 6 for the two extreme points. This keeps the local search at roughly 40-50% of the budget.
- **Test:** the same 6 runs. Go to 10 seeds only if the median cost gap falls by at least 3 points against HADE-NS on the same seeds (to about 6.0% at 30% and 4.1% at 70%) and HV does not fall below the values above.
- **If it fails: NO-GO.** A few dozen finite-difference gradients per run, with a repair that is not an exact projection, cannot close a 7-9% gap on 144 variables, and spending more of the budget on them takes it from the DE search that provides the spread.
- **Not recommended now:** the full run (10 seeds, 3 RE levels, both modes) with setting A or B. It would show an HV gain over HADE-NS that comes mainly from curtailment, with a slightly worse cost gap.

## Follow-up: adjusted setting C (same 6 runs)

Change: the lowest-cost start point minimises cost alone and the lowest-emission start point minimises emission alone, each with up to 6 steps; the random point keeps position weights (weighted sum, 3 steps). K = 15, m = 3. Budget: 16,024-16,072 evaluations, local search 32-48%. The original HADE-NS still reproduces its saved run bit-for-bit.

| RE | Metric | HADE-NS-LS C | HADE-NS | MOPSO | Pass mark |
|---|---|---|---|---|---|
| 30% | Cost gap | 9.75% | 8.97% | 8.69% | about 6.0% |
| 30% | Emission gap | 2.61% | 4.74% | 2.36% | |
| 30% | HV | 0.807 | 0.703 | 0.773 | |
| 30% | IGD+ | 0.222 | 0.214 | 0.205 | |
| 70% | Cost gap | 7.80% | 7.10% | 7.81% | about 4.1% |
| 70% | Emission gap | 2.73% | 4.45% | 1.81% | |
| 70% | HV | 0.734 | 0.605 | 0.745 | |
| 70% | IGD+ | 0.216 | 0.202 | 0.218 | |

Result: the test is not passed. The cost gap is still 0.7-0.8 points above HADE-NS, with six cost-only steps per event from the lowest-cost point. The emission gap and HV improve a little more than with A and B; IGD+ does not improve.

Final recommendation: NO-GO for a full study of HADE-NS-LS as a cost-gap remedy. Finite-difference gradient steps through the repair do not move the cost end, in three different settings. What the pilot does establish, on 3 seeds: replacing about 40% of the DE budget with these steps brings HADE-NS to the curtailment floor and to MOPSO's hypervolume, without closing the gap to the exact front.
