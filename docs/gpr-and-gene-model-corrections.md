# GPR audit and a corrected gene model

Run 2026-12-24. Models v8, v9 and v10; corrected ASADH gene model.

## The 33 "suspect OR" GPRs: the diagnosis was wrong, and the real cause is worse

After the CYP51 fix, 33 further EC-assigned `or` rules were flagged as possible
`and` errors. Checking them against the *A. niger* template settled it:

| Template logic for those 33 reactions | Count |
|---|---|
| **No GPR at all** | **28** |
| Single gene | 4 |
| `or` | 1 |
| `and` | 0 |

So these were not `or`-versus-`and` mistakes. **EC-based assignment invented
multi-gene `or` rules for reactions the template deliberately left ungenned** —
the same root cause as CYP51, which was a gap-filled reaction with no GPR.
Checking the orthologues in yeast-GEM agreed: for 31 of the 33, the orthologues
catalyse *different* reactions in yeast, meaning EC matching attached genes to a
reaction they do not catalyse.

### How much does it matter? Bounded, and small

Two extremes were computed on model v7:

| Treatment | Essential genes |
|---|---|
| All 33 GPRs stripped (faithful to the template) | 157 |
| As published (`or`) | 157 |
| All 33 forced to `and` (maximum interdependence) | 166 |

**At most 9 genes out of 776 — 1.2% — depend on how these rules are written,**
and no gene loses essentiality when they are stripped. The ambiguity is real
but its effect is bounded and quantified rather than unknown.

Only 2 of the 33 have positive evidence for `and`: r107 (β-ketoacyl-ACP
synthase; yeast-GEM places YER061C and YKL192C in one complex) and r2363
(hydroquinone oxygenase; a six-gene yeast complex). **Those two were changed to
`and` (model v8); the other 31 were left as they are and flagged**, because
inventing `and` rules would be the same error in the opposite direction.

Outputs: `results/gpr_or_verdicts.json`, `results/gpr_sensitivity.json`,
`results/gpr_and_fixes_v8.json`.

## Reactions without GPRs: a correction to an earlier count

An earlier report said 35 reactions lacked GPRs. **That figure was wrong.** The
true count is **571 non-boundary reactions**, of which **67 are required for
growth**. The template also has no GPR for 538 of them, so most are not
recoverable by orthology.

For the 33 where the template *does* have a GPR, straightforward transfer
failed: none of the 18 *A. niger* genes involved appears in the
reciprocal-best-hit map. Re-running the search for those genes showed why —
**three different *A. niger* fatty-acid synthase genes all hit the same
*Madurella* protein**, so reciprocal best hits could never resolve them.

Checking the annotations settled it:

| *Madurella* protein | Length | Annotation |
|---|---|---|
| KXX77518.1 | 1,862 aa | Fatty acid synthase subunit alpha |
| KXX77519.1 | 2,123 aa | Fatty acid synthase subunit beta |
| KXX73151.1 | 331 aa | 3-ketodihydrosphingosine reductase |
| KXX79781.1 | 383 aa | Isocitrate dehydrogenase [NAD] subunit 2 |

Fungal fatty-acid synthase is an obligate α₆β₆ complex, so the fatty-acid
synthase reactions were assigned `KXX77518.1 and KXX77519.1`. KXX73151.1 was
assigned on independent annotation agreement despite only 28.9% identity to its
*A. niger* counterpart — its own product name matches the reaction it was mapped
to. **22 GPRs were assigned in total (model v10).**

| | v9 | v10 |
|---|---|---|
| Genes | 776 | 779 |
| Essential | 157 | 161 |
| Growth | 0.1386 | 0.1386 |

The four newly essential genes are exactly the four newly assigned ones.

### Updated target list

| Filter | v7 | v10 |
|---|---|---|
| Essential | 157 | 161 |
| Close human orthologue | 52 | 53 |
| **Candidate targets** | **105** | **108** |
| Detected in grain proteomics | 3 | 3 (unchanged) |

New candidates: FAS subunit alpha, FAS subunit beta, 3-ketodihydrosphingosine
reductase. Isocitrate dehydrogenase subunit 2 was excluded at 63.3% identity to
the human enzyme — the filter working as intended.

**A caveat on the two FAS subunits.** Neither has a detectable human homologue
even at E ≤ 10 with a very-sensitive search. But humans *do* have fatty-acid
synthase (FASN); the fungal enzyme is a different architecture, which is why
sequence search finds nothing. The filter asks about sequence, not function, so
"no human orthologue" overstates the case here — exactly as it does for CYP51
at 36.3% identity. **Sequence identity cannot settle selectivity.**

## The ASADH gene model: diagnosed, and corrected

Aspartate-semialdehyde dehydrogenase, one of the three top targets, is a
UniProt `Fragment` (309 aa against a typical ~363). It was excluded from
docking. The cause and the fix are now established.

**Cause.** In the annotated assembly the gene sits on the minus strand of
scaffold LCTW02000213.1 with its 5′ end **107 bp from the end of a 62,148 bp
scaffold**. The N-terminus runs off the assembly edge. This is not a prediction
error — the sequence is absent.

**Fix.** The unannotated but far more contiguous assembly **GCA_022530565.1**
(Mmyc_Sud5, PacBio) carries the region intact. Spliced protein alignment
(miniprot 0.13) against contig JAJTVB010000005.1 recovers the complete gene:

| Model | Exons | Protein |
|---|---|---|
| Original KXX76393.1 | 2 (1145–2006, 1022–1089) | 309 aa, fragment |
| **Corrected** | **3 (2205–2232, 1145–2137, 1022–1089)** | **362 aa, complete** |

The original annotation lost two things: a 9-codon 5′ exon followed by a 70 bp
intron, **and** 131 bp from the body of the first exon. The corrected protein is
**362 residues with no internal stop codons**, matching the 363-residue *A.
niger* enzyme.

Renumbering follows: the N-terminal extension is **53 residues**, so the
catalytic residues move from Cys101 and His198 in the fragment to **Cys154 and
His251** in the corrected sequence. Anyone using UniProt's positions on the
corrected sequence will hit the wrong residues.

Output: `structures/ASADH_corrected.faa`.

**What remains.** The corrected sequence has no predicted structure — AlphaFold
DB holds only the fragment, and structure prediction is beyond this environment.
Docking this third target needs a model built from the corrected sequence, which
is now a single ColabFold or AlphaFold run. The sequence is ready; the structure
is not.

This correction is worth reporting in its own right: a target enzyme in a WHO
neglected tropical disease pathogen has been carrying an incomplete gene model
in the public annotation, and the sequence to fix it has been sitting in a
second assembly of the same species.
