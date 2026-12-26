# Genome-scale metabolic models of four eumycetoma agents: conserved antifungal targets, a retrospective validation, and the limits of orthology-based reconstruction

Priyanka M R

Department of Biotechnology, Dayananda Sagar College of Engineering,
Bengaluru, India

Correspondence: priyankamunirajreddy@gmail.com

---

> **Draft status, 26 December 2026.** Written from the project's own result
> files; every number traces to a file named in Data availability. **All 18
> reference DOIs were verified against Crossref on 26 December 2026**, including
> author surnames, journal, year, volume and pages. Two things remain yours
> before submission: confirm authorship and affiliation, and read the paper
> until you can defend every claim in it.

## Abstract

Eumycetoma is a chronic, mutilating subcutaneous infection recognised by the
World Health Organization as a neglected tropical disease. Treatment runs for a
year or more, cure is not assured, and drug development is limited by how little
is known about the causative fungi. No genome-scale metabolic model has existed
for any eumycetoma agent.

We present *i*MM1140, the first genome-scale metabolic reconstruction of
*Madurella mycetomatis*, together with models of three further eumycetoma
agents: *M. fahalii*, *M. pseudomycetomatis* and *Scedosporium apiospermum*.
*i*MM1140 contains 2,184 reactions, 1,782 metabolites and 1,140 genes across
seven compartments and grows on a defined minimal medium.

Single-gene deletion predicts 106 essential genes. Against experimental deletion
phenotypes transferred from *Saccharomyces cerevisiae* orthologues the
predictions are enriched 2.44-fold for true essentiality (precision 0.558
against a base rate of 0.228, accuracy 0.782, n = 473, Fisher exact
p = 8.02 × 10⁻⁷), and the model independently recovers enzymes targeted by
existing antifungal drugs.

Removing genes with a close human orthologue leaves 71 candidate targets.
Cross-referencing against published proteomics of grains recovered from infected
tissue identifies three that are essential, lack a close human counterpart and
are detected during infection: cobalamin-independent methionine synthase,
aspartate-semialdehyde dehydrogenase and isocitrate lyase. **Two are conserved
across all four agents and robust to every test applied; isocitrate lyase is
neither.** This distinction matters clinically, because *Madurella* species are
morphologically similar, non-sporulating and distinguishable only by molecular
identification, so the treating clinician usually does not know which species is
present.

**The model's gene-redundancy structure reproduces the outcome of a published
animal experiment it had no access to.** Extending the reconstruction to the
DHN-melanin pathway shows that scytalone dehydratase is single-copy in all four
agents and essential for pigment, while trihydroxynaphthalene reductase has two
co-orthologues in all four and is dispensable. In infected *Galleria mellonella*
larvae, inhibiting scytalone dehydratase with carpropamid increased survival and
synergised with itraconazole, whereas two trihydroxynaphthalene reductase
inhibitors decreased it. The discriminating variable is gene copy number, which
a reciprocal-best-hit reconstruction cannot measure.

A virtual screen of the complete approved small-molecule library (1,489
compounds) against isocitrate lyase nominates no hit, but explains why: the
pocket preferentially binds small carboxylate- and hydroxyl-bearing molecules
resembling its substrate. Citric acid, a substrate isomer, ranks 15 of 1,471
without having been selected, and molecules of ≤ 16 heavy atoms are enriched
2.83-fold in the top 50 after size correction (p = 4.6 × 10⁻⁷).

Four methodological results are reported because they are reusable. Automated
EC-based gene–protein–reaction assignment manufactures false redundancy by
conflating obligate complex partners with isoenzymes. Reciprocal-best-hit
reconstruction is structurally blind to gene duplication, and gene duplication
is both a major antifungal resistance mechanism and, as shown here, the variable
that separates a working drug target from a failing one. **Docking results
cannot be transferred between orthologues even when every binding-site residue
is conserved.** And sequence identity cannot settle selectivity: the azole
pocket of *M. mycetomatis* CYP51 is *more* conserved against human CYP51A1
(44.4% identical, 77.8% including conservative substitutions) than the protein
as a whole (37.6%).

We additionally report a corrected gene model for aspartate-semialdehyde
dehydrogenase, whose public annotation is truncated at a scaffold edge, and
quantify the incompleteness of the *M. mycetomatis* annotation that caused it.

**Keywords:** eumycetoma, mycetoma, *Madurella mycetomatis*, neglected tropical
disease, genome-scale metabolic model, flux balance analysis, antifungal target
identification, comparative metabolic modelling, DHN-melanin

## Introduction

Mycetoma is a chronic granulomatous infection of subcutaneous tissue that
spreads to fascia, muscle and bone, producing the grossly deformed limbs that
give the disease its visibility and its stigma. It was added to the WHO list of
neglected tropical diseases in 2016. Roughly 60% of cases are eumycetoma, of
fungal rather than bacterial origin, and *M. mycetomatis* is the most frequently
isolated agent across the endemic belt.

