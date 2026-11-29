# Closing checks: tuned NSGA-II on fresh seeds, and NREL-118 with the battery

Branch `param-check`. 160 runs, all feasible. Full tables and tests: `final_checks.md`; fronts: `fronts_final_checks.json`.

## Check 1: does tuned NSGA-II really tie HADE-NS?

The best NSGA-II setting of the parameter check (chosen on runs 0-9) was run on runs 10-29 and compared with default HADE-NS on the same 20 seeds (Mann-Whitney U, n = 20, Holm over the three cases).

| Case | Cost gap: tuned NSGA-II / HADE-NS | HV: tuned NSGA-II / HADE-NS | Result |
|---|---|---|---|
| IEEE 30-bus 70% | 1.83% / 1.71% (not significant) | 0.827 / 0.776 (NSGA-II significantly higher) | Tie on cost; tuned NSGA-II better on HV |
| NREL-118 70% | 0.10% / 0.01% (HADE-NS significantly better) | 1.286 / 1.325 (HADE-NS significantly higher) | HADE-NS better |
| IEEE 30-bus 70% + battery | 2.98% / 2.32% (HADE-NS significantly better) | 0.786 / 0.814 (HADE-NS significantly higher) | HADE-NS better |

- The fresh-seed medians of tuned NSGA-II are close to those on the tuning seeds (for example 1.76% -> 1.83% cost gap on IEEE 30-bus 70%), so the parameter-check result was not a selection artefact.
- On IEEE 30-bus 70% the tie holds on fresh seeds, and tuned NSGA-II has a significantly higher HV than default HADE-NS.
- On NREL-118 and with the battery, default HADE-NS stays significantly better on cost gap and HV.

## Check 2: NREL-118 70% with the battery

Battery 1,281 MW / 5,125 MWh (10% of peak, 4 h). Exact optimum: cost 8,969,489 -> 8,878,296 $/day (1.02% lower) and curtailment floor 9,588 -> 6,305 MWh with the battery. The price + battery encoding can represent it: construction 0.007% above on cost, exact on curtailment.

| HADE-NS (medians, 10 seeds) | original | original + battery | price | price + battery |
|---|---|---|---|---|
| Cost gap to own optimum | 2.93% | 3.86% | 0.01% | 0.65% |
| Lowest cost ($/day) | 9,232,673 | 9,220,747 | 8,970,603 | 8,935,646 |
| Lowest curtailment (MWh) | 10,579 | 8,517 | 9,588 | 6,402 |

Findings (Mann-Whitney U, Holm over the four algorithms):

1. **With the price encoding HADE-NS and MOEA/D use the battery.** HADE-NS: lowest cost down 34,957 $/day and lowest curtailment 9,588 -> 6,402 MWh (floor 6,305), both significant; MOEA/D: curtailment 9,588 -> 6,463 MWh (significant), cost down 18,109 $/day (not significant). HADE-NS captures about 38% of the battery's 91,193 $/day saving, MOEA/D about 20%. NSGA-II gets significantly worse with the battery; MOPSO does not change significantly.
2. **In the original encoding the battery lowers curtailment but not cost.** All four reach lower curtailment (significant), but none lowers its cost: HADE-NS's lowest cost is unchanged (not significant), the other three get significantly worse.
3. **The gap to the new optimum widens**, as on the IEEE 30-bus system: HADE-NS 0.01% -> 0.65%, MOEA/D 0.09% -> 0.91% (significant).
4. **Price + battery against original + battery:** HADE-NS and MOEA/D significantly better on every metric (HADE-NS cost gap 3.86% -> 0.65%, HV 0.462 -> 1.169). MOPSO and NSGA-II improve on cost only.
5. **Ranking with price + battery:** HADE-NS > MOEA/D > MOPSO > NSGA-II. HADE-NS is significantly better than NSGA-II and MOPSO on cost gap and HV, and than MOEA/D on curtailment; HADE-NS against MOEA/D is not significant on cost gap or HV.

## What changes in the conclusions

- **Ranking claim:** with the price encoding, default HADE-NS is best on NREL-118 and with the battery, also against a tuned NSGA-II. On IEEE 30-bus 70% without the battery a tuned NSGA-II matches it on cost and beats it on HV. The safe statement is "HADE-NS is the most reliable of the four across systems at default settings; NSGA-II can match it on the IEEE 30-bus system when its mutation index is tuned."
- **Storage claim, now on both systems:** in the original encoding the algorithms can use the battery to cut curtailment but not to cut cost; in the price encoding HADE-NS (both systems), MOPSO (IEEE 30-bus) and MOEA/D (NREL-118) use it for both, while capturing only part of its value (HADE-NS about 60% on IEEE 30-bus, 38% on NREL-118).
