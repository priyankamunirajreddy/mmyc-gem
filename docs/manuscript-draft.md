# Genome-scale metabolic models of four eumycetoma agents identify conserved antifungal targets and expose three limits of orthology-based reconstruction

Priyanka M R

Department of Biotechnology, Dayananda Sagar College of Engineering,
Bengaluru, India

Correspondence: priyankamunirajreddy@gmail.com

---

> **Draft status.** Written from the project's own result files; every number
> traces to a file named in Data availability. Three things remain yours before
> submission: **(1) verify every reference DOI** — the ones marked `[verified]`
> were checked during the work, the rest were written from knowledge and must
> be confirmed against Crossref; (2) decide the gap-filled reactions, which
> affects the wording in Methods and Limitations; (3) confirm authorship and
> affiliation. Do not submit without doing (1).

## Abstract

Eumycetoma is a chronic, mutilating subcutaneous infection recognised by the
World Health Organization as a neglected tropical disease. Treatment runs for a
year or more, cure is not assured, and drug development is limited by how
little is known about the causative fungi. No genome-scale metabolic model has
existed for any eumycetoma agent.

We present *i*MM776, the first genome-scale metabolic reconstruction of
*Madurella mycetomatis*, together with models of three further eumycetoma
agents: *M. fahalii*, *M. pseudomycetomatis* and *Scedosporium apiospermum*.
*i*MM776 contains 2,045 reactions, 1,817 metabolites and 779 genes across seven
compartments and grows on a defined minimal medium.

Single-gene deletion predicts 161 essential genes. Against experimental
deletion phenotypes transferred from *Saccharomyces cerevisiae* orthologues the
predictions are enriched 2.02-fold for true essentiality (precision 0.484
against a base rate of 0.239, n = 468, Fisher exact p = 8.13 × 10⁻⁶), and the
model independently recovers five enzymes targeted by existing antifungal
drugs.

Removing genes with a close human orthologue leaves 108 candidate targets in
*M. mycetomatis* and 62 conserved across all four species. Cross-referencing
against published proteomics of grains recovered from infected tissue
identifies three targets that are essential, lack a close human counterpart and
are experimentally detected during infection: cobalamin-independent methionine
synthase, aspartate-semialdehyde dehydrogenase and isocitrate lyase. **Two of
the three are conserved across all four agents; isocitrate lyase is not.** This
matters clinically, because *Madurella* species are morphologically similar,
non-sporulating, and distinguishable only by molecular identification, so the
treating clinician usually does not know which species is present.

A virtual screen of the complete approved small-molecule library (1,489
compounds) against isocitrate lyase nominates no hit, but explains why: the
pocket preferentially binds small carboxylate- and hydroxyl-bearing molecules
resembling its substrate. Citric acid, a substrate isomer, ranks 15 of 1,471
without having been selected, and molecules of ≤16 heavy atoms are enriched
2.8-fold in the top 50 after size correction (p = 4.6 × 10⁻⁷). No approved drug
resembles isocitrate, which points to substrate-analogue rather than
repurposing chemistry.

Three methodological results are reported because they are reusable. First,
automated EC-based gene–protein–reaction assignment manufactures false
redundancy by conflating obligate complex partners with isoenzymes. Second,
reciprocal-best-hit reconstruction is structurally blind to gene duplication —
*M. fahalii* carries two annotated CYP51 copies and the model captured one —
and gene duplication is a major antifungal resistance mechanism. Third,
**docking results cannot be transferred between orthologues even when every
binding-site residue is conserved**: pocket residues are 11/11 and 14/14
identical between *M. mycetomatis* and *S. apiospermum*, yet the rank
correlation of docking scores is 0.572 and half the top ten compounds change.

We additionally report a corrected gene model for aspartate-semialdehyde
dehydrogenase, whose public annotation is truncated at a scaffold edge.

