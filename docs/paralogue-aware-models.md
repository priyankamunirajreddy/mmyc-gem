# Fixing two limitations: gene duplication and template circularity

Run 2026-12-26.

## Limitation 6: reciprocal best hits is blind to gene duplication — fixed

The earlier models were built by reciprocal best hits, which is one-to-one by
construction and therefore cannot represent a gene duplication. This was
reported as a fundamental limit of the approach, with *M. fahalii*'s two CYP51
copies as the demonstration: both are annotated in its proteome and the model
captured one.

**It was not fundamental. It was a choice of threshold.**

Re-running the orthology search with up to eight hits per template gene and
keeping every hit within 60% of the top bitscore recovers co-orthologues
directly:

| | *M. mycetomatis* | *M. fahalii* |
|---|---|---|
| Template genes with a single confident hit | 4,461 | 5,462 |
| **Template genes with 2+ co-orthologues** | **1,825** | **1,462** |

For *M. fahalii*, the CYP51 template gene now maps to **both** copies —
XP_070917425.1 at 65.7% identity and XP_070912040.1 at 60.2%, both over 95%
coverage. These are the published Mfcyp51A1 and Mfcyp51A2.

### The fix reproduces a published resistance phenotype

In the paralogue-aware *M. fahalii* model the lanosterol 14α-demethylase rule
becomes `XP_070912040.1 or XP_070917425.1`, and **neither copy is essential on
its own** — which is exactly what gene redundancy predicts, and exactly the
structural basis of the reported itraconazole resistance. The model now carries
the mechanism it was previously blind to.

### The paralogue-aware model is better on every measure

Benchmarked against experimental *S. cerevisiae* deletion phenotypes under the
identical protocol:

| | Published v10 | Relaxed orthology | **Paralogue-aware** |
|---|---|---|---|
| Reactions | 2,045 | 2,183 | 2,187 |
| Genes | 779 | 830 | **1,137** |
| Essential genes | 161 (20.7%) | 141 (17.0%) | **106 (9.3%)** |
| Benchmark n | 468 | 458 | 473 |
| **Precision** | 0.484 | 0.491 | **0.548** |
| Base rate | 0.239 | 0.236 | 0.228 |
| **Enrichment** | 2.02× | 2.08× | **2.40×** |
| **Fisher exact** | 8.13 × 10⁻⁶ | 6.91 × 10⁻⁶ | **2.29 × 10⁻⁶** |
| Accuracy | 0.756 | 0.762 | **0.780** |

Essentiality falls from 20.7% to 9.3% because duplicated genes are genuinely
redundant — losing one copy is survivable. Precision *rose* at the same time,
so the model became both more conservative and more accurate. Across the four
species the essential fraction is now 9.3%, 11.1%, 11.0% and 11.3%, against a
16.6–20.7% spread before: the models are internally consistent in a way they
were not.

### Effect on the targets

| | v10 | Paralogue-aware |
|---|---|---|
| Essential | 161 | 106 |
| Close human orthologue | 53 | 36 |
| **Candidate targets** | 108 | **70** |
| Detected in grain proteomics | 3 | **3 — the same three** |

Methionine synthase, aspartate-semialdehyde dehydrogenase, isocitrate lyase,
CYP51 and both fatty-acid synthase subunits remain essential. **The three
prioritised targets are now stable across four model versions built with three
different orthology criteria.**

Species models: *M. fahalii* 2,234 reactions / 1,130 genes; *M.
pseudomycetomatis* 2,231 / 1,141; *S. apiospermum* 2,177 / 1,071.

## Limitation 4: the proteomics overlap — improved, still not significant

| | v10 | Paralogue-aware |
|---|---|---|
| Candidates | 108 | 70 |
| Grain proteins in model | 32 | 38 |
| Expected by chance | 4.44 | **2.34** |
| Observed | 3 | 3 |
| **Hypergeometric p** | **0.845** | **0.418** |

Better, and no longer *below* chance, but nowhere near significance. **The
honest framing is unchanged: proteomic detection is a necessary-condition
filter, not independent corroboration of the prediction.** The paper should
report this p-value.

## Limitation 9: template circularity in the pan-species analysis — tested

Conservation was originally computed in *A. niger* template-gene space, so
"conserved across four species" partly measured template coverage rather than
biology. Recomputing by **direct species-to-species reciprocal best hits**,
with no template involved:

| | Template-based | Direct orthology |
|---|---|---|
| Conserved across three *Madurella* | 81 | **65** |
| Conserved across all four agents | 62 | **51** |
| Methionine synthase in all-four core | yes | **yes** |
| ASADH in all-four core | yes | **yes** |
| Isocitrate lyase in core | no | **no** |

The counts drop by about 20%, which is the circularity being removed. **Every
qualitative conclusion is identical.** The stratification of the three targets —
two pan-species, one *M. mycetomatis*-specific — does not depend on the
template.

## What this means for the paper

**The paralogue-aware model should replace v10 as the published model.** It is
better validated (2.40× against 2.02×), internally consistent across species,
captures gene duplication, and yields the same three prioritised targets from a
more conservative list.

Two limitations can be rewritten rather than merely stated:

- *"Reciprocal-best-hit reconstruction cannot represent gene amplification"*
  becomes *"single-best-hit orthology misses duplications; retaining
  co-orthologues within 60% of the top bitscore recovers them, improves
  predictive accuracy, and reproduces a published resistance phenotype."*
- *"Pan-species conservation may reflect template coverage"* becomes
  *"conservation was verified by direct species-to-species orthology; counts
  fall ~20% and all conclusions hold."*

## Files

`comparative/model_{mmyc,fahalii,pseudomyc,scedo}_par.xml`,
`comparative/essential_*_par.json`, `comparative/candidate_targets_par.json`,
`comparative/candidates_*_par.json`, `comparative/core_targets_direct.json`,
`comparative/grain_overlap_test_par.json`, `comparative/bench_paralog.json`,
`comparative/build_paralog.py`.