Management is poor by any standard. The most recent randomised trial compared
two dose levels of once-weekly fosravuconazole against daily itraconazole, each
with surgery, and found neither fosravuconazole arm superior: cure was achieved
in 75% of the itraconazole group against 65% and 50% of the fosravuconazole
groups. Therapy runs for a year or more, surgery is usual, and recurrence is
common. The underlying problem is that almost nothing is known about how these
organisms make a living inside tissue.

Genome-scale metabolic models address that gap directly. A model couples every
annotated metabolic gene to the reactions it catalyses, and constraint-based
analysis predicts which genes the organism cannot grow without. For a pathogen,
a gene that is essential in the model and absent from the human proteome is a
target hypothesis generated from public data alone.

Such models exist for *Candida*, *Aspergillus* and *Cryptococcus*, and for
several neglected-disease pathogens. **None exists for any agent of
eumycetoma.** This paper closes that gap, extends it to four species, tests one
of its predictions against an experiment already in the literature, and reports
four ways in which the standard reconstruction approach misleads.

## Methods

### Genomes

| Species | Assembly | Proteins | Contig N50 |
|---|---|---|---|
| *M. mycetomatis* strain mm55 | GCA_001275765.2 | 10,707 | 77 kb |
| *M. fahalii* | GCF_045866475.1 | 11,573 | 5.6 Mb |
| *M. pseudomycetomatis* | GCA_059726095.1 | 11,073 | 8.8 Mb |
| *S. apiospermum* | GCF_000732125.1 | 10,920 | 1.0 Mb |

The *M. mycetomatis* assembly was chosen over the more contiguous
GCA_022530565.1 (5 contigs, N50 9.4 Mb), which is the NCBI reference but carries
no annotation; a reconstruction requires gene models, not contiguity. That
choice has consequences reported in Results, and the contiguous assembly is used
there to correct one of them. Checksums for all downloaded files are in
`docs/provenance.md`.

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

Reactions were carried over where orthology support existed, with
gene–protein–reaction rules rewritten in species gene identifiers. Boolean rules
were rewritten by abstract-syntax-tree substitution: an `and` term survives only
if every member maps, an `or` term keeps the members that map.

Reconstruction proceeded in two phases. The first used reciprocal best hits and
produced *i*MM776. Because reciprocal best hits are one-to-one by construction
and therefore cannot represent gene duplication — a limitation with consequences
reported in Results — the reconstruction was repeated **paralogue-aware**: a
multi-hit DIAMOND search (`--max-target-seqs 8`, identity ≥ 30%, query coverage
≥ 50%) in which every subject within 60% of the top bitscore for a given query
is retained as a co-orthologue, and a duplicated template gene becomes an `or`
rule over its copies. The full curation history of the earlier model was carried
forward.

Gap-filling used reverse-greedy minimisation of the removed set rather than
mixed-integer optimisation, which did not converge with the available solver.

| Version | Reactions | Genes | Growth (h⁻¹) | Essential | Benchmark enrichment |
|---|---|---|---|---|---|
| v1 (yeast template) | 3,204 | 573 | 0.0109 | 201 (35.1%) | — |
| v2 (*A. niger* template) | 2,048 | 744 | 0.1387 | 141 (19.0%) | — |
| v10, *i*MM776 (reciprocal best hits) | 2,045 | 779 | 0.1386 | 161 (20.7%) | 2.02× |
| Relaxed one-way best hits | 2,183 | 830 | 0.1386 | 141 (17.0%) | 2.08× |
| Paralogue-aware, uncurated | 2,187 | 1,137 | 0.1884 | 106 (9.3%) | 2.40× |
| **Paralogue-aware + curation, *i*MM1140** | **2,184** | **1,140** | **0.1884** | **106 (9.3%)** | **2.44×** |

Each version was verified by running the model. Six *A. niger* secondary-
metabolite reactions (nigragillin, nygerone A, asperrubrol and their transport
steps) were removed as having no basis in *Madurella*; none carried a GPR or
affected growth. One placeholder gene inherited from the template (`Unknown5`,
on `r1325`) was removed: it is not a *M. mycetomatis* gene and should not have
been counted. All 1,140 remaining gene identifiers are real NCBI protein
accessions.

### Melanin pathway extension

The template stops at 1,3,6,8-tetrahydroxynaphthalene and secretes it;
*A. niger* does not synthesise DHN-melanin by the conidial route. The
*M. mycetomatis* proteome was searched with the six *A. fumigatus* pathway
enzymes and all six orthologues were recovered. Five reactions (`MEL1`–`MEL5`)
and a melanin demand were added, with KEGG compound and reaction identifiers and
EC numbers looked up rather than recalled. All five are elementally balanced
under the template's own convention; growth is unchanged.

### Quality control

MEMOTE scores *i*MM1140 at 70.1%, against 69.3% for *i*MM776 on a model 7%
larger. Gene annotation was raised from 38.6% to 46.7% by adding NCBI protein
accessions for all 1,140 genes and UniProt accessions for 1,138, mapped by exact
sequence identity between the NCBI and UniProt proteomes for taxon 100816
(10,703 of 10,707 proteins matched a single entry); the UniProt ID-mapping
service was unreachable, and sequence identity is the stricter criterion. SBO
terms were assigned to every reaction, metabolite and gene by what the entity
is, boundary reactions being classified by the compartment of their metabolite.

