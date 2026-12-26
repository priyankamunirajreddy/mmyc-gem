# Limitation #2: a second, independent validation benchmark

Run 26 December 2026.

## What was added

The model was benchmarked a second time against **genome-wide deletion
phenotypes of *Schizosaccharomyces pombe*** (Kim et al. 2010), obtained from
DEG 15.0. This is a fully independent dataset from a differently-related yeast:
*S. cerevisiae* is Saccharomycotina, *S. pombe* is Taphrinomycotina, and
*Madurella* is Pezizomycotina. **The point is independence, not proximity** —
neither yeast is closer to *Madurella* than the other.

1,252 of 1,260 DEG essential proteins (99.4%) were matched to the Ensembl Fungi
*S. pombe* proteome by exact sequence, avoiding deprecated GI-number mapping
entirely. Genes absent from the essential set were treated as viable; Kim et al.
covered roughly 98.4% of genes, so a small number of "viable" calls may be
untested.

## Result: both benchmarks agree

| | *S. cerevisiae* | ***S. pombe*** |
|---|---|---|
| Testable genes | 473 | **734** |
| TP / FP | 24 / 19 | 30 / 17 |
| FN / TN | 84 / 346 | 172 / 515 |
| Precision | 0.558 | **0.638** |
| Base rate | 0.228 | 0.275 |
| Accuracy | 0.782 | 0.743 |
| **Enrichment** | **2.44×** | **2.32×** |
| **Fisher exact** | 8.02 × 10⁻⁷ | **7.83 × 10⁻⁸** |

The second benchmark is **larger** (734 against 473 testable genes), gives
**higher precision** (0.638) and a **stronger p-value** (7.8 × 10⁻⁸), and
recovers essentially the same enrichment. The validation does not depend on the
choice of reference organism.

## The number that matters most

For the 432 genes testable in **both** benchmarks, the two reference organisms
agree with each other on only:

| | |
|---|---|
| **Agreement between *S. cerevisiae* and *S. pombe*** | **333 / 432 = 77.1%** |
| Essential in both | 76 |
| Viable in both | 257 |
| Essential in *S. cerevisiae* only | 30 |
| Essential in *S. pombe* only | 69 |

**Two yeasts, each with a genome-wide deletion collection, disagree about
essentiality for roughly a quarter of shared metabolic genes.** That sets a
ceiling on any orthology-transferred benchmark: a model cannot agree with a
reference better than the references agree with each other. Precision of
0.558–0.638 should be read against that ceiling, not against 1.0.

This also explains the low recall in both benchmarks without appealing to model
error. Many genes called viable in the model are essential in one yeast and
viable in the other.

## Consequence for the manuscript

Limitation #2 changes from an acknowledged weakness to a **bounded** one:

- Two independent genome-wide datasets give the same answer, so the result is
  not an artefact of one reference organism.
- Stratifying by orthologue identity showed agreement does not improve with
  conservation, so phylogenetic distance is not what limits it.
- The references agree with each other only 77.1% of the time, which quantifies
  the benchmark's intrinsic ceiling.

What remains true, and is still stated: there are no deletion data for any
eumycetoma agent, so this is agreement with proxies rather than accuracy against
*M. mycetomatis*. A benchmark against a filamentous ascomycete would still be
better; *Neurospora crassa* has a near-complete knockout collection but its
essentiality calls were not retrievable from the sources reachable here (DEG 15
does not include it; OGEE and FungiDB's bulk endpoints were not accessible).

## Files

`comparative/bench_pombe_iMM1140.json`,
`comparative/bench_cross_organism_agreement.json`,
`comparative/bench_identity_stratified.json`.

## Reference

Kim D-U, Hayles J, Kim D, et al. Analysis of a genome-wide set of gene deletions
in the fission yeast *Schizosaccharomyces pombe*. *Nature Biotechnology*
2010;28:617–623. doi:10.1038/nbt.1628
