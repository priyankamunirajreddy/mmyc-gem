# Structures for the three prioritised targets

Retrieved 2026-12-24 from AlphaFold DB (model version 6). No homology
modelling was needed — all three proteins already have predicted structures.

## What was retrieved

| Target | UniProt | Protein | Residues | Mean pLDDT | Very high (≥90) |
|---|---|---|---|---|---|
| KXX73795.1 | A0A175VRB1 | 5-methyltetrahydropteroyltriglutamate–homocysteine S-methyltransferase (cobalamin-independent methionine synthase) | 768 | 96.7 | 93% |
| KXX76393.1 | A0A175VYF7 | Aspartate-semialdehyde dehydrogenase | 309 | 97.4 | 97% |
| KXX76922.1 | A0A175VZY6 | Isocitrate lyase | 548 | 96.1 | 93% |

Files: `structures/AF-<accession>-F1-v6.pdb`.

Confidence is high enough for structure-based work: AlphaFold's own guidance
treats pLDDT above 90 as suitable for reasoning about side-chain positions, and
all three models sit there across almost the whole chain.

UniProt independently assigns the same EC numbers that the orthology pipeline
assigned from yeast (2.1.1.14, 1.2.1.11, and isocitrate lyase). That is an
external check on the annotation, arrived at by a different route.

## A problem found in one of the three

**A0A175VYF7 (aspartate-semialdehyde dehydrogenase) is flagged `Fragment` by
UniProt.** The gene model is incomplete. Fungal ASADH is typically ~360
residues; this entry is 309.

Both catalytic residues fall inside the modelled region (Cys101, the
acyl-thioester intermediate, and His198, the proton acceptor), so the chemistry
is represented. But a fragment cannot be docked honestly: the missing terminus
may contribute to the pocket, and a high AlphaFold confidence score describes
how well the *given sequence* folds, not whether the sequence is complete.

Consequence: **this target is excluded from docking** until its gene model is
corrected. It stays on the target list — the metabolic and proteomic evidence
for it is unaffected — with the gene model noted as work to do. Correcting it
means re-predicting the gene from the genomic scaffold, which is a separate
piece of work.

This is exactly the sort of error that only appears when predictions are taken
to the next stage. It is reported rather than absorbed.

## Pocket definitions for the two that proceed

UniProt supplies curated active and binding sites, so docking can be targeted
rather than blind.

**Methionine synthase (A0A175VRB1)** — active site His705 (proton donor).
Binding sites: 19, 120, 441–443, 494, 525–526, 571, 609, 652, 654, 663, 676,
737. Two domains: MetE N-terminal (4–318) and MetE C-terminal (436–759); the
catalytic zinc site and substrate pocket sit in the C-terminal domain.

**Isocitrate lyase (A0A175VZY6)** — active site Cys215 (proton acceptor).
Binding sites: 106–108, 177, 216–217, 252, 434–438, 468.

Both pockets are defined by curated residue positions, which gives a real box
centre instead of a guess.

## What this stage establishes

Two of the three top targets have high-confidence structures with curated
pockets and are ready for screening. The third has a structure but an
incomplete gene model, and is held back. Nothing here says anything about
whether a compound will bind — that is the next stage.