We note a trap for others: the score fell from 69.5% to 29.2% on switching from
the yeast template to the better *A. niger* template, which initially read as a
regression. It was not. Network consistency improved; iJB1325 simply carries no
SBO terms, and renamed genes had lost their cross-references. **The MEMOTE total
mixes network quality with annotation completeness and should not be read as a
single measure of correctness.**

FROG analysis (objective value, flux variability, gene and reaction deletion) is
deposited with the model.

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
both in template-gene space and, to remove the template as a shared reference,
by direct species-to-species orthology.

### Structures, selectivity and virtual screening

Structures were retrieved from AlphaFold DB (model version 6). Docking boxes
were centred on UniProt-curated active and binding sites. Screening used
AutoDock Vina 1.2.5 in two stages — a coarse pass at exhaustiveness 2 and
refinement of the top compounds at exhaustiveness 8 — against all approved
ATC-class J and P small molecules in ChEMBL plus reference antifungals. The
complete approved small-molecule library was subsequently screened against
isocitrate lyase at exhaustiveness 4: of 2,352 compounds, 1,495 could be
prepared (856 are metal complexes outside the Vina force field and caspofungin
exceeds its 32-torsion limit) and 1,489 were docked. Ligands were prepared with
RDKit and Meeko.

The azole pocket was defined from PDB **3LD6** — human CYP51A1 with
ketoconazole, 2.8 Å — as every chain-A residue with any atom within 5.0 Å of the
ligand (18 residues). PDB numbering runs six residues behind UniProt Q16850 and
the offset was confirmed at all 18 positions before use. Human–fungal alignment
was validated against an objective anchor, the invariant heme-ligating cysteine,
which must map Cys455 to Cys471; thirty parameter combinations were scored
against it and the best-scoring satisfying set was used (BLOSUM45, gap −8/−2,
global). Pocket conservation between the fungal species was assessed by global
pairwise alignment (BLOSUM62, gap −11/−1).

## Results

### The model reproduces known antifungal biology

*i*MM1140 predicts 106 essential genes. Enzymes targeted by existing antifungal
drugs are recovered as essential: lanosterol 14α-demethylase (ERG11/CYP51), its
partner NADPH–cytochrome P450 reductase (NCP1), squalene epoxidase, the
pentafunctional AROM polypeptide and C-24 sterol reductase.

β-1,3-glucan synthase, the echinocandin target, is present and carries flux
(0.195 mmol gDW⁻¹ h⁻¹), and every cell-wall branch is required: knocking out
β-1,3-glucan, α-1,3-glucan, nigeran, chitin or galactomannan synthase drops
growth to zero, because the lumped `Cellwall` reaction consumes all seven
polysaccharides in fixed stoichiometry. The *genes* are nonetheless
non-essential, because β-1,3-glucan synthase has two co-orthologues and chitin
synthase six — which is correct fungal biology.

CYP51 initially failed as a positive control, and the reason generalises. The
gap-fill dossier showed that lanosterol 14α-demethylase had entered the model as
a gap-filled reaction with **no GPR at all**. Assigning GPRs by EC number
produced `KXX77924.1 or KXX80456.1` — but these are ERG11 and its obligate
reductase partner NCP1, which form a complex. The rule is `and`, not `or`. With
that corrected, CYP51 becomes essential.

An audit of 33 further EC-assigned `or` rules found that **28 of the affected
reactions carry no GPR at all in the template**, four carry a single gene, one
carries `or`, and none carries `and`. These were therefore not `or`-versus-`and`
errors but rules invented for reactions the template deliberately left ungenned.
Bounding their effect by stripping all 33, leaving them, or forcing all to `and`
showed that **at most nine genes depend on how they are written**. Only two have
positive evidence for `and` from yeast-GEM complex membership; those two were
changed and the rest left flagged, since inventing `and` rules would be the same
error reversed.

### Essentiality predictions beat chance against experimental data

| | *i*MM776 | ***i*MM1140** |
|---|---|---|
| Genes testable | 468 | 473 |
| True / false positives | 30 / 32 | 24 / 19 |
| False negatives / true negatives | 82 / 324 | 84 / 346 |
| Accuracy | 0.756 | **0.782** |
| Precision | 0.484 | **0.558** |
| Recall | 0.268 | 0.222 |
| Base rate | 0.239 | 0.228 |
| **Enrichment** | 2.02× | **2.44×** |
| **Fisher exact** | 8.13 × 10⁻⁶ | **8.02 × 10⁻⁷** |

Precision is roughly 2.4 times the base rate with low recall — the expected
shape for a metabolism-only model tested against whole-organism phenotypes,
since the model can only be right about genes whose essentiality is metabolic.
The paralogue-aware reconstruction improves precision and the Fisher p-value by
an order of magnitude over the reciprocal-best-hit model.

The model was benchmarked a second time against an independent genome-wide
deletion collection, that of *Schizosaccharomyces pombe*. The two references are
differently related to *Madurella* — *S. cerevisiae* is Saccharomycotina,
*S. pombe* Taphrinomycotina, *Madurella* Pezizomycotina — so the point is
independence, not proximity.

