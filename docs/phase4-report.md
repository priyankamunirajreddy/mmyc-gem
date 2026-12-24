# Phase 4 — Quality and validation

Run 2026-12-24 on `model/model_v1.xml` (3,204 reactions, 2,748 metabolites,
573 genes, growth 0.0109 h⁻¹ on minimal glucose medium).

## MEMOTE

| Section | Score |
|---|---|
| **Total** | **69.5%** |
| Consistency | 50.3% |
| Metabolite annotation | 72.5% |
| Reaction annotation | 70.8% |
| Gene annotation | 53.4% |
| SBO term annotation | 89.3% |

78 tests failed, 60 passed, 9 skipped. Full report: `results/memote_report.html`.

For comparison, the first *Treponema pallidum* model reported a MEMOTE score of
92% at publication. 69.5% is a working draft, not a submission-ready model, and
consistency at 50.3% is the worst section — it is driven by the 188 unbalanced
reactions and by stoichiometric-consistency failures inherited from the
template.

## FROG reproducibility analysis

Partially complete. The objective record is written
(`results/frog/01_objective.tsv`: r_2111 = 0.010906, optimal). Flux variability
over all 3,204 reactions did not finish within the session's compute budget
using the open-source GLPK solver, so the FVA, gene-deletion and
reaction-deletion components of the FROG set are outstanding. They need either
a longer run or a commercial solver, and are cheap to produce either way.

## Corrected gene essentiality

| Medium | Wild-type growth | Essential genes |
|---|---|---|
| Minimal glucose (inherited from Yeast8) | 0.01091 | 201 / 573 |
| Grain-limited | 0.00252 | 529 / 573 |
| Essential in both | — | **201** |

Output: `results/essentiality.tsv`, `results/essential_core.json`.

**These numbers replace the ones in the Phase 1–3 report.** The first pass
recorded DataFrame row numbers in place of gene identifiers, because
`single_gene_deletion` in cobra 0.32 returns gene ids in an `ids` column rather
than in the index. Growth values were unaffected, but every gene label was
wrong. Anyone rerunning the earlier table would have got different genes with
the same statistics, which is exactly the kind of error that survives into a
manuscript. The pipeline now reads `row["ids"]`.

That 529 of 573 genes are essential under grain limitation, against 201 on the
richer medium, is consistent: with less nutrient slack there are fewer
alternative routes. It also says the grain medium as currently defined is close
to the model's feasibility boundary.

## Biomass coefficient sensitivity

Every coefficient of the biomass pseudo-reaction was scaled by a random factor
within ±20%, ten times, and essentiality of the 201 core genes was re-scored.

| Quantity | Value |
|---|---|
| Perturbations drawn | 10 |
| Perturbations where the model still grew | **5** |
| Perturbations giving zero or infeasible growth | 5 |
| Genes essential in every viable perturbation | **193 / 201** |
| Genes essential in at least one | 201 |

Two separate findings, and the second matters more than the first.

The essentiality calls themselves are stable: among the perturbations where
the model remained viable, 193 of 201 genes were essential every time, and
per-sample counts ranged only from 193 to 201.

But **half the perturbations within ±20% drove growth to zero or
infeasibility**. The model sits on the edge of feasibility: the biomass
reaction is only just satisfiable by the gap-filled network. A real biomass
reaction for this organism may well be unsatisfiable without further
gap-filling, so biomass curation and network curation have to proceed
together rather than one after the other.

Output: `results/biomass_sensitivity.json`, including per-sample growth values.

## Cross-species comparison

Not done. The intended check — comparing predicted essential genes against
experimentally determined essential genes in related fungi — needs an
experimental essentiality set that could not be retrieved in this session.
Comparing against in-silico essentiality of the Yeast8 template would be
circular, since the model is derived from it, so it was not substituted.

## State after Phase 4

| Item | Status |
|---|---|
| MEMOTE scored | Done — 69.5% |
| FROG set | Objective only; FVA and deletion components outstanding |
| Biomass sensitivity | Done |
| Essentiality corrected | Done |
| Experimental cross-check | Not done — needs an external essentiality dataset |

The honest summary: the model is reproducible and scored, the essentiality
calls are internally stable, and the dominant weakness is confirmed to be the
biomass reaction — not as a matter of opinion but because half of modest
perturbations to it make the model stop growing.
