# Virtual screening against the prioritised targets

Run 2026-12-24. AutoDock Vina 1.2.5, AlphaFold DB v6 structures, pockets
defined from UniProt-curated active and binding sites.

## The headline, stated plainly

**No compound in this screen is nominated as a repurposing hit.** The screen
ran, the controls behaved informatively, and it produced a ranked list — but
nothing in it clears the bar for a claim. The reasons are given below, because
they are more useful than a top-hit table would be.

## What was screened

| | |
|---|---|
| Library | 243 compounds: all 200 ATC-class J (systemic anti-infective) and 38 ATC-class P (antiparasitic) approved small molecules in ChEMBL, plus reference antifungals |
| Prepared successfully | 218 (25 failed 3D embedding — macrocycles and metal complexes) |
| Excluded | 1 — caspofungin, 47 active torsions, beyond Vina's 32-torsion limit |
| Primary screen | 217 compounds vs isocitrate lyase, exhaustiveness 2 |
| Refinement | top 20 + 6 reference antifungals, exhaustiveness 8, both targets |
| Not screened | the full 2,352-compound approved-drug library — ~21 h of compute, beyond what was available. The script is included so anyone with more compute can run it |

Aspartate-semialdehyde dehydrogenase was excluded at the structure stage: its
gene model is a UniProt `Fragment` (see `docs/structures.md`).

## The controls did their job

**Itraconazole — the eumycetoma standard of care — scores poorly against
isocitrate lyase** (−6.28 kcal/mol, below the library median after
refinement). That is the correct result: itraconazole acts on CYP51, not on
isocitrate lyase, so a weak score here is the pocket behaving specifically.
A screen that had ranked itraconazole top would have been evidence of a
scoring artefact, not of a discovery.

## Three findings that undercut a naive hit list

**1. The methionine synthase pocket scores promiscuously.** Every azole tested
— itraconazole, posaconazole, ketoconazole, isavuconazole, oteseconazole —
scores between −8.1 and −9.9 kcal/mol against methionine synthase, better than
anything scores against isocitrate lyase. Azoles act on CYP51. A pocket that
rewards five compounds with a known, different mechanism is not discriminating,
so **methionine synthase scores from this screen should not be used to rank
compounds.** The pocket is large and the scoring function appears to reward
occupancy rather than fit.

**2. Coarse docking is unreliable for flexible ligands.** Itraconazole scored
−1.83 at exhaustiveness 2 and −6.28 at exhaustiveness 8 — a 4.5 kcal/mol
swing. Comparing the coarse stage against a 105-compound exhaustiveness-4 set
gave Spearman ρ = 0.753 and recovered 17 of the true top 20 in the coarse top
30. Good enough as a filter, not as a ranking. Any single coarse score for a
large flexible molecule is close to meaningless.

**3. The two obvious metrics disagree completely.** By raw score the leaders
are posaconazole and saquinavir (MW 700 and 671). By ligand efficiency they are
the worst in the set, and the leaders become isoniazid, sulfanilamide and
flucytosine (MW 129–172). Raw score favours large molecules; ligand efficiency
favours small ones. Neither ordering is the answer.

To settle it, score was regressed on heavy-atom count across all 216 compounds
with a valid pose:

```
score = -4.98 + (-0.0157 x heavy_atoms),  residual SD 0.88 kcal/mol
```

The size dependence is weak — 0.16 kcal/mol per 10 heavy atoms — so in this
screen raw score is **not** strongly size-biased, and the size-corrected
ranking is close to the raw one. The ligand-efficiency inversion is an artefact
of that metric, not a correction to the raw score.

## The ranked list, for what it is

Best 10 after size correction, against isocitrate lyase (z = residual / 0.88):

| Compound | ATC | Heavy atoms | Score | z |
|---|---|---|---|---|
| Sulfanilamide | J | 11 | −7.55 | −2.73 |
| Tecovirimat | J | 27 | −7.53 | −2.42 |
| Aminosalicylic acid | J | 11 | −7.17 | −2.30 |
| Atovaquone | P | 26 | −7.38 | −2.27 |
| Saquinavir | J | 49 | −7.66 | −2.18 |
| Favipiravir | J | 11 | −7.02 | −2.12 |
| Isoniazid | J | 10 | −6.99 | −2.10 |
| Posaconazole | J | 51 | −7.56 | −2.02 |
| Pyrvinium | P | 29 | −7.16 | −1.96 |
| Cabotegravir | J | 29 | −7.02 | −1.81 |

Nothing here reaches z = −3. For a library of 216 these are ordinary
deviations, and docking scores are not binding affinities. Treat this as an
ordering to start from, not as evidence of binding.

Two observations worth recording:

- **The small fragments have real ligand efficiency.** Sulfanilamide at −7.55
  for 11 heavy atoms is −0.687 kcal/mol per atom. That is a fragment-like
  starting point for the pocket, not a drug to repurpose — sulfanilamide is not
  going to treat eumycetoma.
- **Cabotegravir is the one selective compound.** It scores −7.02 against
  isocitrate lyase and only −3.11 against methionine synthase, a 3.75 kcal/mol
  preference, and it is the only compound in the refined set that prefers
  isocitrate lyase by more than 2.7. Given finding 1 above, selectivity *away*
  from the promiscuous pocket is more meaningful than a good score in it.

## Files

| Path | Holds |
|---|---|
| `results/coarse_icl.tsv` | 217 scores, isocitrate lyase, exhaustiveness 2 |
| `results/refine_icl.tsv` | 26 scores, isocitrate lyase, exhaustiveness 8 |
| `results/refine_metE.tsv` | 26 scores, methionine synthase, exhaustiveness 8 |
| `results/dock_icl_ex4_validation.tsv` | 105 scores used to validate the coarse stage |
| `results/size_corrected_ranking.json` | full size-corrected ranking |
| `results/docking_summary.json` | combined table with ligand efficiency and selectivity |
| `results/excluded_ligands.tsv` | what was excluded and why |
| `scripts/run_dock.sh`, `scripts/prep_ligands.py` | the pipeline, re-runnable on any library |
| `model/docking_boxes.json` | pocket centres, box sizes, residues, pocket pLDDT |

## What would make this stage worth a claim

Not more compounds. The limits here are the scoring function and the single
rigid receptor, and neither is fixed by screening more molecules. What would
change the answer: rescoring the top poses with a physics-based method,
docking against several conformations rather than one AlphaFold model, and —
above all — testing a handful of compounds against the enzyme. Until then the
honest statement is that the targets now have structures, defined pockets and
a working screening pipeline, and that no compound has been shown to bind.