**Keywords:** eumycetoma, mycetoma, *Madurella mycetomatis*, neglected tropical
disease, genome-scale metabolic model, flux balance analysis, antifungal target
identification, comparative metabolic modelling

## Introduction

Mycetoma is a chronic granulomatous infection of subcutaneous tissue that
spreads to fascia, muscle and bone, producing the grossly deformed limbs that
give the disease its visibility and its stigma. It was added to the WHO list of
neglected tropical diseases in 2016. Roughly 60% of cases are eumycetoma, of
fungal rather than bacterial origin, and *M. mycetomatis* is the most
frequently isolated agent across the endemic belt.

Management is poor by any standard. Antifungal therapy is given for a year or
more, often with surgery, and recurrence is common. The underlying problem is
that almost nothing is known about how these organisms make a living inside
tissue.

Genome-scale metabolic models address that gap directly. A model couples every
annotated metabolic gene to the reactions it catalyses, and constraint-based
analysis predicts which genes the organism cannot grow without. For a pathogen,
a gene that is essential in the model and absent from the human proteome is a
target hypothesis generated from public data alone.

Such models exist for *Candida*, *Aspergillus* and *Cryptococcus*, and for
several neglected-disease pathogens. **None exists for any agent of
eumycetoma.** This paper closes that gap, extends it to four species, and
reports both what the models predict and three ways in which the standard
reconstruction approach misleads.

## Methods

### Genomes

| Species | Assembly | Proteins | Contig N50 |
|---|---|---|---|
| *M. mycetomatis* strain mm55 | GCA_001275765.2 | 10,707 | 77 kb |
| *M. fahalii* | GCF_045866475.1 | 11,573 | 5.6 Mb |
| *M. pseudomycetomatis* | GCA_059726095.1 | 11,073 | 8.8 Mb |
| *S. apiospermum* | GCF_000732125.1 | 10,920 | 1.0 Mb |

The *M. mycetomatis* assembly was chosen over the more contiguous
GCA_022530565.1 (5 contigs, N50 9.4 Mb), which is the NCBI reference but
carries no annotation; a reconstruction requires gene models, not contiguity.
That choice has consequences reported in Results. Checksums for all downloaded
files are in `docs/provenance.md`.

*Falciformispora senegalensis* has an assembly but no annotation, and
*Medicopsis romeroi* has neither, so neither could be modelled.

### Template selection

Two templates were evaluated by reciprocal best hits computed with DIAMOND
v2.1.9 (E ≤ 1 × 10⁻⁵):

| Template | RBH pairs | Confident | Median identity | Template genes covered |
|---|---|---|---|---|
| yeast-GEM (*S. cerevisiae*) | 2,369 | 1,915 | 42.8% | 626 / 1,143 (54.8%) |
| iJB1325 (*A. niger*) | 5,142 | 4,589 | 50.6% | 796 / 1,373 (58.0%) |

iJB1325 was selected on both measures, consistent with *M. mycetomatis* being a
filamentous ascomycete. A draft built from yeast-GEM produced a markedly worse
model (35.1% of genes predicted essential against 19.0%), consistent with
over-pruning of a poorly matched template. All four species were reconstructed
from iJB1325 by the same pipeline.

### Reconstruction and curation

Reactions were carried over where a confident reciprocal best hit existed, with
gene–protein–reaction rules rewritten in species gene identifiers. Boolean
rules were rewritten by abstract-syntax-tree substitution: an `and` term
survives only if every member maps, an `or` term keeps the members that map.
Gap-filling used reverse-greedy minimisation of the removed set rather than
mixed-integer optimisation, which did not converge with the available solver.

*i*MM776 proceeded through ten versions, each verified by running the model:

