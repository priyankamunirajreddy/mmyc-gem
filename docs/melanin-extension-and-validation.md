# The DHN-melanin extension, and the project's first experimental validation

Run 2026-12-26.

## How this started: a limitation that was wrong

The manuscript stated that cell-wall and secondary metabolism were absent from
the model. Checking it:

| Process | Reactions in iJB1325 | Retained in iMM1140 |
|---|---|---|
| Chitin | 5 | 5 |
| β/α-glucan | 9 | 7 |
| Mannan | 5 | 5 |
| Ergosterol | 4 | 4 |
| Trehalose | 7 | 6 |
| DHN-melanin (partial) | 6 | 6 |
| Siderophore | 6 | 5 |

Cell-wall biosynthesis is present and carries flux (β-1,3-glucan synthase
0.195, chitin synthase 0.116 mmol/gDW/h). Every branch is required: knocking
out any one of β-1,3-glucan, α-1,3-glucan, nigeran, chitin or galactomannan
synthase drops growth to zero, because the lumped `Cellwall` reaction consumes
all seven polysaccharides in fixed stoichiometry. **The stated limitation was
false and has been removed.**

The genes are nonetheless non-essential, because β-1,3-glucan synthase has two
co-orthologues and chitin synthase six — which is correct fungal biology.

## What was genuinely missing

The template stops at 1,3,6,8-tetrahydroxynaphthalene and secretes it;
*A. niger* does not make DHN-melanin by the conidial route. Searching the
*M. mycetomatis* proteome with the *A. fumigatus* pathway enzymes found all six:

| Enzyme | *M. mycetomatis* | Identity | Coverage | In iMM1140 before |
|---|---|---|---|---|
| alb1 (PKS) | KXX76280.1 | 43.4% | 99.5% | yes |
| ayg1 (heptaketide hydrolyase) | KXX78828.1 | 54.8% | 97.8% | yes |
| arp2 (THN reductase) | KXX75671.1 | 54.4% | 94.5% | **no** |
| arp2 (THN reductase) | KXX73930.1 | 53.8% | 90.1% | yes |
| arp1 (scytalone dehydratase) | KXX74649.1 | 57.9% | 97.0% | **no** |
| abr1 (multicopper oxidase) | KXX76282.1 | 39.8% | 71.1% | yes |
| abr2 (laccase) | KXX77798.1 | 38.6% | 95.1% | **no** |

Five reactions were added (`MEL1`–`MEL5`) plus a melanin demand. All five are
elementally balanced; growth is unchanged at 0.1884; the model produces melanin
at up to 0.877 mmol/gDW/h. The model is now **iMM1141**: 2,187 reactions,
1,141 genes.

## Not novel — and that is the point

The DHN-melanin pathway of *M. mycetomatis* is already described. A dedicated
2022 study tested pathway inhibitors in infected larvae, and a 2025 study
identified *A. fumigatus* pathway homologues across the genome. **No novelty is
claimed for the pathway itself.** What is new is only that it now exists inside
a metabolic model, where its flux and gene logic can be interrogated.

That existing experiment is worth far more to this project than a novelty claim.

## The validation

The model, built without reference to any of this, makes an asymmetric
prediction about the pathway's two druggable enzymes.

**Gene copy number, measured across all four agents (DIAMOND, e ≤ 1, whole
proteome):**

| Enzyme | *M. mycetomatis* | *M. fahalii* | *M. pseudomycetomatis* | *S. apiospermum* |
|---|---|---|---|---|
| Scytalone dehydratase | **1** | **1** | **1** | **1** |
| THN reductase | 2 | 2 | 2 | 2 |

Scytalone dehydratase returns exactly one hit genome-wide even at e-value 1 —
no paralogue of any kind.

**Model prediction (melanin as objective, single-gene deletion):**

| Gene | Enzyme | Melanin flux after KO | Model verdict |
|---|---|---|---|
| KXX74649.1 | scytalone dehydratase | **0.000** | **essential** |
| KXX76280.1 | alb1 PKS | **0.000** | **essential** |
| KXX75671.1 | THN reductase A | 0.877 (100%) | redundant |
| KXX73930.1 | THN reductase B | 0.877 (100%) | redundant |
| KXX76282.1 / KXX77798.1 | oxidase / laccase | 0.877 (100%) | redundant |

