# Cross-species docking: an argument of mine that the data refuted

Run 2026-12-24.

## What I argued, and why it was wrong

I advised against docking the targets separately in each species. The reasoning
was that conserved targets would have near-identical pockets, so four screens
would reproduce one answer at four times the compute.

**The first half of that was right. The second half was wrong.**

Pocket residues were compared by global pairwise alignment between *M.
mycetomatis* and *S. apiospermum*:

| Target | Overall identity | Pocket residues identical |
|---|---|---|
| Methionine synthase | 74.4% | **11 / 11** |
| Isocitrate lyase | 81.7% | **14 / 14** |

Every pocket residue is conserved. So I predicted the docking scores would
match. They do not.

## What the docking actually showed

The same 26-compound refined set was docked against both species' structures at
exhaustiveness 8, identical protocol, identical boxes derived from the same
curated residues.

| | Isocitrate lyase | Methionine synthase |
|---|---|---|
| Compounds | 26 | 26 |
| Mean difference | −0.40 kcal/mol | −0.43 kcal/mol |
| Mean absolute difference | 0.61 | 0.79 |
| **Maximum absolute difference** | **1.85** | **6.14** |
| **Spearman ρ of rankings** | **0.572** | 0.729 |
| **Top-10 overlap between species** | **5 / 10** | 8 / 10 |

For isocitrate lyase, **half the top ten changes when you swap species**, and
the rank correlation of 0.572 is *lower* than the 0.753 measured earlier
between exhaustiveness 2 and 4 on the same protein. Cross-species variation
therefore exceeds this method's own sampling noise. On methionine synthase one
compound moves by 6.1 kcal/mol.

## Why identical residues give different scores

Pocket residue identity is not pocket geometry. At 74–82% overall identity the
backbone differs enough to change the shape of the cavity and the rotamers of
the lining side chains, even when every lining residue is the same amino acid.
Docking scores depend on that shape.

**The practical consequence: docking results cannot be transferred between
orthologues, even when the binding site is fully conserved.** Anyone
prioritising compounds against a pathogen target on the strength of a related
species' structure should expect the ranking to move.

## What this does not change

No compound is nominated as a hit in either species. The earlier reasons still
hold — the methionine synthase pocket scores promiscuously, coarse docking is
unreliable for flexible ligands, and nothing clears a meaningful threshold
after size correction. A different ranking of non-hits is still a ranking of
non-hits.

## What could not be done

| Species | UniProt entry | AlphaFold structure |
|---|---|---|
| *M. fahalii* | yes | **no** — annotation too recent |
| *M. pseudomycetomatis* | **none** | no |
| *S. apiospermum* | yes | yes, both targets |

Only *S. apiospermum* could be docked without first predicting structures.
*M. fahalii*'s orthologues (A0ABQ0GR13, A0ABQ0GBF3) have UniProt entries but no
deposited models; *M. pseudomycetomatis*'s proteins are not in UniProt at all.
Both would need structure prediction, which this environment cannot run.

Given the result above, predicting those two structures and docking them is now
worth doing rather than skippable — the whole point is that each species gives
a different answer.

## Files

`results/scedo_icl.tsv`, `results/scedo_metE.tsv`,
`results/cross_species_docking.json`, `comparative/pocket_conservation.json`,
`comparative/struct/` (structures, boxes, prepared receptors).