| Version | Reactions | Genes | Growth (h⁻¹) | Essential | Unbalanced |
|---|---|---|---|---|---|
| v1 (yeast template) | 3,204 | 573 | 0.0109 | 201 (35.1%) | 188 |
| v2 (*A. niger* template) | 2,048 | 744 | 0.1387 | 141 (19.0%) | 57 |
| v3 (curated) | 2,048 | 749 | 0.1386 | 146 (19.5%) | 30 |
| v4 (+ SBO terms, cross-references) | 2,048 | 749 | 0.1386 | 146 | 30 |
| v6 (+ EC-derived GPRs, CYP51 fix) | 2,048 | 776 | 0.1386 | 157 (20.2%) | 30 |
| v7 (− 3 *A. niger* metabolites) | 2,045 | 776 | 0.1386 | 157 | 27 |
| v8 (+ 2 evidenced `and` rules) | 2,045 | 776 | 0.1386 | 157 | 27 |
| **v10 (+ 22 orthology-transferred GPRs)** | **2,045** | **779** | **0.1386** | **161 (20.7%)** | **27** |

Nigragillin, nygerone A and asperrubrol synthesis were removed as *A. niger*
secondary-metabolite reactions with no basis in *Madurella*; none carried a GPR
or affected growth. Of the 27 remaining unbalanced reactions, 21 are R-group
lipid artefacts inherited from the template's generic lipid classes and are not
fixable without redefining those classes; six require manual chemistry, of
which only inositol phosphorylceramide synthase is required for growth.

### Quality control

MEMOTE scores *i*MM776 at 69.7%. We note a trap for others: the score fell from
69.5% to 29.2% on switching from the yeast template to the better *A. niger*
template, which initially read as a regression. It was not. Network consistency
improved; iJB1325 simply carries no SBO terms, and renamed genes had lost their
cross-references. Restoring annotation returned the score to 69.7% with the
network unchanged. **The MEMOTE total mixes network quality with annotation
completeness and should not be read as a single measure of correctness.**

FROG analysis (objective value, flux variability, gene and reaction deletion)
is deposited with the model.

### Essentiality, benchmarking and target prioritisation

Single-gene deletions were computed with cobrapy; a gene was called essential
when deletion reduced growth below 1% of wild type.

Predictions were benchmarked against experimentally verified *S. cerevisiae*
deletion phenotypes mapped through orthologues. The benchmark initially showed
no signal (precision 0.241 against a 0.230 base rate), traced to a medium
mismatch: yeast deletion data come from rich medium while predictions were made
on minimal medium. Opening all exchanges was too permissive and left no gene
essential. A defined YPD-like medium — minimal plus 30 amino acids, 7
nucleobases and 6 vitamins at 10 mmol gDW⁻¹ h⁻¹ — resolved it.

Candidate targets were obtained by removing essential genes with a close human
orthologue, defined as DIAMOND identity ≥ 40% with query coverage ≥ 50% against
the human proteome (GCF_000001405.40). Cross-species comparison was performed
in template-gene space, each species' candidates being mapped back to their
*A. niger* orthologue.

### Structures and virtual screening

Structures were retrieved from AlphaFold DB (model version 6). Docking boxes
were centred on UniProt-curated active and binding sites. Screening used
AutoDock Vina 1.2.5 in two stages — a coarse pass at exhaustiveness 2 and
refinement of the top compounds at exhaustiveness 8 — against all approved
ATC-class J and P small molecules in ChEMBL plus reference antifungals. The
complete approved small-molecule library was subsequently screened against
isocitrate lyase at exhaustiveness 4: of 2,352 compounds, 1,495 could be
prepared (856 are metal complexes outside the Vina force field and caspofungin
exceeds its 32-torsion limit) and 1,489 were docked.
Ligands were prepared with RDKit and Meeko. Pocket conservation between species
was assessed by global pairwise alignment (BLOSUM62, gap open −11, extend −1).

## Results

### The model reproduces known antifungal biology

