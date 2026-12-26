# Limitation #10: MEMOTE score

Run 2026-12-26. Model: **iMM1140** (`model_iMM1140.xml`).

## Result

**70.1%**, against 69.3% for the previously published iMM776 — on a model that
is 7% larger and therefore carries more of the template's imperfections.

| Section | iMM776 (v10) | **iMM1140** |
|---|---|---|
| Consistency | 54.4% | 54.6% |
| Metabolite annotation | 65.5% | 65.5% |
| Reaction annotation | 59.8% | 59.8% |
| **Gene annotation** | 38.6% | **46.7%** |
| **SBO terms** | 90.2% | **90.9%** |
| **Total** | 69.3% | **70.1%** |

## What was added

**Gene cross-references (1,140 of 1,140).** Every gene ID is an NCBI protein
accession, added as `ncbiprotein`. UniProt accessions were added for 1,138 by
**exact sequence matching** between the NCBI proteome and the UniProt proteome
for taxon 100816 — 10,703 of 10,707 proteins matched a single UniProt entry.
The UniProt ID-mapping endpoint was unreachable from this environment, so
sequence identity was used instead; it is stricter.

The mapping was validated against accessions obtained independently months
earlier for structure retrieval: KXX73795.1 → A0A175VRB1, KXX76922.1 →
A0A175VZY6, KXX76393.1 → A0A175VYF7 — all three match.

**SBO terms (every reaction, metabolite and gene).** Assigned by what each
entity is, not by name: metabolic 1,368; transport 432; exchange 375; demand 10;
biomass 2.

A first pass scored 81.8% because it classified boundary reactions by ID prefix,
which put the eight macromolecular pool drains (`DRAIN_PROTEIN`, `DRAIN_LIPIDS`,
`DRAIN_CELLWALL`, `DRAIN_DNA`, `DRAIN_RNA` and the mitochondrial pair, plus
`DRAIN_Pool`) in the exchange class. They drain *intracellular* pools, so they
are demand reactions. Reclassifying boundary reactions by the compartment of
their metabolite — extracellular to exchange, intracellular irreversible to
demand, intracellular reversible to sink — raised SBO to 90.9% and the total
from 66.4% to 70.1%.

**Verified KEGG identifiers for the melanin extension**, each looked up rather
than recalled: 1,3,6,8-tetrahydroxynaphthalene C04033, scytalone C00779,
1,3,8-trihydroxynaphthalene C01173, vermelone C01624, melanin C05606; reactions
R02906, R02907, R03322. The EC assignments were confirmed against KEGG:
1.1.1.252 tetrahydroxynaphthalene reductase, 4.2.1.94 scytalone dehydratase,
1.10.3.2 laccase.

## A naming error, corrected

The convention `iXX####` sets `####` to the gene count. The model previously
called **iMM1140 actually carried 1,138 genes** — the name was wrong.

One of those 1,138 was `Unknown5`, a placeholder the iJB1325 authors used on
`r1325` (5DDGA reductase) where the gene is unknown. It is not a
*M. mycetomatis* gene and should never have been counted. Its GPR was removed,
leaving `r1325` honestly without one.

With the placeholder gone and the three melanin genes added, the model holds
**1,140 genes, every one a real NCBI accession**, so the name iMM1140 is now
accurate. Earlier documents that applied it to the 1,138-gene model are wrong on
that point.

## Headline numbers re-verified on the final model

Every validation was re-run after the melanin extension and the gene cleanup:

| | Value |
|---|---|
| Reactions / metabolites / genes | 2,187 / 1,785 / 1,140 |
| Growth | 0.1884 |
| Essential genes | 108 (9.5%) |
| Benchmark | n=473, TP=24, FP=19, FN=84, TN=346 |
| Precision / accuracy | 0.558 / 0.782 |
| Enrichment / Fisher p | **2.44× / 8.02 × 10⁻⁷** |
| Unbalanced (non-boundary) | 72, all inherited |

metE, ASADH, isocitrate lyase and CYP51 all remain essential. Scytalone
dehydratase is not essential for growth, as expected — melanin is not a biomass
component.

## The ceiling, stated plainly

Three sections cannot be raised honestly from here.

- **Consistency 54.6%** is the template's 77 unbalanced reactions. Fixing them
  means redefining iJB1325's lumped lipid classes — a separate piece of work,
  and one that would no longer be *A. niger*'s model.
- **Reaction annotation 59.8%** and **metabolite annotation 65.5%** are what the
  template provides. The unannotated metabolites are largely the artificial
  pools (BIOMASS, PROTEIN, CELLWALL, LIPIDS), which have no database identifier
  because they are not chemical species.
- MEMOTE rewards *multiple* cross-references per entity. Adding more would mean
  either a MetaNetX or BiGG mapping service that is unreachable here, or
  inventing identifiers. **No identifier in this model was written without being
  looked up.**

## Files

`model/model_iMM1140.xml`, `model/memote_iMM1140.html`,
`comparative/annotation_report.json`, `comparative/kxx_to_uniprot.json`,
`comparative/essential_iMM1140.json`, `comparative/annotate.py`.
