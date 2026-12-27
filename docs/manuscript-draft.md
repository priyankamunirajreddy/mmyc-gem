# Genome-scale metabolic models of four eumycetoma agents: conserved antifungal targets, a retrospective validation, and the limits of orthology-based reconstruction

**Short title:** Genome-scale metabolic models of eumycetoma agents

**Author:** Priyanka M R, BE (Biotechnology, in progress) — ORCID
[0009-0009-2912-5863](https://orcid.org/0009-0009-2912-5863)

**Affiliation:** Department of Biotechnology, Dayananda Sagar College of
Engineering, Bengaluru, Karnataka, India

**Corresponding author:** Priyanka M R, Department of Biotechnology, Dayananda
Sagar College of Engineering, Bengaluru, Karnataka, India.
Telephone: +91 99000 91116. Email: priyankamunirajreddy@gmail.com

**Keywords:** eumycetoma; *Madurella mycetomatis*; genome-scale metabolic
model; antifungal target identification; DHN-melanin

---

## Abstract

Eumycetoma is a chronic, mutilating subcutaneous infection recognised by the
World Health Organization as a neglected tropical disease. Treatment runs for a
year or more, cure is not assured, and drug development is limited by how little
is known about the causative fungi, for which no genome-scale metabolic model
has existed. We present *i*MM1140, the first such
reconstruction, for *Madurella mycetomatis*, together with models of
*M. fahalii*, *M. pseudomycetomatis* and *Scedosporium apiospermum*. *i*MM1140
contains 2184 reactions, 1782 metabolites and 1140 genes across seven
compartments. Single-gene deletion predicts 106 essential genes. Against
deletion phenotypes transferred from *Saccharomyces cerevisiae* orthologues the
predictions are enriched 2.44-fold (precision 0.558, n = 473,
*P* = 8.0 × 10⁻⁷), and against *Schizosaccharomyces pombe* 2.32-fold (precision
0.638, n = 734, *P* = 7.8 × 10⁻⁸); the two references agree with each other on
only 77.1% of shared genes, so neither is a definitive ground truth.
Removing genes with a close human orthologue leaves 71 candidates, three of
which are detected in grain proteomics. Two of those three are essential
across all four agents; isocitrate lyase is not, and is demoted accordingly.
Extending the reconstruction to the DHN-melanin pathway shows that scytalone
dehydratase is single-copy and essential for pigment while trihydroxynaphthalene
reductase has two co-orthologues and is dispensable, a contrast concordant with
reported inhibitor responses in infected *Galleria mellonella* larvae. The
discriminating variable is gene copy number, which reciprocal-best-hit
reconstruction cannot measure. The principal limitation is a biomass objective
inherited from *A. niger*.

## Lay summary

Eumycetoma is a neglected tropical disease caused by fungi we know little
about. We built the first computer models of their metabolism, shortlisted two
enzymes worth targeting with drugs, and found the models reproduce the outcome
of a published animal experiment.

## Introduction

Mycetoma is a chronic granulomatous infection of subcutaneous tissue that
spreads to fascia, muscle and bone, producing the grossly deformed limbs that
give the disease its visibility and its stigma. It was added to the WHO list of
neglected tropical diseases in 2016 ^1^. Roughly 60% of cases are eumycetoma,
of fungal origin, and *M. mycetomatis* is the most frequently isolated agent
across the endemic belt.

Management is poor by any standard. The most recent randomised trial ^2^ found
neither once-weekly fosravuconazole arm superior to daily itraconazole, each
with surgery (cure 75% with itraconazole against 65% and 50%). Therapy runs for
a year or more and recurrence is common. The underlying problem is that almost
nothing is known about how these organisms make a living inside tissue. The
molecular work that exists is recent and narrow — grain proteomics ^3^,
iron-regulatory expression ^4^, and a kinome survey proposing
cell-wall-integrity kinases as targets ^5^ — and none of it describes
metabolism at network scale.

Genome-scale metabolic models address that gap. A model couples every annotated
metabolic gene to the reactions it catalyses, and constraint-based analysis
predicts which genes the organism cannot grow without; a gene essential in the
model and absent from the human proteome is a target hypothesis generated from
public data alone.

Such models exist for *Candida*, *Aspergillus* and *Cryptococcus*, and for
several neglected-disease pathogens. **None exists for any agent of
eumycetoma.** This paper closes that gap across four species, tests one of its
predictions against an experiment already in the literature, and reports where
the standard reconstruction approach misleads.

## Materials and Methods

### Genomes

The *M. mycetomatis* mm55 assembly ^6^ was chosen over the more contiguous
GCA_022530565.1 (5 contigs, N50 9.4 Mb), which is the NCBI reference but carries
no annotation; a reconstruction requires gene models, not contiguity. That
choice has consequences reported in Results, and the contiguous assembly is used
there to correct one of them. Checksums for all downloaded files are in
`docs/provenance.md` (Table 1).

*Falciformispora senegalensis* has an assembly but no annotation, and
*Medicopsis romeroi* has neither, so neither could be modelled.

### Template selection

Two templates were evaluated by reciprocal best hits computed with DIAMOND
v2.1.9 ^7^ (E ≤ 1 × 10⁻⁵); see Table 2.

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
and cannot represent gene duplication — a limitation with consequences reported
in Results — the reconstruction was repeated **paralogue-aware**: a multi-hit
DIAMOND search (`--max-target-seqs 8`, identity ≥ 30%, query coverage ≥ 50%) in
which every subject within 60% of the top bitscore is retained as a
co-orthologue, and a duplicated template gene becomes an `or` rule over its
copies. The earlier model's curation history was carried forward.

The 60% cut-off was fixed before any downstream result was examined. Its
effect, and that of the `--max-target-seqs 8` cap, were tested afterwards
across the range 0.40–1.00: the number of template genes that map is
invariant, and over the defensible span 0.50–0.70 the species genes
entering the rules vary by 2.5% (Supplementary Material).

Gap-filling used greedy reverse deletion of the removed set rather than
mixed-integer optimisation, which did not converge with the available solver.
Candidate reactions are tested in model order, so the procedure is deterministic
and reproducible. It is not, however, a minimisation: it returns *a* feasible
set rather than a provably minimum one, and a different test order could return
a different set of comparable size. No claim here rests on minimality. Every
restored reaction was afterwards assessed individually on direct orthology
evidence, and it is those assessments, not the greedy step, that justify the
final set (`docs/gapfill-evidence.md`) (Table 3).

Each version was verified by running the model. Six *A. niger* secondary-
metabolite reactions (nigragillin, nygerone A, asperrubrol and their transport
steps) were removed as having no basis in *Madurella*; none carried a GPR or
affected growth. One placeholder gene inherited from the template (`Unknown5`,
on `r1325`) was removed: it is not a *M. mycetomatis* gene and should not have
been counted. All 1,140 remaining gene identifiers are real NCBI protein
accessions.

The model's 1,140 genes are 10.6% of the 10,707 annotated proteins in the
assembly. This is the scope of a metabolic reconstruction rather than a measure
of annotation completeness, and the template sits in the same range: iJB1325
covers 1,373 of 10,609 *A. niger* proteins (12.9%).

### Melanin pathway extension

The template stops at 1,3,6,8-tetrahydroxynaphthalene and secretes it;
*A. niger* does not synthesise DHN-melanin by the conidial route. The
*M. mycetomatis* proteome was searched with the six *A. fumigatus* pathway
enzymes and all six orthologues were recovered. Five reactions (`MEL1`–`MEL5`)
and a melanin demand were added, with KEGG compound and reaction identifiers and
EC numbers looked up rather than recalled. All five are elementally balanced
under the template's own convention; growth is unchanged.

### Quality control

MEMOTE ^10^ scores *i*MM1140 at 70.1%, against 69.3% for *i*MM776 on a model 7%
larger. Gene annotation rose from 38.6% to 46.7% by adding NCBI accessions for
all 1,140 genes and UniProt accessions for 1,138, mapped by exact sequence
identity between the NCBI and UniProt proteomes for taxon 100816 (10,703 of
10,707 matched a single entry), sequence identity being the stricter criterion.
SBO terms were assigned to
every reaction, metabolite and gene, boundary reactions by the compartment of
their metabolite.

### Essentiality, benchmarking and target prioritisation

Single-gene deletions were computed with cobrapy ^11^; a gene was called essential
when deletion reduced growth below 1% of wild type.

Predictions were benchmarked against experimentally verified *S. cerevisiae*
deletion phenotypes mapped through orthologues. The benchmark initially showed
no signal (precision 0.241 against a 0.230 base rate), traced to a medium
mismatch: yeast deletion data come from rich medium, predictions from minimal.
Opening all exchanges left no gene essential; a defined YPD-like medium —
minimal plus 30 amino acids, 7 nucleobases and 6 vitamins at
10 mmol gDW⁻¹ h⁻¹ — resolved it.

Candidate targets were obtained by removing essential genes with a close human
orthologue, defined as DIAMOND identity ≥ 40% with query coverage ≥ 50% against
the human proteome (GCF_000001405.40). Cross-species comparison was performed
both in template-gene space and, to remove the template as a shared reference,
by direct species-to-species orthology.

### Structures, selectivity and virtual screening

Structures came from AlphaFold DB ^12^ (model version 6), with docking boxes
centred on UniProt-curated active and binding sites. Screening used AutoDock
Vina 1.2.5 ^13^ in two stages — a coarse pass at exhaustiveness 2 and
refinement of the top compounds at exhaustiveness 8 — against all approved
ATC-class J and P small molecules in ChEMBL plus reference antifungals. The
complete approved library was subsequently screened against isocitrate lyase at
exhaustiveness 4: of 2,352 compounds, 1,495 could be prepared (856 are metal
complexes outside the Vina force field; caspofungin exceeds its 32-torsion
limit) and 1,489 were docked. Of those, 1,471 returned a negative score; the 18
returning positive scores (0.74 to 127.2 kcal/mol) indicate failed placement
rather than weak binding and are excluded from all ranking statistics. Ligands
were prepared with RDKit and Meeko.

The azole pocket was defined from PDB **3LD6** — human CYP51A1 with
ketoconazole, 2.8 Å — as every chain-A residue with any atom within 5.0 Å of the
ligand (18 residues). PDB numbering runs six residues behind UniProt Q16850 and
the offset was confirmed at all 18 positions before use. Human–fungal alignment
was validated against an objective anchor, the invariant heme-ligating cysteine,
which must map Cys455 to Cys471; the parameter set satisfying that constraint
was used (BLOSUM45, gap −8/−2, global; selection detailed in Supplementary).
Pocket conservation between fungal species used global pairwise alignment
(BLOSUM62, gap −11/−1).

### Code and generative AI

The analysis code was written and executed with generative AI assistance
(disclosed in the Acknowledgments). Every value reported here is regenerated by
the deposited scripts from the deposited inputs.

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
non-essential, β-1,3-glucan synthase having two co-orthologues and chitin
synthase six — correct fungal biology.

CYP51 initially failed as a positive control, and the reason generalises.
Lanosterol 14α-demethylase had entered the model as a gap-filled reaction with
**no GPR at all**; assigning GPRs by EC number produced
`KXX77924.1 or KXX80456.1`, but these are ERG11 and its obligate reductase
partner NCP1, which form a complex. The rule is `and`, not `or`. Corrected,
CYP51 becomes essential.

An audit of 33 further EC-assigned `or` rules showed that **at most nine genes
depend on how those rules are written**, and that most were invented for
reactions the template deliberately left ungenned (Supplementary Material).

### Essentiality predictions beat chance against experimental data

Precision is roughly 2.4 times the base rate with low recall — the expected
shape for a metabolism-only model tested against whole-organism phenotypes,
since the model can only be right about genes whose essentiality is metabolic.
The paralogue-aware reconstruction improves precision and the Fisher p-value by
an order of magnitude over the reciprocal-best-hit model (Table 4).

Three distinct claims are easily conflated here, and only the first is
measured by these numbers (Table 5).

The benchmark licenses the first claim only. The candidate targets below are
hypotheses generated under the second, and the third is why we describe them
as prioritised rather than validated.

The model was benchmarked a second time against an independent genome-wide
deletion collection, that of *Schizosaccharomyces pombe* ^14^. The two references are
differently related to *Madurella* — *S. cerevisiae* is Saccharomycotina,
*S. pombe* Taphrinomycotina, *Madurella* Pezizomycotina — so the point is
independence, not proximity (Table 6).

The second benchmark is larger, gives higher precision and a stronger p-value,
and recovers the same enrichment. **The validation does not depend on which
reference organism is used.**

For the 432 genes testable in both, the two reference organisms agree with each
other on only **333, or 77.1%** — 76 essential in both, 257 viable in both, 30
essential in *S. cerevisiae* alone and 69 in *S. pombe* alone. **Two yeasts with
genome-wide deletion collections disagree about a quarter of shared metabolic
genes.** This disagreement illustrates the uncertainty inherent in transferring
essentiality phenotypes between fungal species and cautions against treating
either reference as a definitive ground truth for *M. mycetomatis*. It does not
itself bound the agreement attainable with either reference, but it means that
precision against one of them is measured against a noisy standard.

Stratifying the 473 benchmarkable genes by identity to their yeast orthologue
tests whether the proxy's phylogenetic distance is what limits agreement. It is
not: enrichment is 2.95× in the less-conserved half (identity 23.4–52.4%) and
2.12× in the more-conserved half (52.4–94.9%), each significant independently,
with no detectable difference in precision (Fisher p = 0.55). Correct and
incorrect calls have near-identical median identity. The residual error tracks
what the model represents rather than how distant the benchmark organism is.

Robustness to the borrowed biomass composition was tested directly on
*i*MM1140 by sampling perturbed coefficients of the `GROWTH` reaction, twenty
random draws per scenario (seed recorded in
`comparative/biomass_perturbation_iMM1140.json`); see Table 7.

The macromolecular composition — the part actually borrowed from *A. niger* —
does not move the predictions at all, even at ±50%. Every sensitivity lies in
the growth-associated maintenance coefficient, where eleven genes change call.
Both targets this paper puts forward remain essential in all sixty draws;
isocitrate lyase is one of the eleven that flips, a third independent line of
evidence separating it from the other two.

### Three targets, of which two are strong

The three are cobalamin-independent methionine synthase (KXX73795.1,
EC 2.1.1.14), aspartate-semialdehyde dehydrogenase (KXX76393.1, EC 1.2.1.11) and
isocitrate lyase (KXX76922.1, EC 4.1.3.1). Each is essential in the model, lacks
a close human counterpart, and has been detected by mass spectrometry in grains
taken from infection ^3^. All three belong to enzyme classes with antimicrobial
precedent: humans use the B12-dependent methionine synthase rather than the MetE
fold, lack the aspartate pathway entirely, and lack the glyoxylate cycle.
UniProt independently assigns the same EC numbers that the orthology pipeline
assigned, an external check by a different route (Table 8).

#### The four models, and what survives across them

All four agents were reconstructed by the same pipeline from the same template,
so the models are directly comparable (Table 9).

Essential in all three *Madurella* species: **65 genes**. Essential in all four
agents including the *Scedosporium* outgroup: **51 genes**.

Conservation is what separates the three candidates (Table 10).

Isocitrate lyase passes every single-species filter and then fails the
comparative one: it is not essential even across the three *Madurella* species.
Because *Madurella* species are not distinguishable without molecular
identification, a target that fails here is one a clinician could not rely on.
Its binding pocket is nonetheless perfectly conserved against *M. fahalii* —
pocket conservation and target validity are independent properties
(Supplementary Material).

**The proteomic overlap is not statistically enriched and is not presented as
corroboration.** Of 1,140 model genes, 38 appear in the grain dataset; 71
candidates would be expected to contain 2.37 of them by chance and contain 3
(hypergeometric p = 0.426). The grain proteomics covers 101 mapped proteins of
a ~10,700-protein proteome, so absence is uninformative and presence is a
necessary condition rather than evidence. It is used as a filter for "observed
during infection", not as independent support.

Double-deletion scanning of 200 non-essential genes identified six
synthetically lethal pairs from 19,900 tested.

### Only two of the three survive every test

The paralogue-aware reconstruction makes the four models internally consistent:
essential fractions span 9.3–11.3%, against 16.6–20.7% under reciprocal best
hits. Growth rates differ because each species retained a different fraction of
the template, so they are not biologically comparable.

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
from the reconstruction. *M. mycetomatis* carries all six pathway enzymes (Table 11).

**No novelty is claimed for the pathway.** Its genes have been described, and
pathway inhibitors have been tested in infected larvae. That prior work is what
makes the following possible.

Copy number, measured across all four agents by whole-proteome search at
e ≤ 1 (DIAMOND); see Table 12.

Scytalone dehydratase returns exactly one hit genome-wide even at e-value 1 — no
paralogue of any kind.

With melanin as the objective, single-gene deletion in the extended model calls
scytalone dehydratase and the alb1 PKS **essential for pigment** and predicts
both THN reductases, the oxidase and the laccase to be **redundant**. Copy
number supports a prediction of potential redundancy; it does not establish that
both copies are expressed or functionally interchangeable.

In *Galleria mellonella* larvae infected with *M. mycetomatis* ^15^, carpropamid — a
scytalone dehydratase inhibitor — increased survival (P < .001) and, combined
with itraconazole, gave 17% survival against 2% for itraconazole alone
(P = .0001). The two THN reductase inhibitors tested, tricyclazole and
pyroquilon, **decreased** survival (P < .001).

**This is a retrospective concordance between predicted gene-level redundancy
and the reported inhibitor-response contrast.** The enzyme the model calls
essential is the one whose inhibitor improved survival and synergised with the
standard drug; the enzyme it calls redundant is the one whose inhibitors did
not. We state the relationship no more strongly than that. The experiment
measured larval survival after inhibitor treatment; it did not establish that
gene redundancy caused the difference, and inhibitor chemistry, off-target
activity and host toxicity are all live alternative explanations — fenoxanil
was toxic in the same study. What the model supplies is a prior mechanism that
would predict this contrast, derived from copy number alone and without access
to the experiment.

The discriminating variable is gene copy number, which the paralogue-aware
reconstruction measures and the reciprocal-best-hit model could not: *i*MM776
contained none of the three downstream enzymes.

An independent check on the orthology calls: that study names the second THN
reductase of *M. mycetomatis* as **KXX75671.1** — the accession this
reconstruction's search returned as the top arp2 hit, assigned without reference
to the paper.

Two targets in one pathway is a single concordant case, not a benchmark. The
agreement is in the direction of the contrast, not the mechanism of the harm,
and larval survival is not efficacy in human eumycetoma. The pathway's
topology was not predicted; it is textbook. What the model contributes is the
gene-level redundancy layered on top, which is the part that separates the two
enzymes.

Scytalone dehydratase is therefore reported as a pan-species, single-copy,
melanin-essential enzyme with no human homologue detectable under the stated
criteria (identity ≥ 40%, coverage ≥ 50%) and with existing chemical matter.
That is a screening criterion, not evidence of therapeutic selectivity. The two THN reductases, by contrast, do have a human homologue
(NP_055049.1, 35.1% identity, 95.5% coverage), so they would have failed the
selectivity filter as well as the redundancy test.

### Reciprocal best hits is blind to gene duplication

*M. fahalii* resists itraconazole where *M. mycetomatis* does not; the reported
mechanism is a distinct CYP51 homologue ^16^. Both copies are annotated in its
proteome. ***i*MM776 captured one** — reciprocal best hits is one-to-one by
construction and cannot represent a duplication (Table 13).

The paralogue-aware reconstruction recovers both *M. fahalii* copies —
XP_070917425.1 (65.7% identity) and XP_070912040.1 (60.2%) — the GPR becomes an
`or`, and **neither copy is essential alone**, reproducing the published
resistance mechanism. Across the whole reconstruction, 1,825 *M. mycetomatis*
template genes have co-orthologues, and 1,462 for *M. fahalii*. Since gene
duplication and target amplification are major antifungal resistance
mechanisms, **reciprocal-best-hit metabolic models should not be used to reason
about resistance.**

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
iJB1325 itself contains 77 unbalanced reactions of 2,320, and **all 72 are
inherited**. *i*MM776's lower count follows from dropping more template content,
not from better curation. Reactions without a GPR rose from 549 to 636, of which
608 have no GPR in the template either; the remaining 27 are `and` rules missing
a required orthologue, so the rule correctly resolves to nothing rather than
being weakened to a partial `or`.

### The virtual screen returned no hit

Two screens were run against isocitrate lyase: 217 approved anti-infectives (ATC
classes J and P), with the top 26 refined against both docked targets; and
subsequently **the complete approved small-molecule library, 1,489 compounds**,
of which 1,471 produced a valid pose. **No compound is nominated as a hit in
either.** Three results explain why, set out in full in the Supplementary
Material: the methionine synthase pocket scores five azoles better than
anything scored against isocitrate lyase and so cannot rank compounds; coarse
docking is unreliable for flexible ligands (Spearman ρ = 0.753 against refined
over 105 compounds); and ligand efficiency inverts the raw ranking as an
artefact of that metric, size dependence being weak.

Two observations survive. **Itraconazole scores poorly against isocitrate
lyase**, the correct result since it acts elsewhere, and a working negative
control. And **cabotegravir is the only selective compound**, preferring
isocitrate lyase over methionine synthase by 3.75 kcal mol⁻¹.

### The complete library shows *why* nothing binds

Screening the full library changed no conclusion — the best size-corrected
outlier moved from z = −2.73 to −3.30, and only droxidopa and sulfanilamide,
both small substrate-like acids, clear z ≤ −3. Sulfanilamide tops both screens,
scored independently against different library compositions.

What the full library adds is a mechanism. The top of the ranking is dominated
by small carboxylic acids, catechols and amino acids. **Isocitrate lyase
cleaves isocitrate, a tricarboxylic acid.** The pocket is selecting the
chemistry it evolved to bind.

Two measurements support this. Molecules of ≤ 16 heavy atoms are 239 of 1,471 in
the library but **23 of the top 50** after size correction — 2.83-fold
enrichment, hypergeometric p = 4.6 × 10⁻⁷. Since the size correction removes the
systematic score–size trend, a preference for small polar molecules that
survives it reflects chemistry rather than the metric.

And **citric acid ranks 15 of 1,471 in the size-corrected ranking** (58th on
raw Vina score; the correction removes the advantage large molecules hold on the
unadjusted metric). Citrate is a near-isomer of isocitrate — effectively the
substrate. It entered the library as an approved compound, not by selection, and
the pocket was defined from curated residue annotations with no reference to
substrate chemistry. Recovering it is computational consistency with
substrate-like chemistry, not a binding measurement.

The negative result is thus mechanistic rather than empty: the pocket binds
substrate mimics, no approved drug resembles isocitrate, and the appropriate
next step is fragment-based or substrate-analogue design rather than
repurposing.

## Discussion

The contribution is a set of models where none existed, validated against
external experimental data, and a target list narrowed by independent lines of
public evidence — metabolic essentiality, human non-homology and proteomic
detection in infected tissue — then stratified by conservation across four
species. Methionine synthase and aspartate-semialdehyde dehydrogenase survive
every test applied.

The melanin result warrants precision about what kind of result it is. The
model was not fitted to the larval experiment: the extension was built from
sequence, copy numbers were measured, and essentiality computed before the
experiment was consulted. What the model reproduced was not a single prediction
but a *contrast* — of two enzymes in one pathway, which is worth inhibiting —
and for a structural reason, one gene against two, that the earlier
reciprocal-best-hit model could not represent.

It is still one case, reported as corroboration rather than benchmark, and the
alternative explanation for half of it — host toxicity rather than target
redundancy — cannot be excluded.

Four negative and methodological results are reported in full in the
Supplementary Material because they are reusable — reciprocal best hits cannot
represent gene amplification; docking rankings do not transfer between
orthologues with identical pockets; sequence identity is the wrong instrument
for selectivity; and automated EC-based rule assignment manufactures false
redundancy. Two earlier conclusions of our own were refuted and corrected here.

The screening result differs from a bare failure. A screen returning nothing is
uninformative; one returning substrate mimics tells you what the pocket wants.
Recovering citrate, a substrate isomer, at rank 15 of 1,471 approved compounds —
from a pocket defined without reference to substrate chemistry — is consistent
with the pocket favouring substrate-like chemistry, and offers an explanation for
the absence of drug-like hits. This remains computational evidence, not a binding
measurement. Repurposing
libraries contain no molecules shaped like isocitrate, so the screen could not
have succeeded.

### Limitations

**The biomass objective function is borrowed.** No quantitative macromolecular
composition exists for any *Madurella* species; published work on grains ^3^ is
qualitative. Composition is known to shift with growth condition and to
propagate into flux and essentiality predictions ^18^, and the *A. niger*
biomass reaction is retained in all four models, so the assumption multiplies
across the comparison rather than cancelling.

Its consequence was tested on *i*MM1140 itself, as reported above: perturbing
the six macromolecular pool coefficients by ±30% and ±50% left all 106 essential
calls unchanged in all forty draws. That follows from the model's structure
rather than being a reassurance — macromolecular demand enters through pooled
polymerisation reactions whose fluxes scale together, so proportional changes
rescale growth without redirecting it. What does move the predictions is the
growth-associated maintenance term, likewise inherited and not calibrable
without a measured growth yield.

**The validation benchmarks are proxies, and their uncertainty has been
measured.**
There are no gene-deletion phenotype data for any eumycetoma agent, so
predictions were tested against yeast essentiality transferred through
orthologues. Three things bound this. First, **two independent genome-wide
collections give the same answer** — *S. cerevisiae* 2.44× (p = 8 × 10⁻⁷, n =
473) and *S. pombe* 2.32× (p = 8 × 10⁻⁸, n = 734) — so the result is not an
artefact of one reference. Second, **stratifying by orthologue identity shows
agreement does not improve with conservation** (2.95× in the less-conserved half
against 2.12× in the more-conserved half, precision difference p = 0.55), so
phylogenetic distance is not what limits it. Third, **the two references agree
with each other on only 77.1%** of the 432 genes testable in both, so neither
can be treated as ground truth for *M. mycetomatis* and precision against either
is measured against a noisy standard.

This remains agreement with proxies, not accuracy against *M. mycetomatis*. A
filamentous ascomycete benchmark would be better: *Neurospora crassa* has a
near-complete knockout collection in the same subphylum, but its essentiality
calls were not retrievable from the sources available here. That comparison
remains the most valuable addition to this validation.

**6.6% of essential calls are reconstruction artefacts**, down from 14.3%.
**Isocitrate lyase is among them**, which is why it is demoted.

**The proteomic overlap is not statistically enriched** (p = 0.426) and is a
filter, not evidence.

**Mannitol-1-phosphatase is retained without gene assignment** — the only such
reaction after the gap-fill evidence review (Supplementary Material).

**No prediction here has been validated genetically, though that is now
possible in principle.** *M. mycetomatis* could until recently not be modified at
all, and the CYP51 work was done in yeast transformants. A protoplast-mediated
transformation protocol with hygromycin selection has since been reported for
strain mm55, the strain modelled here ^19^. Targeted disruption has not yet been
published, so these predictions remain untested — but they are now testable.

### Future work

The decisive experiment is now available: disrupting *metE* and the ASADH gene
in mm55 by the published transformation route ^19^ would test both predictions
directly, and disrupting scytalone dehydratase against its two-copy partner
would test the redundancy mechanism. Beyond that: measuring the
growth-associated maintenance energy; predicting the missing structures;
testing compounds against the purified enzymes; and correcting the truncated
ASADH gene model in the public annotation, for which a corrected sequence is
provided (Supplementary).

## Acknowledgments

<!-- CONFIRM BEFORE SUBMISSION. Medical Mycology requires funding to be stated
here, beginning "This work was supported by...", with grant numbers in
brackets. If there was no funding, the sentence below is the correct form.
Name here anyone who advised on the work but does not meet authorship
criteria. -->

This work received no specific grant from any funding agency in the public,
commercial or not-for-profit sectors.

<!-- CONFIRM BEFORE SUBMISSION. OUP requires generative-AI use to be disclosed
in the Acknowledgments AND in the cover letter, and in Methods where the tool
was integral to the methodology.

MODEL/VERSION: the sessions of 27-28 December 2026 ran on Claude Opus 5
(Anthropic). Earlier sessions on this project may have used a different model
version -- that is not recoverable from here, so check your own account history
rather than assuming. If more than one version was used, name them all.

MONTH-MONTH 2026: the date range of your use. Your account history gives it;
so does `git log --reverse --format=%ad` in this repository once the first
commit date is known.

The final sentence is an attestation. It is true only once you have actually
checked the reported numbers against the output files and checked every
reference against its source. Do not submit it before you have. -->

**Declaration of Generative AI Use.** Claude (Anthropic; Claude Opus 4.5 and Claude Opus 5,
via claude.ai, July–December 2026) was used to assist with writing and refining the
analysis code, running the comparative, sensitivity and docking analyses, the
preparation of figures, and the writing and editing of this manuscript. No
primary data were generated by the tool. The author designed the study, selected all
data sources and methods, verified the reported values against the deposited
output files, and takes full responsibility for the accuracy, integrity, and
final content of the manuscript.

## Disclosures of Potential Conflicts of Interest

<!-- CONFIRM BEFORE SUBMISSION. This is a declaration only the author can
make. -->

None.

## Author contributions

<!-- Medical Mycology collects CRediT roles in the submission system rather
than in the manuscript. For a sole-authored paper the roles below apply; select
them at submission. -->

Priyanka M R: conceptualization, methodology, software, formal analysis,
investigation, data curation, writing — original draft, writing — review and
editing, visualization.

## Data availability

All code, models and result files are at
https://github.com/priyankamunirajreddy/mmyc-gem under the MIT licence.

The exact version used in this manuscript is archived and citable:

- Zenodo, concept DOI (always resolves to the latest version): [10.5281/zenodo.25680678](https://doi.org/10.5281/zenodo.25680678)
- Zenodo, this version (release `v2.0.0`, archived 27 December 2026): [10.5281/zenodo.25680679](https://doi.org/10.5281/zenodo.25680679)
- BioModels accession (SBML L3V1 with `fbc`, plus FROG report): [MODEL2612270001](https://www.biomodels.org/MODEL2612270001)
- Model of record within the archive: `model/model_iMM1140.xml`

Cite the version DOI for exactly the model and code described here; the concept
DOI follows later revisions.

Individual result files are listed in the repository README, and seven reports
under `docs/` document the model, melanin extension, selectivity analysis,
annotation, gap-fill evidence, paralogue-aware reconstruction and provenance.

## References

1. World Health Organization. Mycetoma fact sheet.
    https://www.who.int/news-room/fact-sheets/detail/mycetoma

2. Fahal AH, et al. Two dose levels of once-weekly fosravuconazole versus daily
   itraconazole in combination with surgery in patients with eumycetoma in
   Sudan: a randomised, double-blind, phase 2, proof-of-concept superiority
   trial. *The Lancet Infectious Diseases* 2024;24(11):1254–1265.
   doi:10.1016/S1473-3099(24)00404-3

3. Sheehan G, Konings M, Lim W, et al. Proteomic analysis of the processes
   leading to *Madurella mycetomatis* grain formation in *Galleria mellonella*
   larvae. *PLOS Neglected Tropical Diseases* 2020;14(4):e0008190.
   doi:10.1371/journal.pntd.0008190

4. Abugessaisa I, Konings M, Manabe R, et al. Iron regulatory pathways
   differentially expressed during *Madurella mycetomatis* grain development in
   *Galleria mellonella*. *Nature Communications* 2025;16:5324.
   doi:10.1038/s41467-025-60875-2

5. Konings M, et al. Kinome analysis of *Madurella mycetomatis* identified
   kinases in the cell wall integrity pathway as novel antifungal targets.
   *PLOS Neglected Tropical Diseases* 2025;19:e0013482.
   doi:10.1371/journal.pntd.0013482

6. Litvintseva AP, et al. Genomics and metagenomics of *Madurella mycetomatis*,
   a causative agent of black grain mycetoma in Sudan. *PLOS Neglected Tropical
   Diseases* 2022;16(11):e0010787. doi:10.1371/journal.pntd.0010787

7. Buchfink B, Reuter K, Drost HG. Sensitive protein alignments at
    tree-of-life scale using DIAMOND. *Nature Methods* 2021;18:366–368.
    doi:10.1038/s41592-021-01101-x

8. Lu H, et al. A consensus *S. cerevisiae* metabolic model Yeast8 and its
   ecosystem for comprehensively probing cellular metabolism. *Nature
   Communications* 2019;10:3586. doi:10.1038/s41467-019-11581-3
   (Author Correction: *Nature Communications* 2020;11:5443.
   doi:10.1038/s41467-020-19358-9)

9. Brandl J, et al. A community-driven reconstruction of the *Aspergillus niger*
   metabolic network. *Fungal Biology and Biotechnology* 2018;5:16.
   doi:10.1186/s40694-018-0060-7

10. Lieven C, et al. MEMOTE for standardized genome-scale metabolic model
    testing. *Nature Biotechnology* 2020;38:272–276.
    doi:10.1038/s41587-020-0446-y

11. Ebrahim A, et al. COBRApy: COnstraints-Based Reconstruction and Analysis for
    Python. *BMC Systems Biology* 2013;7:74. doi:10.1186/1752-0509-7-74

12. Varadi M, et al. AlphaFold Protein Structure Database: massively expanding
    the structural coverage of protein-sequence space with high-accuracy models.
    *Nucleic Acids Research* 2021;50(D1):D439–D444. doi:10.1093/nar/gkab1061

13. Eberhardt J, Santos-Martins D, Tillack AF, Forli S. AutoDock Vina 1.2.0: New
    Docking Methods, Expanded Force Field, and Python Bindings. *Journal of
    Chemical Information and Modeling* 2021;61(8):3891–3898.
    doi:10.1021/acs.jcim.1c00203

14. Kim D-U, Hayles J, Kim D, et al. Analysis of a genome-wide set of gene
    deletions in the fission yeast *Schizosaccharomyces pombe*. *Nature
    Biotechnology* 2010;28:617–623. doi:10.1038/nbt.1628

15. Lim W, Konings M, Parel F, et al. Inhibiting DHN- and DOPA-melanin
   biosynthesis pathway increased the therapeutic value of itraconazole in
   *Madurella mycetomatis* infected *Galleria mellonella*. *Medical Mycology*
   2022;60(1):myac003. doi:10.1093/mmy/myac003

16. Yoshioka I, et al. Itraconazole resistance in *Madurella fahalii* linked to a
   distinct homolog of the gene encoding cytochrome P450 14-α sterol
   demethylase. *PLOS Neglected Tropical Diseases* 2025;19:e0012623.
   doi:10.1371/journal.pntd.0012623

17. de Hoog GS, van Diepeningen AD, Mahgoub E-S, van de Sande WWJ. New
species of *Madurella*, causative agents of black-grain mycetoma. *Journal of
Clinical Microbiology* 2012;50(3):988-994. doi:10.1128/JCM.05477-11

18. Schulz C, et al. Genome-scale metabolic modelling when changes in
    environmental conditions affect biomass composition. *PLOS Computational
    Biology* 2021;17(5):e1008528. doi:10.1371/journal.pcbi.1008528

19. du Pré S, Konings M, Schoorl DJA, et al. Protoplast-mediated
    transformation of *Madurella mycetomatis* using hygromycin resistance as a
    selection marker. *PLOS Neglected Tropical Diseases* 2024;18(4):e0012092.
    doi:10.1371/journal.pntd.0012092

20. Li H. Protein-to-genome alignment with miniprot. *Bioinformatics*
    2023;39(1):btad014. doi:10.1093/bioinformatics/btad014  (cited in Supplementary Material)

## Figure legends

All six figures are generated from the deposited result files by
`comparative/make_figures.py`; none contains illustrative or representative
data. Source files are named in each legend.

![](../figures/Figure1_workflow.png)

**Figure 1. Reconstruction and prioritisation workflow.** The six stages from
genome acquisition to target prioritisation, with the method used at each.

Alt text: A left-to-right flow of six boxes: genomes, orthology, draft model, curation, validation, targets, each labelled with the method used.

![](../figures/Figure2_model_characteristics.png)

**Figure 2. The four models.** Reactions, metabolites, genes and essential
genes for *M. mycetomatis* mm55, *M. fahalii*, *M. pseudomycetomatis* and
*S. apiospermum*, all reconstructed by the same pipeline from iJB1325. All four
carry seven compartments. Source: the four SBML models and
`comparative/four_species_summary.json`.

Alt text: Four bar panels comparing reactions, metabolites, genes and essential genes across the four species models.

![](../figures/Figure3_essentiality_validation.png)

**Figure 3. Essentiality validation against two independent deletion
collections.** Confusion matrices for *S. cerevisiae* (n = 473) and
*S. pombe* (n = 734), with precision, recall, base rate, enrichment and Fisher
exact p below each. Right: of 432 genes testable against both references, the
two agree on 333 (77.1%), indicating that neither reference is a definitive
ground truth. Source: `comparative/bench_par_curated.json`,
`comparative/bench_pombe_iMM1140.json`,
`comparative/bench_cross_organism_agreement.json`.

Alt text: Two confusion matrices for the yeast and fission-yeast benchmarks, and a bar chart showing the two references agree on 333 of 432 genes.

![](../figures/Figure4_target_funnel.png)

**Figure 4. Target prioritisation funnel.** 106 essential genes; 71 remain
after removing those with a close human orthologue; 3 of those are detected in
grain proteomics, an overlap that is not statistically enriched
(hypergeometric p = 0.426) and is used as a filter rather than as evidence; 2
survive conservation across all four agents. Source:
`comparative/target_funnel_iMM1140.json`.

Alt text: Four horizontal bars narrowing from 106 essential genes to 71 candidates, 3 detected in grain and 2 robust targets.

![](../figures/Figure5_DHN_melanin.png)

**Figure 5. DHN-melanin copy number and retrospective concordance.** Left:
scytalone dehydratase is single-copy and trihydroxynaphthalene reductase has
two co-orthologues in all four agents. Right: the model's predictions beside
the reported inhibitor responses in infected *Galleria mellonella* ^15^. The
relationship is concordance, not demonstrated causation. Source:
`comparative/melanin_extension.json`, `comparative/essential_melanin.json`.

Alt text: A bar chart of gene copy number for two melanin enzymes in four species, beside a panel pairing each model prediction with the reported inhibitor response.

![](../figures/Figure6_virtual_screening.png)

**Figure 6. Virtual screen against isocitrate lyase.** Left: Vina scores for
the 1,471 compounds that produced a valid pose, of 1,489 docked; no hit
separates from the distribution. Centre:
raw score correlates with molecular size, with the fitted trend dashed and
citric acid marked. Right: after size correction, citric acid — a substrate
isomer that entered the library unselected — ranks 15 of 1,471, and molecules
of ≤ 16 heavy atoms are enriched 2.83-fold in the top 50 (p = 4.6 × 10⁻⁷).
Source: `results/full_icl_ranked.json`,
`results/full_icl_size_bias_test.json`.

Alt text: Three panels: a histogram of docking scores, a scatter of score against molecular size with citric acid marked, and a histogram of size-corrected residuals.

## Tables

**Table 1.** Genome assemblies used for reconstruction.

| Species | Assembly | Proteins | Contig N50 |
|---|---|---|---|
| *M. mycetomatis* strain mm55 | GCA_001275765.2 | 10,707 | 77 kb |
| *M. fahalii* | GCF_045866475.1 | 11,573 | 5.6 Mb |
| *M. pseudomycetomatis* | GCA_059726095.1 | 11,073 | 8.8 Mb |
| *S. apiospermum* | GCF_000732125.1 | 10,920 | 1.0 Mb |

\newpage

**Table 2.** Orthology mapping against each candidate template.

| Template | RBH pairs | Confident | Median identity | Template genes covered |
|---|---|---|---|---|
| yeast-GEM (*S. cerevisiae*) ^8^ | 2,369 | 1,915 | 42.8% | 626 / 1,143 (54.8%) |
| iJB1325 (*A. niger*) ^9^ | 5,142 | 4,589 | 50.6% | 796 / 1,373 (58.0%) |

\newpage

**Table 3.** Model versions and their properties.

| Version | Reactions | Genes | Growth (h⁻¹) | Essential | Benchmark enrichment |
|---|---|---|---|---|---|
| v1 (yeast template) | 3,204 | 573 | 0.0109 | 201 (35.1%) | — |
| v2 (*A. niger* template) | 2,048 | 744 | 0.1387 | 141 (19.0%) | — |
| v10, *i*MM776 (reciprocal best hits) | 2,045 | 779 | 0.1386 | 161 (20.7%) | 2.02× |
| Relaxed one-way best hits | 2,183 | 830 | 0.1386 | 141 (17.0%) | 2.08× |
| Paralogue-aware, uncurated | 2,187 | 1,137 | 0.1884 | 106 (9.3%) | 2.40× |
| **Paralogue-aware + curation, *i*MM1140** | **2,184** | **1,140** | **0.1884** | **106 (9.3%)** | **2.44×** |

\newpage

**Table 4.** Reciprocal-best-hit and paralogue-aware models compared.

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

\newpage

**Table 5.** What the benchmark numbers do and do not establish.

| Claim | Status in this work |
|---|---|
| The model's essentiality calls agree with yeast and fission-yeast deletion phenotypes better than chance | **Measured.** Precision 0.558 and 0.638, enrichment 2.44× and 2.32×, p = 8.02 × 10⁻⁷ and 7.83 × 10⁻⁸ |
| A gene called essential here is essential in *M. mycetomatis* | **Not measured.** No deletion collection exists for any *Madurella* species. Transfer through orthologues is an inference, and the two reference yeasts agree with each other on only 77.1% of shared genes |
| An essential gene is a viable clinical drug target | **Not measured, and not claimed.** Essentiality is a necessary condition, not a sufficient one; druggability, selectivity, tissue penetration into grain and resistance evolution are all untested here |

\newpage

**Table 6.** Essentiality benchmark against two deletion collections.

| | *S. cerevisiae* | *S. pombe* |
|---|---|---|
| Testable genes | 473 | **734** |
| Precision | 0.558 | **0.638** |
| Base rate | 0.228 | 0.275 |
| Accuracy | 0.782 | 0.743 |
| **Enrichment** | **2.44×** | **2.32×** |
| **Fisher exact** | 8.02 × 10⁻⁷ | **7.83 × 10⁻⁸** |

\newpage

**Table 7.** Biomass-coefficient perturbation and essential-call stability.

| Perturbed | Spread | Viable | Essential calls preserved |
|---|---|---|---|
| Six macromolecular pools (cell wall, DNA, lipids, pool, protein, RNA) | ±30% | 20/20 | **106 / 106 in every draw** |
| Same six pools | ±50% | 20/20 | **106 / 106 in every draw** |
| Those pools plus growth-associated maintenance (ATP, H₂O) | ±30% | 20/20 | 95–106, mean 101 |

\newpage

**Table 8.** Successive target-prioritisation filters.

| Filter | Remaining |
|---|---|
| Essential genes | 106 |
| After removing close human orthologues (35 removed) | 71 |
| Also detected in grain proteomics of infected tissue | **3** |

\newpage

**Table 9.** The four reconstructed models.

| | *M. mycetomatis* mm55 | *M. fahalii* | *M. pseudomycetomatis* | *S. apiospermum* |
|---|---|---|---|---|
| Reactions | 2,184 | 2,234 | 2,231 | 2,177 |
| Metabolites | 1,782 | 1,791 | 1,789 | 1,780 |
| Genes | 1,140 | 1,130 | 1,141 | 1,071 |
| Annotated proteome | 10,707 | 11,573 | 11,073 | 10,920 |
| Metabolic gene coverage | 10.6% | 9.8% | 10.3% | 9.8% |
| Growth (h⁻¹) | 0.1884 | 0.4670 | 0.4670 | 0.2042 |
| Essential genes | 106 (9.3%) | 125 (11.1%) | 125 (11.0%) | 121 (11.3%) |

\newpage

**Table 10.** The three candidate targets against each prioritisation criterion.

| Candidate | Essential in mm55 | No close human orthologue | Detected in grain | Essential in all *Madurella* | Essential in all four | Pocket identity to *M. fahalii* |
|---|---|---|---|---|---|---|
| Methionine synthase, metE (KXX73795.1) | yes | yes | yes | **yes** | **yes** | 16/16 residues |
| ASADH (KXX76393.1) | yes | yes | yes | **yes** | **yes** | — |
| Isocitrate lyase (KXX76922.1) | yes | yes | yes | **no** | **no** | 14/14 residues |

\newpage

**Table 11.** DHN-melanin pathway enzymes recovered in *M. mycetomatis*, with identity and coverage to their *Aspergillus fumigatus* orthologues.

| Enzyme | *M. mycetomatis* | Identity | Coverage |
|---|---|---|---|
| alb1 (PKS) | KXX76280.1 | 43.4% | 99.5% |
| ayg1 | KXX78828.1 | 54.8% | 97.8% |
| arp2 (THN reductase) | KXX75671.1 | 54.4% | 94.5% |
| arp2 (THN reductase) | KXX73930.1 | 53.8% | 90.1% |
| arp1 (scytalone dehydratase) | KXX74649.1 | 57.9% | 97.0% |
| abr1 / abr2 | KXX76282.1 / KXX77798.1 | 39.8% / 38.6% | 71.1% / 95.1% |

\newpage

**Table 12.** Copy number of scytalone dehydratase and THN reductase across the four fungal agents.

| Enzyme | *M. mycetomatis* | *M. fahalii* | *M. pseudomycetomatis* | *S. apiospermum* |
|---|---|---|---|---|
| Scytalone dehydratase | **1** | **1** | **1** | **1** |
| THN reductase | 2 | 2 | 2 | 2 |

\newpage

**Table 13.** 14α-demethylase copy number and itraconazole susceptibility. MIC values are from de Hoog et al. ^17^

<!-- CONFIRM BEFORE SUBMISSION. The MIC column is from de Hoog et al. 2012
(J Clin Microbiol 50:988-94), NOT from the Yoshioka reference cited in the
adjacent text. Units are μg/ml per that paper's Table 2 header "MIC (μg/ml)".
Two values verified against that table: M. mycetomatis 0.25 and M. fahalii >16.
The third needs your check: that table shows 0.03 for M. pseudomycetomatis with
0.06 in parentheses, so confirm from the paper which figure your 0.06 refers to
before submitting. -->

| Species | Annotated 14α-demethylases | Itraconazole MIC (μg/ml) |
|---|---|---|
| *M. mycetomatis* | 1 | 0.25 |
| ***M. fahalii*** | **2** (+ obtusifoliol) | **> 16** |
| *M. pseudomycetomatis* | 1 | 0.06 |
| *S. apiospermum* | 1 | — |