*i*MM776 predicts 161 essential genes. Five enzymes targeted by existing
antifungal drugs are recovered as essential: lanosterol 14α-demethylase
(ERG11/CYP51), its partner NADPH–cytochrome P450 reductase (NCP1), squalene
epoxidase, the pentafunctional AROM polypeptide and C-24 sterol reductase.
β-1,3-glucan synthase, the echinocandin target, is absent because cell-wall
synthesis is not represented.

CYP51 initially failed as a positive control, and the reason generalises. The
gap-fill dossier showed that lanosterol 14α-demethylase had entered the model
as a gap-filled reaction with **no GPR at all**. Assigning GPRs by EC number
produced `KXX77924.1 or KXX80456.1` — but these are ERG11 and its obligate
reductase partner NCP1, which form a complex. The rule is `and`, not `or`. With
that corrected, CYP51 becomes essential.

An audit of 33 further EC-assigned `or` rules found that **28 of the affected
reactions carry no GPR at all in the template**, four carry a single gene, one
carries `or`, and none carries `and`. These were therefore not `or`-versus-`and`
errors but rules invented for reactions the template deliberately left
ungenned. Bounding their effect by stripping all 33 (161 essential genes),
leaving them (161) or forcing all to `and` (166) shows **at most 9 genes of 779
depend on how they are written**. Only two have positive evidence for `and`
from yeast-GEM complex membership; those two were changed and the rest left
flagged, since inventing `and` rules would be the same error reversed.

### Essentiality predictions beat chance against experimental data

| | Value |
|---|---|
| Genes testable | 468 |
| True positives / false positives | 30 / 32 |
| False negatives / true negatives | 82 / 324 |
| Accuracy | 0.756 |
| Precision | 0.484 |
| Recall | 0.268 |
| Base rate | 0.239 |
| **Enrichment** | **2.02-fold** |
| **Fisher exact** | **p = 8.13 × 10⁻⁶** |

Precision roughly doubles the base rate with low recall — the expected shape
for a metabolism-only model tested against whole-organism phenotypes, since the
model can only be right about genes whose essentiality is metabolic.

Robustness to the borrowed biomass composition was tested by sampling perturbed
coefficients: all 10 perturbations remained viable and 129 of 141 essential
calls were preserved.

### Three targets with convergent independent evidence

| Filter | Remaining |
|---|---|
| Essential genes | 161 |
| After removing close human orthologues (53 removed) | 108 |
| Also detected in grain proteomics of infected tissue | **3** |

The three are cobalamin-independent methionine synthase (KXX73795.1,
EC 2.1.1.14), aspartate-semialdehyde dehydrogenase (KXX76393.1, EC 1.2.1.11)
and isocitrate lyase (KXX76922.1, EC 4.1.3.1). Each is essential in the model,
lacks a close human counterpart, and has been detected by mass spectrometry in
grains taken from infection. All three belong to enzyme classes with
antimicrobial precedent: humans use the B12-dependent methionine synthase
rather than the MetE fold, lack the aspartate pathway entirely, and lack the
glyoxylate cycle. UniProt independently assigns the same EC numbers that the
orthology pipeline assigned, an external check by a different route.

The grain proteomics covers 101 mapped proteins of a ~10,700-protein proteome,
so absence from that dataset is uninformative. Three confirmed of 108
candidates is a floor, not a ceiling.

Double-deletion scanning of a 200-gene non-essential pool identified six
synthetically lethal pairs from 19,900 tested.

### Only two of the three are conserved across eumycetoma agents

| Model | Species | Reactions | Genes | Essential | Candidates |
|---|---|---|---|---|---|
| *i*MM776 | *M. mycetomatis* | 2,045 | 779 | 161 (20.7%) | 108 |
| *i*MM_fahalii | *M. fahalii* | 2,122 | 825 | 137 (16.6%) | 90 |
| *i*MM_pseudomyc | *M. pseudomycetomatis* | 2,110 | 811 | 140 (17.3%) | 92 |
| *i*MM_scedo | *S. apiospermum* | 2,012 | 714 | 136 (19.0%) | 84 |

