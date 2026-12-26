# iMM1140: the final model, and what the curation carry-over showed

Run 2026-12-26. Supersedes iMM776 (v10).

## The model

| | iMM776 (v10) | **iMM1138 (superseded)** |
|---|---|---|
| Reactions | 2,045 | **2,181** |
| Metabolites | 1,817 | 1,780 |
| Genes | 779 | **1,138** |
| Growth | 0.1386 | 0.1884 |
| Essential genes | 161 (20.7%) | **108 (9.5%)** |
| Candidate targets | 108 | **72** |

Built by paralogue-aware orthology (co-orthologues within 60% of the top
bitscore retained as `or`), with the whole v10 curation carried across: the
*A. niger* secondary-metabolite reactions removed, the CYP51 enzyme–reductase
complex restored as `and`, and the GPR assignments transferred.

## Validation: the best of the four model versions

| | v10 | Relaxed | Paralogue | **Final (curated)** |
|---|---|---|---|---|
| Genes | 779 | 830 | 1,137 | **1,138** |
| Precision | 0.484 | 0.491 | 0.548 | **0.558** |
| Base rate | 0.239 | 0.236 | 0.228 | 0.228 |
| **Enrichment** | 2.02× | 2.08× | 2.40× | **2.44×** |
| **Fisher exact** | 8.13 × 10⁻⁶ | 6.91 × 10⁻⁶ | 2.29 × 10⁻⁶ | **8.02 × 10⁻⁷** |
| Accuracy | 0.756 | 0.762 | 0.780 | **0.782** |

The p-value improved by an order of magnitude from the originally published
model.

## Three apparent regressions, all explained

The paralogue-aware model first looked worse on curation metrics. Tracing each
to its source showed otherwise.

**Unbalanced reactions: 39 → 72.** The iJB1325 template itself contains 77
unbalanced reactions of 2,320. Checking every unbalanced reaction in both
models against the template:

| | Reactions | Unbalanced | Inherited from template | Introduced here |
|---|---|---|---|---|
| iMM776 | 2,045 | 39 | **39** | **0** |
| iMM1140 | 2,181 | 72 | **72** | **0** |

**Neither model introduces a single unbalanced reaction.** iMM776's lower count
is a consequence of having dropped more template content, not of better
curation. iMM1140 retains 72 of the template's 77 because it is more complete.

**Reactions without a GPR: 549 → 635.** The template has 614 such reactions.
Of iMM1140's 635, **608 have no GPR in the template either**. The remaining 27
are `and` rules in which at least one required gene has no *M. mycetomatis*
orthologue, so the rule correctly resolves to nothing rather than being
silently weakened to a partial `or`. Attempting to recover them returned zero,
which is the right answer.

**Essential-gene fraction: 20.7% → 9.5%.** Duplicated genes are genuinely
redundant; losing one copy is survivable. Precision rose at the same time, so
the model became more conservative and more accurate together. Across the four
species the essential fraction is now 9.5%, 11.1%, 11.0% and 11.3%, against a
16.6–20.7% spread before.

## Gap-attributable essentiality more than halved

| | iMM776 | iMM1140 |
|---|---|---|
| Essential calls attributable to reconstruction gaps | 23 of 161 (**14.3%**) | 7 of 106 (**6.6%**) |

**But isocitrate lyase is among the seven.** With every template reaction
retained it ceases to be essential. Combined with the comparative result —
isocitrate lyase is dispensable in all three other species, whose networks are
more complete — **its essentiality is not well supported.**

This does not disprove it as a target: the missing reactions may genuinely be
absent from *M. mycetomatis*. But two independent tests point the same way, and
the honest position is that it is the weakest of the three.

**Methionine synthase and aspartate-semialdehyde dehydrogenase are not
gap-attributable and survive every test applied.**

## Recommended change to the paper's headline

From *three targets with convergent evidence* to:

> **Two pan-species targets** — cobalamin-independent methionine synthase and
> aspartate-semialdehyde dehydrogenase — essential across all four eumycetoma
> agents, lacking close human orthologues, detected in infected tissue, and
> robust to reconstruction completeness. **Plus one *M. mycetomatis*-specific
> candidate**, isocitrate lyase, whose essentiality is sensitive to
> reconstruction gaps and which is dispensable in the other three species.

The grain-proteomics overlap remains unenriched (72 candidates, 3 observed
against 2.40 expected, p = 0.436) and should continue to be reported as a
necessary-condition filter rather than corroboration.

## Files

`comparative/model_final.xml` (iMM1140), `comparative/essential_final.json`,
`comparative/candidate_targets_final.json`, `comparative/grain_overlap_final.json`,
`comparative/bench_par_curated.json`, `comparative/gap_artefact_test_par.json`,
`comparative/curation_carryover.json`, `comparative/unmappable_gprs_final.json`.