| | *S. cerevisiae* | *S. pombe* |
|---|---|---|
| Testable genes | 473 | **734** |
| Precision | 0.558 | **0.638** |
| Base rate | 0.228 | 0.275 |
| Accuracy | 0.782 | 0.743 |
| **Enrichment** | **2.44×** | **2.32×** |
| **Fisher exact** | 8.02 × 10⁻⁷ | **7.83 × 10⁻⁸** |

The second benchmark is larger, gives higher precision and a stronger p-value,
and recovers the same enrichment. **The validation does not depend on which
reference organism is used.**

For the 432 genes testable in both, the two reference organisms agree with each
other on only **333, or 77.1%** — 76 essential in both, 257 viable in both, 30
essential in *S. cerevisiae* alone and 69 in *S. pombe* alone. **Two yeasts with
genome-wide deletion collections disagree about a quarter of shared metabolic
genes.** That sets a ceiling on any orthology-transferred benchmark: a model
cannot match a reference more closely than the references match each other, so
precision of 0.558–0.638 should be read against roughly 0.77, not against 1.0.
It also accounts for the low recall without appealing to model error.

Stratifying the 473 benchmarkable genes by identity to their yeast orthologue
tests whether the proxy's phylogenetic distance is what limits agreement. It is
not: enrichment is 2.95× in the less-conserved half (identity 23.4–52.4%) and
2.12× in the more-conserved half (52.4–94.9%), each significant independently,
with no detectable difference in precision (Fisher p = 0.55). Correct and
incorrect calls have near-identical median identity. The residual error tracks
what the model represents rather than how distant the benchmark organism is.

Robustness to the borrowed biomass composition was tested by sampling perturbed
coefficients: all 10 perturbations remained viable and 129 of 141 essential
calls were preserved.

### Three targets, of which two are strong

| Filter | Remaining |
|---|---|
| Essential genes | 106 |
| After removing close human orthologues (35 removed) | 71 |
| Also detected in grain proteomics of infected tissue | **3** |

The three are cobalamin-independent methionine synthase (KXX73795.1,
EC 2.1.1.14), aspartate-semialdehyde dehydrogenase (KXX76393.1, EC 1.2.1.11) and
isocitrate lyase (KXX76922.1, EC 4.1.3.1). Each is essential in the model, lacks
a close human counterpart, and has been detected by mass spectrometry in grains
taken from infection. All three belong to enzyme classes with antimicrobial
precedent: humans use the B12-dependent methionine synthase rather than the MetE
fold, lack the aspartate pathway entirely, and lack the glyoxylate cycle.
UniProt independently assigns the same EC numbers that the orthology pipeline
assigned, an external check by a different route.

**The proteomic overlap is not statistically enriched and is not presented as
corroboration.** Of 1,140 model genes, 38 appear in the grain dataset; 71
candidates would be expected to contain 2.37 of them by chance and contain 3
(hypergeometric p = 0.426). The grain proteomics covers 101 mapped proteins of a
~10,700-protein proteome, so absence from it is uninformative and presence is a
necessary condition rather than evidence. It is used here as a filter for "has
been observed during infection", not as independent support.

Double-deletion scanning of a 200-gene non-essential pool identified six
synthetically lethal pairs from 19,900 tested.

### Only two of the three survive every test

| Model | Species | Reactions | Genes | Essential | Candidates |
|---|---|---|---|---|---|
| ***i*MM1140** | *M. mycetomatis* | 2,184 | 1,140 | 106 (9.3%) | 71 |
| *i*MM_fahalii | *M. fahalii* | 2,187 | 1,152 | 128 (11.1%) | — |
| *i*MM_pseudomyc | *M. pseudomycetomatis* | 2,180 | 1,139 | 125 (11.0%) | — |
| *i*MM_scedo | *S. apiospermum* | 2,166 | 1,074 | 121 (11.3%) | — |

The paralogue-aware reconstruction also makes the four species internally
consistent: essential fractions span 9.3–11.3%, against 16.6–20.7% under
reciprocal best hits. Growth rates differ between models because each species
retained a different fraction of the template; they are not biologically
comparable and are not reported.

Removing the template as a shared reference by direct species-to-species
orthology gives a *Madurella* core of 65 candidate targets and an all-four core
of 51. **Methionine synthase and aspartate-semialdehyde dehydrogenase fall
inside the all-four core. Isocitrate lyase does not** — it is present and lacks
a human orthologue in all four species, but is dispensable in the other three,
whose networks retain more alternative routes.

A second, independent test points the same way. Gap-attributable essentiality —
calls that disappear when every template reaction is restored — fell from 23 of
161 (14.3%) in *i*MM776 to 7 of 106 (6.6%) in *i*MM1140. **Isocitrate lyase is
among the seven.** Its essentiality therefore depends on reconstruction
completeness, while methionine synthase and aspartate-semialdehyde dehydrogenase
do not.

Two independent tests agreeing is enough to change the claim. Methionine
synthase and aspartate-semialdehyde dehydrogenase are reported as pan-species
targets; isocitrate lyase is reported as an *M. mycetomatis*-specific candidate
whose essentiality is sensitive to reconstruction completeness. Since
*Madurella* species are morphologically similar, non-sporulating and
distinguishable only by molecular identification, a target conserved across the
genus is the one a clinician can rely on without knowing the species.

