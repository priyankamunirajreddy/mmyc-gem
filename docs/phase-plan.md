# Phase plan

Each phase has a gate. Do not begin the next phase until the gate passes.
Estimated durations assume steady part-time work.

## Phase 0 — Setup (week 1)

| Task | Output | Status |
|---|---|---|
| Record the novelty check | `docs/novelty-check.md` | Done, 2026-12-24 |
| Choose the reconstruction route and template | `docs/template-choice.md` | Decided; comparison template to confirm in Phase 1 |
| Create repository skeleton, licence, citation file | This repository | Done |
| Download genome and proteome, record provenance | `data/raw/`, `docs/provenance.md` | **To do** |
| Create the analysis environment | `environment.yml` | File written; environment to create |

**Gate:** `import cobra` succeeds, genome on disk, provenance recorded.

## Phase 1 — Annotation (weeks 2–3)

| Task | Tool |
|---|---|
| Functional annotation of the proteome | eggNOG-mapper (web service, KBase or WSL2) |
| Map proteins to EC numbers, KO terms, orthologues | Script in `scripts/` |
| Identify transporters | TCDB homology search |
| Flag genes with close human orthologues | DIAMOND against the human proteome |
| Confirm the comparison template model | Append to `docs/template-choice.md` |

**Gate:** an EC-annotated gene table with a human-orthologue column, in
`data/annotation/`.

## Phase 2 — Draft reconstruction (weeks 4–5)

| Task |
|---|
| Generate the draft model from the annotation on KBase |
| Set compartments: cytosol, mitochondrion, peroxisome, extracellular |
| Export `model/draft_v0.xml`, committed with the script that produced it |

**Gate:** the model loads in cobrapy without errors.

## Phase 3 — Curation (weeks 6–12)

The long phase. Budget double whatever you first estimate.

| Task | Note |
|---|---|
| Build the biomass reaction; document every coefficient's source | The weakest point of the project; a referee checks it first |
| Set growth- and non-growth-associated maintenance | Needed for realistic flux |
| Define two media: rich, and nutrient-limited representing the grain | Essentiality is condition-dependent |
| Gap-fill until growth is non-zero on a defined medium | Record every added reaction and the reason |
| Mass- and charge-balance all reactions; audit blocked reactions | Quality scoring depends on it |

**Gate:** non-zero growth on a defined medium, no unbalanced reactions.

## Phase 4 — Quality and validation (weeks 13–15)

| Task | Output |
|---|---|
| MEMOTE scoring | Score reported in `results/` and in the paper |
| FROG reproducibility analysis | Report in `results/` |
| Biomass sensitivity analysis | Which essentiality calls survive coefficient changes |
| Compare predicted essentiality with experimentally determined essential genes in related fungi | Independent support |

**Gate:** MEMOTE score recorded; sensitivity analysis identifies the robust
predictions.

## Phase 5 — Analysis (weeks 16–20)

| Task | Output |
|---|---|
| Single- and double-gene deletion scans, both media | Ranked essentiality lists |
| Flux variability analysis | Reactions carrying obligatory flux |
| Filter out targets with close human orthologues | Druggable shortlist |
| Cross-check against the published kinome and CYP51 predictions | Agreement and disagreement table — a result in its own right |
| Virtual screening of top targets against open compound libraries | Ranked hits, labelled as predictions |

**Gate:** a target shortlist where every entry carries stated evidence and
stated uncertainty.

## Phase 6 — Release and write-up (weeks 21–26)

| Task | Destination |
|---|---|
| Submit the curated SBML model | BioModels → MODEL accession |
| Tag a release and mint a DOI | GitHub → Zenodo |
| Register the tool | bio.tools, WorkflowHub |
| Deposit annotation table, biomass derivation, media definitions | Zenodo dataset |
| Write the manuscript | Preprint, then PLOS NTDs or mSystems |
| Share the target list with MycetOS | Community uptake |

**Gate:** accession in hand, preprint posted.

## Scope boundaries — fixed, to prevent drift

Not in this project: wet-lab validation; new sequencing; molecular dynamics;
any claim that a predicted target is validated; host or host–pathogen
modelling, which would need data that does not exist.

## Risks and responses

| Risk | Response |
|---|---|
| Model will not grow after gap-filling | Reduce to a core biomass, grow that, then add components back |
| Annotation too sparse for a usable draft | Transfer annotations by orthology from a related Ascomycete, and declare it |
| Someone publishes the model first | The novelty check is dated; pivot to a comparative second-organism arm, which keeps most of the work |
| Essentiality predictions look implausible | Report them with the sensitivity analysis; do not tune until they look agreeable |