Growth rates differ between models because each species retained a different
fraction of the template; they are not biologically comparable and are not
reported.

| Scope | Candidate targets |
|---|---|
| Conserved across all three *Madurella* | **81** |
| Conserved across all four eumycetoma agents | **62** |

Methionine synthase and aspartate-semialdehyde dehydrogenase fall inside the
all-four core. **Isocitrate lyase does not**: it is present and lacks a human
orthologue in all four species, but is dispensable in the other three, whose
networks retain more alternative routes. It remains a valid *M.
mycetomatis*-specific target, but a weaker claim than the other two.

Since *Madurella* species are morphologically similar, non-sporulating and
distinguishable only by molecular identification, a target conserved across the
genus is the one a clinician can rely on without knowing the species.

### Reciprocal best hits is blind to gene duplication

*M. fahalii* resists itraconazole, the standard treatment, where *M.
mycetomatis* does not. The mechanism is a duplicated CYP51 paralogue
(Mfcyp51A2) reported independently. Both copies are annotated in the *M.
fahalii* proteome. **The model captured one.** Reciprocal best hits is
one-to-one by construction and cannot represent a duplication.

| Species | Annotated 14α-demethylases | Itraconazole MIC |
|---|---|---|
| *M. mycetomatis* | 1 | 0.25 |
| ***M. fahalii*** | **2** (+ obtusifoliol) | **> 16** |
| *M. pseudomycetomatis* | 1 | 0.06 |
| *S. apiospermum* | 1 | — |

Copy number tracks resistance exactly across the species with MIC data, yet is
invisible to the reconstruction. Since gene duplication and target
amplification are major antifungal resistance mechanisms, **orthology-based
metabolic models should not be used to reason about resistance.** The same
limitation produced an earlier failure in this work, where three *A. niger*
fatty-acid synthase genes mapped to one *Madurella* protein and reciprocal best
hits resolved none of them.

### How much of the essentiality is a reconstruction artefact

The *M. mycetomatis* assembly is 70-fold more fragmented than *M. fahalii*'s
(N50 77 kb against 5.6 Mb). 87 reactions present in the *M. fahalii* model are
absent from *i*MM776; these involve 81 template genes, 80 of which map to
protein accessions, and **60 of those 80 have hits in the *M. mycetomatis*
proteome** at E ≤ 1 × 10⁻³:

| Reason the orthologue was missed | Count |
|---|---|
| **Passed both thresholds — lost only to the reciprocity test** | **43** |
| Failed identity (< 30%) | 8 |
| Failed coverage (< 50%) | 6 |
| Failed both | 3 |

Median identity 42.4%, median coverage 91.6%. A model was therefore rebuilt with
one-way best hits under the same thresholds and benchmarked head to head:

| | *i*MM776 (reciprocal) | Relaxed (one-way) |
|---|---|---|
| Reactions | 2,045 | 2,183 |
| Genes | 779 | 830 |
| Essential | 161 (20.7%) | 141 (17.0%) |
| Benchmark n | 468 | 458 |
| Precision | 0.484 | 0.491 |
| Base rate | 0.239 | 0.236 |
| **Enrichment** | **2.02×** | **2.08×** |
| Fisher exact | 8.13 × 10⁻⁶ | 6.91 × 10⁻⁶ |
| Accuracy | 0.756 | 0.762 |

**The difference is within noise.** Strict orthology cost 51 genes and 138
reactions without measurably affecting predictive accuracy. Two numbers do
follow: **23 of the 161 essential calls (14%) disappear when the gaps are
filled**, so that fraction of the essentiality is a reconstruction artefact;
and **none of the four key targets is among them** — methionine synthase,
aspartate-semialdehyde dehydrogenase, isocitrate lyase and CYP51 are essential
in both models.

### A corrected gene model