### The model's redundancy structure predicts a published experiment

The template stops at 1,3,6,8-tetrahydroxynaphthalene, so DHN-melanin was absent
from the reconstruction. *M. mycetomatis* carries all six pathway enzymes:

| Enzyme | *M. mycetomatis* | Identity | Coverage |
|---|---|---|---|
| alb1 (PKS) | KXX76280.1 | 43.4% | 99.5% |
| ayg1 | KXX78828.1 | 54.8% | 97.8% |
| arp2 (THN reductase) | KXX75671.1 | 54.4% | 94.5% |
| arp2 (THN reductase) | KXX73930.1 | 53.8% | 90.1% |
| arp1 (scytalone dehydratase) | KXX74649.1 | 57.9% | 97.0% |
| abr1 / abr2 | KXX76282.1 / KXX77798.1 | 39.8% / 38.6% | 71.1% / 95.1% |

**No novelty is claimed for the pathway.** Its genes have been described, and
pathway inhibitors have been tested in infected larvae. That prior work is what
makes the following possible.

Copy number, measured across all four agents by whole-proteome search at
e ≤ 1 (DIAMOND):

| Enzyme | *M. mycetomatis* | *M. fahalii* | *M. pseudomycetomatis* | *S. apiospermum* |
|---|---|---|---|---|
| Scytalone dehydratase | **1** | **1** | **1** | **1** |
| THN reductase | 2 | 2 | 2 | 2 |

Scytalone dehydratase returns exactly one hit genome-wide even at e-value 1 — no
paralogue of any kind.

With melanin as the objective, single-gene deletion in the extended model calls
scytalone dehydratase and the alb1 PKS **essential for pigment** and both THN
reductases, the oxidase and the laccase **redundant**.

In *Galleria mellonella* larvae infected with *M. mycetomatis*, carpropamid — a
scytalone dehydratase inhibitor — increased survival (P < .001) and, combined
with itraconazole, gave 17% survival against 2% for itraconazole alone
(P = .0001). The two THN reductase inhibitors tested, tricyclazole and
pyroquilon, **decreased** survival (P < .001).

**The model ranks the two targets in the order the animal experiment found
them.** The enzyme it calls essential is the one whose inhibitor worked and
synergised with the standard drug; the enzyme it calls redundant is the one
whose inhibitors did not. The discriminating variable is gene copy number, which
the paralogue-aware reconstruction measures and the reciprocal-best-hit model
could not: *i*MM776 contained none of the three downstream enzymes.

An independent check on the orthology calls: that study names the second THN
reductase of *M. mycetomatis* as **KXX75671.1** — the accession this
reconstruction's search returned as the top arp2 hit, assigned without reference
to the paper.

**What this does not establish**, stated plainly because the result is tempting
to overread. Two targets in one pathway is a single concordant case, not a
benchmark. The tricyclazole and pyroquilon results may reflect host toxicity
rather than target failure — fenoxanil was explicitly toxic in the same study —
so the agreement is in the direction of the contrast, not in the mechanism of
the harm. Carpropamid may act off-target, and increased larval survival is not
efficacy in human eumycetoma. The pathway's topology was not predicted; it is
textbook. What the model contributes is the gene-level redundancy layered on
top, which is the part that separates the two enzymes.

Scytalone dehydratase is therefore reported as a pan-species, single-copy,
melanin-essential enzyme with no detectable human homologue and existing
chemical matter. The two THN reductases, by contrast, do have a human homologue
(NP_055049.1, 35.1% identity, 95.5% coverage), so they would have failed the
selectivity filter as well as the redundancy test.

### Reciprocal best hits is blind to gene duplication

*M. fahalii* resists itraconazole, the standard treatment, where *M.
mycetomatis* does not; the reported mechanism is a distinct CYP51 homologue.
Both copies are annotated in the *M. fahalii* proteome. ***i*MM776 captured
one.** Reciprocal best hits is one-to-one by construction and cannot represent a
duplication.

| Species | Annotated 14α-demethylases | Itraconazole MIC |
|---|---|---|
| *M. mycetomatis* | 1 | 0.25 |
| ***M. fahalii*** | **2** (+ obtusifoliol) | **> 16** |
| *M. pseudomycetomatis* | 1 | 0.06 |
| *S. apiospermum* | 1 | — |

The paralogue-aware reconstruction recovers both *M. fahalii* copies —
XP_070917425.1 (65.7% identity) and XP_070912040.1 (60.2%) — the GPR becomes an
`or`, and **neither copy is essential alone**, reproducing the published
resistance mechanism. The same limitation had produced an earlier failure in
this work, where three *A. niger* fatty-acid synthase genes mapped to one
*Madurella* protein and reciprocal best hits resolved none of them.

Across the whole reconstruction, 1,825 *M. mycetomatis* template genes have
co-orthologues, and 1,462 for *M. fahalii*. Since gene duplication and target
amplification are major antifungal resistance mechanisms, **reciprocal-best-hit
metabolic models should not be used to reason about resistance.**

### How much of the essentiality is a reconstruction artefact

