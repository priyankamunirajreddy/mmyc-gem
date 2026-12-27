# Co-orthologue threshold sensitivity (run 2026-12-27)

Addresses the review point that the 60% bitscore rule in `build_paralog.py`
needs justification.

## How it was run

Reference data re-downloaded from NCBI (the originals were lost with the old
working container):

| File | Accession | Count |
|---|---|---|
| *A. niger* proteome (template) | GCF_000002855.3 | 10,609 proteins |
| *A. niger* annotation | GCF_000002855.3 | `genomic.gff` |
| *M. mycetomatis* mm55 proteome | GCA_001275765.2 | 10,707 proteins |

The 10,707 figure reproduces the Methods table exactly.

Search repeated with DIAMOND v2.1.9, identical settings to the pipeline:
`--max-target-seqs 8 --evalue 1e-5`, hits filtered at identity >= 30% and
query coverage >= 50%. Template gene -> protein mapping parsed from the GFF
with the same logic as `build_paralog.py`. Only the grouping threshold was
varied.

## Result 1 - threshold scan

| Threshold | Template genes mapped | Duplicated groups | Mean group size | Max group | Distinct Mm genes |
|---|---|---|---|---|---|
| 0.40 | 6,286 | 2,219 (35.3%) | 1.843 | 8 | 6,035 |
| 0.50 | 6,286 | 2,035 (32.4%) | 1.733 | 8 | 5,977 |
| 0.55 | 6,286 | 1,925 (30.6%) | 1.678 | 8 | 5,955 |
| **0.60 (used)** | **6,286** | **1,825 (29.0%)** | **1.618** | **8** | **5,902** |
| 0.65 | 6,286 | 1,750 (27.8%) | 1.562 | 8 | 5,866 |
| 0.70 | 6,286 | 1,678 (26.7%) | 1.513 | 8 | 5,830 |
| 0.80 | 6,286 | 1,455 (23.1%) | 1.378 | 8 | 5,707 |
| 0.90 | 6,286 | 1,151 (18.3%) | 1.242 | 8 | 5,549 |
| 1.00 | 6,286 | 648 (10.3%) | 1.105 | 3 | 5,285 |

**Template genes mapped is invariant at 6,286 across the whole range.** The
threshold decides only how many co-orthologues a mapped gene gets, never
whether it maps. Gene coverage of the model therefore does not depend on this
parameter at all.

The duplication fraction declines smoothly and monotonically. There is no
discontinuity, and 0.60 is not at a cliff edge. Over the defensible span
0.50-0.70:

- duplicated groups vary by 19.6% relative (2,035 -> 1,678)
- distinct species genes entering GPRs vary by 2.5% (5,977 -> 5,830)

## Result 2 - the max-target-seqs cap

`--max-target-seqs 8` caps any family at eight co-orthologues. This was not
stated in the Methods and is a real hidden constraint, so it was tested.

| Setting | Mapped | Duplicated | Mean group | Max group | Groups at cap | Distinct Mm genes |
|---|---|---|---|---|---|---|
| `--max-target-seqs 8` | 6,286 | 1,825 | 1.618 | 8 | 111 (1.8%) | 5,902 |
| `--max-target-seqs 25` | 6,289 | 1,828 | 1.692 | 24 | 0 | 5,948 |

Lifting the cap changes the mapped gene count by 3 and distinct species genes
by 46 (0.8%). The cap truncates 111 large families and does not affect the
conclusions.

## What this does and does not cover

Covered: the orthology-mapping step, which is where the 60% rule acts.

Not covered: the downstream model rebuild at each threshold (gene count,
essential count, benchmark enrichment). That needs the processed template
model `aniger_3.xml`, which was lost with the old container and is not in the
repository. Reconstructing it exactly may not be possible, so those numbers
are not reported rather than being approximated.

Not affected: the melanin copy-number result (scytalone dehydratase
single-copy, THN reductase two-copy in all four agents). That came from a
separate whole-proteome search at E <= 1, not from this grouping rule, so the
strongest result in the paper is independent of both parameters examined here.