Aspartate-semialdehyde dehydrogenase is a UniProt `Fragment` (309 residues
against a typical ~363). In the annotated assembly the gene lies on the minus
strand with its 5′ end **107 bp from the end of a 62,148 bp scaffold**: the
N-terminus runs off the assembly edge. This is not a prediction error — the
sequence is absent.

The unannotated but far more contiguous GCA_022530565.1 carries the region
intact. Spliced protein alignment recovers the complete gene:

| Model | Exons | Protein |
|---|---|---|
| Original KXX76393.1 | 2 | 309 aa, fragment |
| **Corrected** | **3** | **362 aa, complete, no internal stops** |

The original annotation lost a 9-codon 5′ exon followed by a 70 bp intron, and
131 bp from the body of the first exon. **The catalytic residues renumber from
Cys101 and His198 to Cys154 and His251**, so positions taken from the public
entry point at the wrong residues of the corrected protein.

### The virtual screen returned no hit

Two screens were run against isocitrate lyase: 217 approved anti-infectives
(ATC classes J and P), with the top 26 refined against both docked targets; and
subsequently **the complete approved small-molecule library, 1,489 compounds**,
of which 1,471 produced a valid pose. **No compound is nominated as a hit in
either.** Three results explain why:

1. **The methionine synthase pocket scores promiscuously.** All five azoles
   tested score between −8.1 and −9.9 kcal mol⁻¹, better than anything scores
   against isocitrate lyase. Azoles act on CYP51. A pocket that rewards five
   compounds with a known different mechanism cannot rank compounds.
2. **Coarse docking is unreliable for flexible ligands.** Itraconazole scored
   −1.83 at exhaustiveness 2 and −6.28 at exhaustiveness 8. Coarse-versus-
   refined comparison over 105 compounds gave Spearman ρ = 0.753, adequate as a
   filter and inadequate as a ranking.
3. **Raw score and ligand efficiency rank the library in opposite orders.**
   Regressing score on heavy-atom count across 216 compounds with a valid pose
   gives score = −4.98 − 0.0157 × heavy atoms (residual SD 0.88), a weak size
   dependence. Raw score therefore stands and the ligand-efficiency inversion is
   an artefact of that metric. No compound exceeds z = −2.73.

Two observations survive. **Itraconazole scores poorly against isocitrate
lyase**, the correct result since it acts elsewhere, and a working negative
control. And **cabotegravir is the only selective compound**, preferring
isocitrate lyase over methionine synthase by 3.75 kcal mol⁻¹.

### The complete library shows *why* nothing binds

Screening the full library changed no conclusion — the best size-corrected
outlier moved from z = −2.73 (243 compounds) to −3.30 (1,489), and only two
compounds clear z ≤ −3, droxidopa and sulfanilamide, both small substrate-like
acids. Sulfanilamide appears at the top of both screens, scored independently
against different library compositions.

What the full library adds is a mechanism. The top of the ranking is not
arbitrary: it is dominated by small carboxylic acids, catechols and amino acids
— droxidopa, ascorbic acid, dopamine, mafenide, levodopa, tyrosine, carglumic
acid, aminosalicylic acid. **Isocitrate lyase cleaves isocitrate, a
tricarboxylic acid.** The pocket is selecting the chemistry it evolved to bind.

Two measurements support this. Molecules of ≤16 heavy atoms are 239 of 1,471 in
the library but **23 of the top 50** after size correction — 2.83-fold
enrichment, hypergeometric p = 4.6 × 10⁻⁷. Since the size correction removes
the systematic score–size trend, a preference for small polar molecules that
survives it reflects chemistry rather than the metric.

And **citric acid ranks 15 of 1,471.** Citrate is a near-isomer of isocitrate —
effectively the substrate. It entered the library because it is an approved
compound, not by selection, and the pocket was defined from curated residue
annotations with no reference to substrate chemistry. The screen therefore
recovered the substrate analogue independently, which is evidence that the
pocket definition and box placement are correct.