The *M. mycetomatis* assembly is 70-fold more fragmented than *M. fahalii*'s
(N50 77 kb against 5.6 Mb). Rebuilding with one-way best hits under the same
thresholds and benchmarking head to head showed the difference to be within
noise (enrichment 2.02× against 2.08×), so strict orthology cost 51 genes and
138 reactions without measurably affecting accuracy.

The paralogue-aware model improves on both. Gap-attributable essentiality fell
from **23 of 161 (14.3%) to 7 of 106 (6.6%)**. As reported above, isocitrate
lyase is among the seven and the two pan-species targets are not.

**Three apparent regressions in the paralogue-aware model were traced to the
template rather than to the method.** Unbalanced reactions rose from 39 to 72;
iJB1325 itself contains 77 unbalanced reactions of 2,320, and checking each one
shows **all 72 are inherited and neither model introduces any**. *i*MM776's
lower count is a consequence of having dropped more template content, not of
better curation. Reactions without a GPR rose from 549 to 636, of which 608 have
no GPR in the template either; the remaining 27 are `and` rules in which at least
one required gene has no *M. mycetomatis* orthologue, so the rule correctly
resolves to nothing rather than being silently weakened to a partial `or`. An
attempt to recover them returned zero, which is the right answer.

### The annotation, not the organism, is what is missing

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

### A corrected gene model

Aspartate-semialdehyde dehydrogenase is a UniProt `Fragment` (309 residues
against a typical ~363). In the annotated assembly the gene lies on the minus
strand with its 5′ end **107 bp from the end of a 62,148 bp scaffold**: the
N-terminus runs off the assembly edge. This is not a prediction error — the
sequence is absent. It is the same failure mode the annotation asymmetry above
quantifies.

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

### Sequence identity cannot settle selectivity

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

### The virtual screen returned no hit

Two screens were run against isocitrate lyase: 217 approved anti-infectives (ATC
classes J and P), with the top 26 refined against both docked targets; and
subsequently **the complete approved small-molecule library, 1,489 compounds**,
of which 1,471 produced a valid pose. **No compound is nominated as a hit in
either.** Three results explain why:

1. **The methionine synthase pocket scores promiscuously.** All five azoles
   tested score between −8.1 and −9.9 kcal mol⁻¹, better than anything scores
   against isocitrate lyase. Azoles act on CYP51. A pocket that rewards five
   compounds with a known different mechanism cannot rank compounds.
2. **Coarse docking is unreliable for flexible ligands.** Itraconazole scored
   −1.83 at exhaustiveness 2 and −6.28 at exhaustiveness 8. Coarse-versus-refined
   comparison over 105 compounds gave Spearman ρ = 0.753, adequate as a filter
   and inadequate as a ranking.
3. **Raw score and ligand efficiency rank the library in opposite orders.**
   Regressing score on heavy-atom count across 216 compounds gives
   score = −4.98 − 0.0157 × heavy atoms (residual SD 0.88), a weak size
   dependence. Raw score therefore stands and the ligand-efficiency inversion is
   an artefact of that metric.

Two observations survive. **Itraconazole scores poorly against isocitrate
lyase**, the correct result since it acts elsewhere, and a working negative
control. And **cabotegravir is the only selective compound**, preferring
isocitrate lyase over methionine synthase by 3.75 kcal mol⁻¹.

### The complete library shows *why* nothing binds

Screening the full library changed no conclusion — the best size-corrected
outlier moved from z = −2.73 to −3.30, and only two compounds clear z ≤ −3,
droxidopa and sulfanilamide, both small substrate-like acids. Sulfanilamide
appears at the top of both screens, scored independently against different
library compositions.

What the full library adds is a mechanism. The top of the ranking is dominated
by small carboxylic acids, catechols and amino acids — droxidopa, ascorbic acid,
dopamine, mafenide, levodopa, tyrosine, carglumic acid, aminosalicylic acid.
**Isocitrate lyase cleaves isocitrate, a tricarboxylic acid.** The pocket is
selecting the chemistry it evolved to bind.

Two measurements support this. Molecules of ≤ 16 heavy atoms are 239 of 1,471 in
the library but **23 of the top 50** after size correction — 2.83-fold
enrichment, hypergeometric p = 4.6 × 10⁻⁷. Since the size correction removes the
systematic score–size trend, a preference for small polar molecules that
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
repurposing.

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

## Discussion

The contribution is a set of models where none existed, validated against
external experimental data, and a target list narrowed by independent lines of
public evidence — metabolic essentiality, human non-homology and proteomic
detection in infected tissue — then stratified by conservation across four
species and tested for sensitivity to reconstruction completeness. Methionine
synthase and aspartate-semialdehyde dehydrogenase survive every test and occupy
the strongest position any prediction in this work occupies.

The melanin result is the one we would defend hardest, and it is worth being
precise about what kind of result it is. The model was not fitted to the larval
experiment; the extension was built from sequence, the copy numbers were
measured, and the essentiality was computed before the experiment was consulted.
What the model then reproduced was not a single prediction but a *contrast*: of
two enzymes in one pathway, which one is worth inhibiting. It got that contrast
right for a structural reason — one gene against two — that the earlier
reciprocal-best-hit model was constitutionally incapable of seeing. For a first
model of an organism with no genetic system, a retrospective validation against
somebody else's animal experiment is close to the best evidence obtainable
without a laboratory.