**Published outcome in *Galleria mellonella*, 2022, independent of this work:**

| Inhibitor | Target | Reported effect on survival |
|---|---|---|
| Carpropamid | scytalone dehydratase | **increased** (P < .001); with itraconazole 17% vs 2% (P = .0001) |
| Fenoxanil | scytalone dehydratase | increased (P < .05), but itself toxic |
| Tricyclazole | THN reductase | **decreased** (P < .001) |
| Pyroquilon (50 mg/kg) | THN reductase | **decreased** (P < .001) |

**The model ranks the two targets in the order the animal experiment found.**
The enzyme it calls essential is the one whose inhibitor worked and synergised
with itraconazole; the enzyme it calls redundant is the one whose two inhibitors
did not. The discriminating variable is gene copy number, which the
paralogue-aware reconstruction measures and the earlier one-way-best-hit model
could not: **iMM776 contained none of the three downstream enzymes.**

Independent corroboration of the orthology calls: the 2022 study names the
second THN reductase of *M. mycetomatis* as **KXX75671.1** — the same accession
this reconstruction's DIAMOND search returned as the top arp2 hit, assigned
without reference to that paper.

## What this validation does not establish

Stated plainly, because the result is tempting to overread.

- **Two targets in one pathway is corroboration, not a benchmark.** It is a
  single concordant case, not a statistic.
- **The tricyclazole and pyroquilon results may be host toxicity**, not target
  failure. Fenoxanil was explicitly toxic in the same study. The agreement is
  in the *direction* of the contrast, not in the mechanism of the harm.
- **Carpropamid may act off-target**, and increased larval survival is not
  efficacy in human eumycetoma.
- **The topology was not predicted** — the DHN pathway's biochemistry is
  textbook. What the model contributes is the gene-level redundancy on top of
  it, which is the part that separates the two targets.
- Melanin is not in the biomass function, so none of these genes is essential
  for growth; they are essential for pigment only. Three genes
  (KXX74649.1, KXX75982.1, KXX76280.1) are essential for melanin and
  dispensable for growth.

## Consequence for the manuscript

Limitation #7 is withdrawn as factually wrong. Limitation #2 ("no experimental
validation") is downgraded: one retrospective, independent validation now
exists, with the caveats above stated in the text rather than in a supplement.

Scytalone dehydratase joins the target list as a **pan-species, single-copy,
melanin-essential enzyme with no human homologue** (no hit at e < 1e-3) and with
existing chemical matter. The two THN reductases are reported alongside it as a
worked example of why copy number matters in target selection.

Note that the two THN reductases *do* have a human homologue (NP_055049.1,
35.1% identity, 95.5% coverage), so they would have been filtered on
selectivity as well as on redundancy.

## Files

`comparative/model_melanin.xml` (iMM1141), `comparative/melanin_extension.json`,
`comparative/essential_melanin.json`, `comparative/add_melanin.py`.

## References

- Lim W, Konings M, Parel F, … van de Sande WWJ. Inhibiting DHN- and
  DOPA-melanin biosynthesis pathway increased the therapeutic value of
  itraconazole in *Madurella mycetomatis* infected *Galleria mellonella*.
  *Medical Mycology* 2022;60:myac003. doi:10.1093/mmy/myac003
- Abugessaisa I, Konings M, Manabe R, … van de Sande WWJ. Iron regulatory
  pathways differentially expressed during *Madurella mycetomatis* grain
  development in *Galleria mellonella*. *Nature Communications*
  2025;16:5324. doi:10.1038/s41467-025-60875-2
- Sheehan G, Konings M, Lim W, … van de Sande WWJ. Proteomic analysis of the
  processes leading to *Madurella mycetomatis* grain formation in *Galleria
  mellonella* larvae. *PLOS Neglected Tropical Diseases*
  2020;14:e0008190. doi:10.1371/journal.pntd.0008190

All three DOIs verified against Crossref on 2026-12-26.
