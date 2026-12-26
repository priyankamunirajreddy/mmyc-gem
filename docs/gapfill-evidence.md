# Limitation #8: evidence for the gap-filled reactions

Run 2026-12-26. Model: iMM1140.

Your decision burden was ~23 reactions. **It is now 1**, and the answer to the
others is evidenced rather than assumed.

## What was actually in question

iMM1140 holds 636 non-boundary reactions without a GPR. Only **58** of them are
growth-required (knockout drops growth by more than 99%); the rest are inert and
need no decision.

Of those 58:

| | |
|---|---|
| Lumped or artificial reactions — the template has no gene for them either | **32** — no gene call involved, nothing to decide |
| The template has a gene, but no *M. mycetomatis* orthologue was mapped | **26** — the real question |

## Step 1: re-search the *A. niger* genes directly

The reconstruction searched *M. mycetomatis* against *A. niger* and required
reciprocal best hits. Searching in the opposite direction, with no reciprocity
requirement, tells you whether the enzyme is there at all.

The 26 reactions involve 48 *A. niger* genes; 45 had retrievable sequences
(locus tags resolved through the RefSeq GFF `old_locus_tag` chain).
**43 of 45 returned a hit**, many of them strong — An04g01080 at 75.5% identity
and 100% coverage, An17g00820 at 80.6%, An12g00720 at 68.8%. These enzymes are
present; they were missed only because their best reciprocal partner is a
different *A. niger* gene.

That reclassified 34 of the 58 to **keep**.

## Step 2: the two genes with no hit at all

An04g02060 (AICAR transformylase) and An14g06870 (ribonucleotide reductase small
subunit) returned nothing against the whole mm55 proteome. Both are universally
essential — no organism grows without them.

Testing six universally conserved enzymes against all four agents (best hit,
e ≤ 1e-5):

| Enzyme (*S. cerevisiae* query) | mm55 | *M. fahalii* | *M. pseudomycetomatis* | *S. apiospermum* |
|---|---|---|---|---|
| ADE17 (AICAR transformylase) | **—** | 71.2% | 70.4% | 71.4% |
| RNR2 (RNR small chain 1) | **—** | 69.4% | 69.7% | 72.1% |
| RNR4 (RNR small chain 2) | **—** | 52.9% | 52.9% | 53.5% |
| GUK1 (guanylate kinase) | 52.7% | 53.8% | 51.6% | 56.0% |
| ERG2 (C-8 sterol isomerase) | **—** | 51.4% | 51.8% | 51.8% |
| MET16 (PAPS reductase) | **—** | 52.3% | 53.1% | — |

**mm55 has one of six. The three better-assembled genomes have five or six.**
These enzymes are not absent from the organism; they are absent from its
annotation.

## Step 3: quantifying the annotation gap

Reciprocal whole-proteome detection between mm55 (contig N50 77 kb) and
*M. fahalii* (N50 5.6 Mb), e ≤ 1e-5:

| | |
|---|---|
| mm55 proteins with an *M. fahalii* homologue | 10,083 / 10,707 = **94.2%** |
| *M. fahalii* proteins with an mm55 homologue | 9,480 / 11,331 = **83.7%** |

A **10.5 percentage-point asymmetry**: 1,851 *M. fahalii* proteins have no mm55
counterpart against 624 the other way. For two congeneric species that gap is
assembly and annotation, not biology. (Some of the 1,851 will be genuine
*M. fahalii* genes or spurious models in its annotation, so this is an upper
bound on what mm55 is missing — but the direction is unambiguous, and the
six-enzyme panel shows the same thing.)

This is the strongest available justification for gap-filling: **the enzymes
exist in the clade and are missing from this genome's gene calls.** It is also
an independent confirmation of the ASADH gene-model correction, which showed the
same failure mode — a gene truncated at a contig boundary.

## Step 4: the clade test settles 20 more

For each of the 24 still in question, the unsupported *A. niger* genes were
searched against the three sister proteomes:

**20 reclassified to keep** — present in at least two sister species, missing
only from mm55: phosphomannomutase, glucan branching enzyme, both α-glucan
synthases, AICAR transformylase (×2), ribonucleotide reductase (×4), GMP
synthase, guanylate kinase (×2), the sphingosine galactosyltransferases (×2),
MIPC synthase (×2), prenyltransferase, C-8 sterol isomerase, PAPS reductase.

**4 were absent from the entire clade**, and these turned out not to be
gap-filling problems at all.

## What the last four really were

| Reaction | Enzyme | Feeds |
|---|---|---|
| r858, r859, r860 | galactosyltransferases | trigalactosyl-dimannosyl-inositol-phosphoceramide → `Lipidsassemb` |
| r188 | mannitol-1-phosphatase | D-mannitol → `Pool` |

Both trace to the **borrowed *A. niger* biomass**, not to reconstruction gaps.

**The galactosylceramide branch has been removed.** No agent in the clade has
the galactosyltransferases, its biomass coefficient is 5 × 10⁻⁶, and removing
the three reactions together with the TGDMIPC demand leaves growth at 0.1884
exactly. This is an *A. niger* sphingolipid class that the eumycetoma agents do
not make.

**Mannitol was kept, and is the one remaining judgement call.** Mannitol is a
well-documented fungal osmolyte and *M. mycetomatis* has gene support for both
mannitol dehydrogenase (`r189`, three copies) and mannitol transport (`r1043`,
four copies) — only the specific *A. niger* phosphatase route is unsupported,
and `r190` on the other side of that cycle has no GPR either. Removing mannitol
from the pool raises growth slightly, to 0.1896. **The question is whether the
template's mannitol-1-phosphate cycle is the right route, not whether the
organism makes mannitol.** It is flagged in the model and affects nothing
downstream of the targets.

## Final model

| | |
|---|---|
| Reactions / metabolites / genes | 2,184 / 1,782 / 1,140 |
| Growth | 0.1884 |
| Essential genes | **106 (9.3%)** |
| Enrichment / Fisher p | **2.44× / 8.02 × 10⁻⁷** (unchanged) |
| Precision / accuracy | 0.558 / 0.782 (unchanged) |

metE, ASADH, isocitrate lyase and CYP51 all remain essential.

## Files

`comparative/gapfill_dossier_iMM1140.tsv` — all 58 reactions with equation,
flux, growth-without, template GPR, per-gene homology evidence, sister-species
support and a recommendation. `comparative/gapfill_iMM1140.json`,
`comparative/an_tag_to_protein.json`, `model/model_iMM1140.xml`.