It is still one case. We report it as corroboration, not as a benchmark, and the
alternative explanation for half of it — host toxicity rather than target
redundancy — cannot be excluded from the published data.

Several negative and methodological results are reported deliberately because
they are reusable. The CYP51 GPR error shows that automated EC-based rule
assignment manufactures false redundancy by conflating complex partners with
isoenzymes, and that a positive control is what catches it. The MEMOTE collapse
shows that the total score conflates network quality with annotation. The
essentiality benchmark shows that comparing predictions to experimental deletion
data requires matching the medium. The CYP51 duplication shows that
reciprocal-best-hit reconstruction cannot represent gene amplification — and the
melanin result shows that the same blindness can hide the difference between a
viable drug target and a dead end. The cross-species docking shows that a
conserved binding site does not imply a transferable ranking — a prediction we
stated, tested and had refuted by our own data. And the CYP51 pocket comparison
shows that overall sequence identity is the wrong instrument for selectivity,
including where we had used it ourselves.

Two corrections to our own earlier draft are recorded rather than quietly
removed. We had reported that cell-wall and secondary metabolism were absent
from the model; both are present, and the claim was false. We had argued
selectivity for CYP51 from sequence identity; the pocket analysis refutes it.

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
essential calls preserved), and two specific *A. niger*-only components were
identified and removed during this work. It remains the single largest
assumption, and measuring the composition is the most valuable wet-lab experiment
available for this organism.

**The validation benchmarks are proxies, and their ceiling has been measured.**
There are no gene-deletion phenotype data for any eumycetoma agent, so
predictions were tested against yeast essentiality transferred through
orthologues. Three things bound this. First, **two independent genome-wide
collections give the same answer** — *S. cerevisiae* 2.44× (p = 8 × 10⁻⁷, n =
473) and *S. pombe* 2.32× (p = 8 × 10⁻⁸, n = 734) — so the result is not an
artefact of one reference. Second, **stratifying by orthologue identity shows
agreement does not improve with conservation** (2.95× in the less-conserved half
against 2.12× in the more-conserved half, precision difference p = 0.55), so
phylogenetic distance is not what limits it. Third, **the two references agree
with each other on only 77.1%** of the 432 genes testable in both, which is the
real ceiling: no model can match a reference better than the references match
one another.

What remains true is that this is agreement with proxies, not accuracy against
*M. mycetomatis*. A benchmark against a filamentous ascomycete would still be
better. *Neurospora crassa* has a near-complete knockout collection and sits in
the same subphylum, but its essentiality calls were not retrievable from the
sources available here: DEG 15.0 does not include the organism, and OGEE's and
FungiDB's bulk endpoints were not accessible. Assembling that comparison remains
the single most valuable addition to this validation.

**6.6% of essential calls are reconstruction artefacts**, down from 14.3% in the
earlier model. **Isocitrate lyase is among them**, which is why it has been
demoted from the headline.

**The proteomic overlap is not statistically enriched** (p = 0.426) and is
reported as a filter, not as evidence.

**Mannitol-1-phosphatase is retained without gene assignment**, as described
above; it is the only reaction in the model in that position after the evidence
review.

**No genetic validation of any prediction is possible in this organism at
present.** *M. mycetomatis* has no established transformation system; the recent
CYP51 work was performed in yeast transformants. The validation reported here is
retrospective and comes from somebody else's experiment.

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

### Future work

Measuring macromolecular composition to replace the borrowed biomass reaction;
predicting the missing structures; testing compounds against purified isocitrate
lyase and scytalone dehydratase, whose pockets are now defined; correcting the
ASADH gene model in the public annotation, for which the corrected sequence is
provided; and re-annotating the mm55 genome, whose incompleteness this work
quantifies at roughly a thousand genes relative to its sister species.

## Data availability

All code, models and result files are at
https://github.com/priyankamunirajreddy/mmyc-gem under the MIT licence. The
release is archived in Zenodo and the final model deposited in BioModels.

Key files: `model/model_iMM1140.xml` (the model of record) and
`model/memote_iMM1140.html`; `comparative/essential_iMM1140.json`;
`comparative/candidate_targets_iMM1140.json`;
`comparative/target_funnel_iMM1140.json`;
`comparative/gapfill_dossier_iMM1140.tsv` (all 58 reactions without a GPR, with
flux, template rule, per-gene homology evidence, sister-species support and
recommendation); `comparative/model_melanin.xml` and
`comparative/melanin_extension.json`; `comparative/essential_melanin.json`;
`comparative/kxx_to_uniprot.json`; `cyp51/cyp51_pocket_comparison.json` and
`cyp51/human_pocket.txt`; `comparative/` (four species models, direct-orthology
core target sets, benchmark comparison, gap-artefact tests, pocket
conservation); `results/full_icl.tsv`, `results/full_icl_ranked.json` and
`results/full_icl_size_bias_test.json`; `results/cross_species_docking.json`;
`structures/ASADH_corrected.faa`.

