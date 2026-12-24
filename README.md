# iMM776 — a genome-scale metabolic model of *Madurella mycetomatis*

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

The first genome-scale metabolic reconstruction of *Madurella mycetomatis*, the
principal agent of **eumycetoma** — a chronic, disfiguring subcutaneous
infection recognised by the WHO as a neglected tropical disease. No metabolic
model has previously existed for any eumycetoma agent.

| | |
|---|---|
| **Model** | iMM776 — 2,045 reactions, 1,817 metabolites, 779 genes, 7 compartments |
| **Growth** | 0.1386 h⁻¹ on a defined minimal medium |
| **Essential genes** | 161 predicted |
| **Validation** | 1.98-fold enrichment for true essentiality, Fisher exact **p = 2.78 × 10⁻⁵** |
| **Candidate targets** | 108 after removing close human orthologues |
| **Evidence-backed targets** | **3**, also detected in proteomics of infected tissue |
| **MEMOTE** | 69.7% |
| **Deposit file** | `model/model_v10_biomodels.xml` — valid SBML, 0 errors, 0 warnings |

## The three prioritised targets

Essential in the model, no close human orthologue, **and** detected by
published proteomics in grains taken from infected tissue:

| Protein | Enzyme | EC | Why it is credible |
|---|---|---|---|
| KXX73795.1 | Cobalamin-independent methionine synthase | 2.1.1.14 | Humans use the B12-dependent enzyme, so the fold is not shared |
| KXX76393.1 | Aspartate-semialdehyde dehydrogenase | 1.2.1.11 | Humans lack the aspartate pathway entirely |
| KXX76922.1 | Isocitrate lyase | 4.1.3.1 | Humans lack the glyoxylate cycle; a fungal virulence factor |

All three have high-confidence AlphaFold structures (mean pLDDT 96–97) with
pockets defined from UniProt-curated active sites.

## What is here

```
model/      model_v1 .. model_v10 (full curation history)
            model_v10_biomodels.xml   <- the deposit file
            docking_boxes.json, media definitions
mmycgem/    annotation, audit, media, biomass, essentiality modules
scripts/    reconstruction, docking and ligand-preparation pipeline
data/       gene table, orthologue maps, screening libraries
structures/ AlphaFold models for the three targets; corrected ASADH sequence
results/    every intermediate: essentiality, benchmarks, FROG, MEMOTE,
            gap-fill dossier, GPR audits, docking scores
docs/       reports for every phase, and the manuscript draft
deposit/    bio.tools entry and the submission guide
```

Start with `docs/manuscript-draft.md` for the whole story, or
`docs/target-prioritisation.md` for the targets alone.

## Reproducing it

```bash
conda env create -f environment.yml
conda activate mmyc-gem
bash scripts/fetch_data.sh          # genomes and reference proteomes
python scripts/run_phases_1_3.py    # reconstruct, gap-fill, curate
```

Docking needs an AutoDock Vina binary on the path:

```bash
python scripts/prep_ligands.py data/focused_library.json lig_out 0 1
bash scripts/run_dock.sh icl_A0A175VZY6 600 8 lig_out results/dock.tsv
```

Everything runs on a laptop. No HPC or GPU is required.

## Results worth knowing about, including the negative ones

**The virtual screen found nothing.** 217 approved anti-infectives were docked
against isocitrate lyase and no compound is nominated as a hit. Three findings
explain why, and they are reusable: the methionine synthase pocket scores
promiscuously (all five azoles tested score better there than anything scores
against isocitrate lyase, and azoles act on CYP51); coarse docking is
unreliable for flexible ligands (itraconazole moved 4.5 kcal mol⁻¹ between
exhaustiveness settings); and raw score and ligand efficiency rank the library
in opposite orders. Details in `docs/virtual-screening.md`.

**A gene model in the public annotation is wrong, and is corrected here.**
Aspartate-semialdehyde dehydrogenase is a truncated fragment in UniProt because
its 5′ end runs off the edge of a 62 kb scaffold. The more contiguous assembly
GCA_022530565.1 carries the region intact; spliced alignment recovers a
complete 362-residue, three-exon gene. The catalytic residues renumber from
Cys101/His198 to **Cys154/His251**. See `structures/ASADH_corrected.faa`.

**Automated EC-based GPR assignment manufactures false redundancy.** Lanosterol
14α-demethylase initially failed as a positive control because EC matching
produced `ERG11 or NCP1` — but those are an enzyme and its obligate reductase
partner, so the rule is `and`. An audit of 33 similar rules found that 28 of
the affected reactions have no GPR at all in the template; the effect on
essentiality is bounded at 9 genes of 779. See
`docs/gpr-and-gene-model-corrections.md`.

**MEMOTE's total score mixes network quality with annotation completeness.**
It fell from 69.5% to 29.2% when we moved to a *better* template, purely
because that template carries no SBO terms. Restoring annotation returned it to
69.7% with the network unchanged.

## Known limitations

- **The biomass objective function is carried over from *A. niger*.** No
  measured macromolecular composition exists for *M. mycetomatis*; published
  work on grains is qualitative. Essentiality calls were tested against
  perturbed coefficients (129 of 141 preserved), but this remains the model's
  largest assumption, and measuring the composition is the most valuable
  wet-lab experiment anyone could do here.
- **47 gap-filled reactions are inferences**, documented in a dossier rather
  than silently absorbed.
- **Sequence identity cannot settle selectivity.** The human-orthologue filter
  retains CYP51 at 36.3% identity and both fatty-acid synthase subunits with no
  detectable human hit at all — yet humans have FASN doing the same chemistry.
- **Cell wall and secondary metabolism are not represented**, so echinocandin
  targets and melanin synthesis fall outside the model.
- **Nothing here has been validated experimentally.**

## Citing

See `CITATION.cff`. A Zenodo DOI will be added on first release.

## Licence

MIT — see `LICENSE`.
