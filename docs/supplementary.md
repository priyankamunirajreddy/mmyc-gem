# Supplementary Material

Genome-scale metabolic models of four eumycetoma agents

Priyanka M R

These analyses support the main text but are not required to follow its
argument. Reference numbers match the main reference list.

## A corrected gene model

Aspartate-semialdehyde dehydrogenase is a UniProt `Fragment` (309 residues
against a typical ~363). In the annotated assembly the gene lies on the minus
strand with its 5′ end **107 bp from the end of a 62,148 bp scaffold**: the
N-terminus runs off the assembly edge. This is not a prediction error — the
sequence is absent. It is the same failure mode the annotation asymmetry above
quantifies.

The unannotated but far more contiguous GCA_022530565.1 carries the region
intact. Spliced protein alignment with miniprot ^20^ recovers the complete gene:

| Model | Exons | Protein |
|---|---|---|
| Original KXX76393.1 | 2 | 309 aa, fragment |
| **Corrected** | **3** | **362 aa, complete, no internal stops** |

The original annotation lost a 9-codon 5′ exon followed by a 70 bp intron, and
131 bp from the body of the first exon. **The catalytic residues renumber from
Cys101 and His198 to Cys154 and His251**, so positions taken from the public
entry point at the wrong residues of the corrected protein.

## Sequence identity cannot settle selectivity

The azole pocket of human CYP51A1, defined from PDB 3LD6 as the 18 residues
within 5.0 Å of ketoconazole, was mapped onto *M. mycetomatis* CYP51:

| Measure | Value |
|---|---|
| Overall identity | **37.6%** (199/529) |
| Pocket identity | **44.4%** (8/18) |
| Pocket + conservative substitutions | **77.8%** (14/18) |

**The pocket is better conserved than the protein as a whole.** Only four of
eighteen positions change chemical class. Overall sequence identity therefore
cannot be used to argue azole selectivity, and azole cross-reactivity with human
CYP51A1 is in any case well documented clinically. CYP51 is a positive control
in this work rather than a proposed target, so this costs the target list
nothing — but it invalidates identity as a selectivity argument.

The proposed targets need no such argument. Searched against 137,108 human
RefSeq proteins at a deliberately permissive e-value of 10, methionine synthase,
aspartate-semialdehyde dehydrogenase, isocitrate lyase and scytalone dehydratase
return **nothing at all**, while CYP51 as a positive control hits human CYP51A1
at 36.3% identity, 99.8% coverage, e = 6 × 10⁻⁹⁷ — confirming the search detects
homology when it exists. **Selectivity for these targets rests on the absence of
the enzyme from human biology, not on how different its sequence is.**

## Docking does not transfer between orthologues with identical pockets

Pocket residues were compared between *M. mycetomatis* and *S. apiospermum*:

| Target | Overall identity | Pocket residues identical |
|---|---|---|
| Methionine synthase | 74.4% | **11 / 11** |
| Isocitrate lyase | 81.7% | **14 / 14** |

Every binding-site residue is conserved. We predicted the docking scores would
match, and tested it with the identical 26-compound set, protocol and box
definitions:

| | Isocitrate lyase | Methionine synthase |
|---|---|---|
| Mean absolute difference | 0.61 kcal mol⁻¹ | 0.79 |
| Maximum absolute difference | 1.85 | **6.14** |
| **Spearman ρ of rankings** | **0.572** | 0.729 |
| **Top-10 overlap** | **5 / 10** | 8 / 10 |

**The prediction was wrong.** For isocitrate lyase half the top ten changes
between species, and ρ = 0.572 is *lower* than the 0.753 measured between
exhaustiveness settings on the same protein — so cross-species variation exceeds
the method's own sampling noise.

Receptor flexibility perturbs the ranking further still: re-docking the top 25
compounds against isocitrate lyase with five flexible pocket side chains gives
ρ = 0.465 against the rigid ranking. The three perturbations therefore order
cleanly — sampling noise 0.753, orthologue substitution 0.572, side-chain
relaxation 0.465 — while none of them produces a hit.

Pocket residue identity is not pocket geometry: at 74–82% overall identity the
backbone differs enough to change cavity shape and side-chain rotamers even when
every lining residue is the same amino acid. **Docking results cannot be
transferred between orthologues, even when the binding site is fully
conserved.**

## The annotation, not the organism, is what is missing

*i*MM1140 holds 636 non-boundary reactions without a GPR, of which 58 are
growth-required. Thirty-two of those are lumped or artificial reactions for
which the template has no gene either. The remaining 26 were investigated.