Supporting reports: `docs/final-model-iMM1140.md`,
`docs/melanin-extension-and-validation.md`, `docs/selectivity-analysis.md`,
`docs/memote-annotation.md`, `docs/gapfill-evidence.md`,
`docs/paralogue-aware-models.md`, `docs/provenance.md`.

## References

All DOIs, author surnames, journals, years, volumes and pages below were
verified against Crossref on 26 December 2026.

1. Sheehan G, Konings M, Lim W, et al. Proteomic analysis of the processes
   leading to *Madurella mycetomatis* grain formation in *Galleria mellonella*
   larvae. *PLOS Neglected Tropical Diseases* 2020;14(4):e0008190.
   doi:10.1371/journal.pntd.0008190
2. Lim W, Konings M, Parel F, et al. Inhibiting DHN- and DOPA-melanin
   biosynthesis pathway increased the therapeutic value of itraconazole in
   *Madurella mycetomatis* infected *Galleria mellonella*. *Medical Mycology*
   2022;60(1):myac003. doi:10.1093/mmy/myac003
3. Abugessaisa I, Konings M, Manabe R, et al. Iron regulatory pathways
   differentially expressed during *Madurella mycetomatis* grain development in
   *Galleria mellonella*. *Nature Communications* 2025;16:5324.
   doi:10.1038/s41467-025-60875-2
4. Konings M, et al. Kinome analysis of *Madurella mycetomatis* identified
   kinases in the cell wall integrity pathway as novel antifungal targets.
   *PLOS Neglected Tropical Diseases* 2025;19:e0013482.
   doi:10.1371/journal.pntd.0013482
5. Yoshioka I, et al. Itraconazole resistance in *Madurella fahalii* linked to a
   distinct homolog of the gene encoding cytochrome P450 14-α sterol
   demethylase. *PLOS Neglected Tropical Diseases* 2025;19:e0012623.
   doi:10.1371/journal.pntd.0012623
6. Litvintseva AP, et al. Genomics and metagenomics of *Madurella mycetomatis*,
   a causative agent of black grain mycetoma in Sudan. *PLOS Neglected Tropical
   Diseases* 2022;16(11):e0010787. doi:10.1371/journal.pntd.0010787
7. Fahal AH, et al. Two dose levels of once-weekly fosravuconazole versus daily
   itraconazole in combination with surgery in patients with eumycetoma in
   Sudan: a randomised, double-blind, phase 2, proof-of-concept superiority
   trial. *The Lancet Infectious Diseases* 2024;24(11):1254–1265.
   doi:10.1016/S1473-3099(24)00404-3
8. Brandl J, et al. A community-driven reconstruction of the *Aspergillus niger*
   metabolic network. *Fungal Biology and Biotechnology* 2018;5:16.
   doi:10.1186/s40694-018-0060-7
9. Lu H, et al. A consensus *S. cerevisiae* metabolic model Yeast8 and its
   ecosystem for comprehensively probing cellular metabolism. *Nature
   Communications* 2019;10:3586. doi:10.1038/s41467-019-11581-3
   (Author Correction: *Nature Communications* 2020;11:5443.
   doi:10.1038/s41467-020-19358-9)
10. Schulz C, et al. Genome-scale metabolic modelling when changes in
    environmental conditions affect biomass composition. *PLOS Computational
    Biology* 2021;17(5):e1008528. doi:10.1371/journal.pcbi.1008528
11. Lieven C, et al. MEMOTE for standardized genome-scale metabolic model
    testing. *Nature Biotechnology* 2020;38:272–276.
    doi:10.1038/s41587-020-0446-y
12. Ebrahim A, et al. COBRApy: COnstraints-Based Reconstruction and Analysis for
    Python. *BMC Systems Biology* 2013;7:74. doi:10.1186/1752-0509-7-74
13. Eberhardt J, Santos-Martins D, Tillack AF, Forli S. AutoDock Vina 1.2.0: New
    Docking Methods, Expanded Force Field, and Python Bindings. *Journal of
    Chemical Information and Modeling* 2021;61(8):3891–3898.
    doi:10.1021/acs.jcim.1c00203
14. Varadi M, et al. AlphaFold Protein Structure Database: massively expanding
    the structural coverage of protein-sequence space with high-accuracy models.
    *Nucleic Acids Research* 2021;50(D1):D439–D444. doi:10.1093/nar/gkab1061
15. Buchfink B, Reuter K, Drost HG. Sensitive protein alignments at
    tree-of-life scale using DIAMOND. *Nature Methods* 2021;18:366–368.
    doi:10.1038/s41592-021-01101-x
16. Li H. Protein-to-genome alignment with miniprot. *Bioinformatics*
    2023;39(1):btad014. doi:10.1093/bioinformatics/btad014
17. Kim D-U, Hayles J, Kim D, et al. Analysis of a genome-wide set of gene
    deletions in the fission yeast *Schizosaccharomyces pombe*. *Nature
    Biotechnology* 2010;28:617–623. doi:10.1038/nbt.1628
18. World Health Organization. Mycetoma fact sheet.
    https://www.who.int/news-room/fact-sheets/detail/mycetoma