The negative result is thus mechanistic rather than empty: the pocket binds
substrate mimics, no approved drug resembles isocitrate, and the appropriate
next step is fragment-based or substrate-analogue design rather than
repurposing. This is consistent with known isocitrate lyase inhibitors in other
organisms, which are substrate mimics.

### Docking does not transfer between orthologues with identical pockets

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
| Mean difference | −0.40 kcal mol⁻¹ | −0.43 |
| Mean absolute difference | 0.61 | 0.79 |
| Maximum absolute difference | 1.85 | **6.14** |
| **Spearman ρ of rankings** | **0.572** | 0.729 |
| **Top-10 overlap** | **5 / 10** | 8 / 10 |

**The prediction was wrong.** For isocitrate lyase half the top ten changes
between species, and ρ = 0.572 is *lower* than the 0.753 measured between
exhaustiveness settings on the same protein — so cross-species variation
exceeds the method's own sampling noise.

Pocket residue identity is not pocket geometry: at 74–82% overall identity the
backbone differs enough to change cavity shape and side-chain rotamers even
when every lining residue is the same amino acid. **Docking results cannot be
transferred between orthologues, even when the binding site is fully
conserved.**

## Discussion

The contribution is a set of models where none existed, validated against
external experimental data, and a target list narrowed by three independent
lines of public evidence — metabolic essentiality, human non-homology and
proteomic detection in infected tissue — then stratified by conservation across
four species. The two pan-species targets, methionine synthase and
aspartate-semialdehyde dehydrogenase, occupy the strongest position any
prediction in this work occupies.

Several negative and methodological results are reported deliberately because
they are reusable. The CYP51 GPR error shows that automated EC-based rule
assignment manufactures false redundancy by conflating complex partners with
isoenzymes, and that a positive control is what catches it. The MEMOTE collapse
shows that the total score conflates network quality with annotation. The
essentiality benchmark shows that comparing predictions to experimental
deletion data requires matching the medium. The CYP51 duplication shows that
reciprocal-best-hit reconstruction cannot represent gene amplification. And the
cross-species docking shows that a conserved binding site does not imply a
transferable ranking — a prediction we stated, tested and had refuted by our own
data.

The screening result is worth distinguishing from a bare failure. A screen that
returns nothing is uninformative; one that returns substrate mimics tells you
what the pocket wants. Recovering citrate, a substrate isomer, in the top 1% of
1,471 approved compounds — from a pocket defined without reference to substrate
chemistry — both validates the pocket and explains the absence of drug-like
hits. Repurposing libraries contain no molecules shaped like isocitrate, so the
screen could not have succeeded, and knowing that is more useful than a longer
list of non-hits.

### Limitations

**The biomass objective function is borrowed.** No quantitative macromolecular
composition exists for any *Madurella* species; published work on grains is
qualitative, describing melanin, proteins, lipids, chitin and heavy metals
without stoichiometry. The *A. niger* biomass reaction is retained in all four
models, so the assumption multiplies across the comparison rather than
cancelling. Its consequence was tested by perturbing coefficients (129 of 141
essential calls preserved), but it remains the single largest assumption, and
measuring the composition is the most valuable wet-lab experiment available for
this organism.

**14% of essential calls are reconstruction artefacts**, quantified above. None
affects the prioritised targets.

**47 gap-filled reactions are inferences**, collapsing to 23 independent
decisions, 16 of them fatty-acid synthase steps; 46 of 47 are required for
growth and 39 carry flux. They are documented in a dossier rather than silently
absorbed.

**Sequence identity cannot settle selectivity.** The human-orthologue filter
retains CYP51 at 36.3% identity, just under the threshold, and both fatty-acid
synthase subunits with no detectable human hit at E ≤ 10 — yet humans have FASN
performing the same chemistry in a different architecture. The filter asks about
sequence, not function.

**Cell wall and secondary metabolism are not represented**, so echinocandin
targets and melanin synthesis — the latter central to grain biology — fall
outside scope.

