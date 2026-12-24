# Target prioritisation — three targets confirmed in infected tissue

Run 2026-12-24, model v7. This combines the metabolic predictions with two
independent published datasets, and narrows 98 candidates to three with
direct evidence from the disease itself.

## The three

Essential in the model, no close human orthologue, **and detected by
proteomics in grains taken from infected tissue**:

| Protein | Enzyme | EC | Yeast ortholog | Why it is a credible target |
|---|---|---|---|---|
| KXX73795.1 | **Methionine synthase** | 2.1.1.14 | YER091C (MET6) | The cobalamin-independent form. Humans use the B12-dependent enzyme instead, so the fold is not shared. An established antifungal target in *Candida* and *Cryptococcus* |
| KXX76393.1 | **Aspartate-semialdehyde dehydrogenase** | 1.2.1.11 | YDR158W (HOM2) | Gateway of the aspartate pathway to threonine, methionine and lysine. The pathway is absent in humans — a classic antimicrobial target class |
| KXX76922.1 | **Isocitrate lyase** | 4.1.3.1, 4.1.3.30 | YER065C (ICL1) | Glyoxylate cycle, absent in humans, and a virulence factor in fungal infection. Independently chosen as the docking target in published *Mycobacterium ulcerans* work |

Each clears three independent filters: the model says the organism cannot grow
without it, homology says humans do not have a close counterpart, and
somebody else's mass spectrometry says the protein is actually there during
infection. Nothing in this project is better supported.

## How the filtering ran

| Stage | Count |
|---|---|
| Genes in model v7 | 776 |
| Essential | 157 |
| After removing close human orthologues | 98 |
| *M. mycetomatis* proteins detected in grains (Sheehan 2020, doi:10.1371/journal.pntd.0008190, not read in full) | 129 accessions, 101 mapped to genome protein IDs |
| Of those, present in the metabolic model | 32 |
| Of those, predicted essential | 6 |
| **Candidate targets also detected in grains** | **3** |

The grain proteomics covers only 101 mapped proteins out of a ~10,700-protein
proteome, so absence from that list means nothing — a protein can be essential
and present without having been detected. Three confirmed hits out of 98
candidates is therefore a floor, not a ceiling.

Output: `results/grain_expression_check.json`.

## Cross-check against the published kinome

The *M. mycetomatis* kinome paper (Konings 2025,
doi:10.1371/journal.pntd.0013482, not read in full) lists 166 kinases, 109
with an *A. nidulans* deletion phenotype.

| Measure | Value |
|---|---|
| Kinases in the published kinome | 166 |
| Also present in the metabolic model | **4** |
| With comparable *A. nidulans* deletion data | 2 |
| Agreement with the model's essentiality call | 1 / 2 |

Two overlapping genes is not a validation, and reporting it as one would be
dishonest. The real finding is that **the two approaches barely overlap**:
kinases are signalling proteins and a metabolic model contains metabolic
enzymes. The kinome study and this model address different halves of the
druggable proteome, so they are complementary rather than confirmatory. A
combined target list is more useful than either alone.

Output: `results/kinome_crosscheck.json`.

## Balance curation, continued

| Class | Count | Resolution |
|---|---|---|
| R-group lipid artefacts | 21 | Not fixable — the template represents lipid classes generically |
| *A. niger*-specific secondary metabolites | 3 | **Removed** — nigragillin, nygerone A and asperrubrol are *A. niger* natural products with no reason to exist in *Madurella*. None carried a GPR or affected growth |
| Needing manual chemistry | 6 | Listed with equations and flux for decision |

Model v7: 2,045 reactions, 27 unbalanced, growth unchanged at 0.1386.

Outputs: `results/unbalanced_v6.tsv`, `results/balance_proposals_v6.json`.

Of the six remaining, only IPC synthase (r855) is required for growth; the
other five can be removed instead of repaired if the chemistry proves
intractable, since the model does not depend on them.

## What this does not establish

The three top targets are predictions supported by convergent evidence, not
validated targets. No compound has been tested, no gene has been knocked out
in this organism, and the biomass reaction behind the essentiality calls still
comes from *A. niger*. What has been shown is that three enzymes pass every
filter that public data can apply.
