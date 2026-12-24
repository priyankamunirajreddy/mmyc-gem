# Final computational state — model v4

Run 2026-12-24. This records where the project stands after the computational
work was taken as far as public data allows.

## Current model

`model/model_v4.xml` — *Madurella mycetomatis* genome-scale metabolic model.

| Property | Value |
|---|---|
| Reactions | 2,048 |
| Metabolites | 1,818 |
| Genes | 749 |
| Growth (minimal medium) | 0.1386 h⁻¹ |
| Template | *Aspergillus niger* iJB1325 |
| Confident orthologs behind it | 4,589 |
| Gap-filled reactions with no evidence | 47 |
| Unbalanced reactions | 30 (21 are R-group lipid artefacts) |
| **MEMOTE total** | **69.7%** |

## Model history

| Version | Template | Genes | Growth | Essential | Unbalanced | MEMOTE |
|---|---|---|---|---|---|---|
| v1 | Yeast8 | 573 | 0.0109 | 201 (35.1%) | 188 | 69.5% |
| v2 | iJB1325 | 744 | 0.1387 | 141 (19.0%) | 57 | 29.2% |
| v3 | iJB1325, curated | 749 | 0.1386 | 146 (19.5%) | 30 | — |
| **v4** | iJB1325, curated + annotated | 749 | 0.1386 | 146 (19.5%) | 30 | **69.7%** |

The v2 dip is instructive and belongs in the paper: switching to the better
template improved every biological measure while the MEMOTE score fell, purely
because iJB1325 carries no SBO terms and the renamed genes carried no
cross-references. Restoring those in v4 recovered the score without touching a
single reaction. A total MEMOTE score mixes network quality with annotation
completeness, and ranking models by it alone would have selected the worse
model.

## MEMOTE by section

| Section | v1 (yeast) | v2 (unannotated) | **v4** |
|---|---|---|---|
| Consistency | 50.3% | 54.2% | **54.4%** |
| Metabolite annotation | 72.5% | 61.6% | 65.5% |
| Reaction annotation | 70.8% | 47.4% | 59.7% |
| Gene annotation | 53.4% | 0.0% | 40.0% |
| SBO terms | 89.3% | 0.0% | **90.9%** |

Annotation added in v4: SBO terms on all 2,048 reactions (1,252 metabolic, 410
transport, 384 exchange/demand/sink, 2 biomass), all 1,818 metabolites and all
749 genes; NCBI protein accessions for 749 genes; *A. niger* ortholog
cross-references for 747; yeast ortholog cross-references for 444.

## FROG reproducibility set — complete

| File | Contents |
|---|---|
| `results/frog/01_objective.tsv` | Objective value and status |
| `results/frog/02_fva.tsv` | Flux variability, all reactions |
| `results/frog/03_gene_deletion.tsv` | All single gene deletions |
| `results/frog/04_reaction_deletion.tsv` | All single reaction deletions |

## Target shortlist

| Category | Count |
|---|---|
| Essential genes | 146 |
| Excluded — close human orthologue | 48 |
| **Candidate targets** | **98** |

`results/target_shortlist_v3.tsv`. Exclusions are listed with their reason
rather than removed. The shortlist includes the pentafunctional AROM protein
of the shikimate pathway, which is absent from humans and a long-established
antifungal target — a pipeline that missed it would be suspect.

## What is finished and what is not

| Item | State | Who |
|---|---|---|
| Annotation, orthology | Done | — |
| Draft reconstruction, gap-filling | Done | — |
| Media definitions | Done | — |
| Mass/charge balancing | As far as chemistry allows automatically | — |
| Gap-fill evidence classification | Done | — |
| MEMOTE, FROG, sensitivity | Done | — |
| Essentiality, human filter, shortlist | Done | — |
| 47 gap-filled reactions without evidence | Each needs manual judgment | You, with help |
| 9 non-R-group unbalanced reactions | Manual chemistry | You, with help |
| **Biomass from this organism** | **Impossible — no measurements exist** | Wet lab, future work |
| Maintenance costs | Still *A. niger*'s | Same limitation |
| Virtual screening | Not started — needs structures for the 98 targets | Can be automated |
| Cross-check against experimental fungal essentiality | Needs an external dataset | Retrievable |
| Manuscript | Not started | You |
| BioModels deposit, Zenodo, bio.tools | Not started | You — your accounts, your name |

## The honest ceiling

The computational work is close to its limit. What remains divides into three
kinds, and only one of them is a matter of more compute:

1. **Mechanical and automatable** — virtual screening, external essentiality
   comparison. Days of work, no judgment required.
2. **Judgment** — the 47 unevidenced reactions, the 9 chemistry fixes, and the
   manuscript. These need a person who can defend each decision.
3. **Impossible without an experiment** — the biomass reaction. No amount of
   computation substitutes for measuring what this organism is made of.

The model is a usable, reproducible, quality-scored resource with a defensible
target shortlist. It is not a finished paper, and the gap between those two is
mostly writing and judgment rather than code.