**Two species could not be docked.** *M. fahalii*'s target orthologues have
UniProt entries but no deposited AlphaFold models, and *M. pseudomycetomatis*'s
are not in UniProt at all. Given the cross-species result above, predicting
those structures is now necessary rather than optional.

**No experimental validation of any prediction has been performed.**

### Future work

Four steps would convert predictions into findings: measuring macromolecular
composition to replace the borrowed biomass reaction; deleting or knocking down
the two pan-species targets; testing compounds against purified isocitrate
lyase, whose structure and pocket are now defined; and correcting the ASADH
gene model in the public annotation, for which the corrected sequence is
provided here.

## Data availability

All code, models and result files are at
https://github.com/priyankamunirajreddy/mmyc-gem under the MIT licence. The
final model will be deposited in BioModels and the release archived in Zenodo.

Key files: `model/model_v10.xml` and `model/model_v10_biomodels.xml`;
`results/essentiality_benchmark_v6.json`; `results/target_shortlist_v10.tsv`;
`results/candidate_targets_v10.json`; `results/grain_expression_check.json`;
`results/kinome_crosscheck.json`; `results/gpr_sensitivity.json`;
`results/biomass_sensitivity_v2.json`; `results/synthetic_lethal_pairs.tsv`;
`results/gapfill_dossier.tsv`; `results/coarse_icl.tsv`;
`results/refine_icl.tsv`; `results/refine_metE.tsv`;
`results/full_icl.tsv`; `results/full_icl_ranked.json`;
`results/full_icl_size_bias_test.json`;
`results/scedo_icl.tsv`; `results/scedo_metE.tsv`;
`results/cross_species_docking.json`; `results/size_corrected_ranking.json`;
`comparative/` (three species models, core target sets, benchmark comparison,
pocket conservation); `structures/ASADH_corrected.faa`.

## References

Verified during this work:

1. Sheehan G, et al. Proteomic analysis of *Madurella mycetomatis* grains.
   *PLoS Negl Trop Dis* 2020. doi:10.1371/journal.pntd.0008190 `[verified]`
2. Konings M, et al. The *Madurella mycetomatis* kinome. *PLoS Negl Trop Dis*
   2025. doi:10.1371/journal.pntd.0013482 `[verified]`
3. Schulz C, et al. Biomass composition in genome-scale models.
   *PLoS Comput Biol* 2021. doi:10.1371/journal.pcbi.1008528 `[verified]`
4. CYP51 duplication and itraconazole susceptibility in *M. fahalii*.
   *PLoS Negl Trop Dis* 2025. doi:10.1371/journal.pntd.0012623 `[verified]`

**To be verified before submission** — author lists and DOIs below were written
from knowledge, not checked against a record:

5. Brandl J, et al. A community-driven reconstruction of *Aspergillus niger*
   metabolism (iJB1325). *Fungal Biol Biotechnol* 2018.
6. Lu H, et al. A consensus *S. cerevisiae* metabolic model, yeast8.
   *Nat Commun* 2019.
7. Lieven C, et al. MEMOTE for standardized genome-scale metabolic model
   testing. *Nat Biotechnol* 2020.
8. Ebrahim A, et al. COBRApy: constraint-based reconstruction and analysis for
   Python. *BMC Syst Biol* 2013.
9. Eberhardt J, et al. AutoDock Vina 1.2.0. *J Chem Inf Model* 2021.
10. Varadi M, et al. AlphaFold Protein Structure Database. *Nucleic Acids Res*.
11. Buchfink B, et al. Sensitive protein alignments at tree-of-life scale using
    DIAMOND. *Nat Methods* 2021.
12. Li H. Protein-to-genome alignment with miniprot. *Bioinformatics* 2023.
13. Fahal AH, et al. Fosravuconazole versus itraconazole for eumycetoma
    (randomised trial).
14. WHO. Mycetoma fact sheet.
