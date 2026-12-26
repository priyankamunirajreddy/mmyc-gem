# Limitation #5: sequence identity cannot settle selectivity

Run 2026-12-26. The manuscript argued target selectivity from overall sequence
identity against the human proteome. That argument is weak, and this replaces it.

## The pocket was defined from a crystal structure, not from memory

PDB **3LD6** — human lanosterol 14α-demethylase (CYP51A1) with ketoconazole,
X-ray, 2.8 Å, with heme. Every chain-A protein residue with any atom within
5.0 Å of ketoconazole was taken as the pocket: **18 residues**.

PDB numbering runs 6 residues behind UniProt Q16850 (the construct carries an
engineered N-terminus). The offset was determined from SEQRES and confirmed at
all 18 positions before use.

Pocket (UniProt numbering): F83, F111, Y113, Y137, L140, T141, F145, F240,
H242, W245, G313, L314, L316, A317, I385, M386, M387, M493.

## The alignment was validated before it was trusted

A first global alignment placed the pocket 15 residues *behind* while placing
the heme motif 16 ahead — a 31-residue inconsistency. Thirty parameter
combinations were scored against an objective anchor: the invariant
heme-ligating cysteine, which must map Cys455 (human) to Cys471 (fungal).

The heme-binding motif **FGAGRHRCIG is identical in both proteins**. Fifteen of
thirty parameter sets satisfied the anchor; the best-scoring was used
(BLOSUM45, gap −8/−2, global). The accepted alignment also places the I-helix
(`GQHTSSTTSAWMGFFLAR` / `GQHSSSSTSSWIMLRLAS`), the K-helix
(`KETLRLRPPIM` / `KETLRLHAPIH`) and `PVFGKGVAYDVPNP` / `PVFGKDVVYDCPNS` in
register. The apparent discrepancy was real biology: *M. mycetomatis* CYP51
carries an insertion of roughly 30 residues between the human-numbered
positions 414 and 448.

## Result: the pocket is MORE conserved than the protein

| Measure | Value |
|---|---|
| Overall identity (human CYP51A1 vs KXX80456.1) | **37.6%** (199/529) |
| Pocket identity | **44.4%** (8/18) |
| Pocket identity + conservative substitutions | **77.8%** (14/18) |

| Human | Fungal | |
|---|---|---|
| Y137, L140, T141, F145, F240, L314, A317, M387 | Y122, L125, T126, F130, F229, L303, A306, M376 | identical |
| F83, W245, G313, L316, M386, M493 | Y68, F234, A302, M305, I375, L511 | same chemical class |
| F111, Y113, H242, I385 | T96, V98, P231, S374 | different class |

**This refutes the manuscript's argument rather than supporting it.** The azole
pocket is *better* conserved than the protein as a whole, so overall identity
cannot be used to claim selectivity — and azole cross-reactivity with human
CYP51A1 is in any case well documented clinically. Only four of eighteen pocket
positions change chemical class.

CYP51 is a positive control in this work, not a proposed target, so this costs
the paper nothing. It does mean the selectivity sentence about CYP51 must go.

## The real targets need no identity argument at all

Searched against 137,108 human RefSeq proteins at a deliberately permissive
**e-value of 10**:

| Gene | Enzyme | Human hit |
|---|---|---|
| KXX73795.1 | cobalamin-independent methionine synthase | **none** |
| KXX76393.1 | aspartate-semialdehyde dehydrogenase | **none** |
| KXX76922.1 | isocitrate lyase | **none** |
| KXX74649.1 | scytalone dehydratase | **none** |
| KXX80456.1 | CYP51 *(control)* | NP_000777.1, 36.3% id, 99.8% cov, e = 6 × 10⁻⁹⁷ |

The control confirms the search is working. The four targets return nothing at
all.

This is the right argument, and it is categorical rather than graded: humans use
the B12-dependent methionine synthase MTR, have no aspartate-semialdehyde
pathway, no glyoxylate shunt, and no DHN-melanin pathway. **Selectivity for
these targets rests on the absence of the enzyme from human biology, not on how
different its sequence is.**

## Change to the manuscript

- Delete the identity-based selectivity claim for CYP51; replace with the
  pocket comparison and the note that azole selectivity is modest.
- Restate target selectivity as absence of any detectable human homologue
  (e ≤ 10), with the CYP51 positive control reported alongside to show the
  search detects homology when it exists.
- Keep the ≥40% identity / ≥50% coverage filter as the screening step, but stop
  describing it as evidence of selectivity; it is an exclusion criterion.

## Files

`cyp51/cyp51_pocket_comparison.json`, `cyp51/human_pocket.txt`.
Source structure: PDB 3LD6. Sequences: UniProt Q16850, NCBI KXX80456.1.