Searching the *A. niger* genes against *M. mycetomatis* without the reciprocity
requirement, **43 of 45 returned a hit**, many strong (75.5% identity at 100%
coverage; 80.6%; 68.8%). These enzymes are present and were missed only because
their best reciprocal partner is a different *A. niger* gene.

The two with no hit — AICAR transformylase and ribonucleotide reductase small
subunit — are universally essential, which prompted a direct test. Six
universally conserved enzymes were searched against all four proteomes:

| Enzyme (*S. cerevisiae* query) | mm55 | *M. fahalii* | *M. pseudomycetomatis* | *S. apiospermum* |
|---|---|---|---|---|
| ADE17 (AICAR transformylase) | **—** | 71.2% | 70.4% | 71.4% |
| RNR2 | **—** | 69.4% | 69.7% | 72.1% |
| RNR4 | **—** | 52.9% | 52.9% | 53.5% |
| GUK1 (guanylate kinase) | 52.7% | 53.8% | 51.6% | 56.0% |
| ERG2 (C-8 sterol isomerase) | **—** | 51.4% | 51.8% | 51.8% |
| MET16 (PAPS reductase) | **—** | 52.3% | 53.1% | — |

**mm55 has one of six; the three better-assembled genomes have five or six.**
Reciprocal whole-proteome detection quantifies this: 94.2% of mm55 proteins have
an *M. fahalii* homologue, but only 83.7% of *M. fahalii* proteins have an mm55
one — a 10.5 percentage-point asymmetry, 1,851 proteins against 624. For two
congeneric species that gap is assembly and annotation, not biology. Some of the
1,851 will be genuine *M. fahalii* genes or spurious models, so this is an upper
bound; the direction is unambiguous.

**This is the justification for gap-filling: the enzymes exist in the clade and
are missing from this genome's gene calls.** Searching each remaining
unsupported gene against the three sister proteomes reclassified 20 more
reactions as supported. Four were absent from the entire clade and proved not to
be gap-filling problems at all: three galactosyltransferases feeding an
*A. niger* sphingolipid (biomass coefficient 5 × 10⁻⁶; removed, growth
unchanged) and mannitol-1-phosphatase. The latter is retained without gene
assignment — *M. mycetomatis* encodes an annotated mannitol-1-phosphate
5-dehydrogenase (KXX75426.1), three mannitol 2-dehydrogenases and four mannitol
transporters, so mannitol metabolism is supported even though the phosphatase
step is unassigned, and the *A. niger* gene from which it would be inherited
(An16g03800) is itself annotated only as a phosphoglycerate mutase family
protein.

## Additional limitations relating to these analyses

**Two species could not be docked, but the gap is smaller than the cross-species
result implies.** *M. fahalii*'s target orthologues have UniProt entries but no
deposited AlphaFold models (re-checked 26 December 2026), and
*M. pseudomycetomatis*'s are not in UniProt at all. The docking-transfer failure
reported above was measured against *S. apiospermum* at 74.1% and 81.5%
identity. The *M. fahalii* orthologues are **97.0% and 98.0% identical to their
*M. mycetomatis* counterparts, with no length change and no indels — 23 and 11
differing residues respectively — and all 16 and all 14 curated pocket residues
identical**. At that distance the backbone is unlikely to differ enough to
reproduce the *S. apiospermum* effect, so the cross-species caveat should be
read as applying to the genus-to-genus comparison rather than within
*Madurella*. Predicted structures remain worth having, and must be predicted
*ab initio* rather than by homology: a model threaded onto the *M. mycetomatis*
backbone would inherit it and could not test transferability at all.

**Docking used a rigid receptor; side-chain flexibility was tested and changes
no conclusion.** The top 25 compounds were re-docked against isocitrate lyase
with five pocket side chains flexible (Arg252, Trp108, Asp177, His217, Asn434;
12 side-chain torsions). The effect on score is net neutral — mean +0.053,
median −0.002 kcal mol⁻¹, 13 compounds improved and 12 worsened — and the best
flexible score, −8.311 kcal mol⁻¹ for mafenide, remains short of a hit.
**The negative screening result is therefore not an artefact of receptor
rigidity.** The ranking is less robust: Spearman ρ between rigid and flexible
orders is 0.465 with a top-5 overlap of 1 of 5, lower than both the
cross-species value (0.572) and the method's own sampling noise (0.753) — though
the 25 compounds span only 2.72 kcal mol⁻¹, so rank correlation is unstable
there by construction. Backbone flexibility was not sampled, and a full
induced-fit treatment would require ensemble docking or molecular dynamics.

**MEMOTE's remaining deficit is inherited.** Consistency (54.6%) is the
template's 77 unbalanced reactions, and reaction and metabolite annotation
(59.8%, 65.5%) are what iJB1325 provides; the unannotated metabolites are
largely artificial pools with no database identifier. No identifier in this
model was written without being looked up.

