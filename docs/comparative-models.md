# Comparative models across eumycetoma agents

Run 2026-12-24. Four species, built with one pipeline.

## Why this was reframed before any model was built

The original motivation was to ask why *M. fahalii* resists itraconazole while
*M. mycetomatis* does not. **A literature check killed that question.** The
mechanism was published in March 2025: *M. fahalii* carries two copies of
CYP51 — one conserved across *Madurella* (Mfcyp51A1) and one species-specific
(Mfcyp51A2) — and yeast transformants carrying Mfcyp51A2 show reduced
itraconazole susceptibility (doi:10.1371/journal.pntd.0012623). That is a
target-level mechanism a metabolic model cannot speak to.

This is the second framing in this project killed by a literature check. Both
times the check cost minutes and would have cost a review cycle.

**The surviving question:** which essential targets are conserved across *all*
eumycetoma agents? It matters clinically, because *Madurella* species share
similar morphology, are non-sporulating, and can only be told apart by
molecular identification — so a clinician usually does not know which species
they are treating. A target that only works on one species is a target that
sometimes fails.

## The four models

| Model | Species | Reactions | Genes | Essential | Growth |
|---|---|---|---|---|---|
| iMM776 | *M. mycetomatis* | 2,045 | 779 | 161 (20.7%) | 0.1386 |
| iMM_fahalii | *M. fahalii* | 2,122 | 825 | 137 (16.6%) | 0.2382 |
| iMM_pseudomyc | *M. pseudomycetomatis* | 2,110 | 811 | 140 (17.3%) | 0.2382 |
| iMM_scedo | *S. apiospermum* | 2,012 | 714 | 136 (19.0%) | 0.5325 |

Not buildable: *Falciformispora senegalensis* (assembly exists, unannotated)
and *Medicopsis romeroi* (no assembly).

**The growth rates are not biology.** They differ because each species retained
a different fraction of the template. They should not be compared.

## The core target set

| Scope | Candidate targets |
|---|---|
| *M. mycetomatis* alone | 108 |
| *M. fahalii* | 90 |
| *M. pseudomycetomatis* | 92 |
| *S. apiospermum* | 84 |
| **Conserved across all three *Madurella*** | **81** |
| **Conserved across all four eumycetoma agents** | **62** |

Of the three proteomics-confirmed targets:

| Target | In *Madurella* core | In all-four core |
|---|---|---|
| Methionine synthase (KXX73795.1) | yes | **yes** |
| Aspartate-semialdehyde dehydrogenase (KXX76393.1) | yes | **yes** |
| Isocitrate lyase (KXX76922.1) | no | no |

**This stratifies the three.** Methionine synthase and ASADH are essential in
every eumycetoma agent tested and lack close human counterparts in all of
them — the strongest position any target in this project occupies. Isocitrate
lyase is essential in *M. mycetomatis* but dispensable in the other three,
whose networks retain more alternative routes. It remains a *M.
mycetomatis*-specific target, which is a weaker claim than the other two.

## A limitation of the whole approach, found by accident

*M. fahalii*'s two CYP51 copies are both annotated in its proteome
(XP_070912040.1 and XP_070917425.1, plus an obtusifoliol 14α-demethylase).
**The model captured only one.** Reciprocal best hits is one-to-one by
construction, so it cannot represent a gene duplication.

| Species | Annotated 14α-demethylases | Itraconazole MIC |
|---|---|---|
| *M. mycetomatis* | 1 | 0.25 |
| ***M. fahalii*** | **2** (+ obtusifoliol) | **>16** |
| *M. pseudomycetomatis* | 1 | 0.06 |
| *S. apiospermum* | 1 | — |

Copy number tracks resistance exactly across the species with MIC data. But a
reconstruction built this way is **structurally blind to gene duplication,
which is a major antifungal resistance mechanism.** Anyone using
orthology-based GEMs to reason about resistance should know this. The same
limitation produced the earlier fatty-acid synthase problem, where three *A.
niger* genes mapped to one *Madurella* protein.

## How much of iMM776's essentiality is a reconstruction artefact

*M. mycetomatis*'s assembly has a contig N50 of 77 kb against 5.6 Mb for *M.
fahalii* — **70-fold more fragmented**. Genes truncated at scaffold edges fail
orthology detection, which is exactly what happened to ASADH.

87 reactions are present in the *M. fahalii* model and absent from iMM776.
Those involve 81 template genes; 80 map to protein accessions, and **60 of the
80 have hits in the *M. mycetomatis* proteome** at E ≤ 1 × 10⁻³. Of those 60:

| Why it was missed | Count |
|---|---|
| **Passed both thresholds — lost only to the reciprocity test** | **43** |
| Failed identity (<30%) | 8 |
| Failed coverage (<50%) | 6 |
| Failed both | 3 |

Median identity 42.4%, median coverage 91.6%. These are good orthologues that
reciprocal best hits rejected.

### So a relaxed model was built and benchmarked head to head

| | Published (iMM776 v10) | Relaxed orthology |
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
reactions but did not measurably hurt predictive accuracy. The published model
stands; this is a robustness check that came back benign, not a correction.

Two results do come out of it:

- **23 of the 161 essential calls (14%) disappear when the gaps are filled.**
  That fraction of iMM776's essentiality is a reconstruction artefact, and the
  paper should say so.
- **None of the four key targets is among them.** Methionine synthase, ASADH,
  isocitrate lyase and CYP51 are all essential in both models. The headline
  targets survive the stricter test.

## Files

`comparative/` holds the three new models, their essentiality sets, candidate
lists, orthologue maps, the relaxed *M. mycetomatis* model, both benchmark
results and the core target sets.

## What this does and does not add

It adds a defensible narrowing: **62 targets essential in every eumycetoma
agent tested**, and the finding that two of the three proteomics-confirmed
targets sit inside that set while the third does not.

It does not add a resistance explanation — that was published first — and it
cannot, for the structural reason given above. Nor does it add proteomic or
kinome evidence for the new species; those datasets exist only for *M.
mycetomatis*, so no new species can produce a proteomics-confirmed target.

All four models share the same borrowed *A. niger* biomass reaction, so that
limitation multiplies across the comparison rather than cancelling out.
