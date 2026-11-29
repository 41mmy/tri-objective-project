## 7. Go / no-go

All numbers below are from this pilot (IEEE 30-bus, Deterministic, 10 seeds, synthetic coefficients).

**1. Is the valve-point term significant? Yes.**
It is 5.9% / 7.2% / 7.0% of the cost at the convex QP optimum (30 / 50 / 70% penetration) and 4.6-7.7% of the
cost at the algorithms' own lowest-cost solutions. It changes the landscape a lot for the metaheuristics: their
median cost gap to the lower bound roughly doubles, from 7.0-10.0% in the convex runs (same seeds) to
15.7-18.8% here.

**2. Is the lower-upper bracket tight enough (< ~3%)? No.**
The bracket is 4.25% / 4.84% / 4.65%. The best upper bound always comes from the multistart local search, never
from a pilot run. If a reference with a known gap is required, an exact global method is needed for one or two
cases (for example a piecewise-linear MILP/MIQP of the |sin| term); the present bracket cannot say whether a
remaining gap is the algorithm's or the bound's.

**3. Do the rankings change? Hypervolume: no. Cost and IGD+: yes, against HADE-NS.**
- HV: identical order in all three scenarios, MOPSO > MOEA/D > HADE-NS > NSGA-II (convex and valve-point).
- Cost gap: HADE-NS falls from 1st to 4th at 50% and 70% (3rd -> 3rd at 30%); MOPSO rises (2 -> 1, 3 -> 2, 3 -> 1).
- IGD+: HADE-NS falls (2 -> 3, 3 -> 4, 1 -> 4); MOPSO rises at 30% and 70%.
- HADE-NS does not gain from the non-convex cost on any metric.
- With n = 10 most cost differences are not significant at 30% and 50% (see section 5); at 70% they mostly are.

**4. All runs feasible? Yes, 120/120.** No algorithm is broken by the change; evaluation counts equal the main
study (16,080; HADE-NS 16,132; MOEA/D 16,068). The convex code path is unchanged: three saved runs of
`fronts_30_unified_v2.json` re-ran bit-identically with the modified code.

**5. Wall time for a full run.**
The pilot took 14.4 min for 120 runs on 6 workers. A full IEEE 30-bus experiment (30 seeds, 3 scenarios, both
modes, 720 runs) is about 1.5 h on this machine. NREL-118 would take about as long as the convex NREL-118 run
(roughly 3 h here), but it has no valve-point coefficients: synthetic ones would be needed for 54 units.
The reference calculation (20 local searches per scenario) took about 25 min for the three scenarios.

**6. Recommendation: NO-GO for a full run as configured; ADJUST first if the non-convex case is wanted.**

Why not run it as it is:
- A full run would repeat at n = 30 what the pilot already shows: the same HV order, and no gain for HADE-NS.
- The metaheuristics are far from good solutions on this variant. Their best run in any scenario
  (14,018 / 12,553 / 11,044) is 9-10% above the local-search solution (12,761 / 11,384 / 10,114), and even the
  worst feasible local search from a random start (13,450 / 11,717 / 10,517) beats the best metaheuristic run
  in every scenario. So the
  non-convex cost does not make the metaheuristics competitive here; a QP solve followed by a local search does
  much better at a fraction of the evaluations. The experiment would not support "metaheuristics are needed for
  the non-convex case".
- The coefficients are synthetic, and the reference bracket (4.3-4.8%) is wider than the 3% target.

What to change before any full run (in this order):
1. Get a tight reference for at least one scenario with an exact global method (piecewise-linear MILP/MIQP),
   so that gaps can be stated against a known optimum.
2. Decide what the experiment is for. If it is to show that the ranking is stable under a non-convex cost, the
   pilot already shows that for HV; a short, clearly labelled robustness note (n = 10, synthetic coefficients)
   may be enough. If it is to show an advantage of metaheuristics, the evaluation budget is the obstacle
   (the convex budget test left 4.6-8.2% at 16x the budget), and this pilot does not suggest that advantage exists.
3. Use published coefficients if a data set matching the cost data can be found; none was found for the
   Alsac-Stott cost data used here (the published IEEE 30-bus valve-point case covers units 1-2 only and
   changes their quadratic coefficients).
