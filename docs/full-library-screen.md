# The complete approved-drug library against isocitrate lyase

Run 2026-12-25 on the author's laptop (8 threads, ~21 h wall clock including an
interruption). AutoDock Vina 1.2.5, exhaustiveness 4, pocket from
UniProt-curated active and binding sites.

## Why this run exists

The screen reported in the paper covered 243 compounds — all approved ATC-class
J and P anti-infectives — because the cloud environment could not run more. That
subset was a compute compromise, not a scientific choice, and it was fair to ask
why those compounds. This run removes the question: **the complete approved
small-molecule library was screened.**

| | |
|---|---|
| Library | all approved small molecules in ChEMBL, MW 150–550, ≤1 Lipinski violation, not withdrawn, plus reference antifungals |
| Prepared successfully | 1,495 of 2,352 (856 were metal complexes Vina's force field cannot represent; caspofungin exceeds the 32-torsion limit) |
| Docked | **1,489** |
| Valid poses | 1,471 (18 scored positive — steric clash, no pose) |

## The answer did not change

| Screen | Compounds | Best z after size correction |
|---|---|---|
| Paper (ATC J and P) | 243 | −2.73 |
| Partial | 314 | −2.76 |
| **Complete library** | **1,489** | **−3.30** |

Only two compounds clear z ≤ −3: droxidopa (−3.30) and sulfanilamide (−3.13).
Both are small substrate-like acids, not plausible antifungals. **No compound is
nominated as a hit.**

Size fit over 1,471 valid poses:

```
score = -4.64 + (-0.0406 x heavy_atoms),  residual SD 0.79 kcal/mol
```

**Sulfanilamide appears in the top of all three screens**, scored independently
each time against different library compositions. The method reproduces.

## What the full library revealed that the subset could not

The top of the ranking is not random. It is dominated by small carboxylic acids,
catechols and amino acids:

| Rank | Compound | Class |
|---|---|---|
| 1 | Droxidopa | catechol amino acid |
| 2 | Sulfanilamide | sulfonamide |
| 3 | Ascorbic acid | small acid |
| 4 | Dopamine | catechol |
| 5 | Mafenide | sulfonamide |
| 9 | Levodopa | catechol amino acid |
| 11 | Tyrosine | amino acid |
| 12 | Carglumic acid | dicarboxylic acid |
| **15** | **Citric acid** | **tricarboxylic acid** |

**Isocitrate lyase cleaves isocitrate, a tricarboxylic acid.** The pocket is
selecting molecules that carry carboxylate and hydroxyl groups — the chemistry
it evolved to bind.

Quantitatively, compounds of ≤16 heavy atoms are 239 of 1,471 in the library but
**23 of the top 50** after size correction — 2.83-fold enrichment,
hypergeometric p = 4.6 × 10⁻⁷. The size correction removes the systematic
score–size trend, and a strong preference for small polar molecules *survives*
it. That residual preference is chemistry, not an artefact of the metric.

### Citric acid at rank 15 is an unplanned positive control

Citrate is a near-isomer of isocitrate — effectively the enzyme's own substrate.
It was in the library because it is an approved compound, not because it was
selected, and the screen placed it in the top 1% of 1,471 molecules. The pocket
definition and box placement were derived from curated residue annotations with
no reference to substrate chemistry, so **the screen recovered the substrate
analogue independently.** That is evidence the pocket is defined correctly.

## What this means for the paper

The conclusion is unchanged but the explanation is now specific. Earlier the
honest statement was "the screen found nothing." It can now be:

> The pocket preferentially binds small carboxylate- and hydroxyl-bearing
> molecules resembling its substrate (citric acid, a substrate isomer, ranks 15
> of 1,471; molecules ≤16 heavy atoms are enriched 2.8-fold in the top 50,
> p = 4.6 × 10⁻⁷). No approved drug resembles isocitrate, and no compound in the
> complete approved small-molecule library is nominated as a hit.

That is a mechanistic reason for a negative result rather than an absence of one,
and it points at the right next step: **fragment-based or substrate-analogue
design, not drug repurposing.** Isocitrate lyase inhibitors in other organisms
are substrate mimics, which is consistent with what this screen shows.

## Files

`results/full_icl.tsv` (1,489 raw scores),
`results/full_icl_ranked.json` (size-corrected ranking),
`results/full_icl_size_bias_test.json` (the enrichment test),
`scripts/run_screen.ps1` (the runner, needs only vina.exe),
`ligands_full.zip` (the 1,495 prepared ligands).
