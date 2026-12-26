# iMM1140 — genome-scale metabolic models of four eumycetoma agents

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

The first genome-scale metabolic reconstructions of the fungi that cause
**eumycetoma** — a chronic, disfiguring subcutaneous infection recognised by the
WHO as a neglected tropical disease. No metabolic model has previously existed
for any eumycetoma agent.

| | |
|---|---|
| **Model** | iMM1140 — 2,184 reactions, 1,782 metabolites, 1,140 genes, 7 compartments |
| **Growth** | 0.1884 h⁻¹ on a defined minimal medium |
| **Essential genes** | 106 (9.3%) |
| **Validation** | **2.44-fold** enrichment for true essentiality, precision 0.558 vs 0.228 base rate, n = 473, Fisher exact **p = 8.02 × 10⁻⁷** |
| **Candidate targets** | 71 after removing close human orthologues |
| **Pan-species targets** | **2**, conserved across all four agents and robust to every test applied |
| **Retrospective validation** | the model's gene-redundancy structure reproduces the published *in vivo* outcome of two melanin-pathway inhibitors |
| **MEMOTE** | 70.1% |
| **Deposit file** | `model/model_iMM1140_biomodels.xml` — valid SBML, **0 errors, 0 warnings** |

Models of *M. fahalii*, *M. pseudomycetomatis* and *Scedosporium apiospermum*
are included in `comparative/`.

## The prioritised targets

Essential in the model, no close human orthologue, **and** detected by published
proteomics in grains taken from infected tissue:

| Protein | Enzyme | EC | Standing |
|---|---|---|---|
| KXX73795.1 | Cobalamin-independent methionine synthase | 2.1.1.14 | **Pan-species.** Humans use the B12-dependent enzyme, so the fold is not shared. Not gap-attributable |
| KXX76393.1 | Aspartate-semialdehyde dehydrogenase | 1.2.1.11 | **Pan-species.** Humans lack the aspartate pathway entirely. Not gap-attributable |
| KXX76922.1 | Isocitrate lyase | 4.1.3.1 | *M. mycetomatis*-specific. Dispensable in the other three agents, and its essentiality is sensitive to reconstruction completeness |

A fourth target comes from the melanin extension:

| KXX74649.1 | Scytalone dehydratase | 4.2.1.94 | Single-copy in all four agents, essential for pigment, no detectable human homologue, existing chemical matter |
|---|---|---|---|

Selectivity for all four rests on **absence from the human proteome** — none
returns any hit against 137,108 human proteins even at e ≤ 10 — not on sequence
identity. See `docs/selectivity-analysis.md` for why identity is the wrong
instrument.

## What is here

```
model/        model_iMM1140.xml            <- the model of record
              model_iMM1140_biomodels.xml  <- the deposit file (0 errors, 0 warnings)
              memote_iMM1140.html
              model_v1 .. model_v10        (full curation history)
comparative/  four species models, paralogue-aware reconstruction,
              direct-orthology core target sets, melanin extension,
              gap-fill evidence dossier, FROG outputs, benchmark comparisons
cyp51/        azole pocket definition and the human comparison
mmycgem/      annotation, audit, media, biomass, essentiality modules
scripts/      reconstruction, docking and ligand-preparation pipeline
data/         gene table, orthologue maps, screening libraries
structures/   AlphaFold models; corrected ASADH sequence
results/      essentiality, benchmarks, GPR audits, docking scores
docs/         reports for every phase, and the manuscript draft
deposit/      bio.tools entry and the submission guide
```

Start with `docs/manuscript-draft.md` for the whole story, or
`docs/final-model-iMM1140.md` for the model alone.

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

