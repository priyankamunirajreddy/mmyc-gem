# mmyc-gem

Genome-scale metabolic model of *Madurella mycetomatis*, the principal
causative agent of eumycetoma, with metabolism-derived prioritisation of
antifungal targets.

**Status:** Phase 0 — setup. No model exists yet.

## Why

Eumycetoma is a WHO-recognised neglected tropical disease treated with
prolonged antifungal therapy combined with surgery, with limited success.
Published computational work on *M. mycetomatis* is target-centric (kinome
ranking, CYP51 homology modelling and docking). No genome-scale metabolic
model of this organism has been published — see `docs/novelty-check.md` for
the searches behind that claim and the date they were run.

## What this repository will contain

| Path | Contents |
|---|---|
| `data/raw/` | Downloaded genome and proteome. **Read-only — never edit.** |
| `data/annotation/` | Functional annotation output, EC-number table, human-orthologue flags |
| `model/` | Draft and curated SBML models, each committed with the script that produced it |
| `notebooks/` | Reconstruction, curation and analysis notebooks |
| `scripts/` | Reproducible pipeline steps |
| `results/` | Essentiality tables, quality reports, target shortlist |
| `docs/` | Novelty check, template choice, provenance, phase plan |

## Planned outputs

| Artefact | Destination |
|---|---|
| Curated SBML model | BioModels (MODEL accession) |
| Pipeline and curation scripts | This repository, tagged release → Zenodo DOI |
| Annotation table, biomass derivation, media definitions | Zenodo dataset |
| Quality report (MEMOTE, FROG) | `results/`, and the paper's supplement |
| Manuscript | Preprint, then PLOS NTDs or mSystems |

## Reproducibility rules

1. `data/raw/` is never edited. Every file there is recorded in
   `docs/provenance.md` with its accession, version, download date and
   checksum.
2. Every model version is committed together with the script or notebook that
   produced it. BioModels curation requires that published results be
   reproducible from the submitted model.
3. Every gap-filled reaction and every biomass coefficient is recorded with its
   source, in `docs/` or in the curation notebook.
4. Predictions are reported as predictions. Nothing in this repository is
   experimentally validated.

## Setup

See `docs/phase-plan.md` for the full plan and `environment.yml` for the
analysis environment. Note that some pipeline tools do not run natively on
Windows; `docs/template-choice.md` records which steps run where.

## Licence

MIT — see `LICENSE`.
