# Model v2 — second template, and what it fixed

Run 2026-12-24. Phase 4 identified over-pruning as the root problem: too few
*Madurella* genes matched *Saccharomyces cerevisiae*, so the pruned network
lost its redundancy and half of modest biomass perturbations stopped growth.
This phase replaced the template.

## Template choice

*Aspergillus niger* iJB1325, a filamentous ascomycete like *Madurella* rather
than a budding yeast. It is heavily curated: built from 876 publications and
validated against 3,482 structural checks (Brandl 2018,
doi:10.1186/s40694-018-0060-7, not read in full). The strain CBS 513.88 version
was used, since its gene identifiers map cleanly to the RefSeq assembly
GCF_000002855.3 via `old_locus_tag`.

## Orthology — the template matters more than the method

| Measure | Yeast8 template (v1) | iJB1325 template (v2) |
|---|---|---|
| *M. mycetomatis* proteins with a hit | 3,360 | **7,242** |
| Reciprocal best hits | 2,369 | **5,142** |
| Confident orthologs (≥50% coverage both ways) | 1,915 | **4,589** |
| Median identity of RBH | 42.8% | **50.6%** |
| Template metabolic genes with an ortholog | 626 / 1,143 (54.8%) | **796 / 1,373 (58.0%)** |

## The two models side by side

| Property | v1 (yeast template) | v2 (*A. niger* template) |
|---|---|---|
| Reactions | 3,204 | 2,048 |
| Metabolites | 2,748 | 1,818 |
| Genes | 573 | **744** |
| Growth | 0.0109 | **0.1387** |
| Gap-filled reactions without gene evidence | 58 | **56** |
| Mass/charge unbalanced reactions | 188 | **57** |
| Reactions with a metabolite lacking a formula | 18 | **13** |
| Essential genes | 201 / 573 (35.1%) | **141 / 744 (19.0%)** |
| Biomass perturbations (±20%) leaving a viable model | 5 / 10 | **10 / 10** |
| Essential genes robust across all viable perturbations | 193 / 201 | **129 / 141** |
| MEMOTE total | **69.5%** | 29.2% |

Everything biological improved. 19% essential genes is in the normal range for
a curated genome-scale model, where 35% was not, and the knife-edge
feasibility is gone: every perturbation that killed v1 leaves v2 growing.

## The MEMOTE score went down, and why that is not a contradiction

| MEMOTE section | v1 | v2 |
|---|---|---|
| Consistency | 50.3% | **54.2%** |
| Metabolite annotation | 72.5% | 61.6% |
| Reaction annotation | 70.8% | 47.4% |
| Gene annotation | 53.4% | **0.0%** |
| SBO term annotation | 89.3% | **0.0%** |

The drop is entirely metadata, not network quality. Consistency — the section
that measures whether the model is a sound stoichiometric network — improved.
The two zeroes have mechanical causes: iJB1325 carries no SBO terms where
Yeast8 does, and the *Madurella* gene identifiers that replaced the *A. niger*
ones carry no database cross-references. Both are fixable by annotation work
that touches no reaction, and doing so should lift v2 above v1's 69.5%.

The lesson worth recording: a MEMOTE score mixes network quality with
annotation completeness, so comparing two models by total score alone would
have led to keeping the worse model.

## Target shortlist

Essential genes from v2, filtered against the human proteome (≥40% identity,
e ≤ 1e-10, ≥50% query coverage):

| Category | Count |
|---|---|
| Essential genes | 141 |
| With a close human orthologue — excluded | 45 |
| **Candidate targets** | **96** |

Output: `results/target_shortlist.tsv`, with the exclusion reason on every row
rather than silently dropped.

As a sanity check, the shortlist contains the pentafunctional AROM protein
(EC 1.1.1.25, 2.5.1.19, 2.7.1.71, 4.2.1.10, 4.2.3.4), the shikimate pathway
enzyme absent from humans and a long-standing antifungal target. A pipeline
that missed it would be suspect.

These are predictions from a model whose biomass reaction still comes from
another organism. They are a ranked starting point for curation, not targets.

## What this leaves

| Item | State |
|---|---|
| Template replaced, network rebuilt | Done |
| Essentiality plausible and robust | Done |
| Target shortlist with human filter | Done |
| SBO terms and gene cross-references | **Missing — the whole MEMOTE gap** |
| Biomass from *M. mycetomatis* data | Still *A. niger*'s |
| 56 gap-filled reactions | Still unjustified individually |
| 57 unbalanced reactions | Down from 188, still to fix |
| FROG set | Objective only |
| Virtual screening | Not started |

Next in order of value: annotation metadata (mechanical, large MEMOTE gain),
then the biomass reaction (literature work), then individual justification of
the gap-filled reactions.
