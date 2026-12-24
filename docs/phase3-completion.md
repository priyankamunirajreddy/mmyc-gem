# Phase 3 completion — curation of model v3

Run 2026-12-24, continuing from model v2. Three items were outstanding:
biomass, the 56 unjustified gap-filled reactions, and 57 unbalanced reactions.
Two are resolved as far as the data allows; one cannot be resolved at all, and
that is itself the finding.

## Model v3

| Property | v2 | **v3** |
|---|---|---|
| Reactions | 2,048 | 2,048 |
| Metabolites | 1,818 | 1,818 |
| Genes | 744 | **749** |
| Growth | 0.1387 | 0.1386 |
| Unbalanced reactions | 57 | **30** |
| Gap-filled reactions with no evidence at all | 56 | **47** |
| Essential genes | 141 / 744 (19.0%) | 146 / 749 (19.5%) |
| Candidate targets after human filter | 96 | **98** |

## 1. Gap-filled reactions — evidence recovered for 9 of 56

Each gap-filled reaction was re-examined against a relaxed homology search
(one-way best hit, any coverage) rather than the strict reciprocal-best-hit
rule used to build the model.

| Evidence class | Count |
|---|---|
| Weak homolog found — GPR restored, annotated as low confidence | **9** |
| No homolog at any threshold — remains a genuine gap | 47 |

Several of the nine are not weak at all: four sit at 75% identity with 100%
query coverage and were excluded only because the reciprocal-best-hit rule
rejected them, usually where a gene family makes the reciprocal direction pick
a different member. Each restored reaction carries a note in the SBML giving
the identity and coverage behind it, so the confidence travels with the model.

Output: `results/gapfill_evidence.tsv`.

The remaining 47 are real gaps. They are reactions the network needs for
growth but for which this organism shows no detectable homolog. Each is a
hypothesis: either the annotation is incomplete, or *Madurella* uses a
different route. Resolving them one at a time is manual work that no script
replaces.

## 2. Mass and charge balance — 27 of 57 fixed

Imbalances were classified, then repaired where the chemistry is unambiguous:
adding or removing water and protons in the reaction's own compartment, with
every fix verified to balance afterwards and rejected if it did not.

| Class | Count | Action |
|---|---|---|
| Proton and/or water only | 27 | **Fixed automatically** |
| Involve an R group (generic lipid formulas) | 21 | Left — an artefact of how the template represents lipid classes, not an error to repair here |
| Other element imbalances (C, N, S) | 9 | Left for manual curation |

Growth changed from 0.1387 to 0.1386, confirming the fixes were chemical
bookkeeping and not a change to the model's behaviour.

Outputs: `results/unbalanced_reactions.tsv` (all 57 classified),
`results/balance_fixes.tsv` (the 27 applied).

## 3. Biomass — no

There is no quantitative macromolecular composition for *Madurella
mycetomatis* in the literature. The published work on grain composition is
qualitative: grains contain melanin, proteins, lipids and heavy metals
(Ibrahim 2013, doi:10.1371/journal.pone.0057774, not read in full), and chitin
is present in the cell wall (van de Sande 2015,
doi:10.1371/journal.pntd.0004061, not read in full). No figures for protein,
carbohydrate, lipid, DNA or RNA mass fractions exist to build a biomass
reaction from.

Consequences, stated plainly so they end up in the manuscript rather than in a
reviewer's report:

- The biomass reaction remains *Aspergillus niger*'s, from iJB1325. Every
  coefficient is provenance class "related", none "measured".
- *A. niger* is a defensible donor — a filamentous ascomycete with a measured
  composition — and is a better one than yeast, but it is not this organism.
- Melanin is a documented major component of the grain and a candidate drug
  target pathway in its own right, and it is absent from the biomass reaction
  entirely. That is a known omission, not an oversight.
- The honest route to a measured biomass is an experiment: dry-weight
  fractionation of cultured mycelium. That is outside a computational project
  and belongs in the "future work" section.

What can be done without that data has been done: the ±20% coefficient
sensitivity on v2 showed the model stays viable in 10 of 10 perturbations and
that 129 of 141 essential genes hold across all of them, so the predictions do
not hinge on the exact coefficients even though the coefficients are borrowed.

## State of Phase 3

| Item | State |
|---|---|
| Gap-filling | Done |
| Media | Done |
| Mass/charge balance | 27 of 57 fixed; 21 are R-group artefacts; 9 need manual chemistry |
| Gap-fill evidence | 9 of 56 recovered and annotated; 47 remain genuine gaps |
| Biomass from this organism | **Impossible with existing data** — documented as a limitation and as future experimental work |
| Maintenance costs | Still *A. niger*'s |

Phase 3 is as complete as public data permits. The residue is not laziness or
missing compute: it is an organism nobody has measured.
