# Reconstruction route and template choice

This decision fixes the reaction namespace, the compartment structure and the
biomass starting point. Changing it later means redoing the curation, so it is
recorded here with reasons before any model is built.

## Decision

| Item | Choice | Reason |
|---|---|---|
| Draft reconstruction | **KBase / ModelSEED** (free web platform, runs the compute on their servers) | Fungal-capable, no local install, no HPC. The first *Treponema pallidum* model was drafted on KBase before manual curation, so the route has precedent in a published model of a hard organism |
| Not used for drafting | CarveMe | Built around bacterial templates; a fungal reconstruction from it needs more repair than it saves |
| Not used for drafting | RAVEN toolbox | The standard fungal route, but requires MATLAB, which is not available here |
| Curation and analysis | **cobrapy**, locally | Free, Python, runs on a laptop; no solver licence needed (GLPK ships with it) |
| Quality assessment | **MEMOTE**, plus FROG analysis | These are what referees of model papers now expect |
| Reference template for comparison | A curated Ascomycete model — Yeast8 (*S. cerevisiae*) and/or a published *Aspergillus* model | Closest well-curated relatives; used to sanity-check compartment assignment, biomass composition and central carbon pathways, not to copy wholesale |

## Compartments to be represented

| Compartment | Note |
|---|---|
| Cytosol | — |
| Mitochondrion | Required for respiration and TCA cycle |
| Peroxisome | Fungal beta-oxidation and the glyoxylate cycle |
| Extracellular | Exchange reactions define the medium |

Automated bacterial pipelines do not create these. Compartment assignment is
manual curation work and is the main reason a fungal model takes longer than a
bacterial one.

## Where each step runs

| Step | Runs on | Reason |
|---|---|---|
| Genome and proteome download | Windows | Simple download |
| Functional annotation (eggNOG-mapper) | **KBase, the eggNOG-mapper web service, or WSL2** | eggNOG-mapper and DIAMOND do not run natively on Windows |
| Draft reconstruction | KBase | As above |
| Curation, FBA, deletion scans, MEMOTE | Windows, in the conda environment | cobrapy and MEMOTE are pure Python and work natively |
| Virtual screening (later phase) | Windows, or WSL2 | AutoDock Vina has Windows builds |

## Open question to settle in Phase 1

Which published Ascomycete model to use as the comparison template. Decide
after seeing how complete the *M. mycetomatis* annotation is: a sparse
annotation argues for a closer relative with a well-curated model, even if that
model is smaller.

Record the final choice here, with the model's accession or DOI, before Phase 2
begins.