**The model predicted which of two melanin-pathway drug targets would work.**
Scytalone dehydratase is single-copy in all four agents and essential for
pigment; trihydroxynaphthalene reductase has two co-orthologues in all four and
is dispensable. In infected larvae, a scytalone dehydratase inhibitor increased
survival and synergised with itraconazole, while two reductase inhibitors
decreased it. The model was built from sequence, without reference to that
experiment, and the discriminating variable is gene copy number — which a
reciprocal-best-hit reconstruction cannot measure. It is one concordant case,
not a benchmark; the caveats are stated in
`docs/melanin-extension-and-validation.md`.

**Reciprocal best hits is blind to gene duplication.** *M. fahalii* carries two
CYP51 copies and resists itraconazole; the earlier model captured one. The
paralogue-aware reconstruction recovers both, the rule becomes `or`, and neither
copy is essential alone — reproducing the published resistance mechanism.

**The virtual screen found nothing, and explains why.** The complete approved
small-molecule library (1,489 compounds) was docked against isocitrate lyase with
no hit. The top of the ranking is dominated by small carboxylic acids and
catechols; citric acid, a substrate isomer, ranks 15 of 1,471 from a pocket
defined without reference to substrate chemistry; molecules of ≤ 16 heavy atoms
are enriched 2.83-fold in the top 50 after size correction
(p = 4.6 × 10⁻⁷). Repurposing libraries contain nothing shaped like isocitrate.

**Docking does not transfer between orthologues with identical pockets.** Pocket
residues are 11/11 and 14/14 identical between *M. mycetomatis* and
*S. apiospermum*, yet Spearman ρ of docking ranks is 0.572 and 0.729 — lower
than the method's own sampling noise. We predicted otherwise and were refuted by
our own data.

**A gene model in the public annotation is wrong, and is corrected here.**
Aspartate-semialdehyde dehydrogenase is a truncated fragment in UniProt because
its 5′ end runs off the edge of a 62 kb scaffold. Spliced alignment against the
contiguous assembly recovers a complete 362-residue, three-exon gene; the
catalytic residues renumber from Cys101/His198 to **Cys154/His251**.

**The mm55 annotation is missing roughly a thousand genes.** 94.2% of mm55
proteins have an *M. fahalii* homologue, but only 83.7% of *M. fahalii* proteins
have an mm55 one. Of six universally conserved enzymes, mm55 has one and the
three better-assembled genomes have five or six. This is the justification for
gap-filling, and the same failure mode that truncated ASADH.

**Automated EC-based GPR assignment manufactures false redundancy.** Lanosterol
14α-demethylase initially failed as a positive control because EC matching
produced `ERG11 or NCP1` — an enzyme and its obligate reductase partner, so the
rule is `and`.

**MEMOTE's total score mixes network quality with annotation completeness.** It
fell from 69.5% to 29.2% when we moved to a *better* template, purely because
that template carries no SBO terms.

## Known limitations

- **The biomass objective function is carried over from *A. niger*.** No
  measured macromolecular composition exists for *M. mycetomatis*. Essentiality
  calls were tested against perturbed coefficients (129 of 141 preserved), and
  two *A. niger*-only components were found and removed during this work. It
  remains the model's largest assumption.
- **6.6% of essential calls are reconstruction artefacts**, down from 14.3%.
  Isocitrate lyase is among them, which is why it has been demoted.
- **The proteomic overlap is not statistically enriched** (p = 0.426) and is
  reported as a filter, not as evidence.
- **No genetic validation is possible in this organism at present** — there is
  no established transformation system. The validation here is retrospective.
- **Docking used a rigid receptor.**
- **Two species could not be docked** — no AlphaFold models for *M. fahalii*'s
  target orthologues, and *M. pseudomycetomatis*'s are not in UniProt.
- **MEMOTE's remaining deficit is inherited** from the template's unbalanced
  reactions and annotation gaps. No identifier in this model was written without
  being looked up.

Two claims in earlier versions of this repository were wrong and are corrected
rather than quietly removed: cell wall and secondary metabolism **are**
represented, and sequence identity does **not** establish CYP51 selectivity.

## Citing

See `CITATION.cff`. The Zenodo DOI is added on release.

## Licence

MIT — see `LICENSE`.
