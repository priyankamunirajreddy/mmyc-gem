# GPR completion — model v6, and the CYP51 fix

Run 2026-12-24. This started as the dossier for the 47 unevidenced gap-filled
reactions and turned into a fix for the validation failure found earlier.

## What the dossier revealed

The 47 reactions collapse into 23 decisions once grouped by enzyme, because
whole blocks belong to one pathway:

| Count | Enzyme family |
|---|---|
| 16 | Fatty-acid synthase |
| 3 | 3-dehydrosphinganine reductase |
| 3 | Galactosyltransferase |
| 2 each | ACP acetyltransferase, AICAR transformylase, guanylate kinase, MIPC synthase, sphingosine galactosyltransferase |
| 1 each | 14 others, **including the entire ergosterol pathway: squalene synthase, lanosterol cyclase, CYP51 (ERG11), C-8 sterol isomerase, C-24 sterol reductase** |

46 of the 47 are required for growth, and 39 carry flux at the optimum. These
are not peripheral reactions; they are core metabolism whose genes went
undetected by the reciprocal-best-hit rule.

Output: `results/gapfill_dossier.tsv`, `results/gapfill_groups.json`.

## Why CYP51 was not essential

The earlier validation found that CYP51 — the azole target, and itraconazole
is the drug actually used against eumycetoma — was not called essential. The
dossier explains it: **r872, lanosterol 14α-demethylase, was one of the
gap-filled reactions and had no gene attached at all.** Deleting "the CYP51
gene" did nothing because the model had no CYP51 gene to delete.

The proteome does contain one. It was simply never linked.

## GPR completion

Enzyme Commission numbers were assembled from two sources — the yeast
orthologs already in the gene table, and the *A. niger* template's own
reaction annotations mapped through the *A. niger* orthologs — giving 687 EC
numbers with at least one *Madurella* protein. Reactions lacking a GPR were
then matched by EC.

| Step | GPRs attached |
|---|---|
| EC match, first pass | 12 |
| EC match after expanding coverage via *A. niger* | 75 |
| Manual, for reactions the template left unannotated (CYP51, C-24 sterol reductase) | 2 |

Model genes rose from 749 to 776.

## The OR/AND error, and what it teaches

EC matching first assigned r872 the rule `KXX77924.1 or KXX80456.1`, and CYP51
still looked non-essential — deleting either gene left the other. Checking the
orthologs showed why:

| Gene | Yeast ortholog | Actually is |
|---|---|---|
| KXX80456.1 | YHR007C (ERG11) | **CYP51 itself** |
| KXX77924.1 | YHR042W (NCP1) | Its NADPH-cytochrome P450 **reductase partner** |

Both carry EC 1.14.13.70 in the annotation, so EC matching merged an enzyme
with its redox partner and joined them with OR — implying either alone
suffices, which is false. The rule is now `KXX80456.1 and KXX77924.1`.

**With that fixed, CYP51 is essential**, as it must be for an organism treated
with azoles.

This is a general hazard of EC-based GPR assignment, not a one-off. An audit
flagged **33 other EC-assigned OR rules whose genes have different yeast
orthologs**, each a candidate for the same error. They are listed in
`results/suspect_or_gprs.json` and need the same ortholog check — isoenzymes
are legitimately OR, enzyme-plus-partner is not.

## Effect on external validation

| Model | n | Precision | Recall | Baseline | Enrichment | Fisher p |
|---|---|---|---|---|---|---|
| v4 | 439 | 0.442 | 0.228 | 0.230 | 1.92× | 3.2 × 10⁻⁴ |
| **v6** | 466 | **0.467** | **0.255** | 0.236 | **1.98×** | **2.8 × 10⁻⁵** |

More genes testable, better precision and recall, and the significance
improves by an order of magnitude.

## Positive controls in v6

| Target | Essential |
|---|---|
| ERG11 / CYP51 (azoles) | **Yes** |
| NCP1 reductase | **Yes** |
| Squalene epoxidase (terbinafine) | **Yes** |
| AROM / shikimate | **Yes** |
| C-24 sterol reductase | **Yes** |

All four known antifungal target enzymes present in the model are now
recovered, where v4 recovered two.

## Outstanding

- The 33 suspect OR rules need an ortholog-by-ortholog check.
- 35 reactions still have no GPR, mostly fatty-acid synthase steps whose EC
  (2.3.1.85) has no *Madurella* protein assigned — the FAS genes exist in the
  genome but were not annotated with that EC by either route.
- The biomass reaction is still *A. niger*'s. Nothing here changes that.