## Co-orthologue threshold sensitivity

The 60% cut-off was fixed before any downstream result was examined; its effect
was tested afterwards by repeating the grouping across the range 0.40–1.00.

| Bitscore threshold | Template genes mapped | Duplicated groups | Mean group size | Distinct *M. mycetomatis* genes |
|---|---|---|---|---|
| 0.40 | 6,286 | 2,219 (35.3%) | 1.843 | 6,035 |
| 0.50 | 6,286 | 2,035 (32.4%) | 1.733 | 5,977 |
| 0.55 | 6,286 | 1,925 (30.6%) | 1.678 | 5,955 |
| **0.60 (used)** | **6,286** | **1,825 (29.0%)** | **1.618** | **5,902** |
| 0.65 | 6,286 | 1,750 (27.8%) | 1.562 | 5,866 |
| 0.70 | 6,286 | 1,678 (26.7%) | 1.513 | 5,830 |
| 0.80 | 6,286 | 1,455 (23.1%) | 1.378 | 5,707 |
| 0.90 | 6,286 | 1,151 (18.3%) | 1.242 | 5,549 |
| 1.00 | 6,286 | 648 (10.3%) | 1.105 | 5,285 |

The number of template genes that map is **invariant** across the entire range.
The threshold governs only how many co-orthologues a mapped gene receives, never
whether it maps at all, so the gene coverage of the model does not depend on it.
The duplication fraction falls smoothly with no discontinuity, and 0.60 does not
sit at a cliff. Across the defensible span 0.50–0.70 the number of duplicated
groups varies by 19.6% relative, while the set of species genes entering the
gene–protein–reaction rules varies by 2.5%.

The `--max-target-seqs 8` setting caps any gene family at eight co-orthologues.
That cap binds for 111 of 6,286 groups (1.8%). Repeating the search at
`--max-target-seqs 25`, where no group reaches the cap, changes the mapped gene
count by three and the distinct species genes by 46 (0.8%), and raises mean
group size from 1.618 to 1.692. The cap therefore truncates a small number of
large families without affecting the conclusions.

Neither parameter governs the melanin copy-number result reported below, which
comes from a separate whole-proteome search at E ≤ 1 rather than from this
grouping rule.

## A note on reading MEMOTE totals

We note a trap for others: the score fell from 69.5% to 29.2% on switching from
the yeast template to the better *A. niger* template, which initially read as a
regression. It was not. Network consistency improved; iJB1325 simply carries no
SBO terms, and renamed genes had lost their cross-references. **The MEMOTE total
mixes network quality with annotation completeness and should not be read as a
single measure of correctness.**

FROG analysis (objective value, flux variability, gene and reaction deletion) is
deposited with the model.

## Azole-pocket alignment parameters

The human–fungal CYP51 alignment was validated against an objective anchor, the
invariant heme-ligating cysteine, which must map Cys455 (human, UniProt Q16850)
to Cys471 (*M. mycetomatis*). Thirty substitution-matrix and gap-penalty
combinations were scored against that constraint, and the best-scoring set that
satisfied it was used for the pocket comparison reported in the main text
(BLOSUM45, gap open −8, gap extend −2, global alignment).

## Why the virtual screen produced no hit

1. **The methionine synthase pocket scores promiscuously.** All five azoles
   tested score between −8.1 and −9.9 kcal mol⁻¹, better than anything against
   isocitrate lyase. Azoles act on CYP51; a pocket rewarding five compounds of
   a known different mechanism cannot rank compounds.
2. **Coarse docking is unreliable for flexible ligands.** Itraconazole scored
   −1.83 at exhaustiveness 2 and −6.28 at exhaustiveness 8; over 105 compounds
   coarse against refined gave Spearman ρ = 0.753 — adequate as a filter, not as
   a ranking.
3. **Raw score and ligand efficiency rank the library in opposite orders.**
   Regressing score on heavy-atom count across 216 compounds gives
   score = −4.98 − 0.0157 × heavy atoms (residual SD 0.88), a weak size
   dependence, so raw score stands and the inversion is an artefact of that
   metric.

## Audit of EC-assigned GPR rules

An audit of 33 further EC-assigned `or` rules found that **28 of the affected
reactions carry no GPR at all in the template**, four a single gene, one `or`,
and none `and` — not `or`-versus-`and` errors but rules invented for reactions
the template deliberately left ungenned. Stripping all 33, leaving them, or
forcing all to `and` showed that **at most nine genes depend on how they are
written**. Only two have positive evidence for `and` from yeast-GEM complex
membership; those were changed and the rest left flagged.
