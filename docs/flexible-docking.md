# Limitation #8: rigid-receptor docking

Run 26 December 2026. AutoDock Vina 1.2.5, receptor AF-A0A175VZY6-F1-v6
(isocitrate lyase), exhaustiveness 8, seed 42.

## What was done

Five pocket side chains were made flexible, chosen as the curated pocket
residues with the most side-chain torsions: **Arg252, Trp108, Asp177, His217,
Asn434** — 12 rotatable side-chain bonds in total. Rigid and flexible receptor
files were prepared with Meeko 0.9.0 (`mk_prepare_receptor.py`).

The top 25 compounds by size-corrected z from the full-library screen were
re-docked, plus citric acid as a substrate-mimic control. **25 of 26
completed**; itraconazole (49 heavy atoms) did not finish within the available
compute and is the one gap — it had already scored −6.774 (z = −0.19) as a rigid
non-hit.

## Result 1: the negative conclusion holds

| | Rigid | Flexible |
|---|---|---|
| Best score | −7.871 (lumacaftor) | **−8.311 (mafenide)** |
| Mean change | — | **+0.053 kcal mol⁻¹** |
| Median change | — | **−0.002** |
| Improved / worsened | — | 13 / 12 |
| Range of change | — | −1.005 to +1.583 |

Side-chain flexibility is **net neutral**. The best flexible score, −8.311, is
still short of the −9 to −10 kcal mol⁻¹ normally required to nominate a hit.
**No compound becomes a hit when the pocket is allowed to relax**, so the
screen's negative result is not an artefact of holding the receptor rigid.

The largest gains go to small catecholamines and sulfonamides — mafenide
(−1.005), fluorodopa (−0.846), levodopa (−0.777) — which is consistent with the
substrate-mimic mechanism already reported: these are the molecules whose fit a
relaxing pocket can improve.

## Result 2: the ranking is less robust than the score

| Comparison | Spearman ρ |
|---|---|
| Exhaustiveness 2 vs 8, same receptor | 0.753 |
| *M. mycetomatis* vs *S. apiospermum*, identical pocket residues | 0.572 |
| **Rigid vs flexible receptor, same protein** | **0.465** |

Top-5 overlap between rigid and flexible rankings is **1 of 5**. Receptor
flexibility perturbs the ordering more than cross-species substitution does, and
far more than the method's own sampling noise.

This extends rather than changes the paper's existing message: docking ranks from
a single rigid structure should not be treated as a reliable ordering. Three
independent perturbations — sampling, orthologue, side-chain relaxation — each
reshuffle the top of the list.

## The caveat that matters

**The 25 compounds span only 2.72 kcal mol⁻¹** (−8.311 to −5.595). When scores
are packed into a band that narrow, rank correlation is unstable by
construction: a 0.3 kcal mol⁻¹ shift moves a compound several places. A low ρ
here therefore reflects both genuine sensitivity to side-chain geometry **and**
the absence of real separation between compounds. The robust statement is the
first result — no hit emerges — not the precise value of ρ.

Two further limits: only five residues were made flexible, and only against
isocitrate lyase. Backbone flexibility was not sampled at all, and a full
induced-fit treatment would need ensemble docking or molecular dynamics.

## Consequence for the manuscript

Limitation #8 changes from "docking used a rigid receptor" to a tested
statement: the no-hit conclusion survives side-chain flexibility, while the
ranking does not. The limitation is not removed — backbone flexibility remains
unsampled — but the part of it that could have overturned a conclusion has been
closed.

## Files

`comparative/flex_docking_icl.json`, `comparative/flex_icl_all.tsv`,
`comparative/flexres_selection.json`.
