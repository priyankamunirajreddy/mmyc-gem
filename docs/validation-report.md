# External validation of model v4

Run 2026-12-24. Phase 4 task 4.4 and Phase 5 tasks 5.2 and 5.6. This is the
first validation in the project that tests predictions against someone else's
experiments rather than against the model itself.

## 1. Benchmark against experimental yeast essentiality

Predicted essential genes in *M. mycetomatis* were compared with experimentally
determined essentiality of their *S. cerevisiae* orthologs, using the Stanford
yeast deletion project's inviable-ORF list (1,122 essential ORFs; 5,061 verified
ORFs tested), obtained from the yeast-GEM repository's `data/essentialGenes`.

Testable set: 439 model genes with a yeast ortholog that appears in the
experimental data.

| Medium used for prediction | n | TP | FP | FN | TN | Precision | Recall | Baseline | Enrichment |
|---|---|---|---|---|---|---|---|---|---|
| Minimal glucose | 439 | 26 | 82 | 75 | 256 | 0.241 | 0.257 | 0.230 | 1.05× |
| **YPD-like rich** | 439 | 23 | 29 | 78 | 309 | **0.442** | 0.228 | 0.230 | **1.92×** |

For the matched comparison: accuracy 0.756, F1 0.301, **Fisher exact
p = 3.2 × 10⁻⁴**.

The medium matters, and getting it wrong destroys the signal. The yeast
deletion collection was screened on rich medium, where biosynthetic genes are
dispensable because the nutrient is supplied. Predicting on minimal medium
makes every biosynthetic gene essential by construction, and the comparison
then measures nothing — 1.05× is chance. Against a medium matched to the
experiment, predictions are enriched for experimentally essential orthologs
almost twofold, and the enrichment is significant.

Recall stays low at 0.228, and that is expected rather than concealed: the
model contains only metabolic genes, essentiality in the deletion collection
arises from many non-metabolic causes, and essentiality is imperfectly
conserved between a budding yeast and a filamentous ascomycete. The useful
claim is precision — that a gene this model calls essential is roughly twice as
likely as chance to be essential in a real experiment.

Outputs: `results/essentiality_benchmark.tsv`, `results/essentiality_benchmark.json`,
`medium_rich_ypd.json`.

## 2. Known antifungal targets as positive controls

| Target | Drug class | In model | Genes | Essential (minimal medium) |
|---|---|---|---|---|
| Squalene epoxidase | Allylamines (terbinafine) | Yes | 1 | **Yes** |
| AROM, shikimate pathway | No human counterpart | Yes | 1 | **Yes** |
| CYP51, sterol 14α-demethylase | **Azoles — itraconazole, the drug actually used in eumycetoma** | Yes | 1 | **No** |
| Chitin synthase | — | Yes | 3 | No |
| β-1,3-glucan synthase | Echinocandins | **No** | 0 | — |

Two of these are results the project should report against itself.

**CYP51 is in the model and is not called essential.** That is a failure of the
model, not a finding about the organism: itraconazole is the mainstay of
eumycetoma treatment, so the azole target ought to be essential. The likely
cause is that the inherited biomass reaction does not impose a strict
ergosterol demand, so the sterol pathway can be bypassed. This is a concrete,
testable curation task and it traces straight back to the borrowed biomass.

**β-1,3-glucan synthase is absent entirely**, which is a known scope limit of
metabolic models — cell-wall polymer synthases are often not represented.

The three chitin synthase genes are all non-essential, which is the expected
behaviour of a redundant multigene family rather than an error.

## 3. Synthetic lethal pairs

Double-gene deletions were scanned across 200 non-essential genes
(19,900 pairs). Six pairs are lethal in combination while neither gene is
lethal alone.

Output: `results/synthetic_lethal_pairs.tsv`.

Six is a small number and reflects how much redundancy the gap-filled network
retains. These pairs are the model's suggestion for combination targets, and
they carry the same caveat as every other prediction here.

## 4. What this validation establishes, and what it does not

Established:
- Predictions are significantly better than chance against independent
  experimental data (p = 3.2 × 10⁻⁴).
- Two well-known antifungal targets are recovered correctly.
- The benchmark is reproducible from public data.

Not established:
- That any specific predicted target is real. Precision 0.442 means more than
  half the calls would be wrong even in yeast.
- Anything about *M. mycetomatis* itself experimentally. The benchmark borrows
  yeast's experiments, as the biomass borrows *A. niger*'s composition.

The CYP51 failure is the most useful single result in this report, because it
points at the biomass reaction as the next thing to fix and gives a concrete
test for whether a fix worked: a corrected model should call CYP51 essential.
