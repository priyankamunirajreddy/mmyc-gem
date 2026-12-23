# Phases 1–3 — what was built and what is wrong with it

Run on 2026-12-24. Everything below is reproducible from `scripts/` and the
accessions in `docs/provenance.md`.

## Headline

A draft genome-scale metabolic model of *Madurella mycetomatis* exists and
grows in silico: **3,204 reactions, 2,748 metabolites, 573 genes**, growth
0.0109 h⁻¹ on a minimal glucose medium. It was built by orthology from Yeast8
plus a minimal gap-fill of 58 reactions.

It is **not yet publishable**. The problems are listed at the end, and they are
the real content of the next phase.

## Phase 1 — Annotation

eggNOG-mapper was not used: its database is tens of gigabytes and does not run
on this setup. Instead, function was transferred by orthology to a curated
template, which is the route the template-choice document anticipated.

| Step | Result |
|---|---|
| Proteins in the assembly | 10,707 |
| DIAMOND search vs *S. cerevisiae* proteome | 3,360 proteins with a hit |
| Reciprocal best hits (RBH) | 2,369 |
| RBH with ≥50% coverage both ways — used as confident orthologs | 1,915 |
| Median identity of RBH | 42.8% |
| Mapped onto Yeast8 metabolic genes | 626 of 1,143 (54.8%) |
| With an EC number transferred | 538 |
| Close human orthologue (≥40% identity, e ≤ 1e-10, ≥50% query coverage) | 1,057 |

Output: `data/annotation/gene_table.tsv`.

The 45% of Yeast8 metabolic genes with no confident ortholog is the central
fact of this project. Some are genuine absences — *Madurella* is not yeast —
and some are detection failures at 42.8% median identity. Separating the two is
curation work, not a computation.

## Phase 2 — Draft reconstruction

Yeast8 was pruned to the reactions whose gene-protein-reaction rules could
still be satisfied by orthologous genes.

| Model | Reactions | Metabolites | Genes | Growth |
|---|---|---|---|---|
| Yeast8 (template) | 4,105 | 2,748 | 1,143 | 0.0811 |
| Draft v0 (pruned) | 3,146 | 2,748 | 626 | **infeasible** |

The draft could not produce ATP, let alone biomass. Three stringency levels
were tried — strict RBH with coverage, any RBH, any best hit — and all three
were infeasible, so the gaps are real rather than an artefact of one threshold.

Compartments inherited from the template: cytoplasm, mitochondrion, peroxisome,
nucleus, vacuole, endoplasmic reticulum and its membrane, Golgi and its
membrane, lipid particle, cell envelope, extracellular, mitochondrial membrane,
vacuolar membrane.

Output: `model/model_draft_v0.xml`.

## Phase 3 — Curation

### Gap-filling

MILP gap-filling did not converge in a reasonable time with the open-source
solver, so a reverse-greedy minimisation was used instead: start from the
template, remove each candidate reaction in turn, and keep it only if growth
falls below 10% of the template's.

| Quantity | Value |
|---|---|
| Candidate reactions (in Yeast8, absent from the draft) | 959 |
| Minimal set needed to restore growth | **58** |
| Growth after gap-filling | 0.0109 (13% of the template's) |

Those 58 reactions carry no gene evidence in this organism. Each is tagged in
the SBML with `evidence: gap-filled from Yeast8; no ortholog detected`, and
each is a hypothesis to check by hand: either the ortholog exists and was
missed, or the organism uses a different route, or the model is wrong.

### Media

| Medium | Definition | Growth |
|---|---|---|
| Minimal glucose (inherited from Yeast8) | glucose 1.0, ammonium, phosphate, sulphate, oxygen and ions unlimited | 0.01091 |
| Grain-limited | glucose 0.5, ammonium 1.0, iron 0.1, oxygen 10 | 0.00252 |

The grain medium is a scaffold representing scarcity inside the mycetoma
grain, not a measured composition. Iron at 0.01 makes the model infeasible,
which locates one sensitivity worth investigating rather than settling it.

Output: `model/media.json`.

### Quality audit

| Check | Result |
|---|---|
| Mass/charge unbalanced reactions | 188 |
| Reactions with a metabolite lacking a formula | 18 |
| Thermodynamically infeasible loops | None detected — loopless objective equals the FBA objective |

Most of the imbalance is inherited from the template rather than introduced
here; it still has to be fixed before submission, because MEMOTE scores it.

### Essentiality (first pass)

| Medium | Wild-type growth | Essential genes |
|---|---|---|
| Minimal glucose | 0.01091 | 315 / 573 |
| Grain-limited | 0.00252 | 199 / 573 |
| Essential in both | — | **199** |

Output: `results/essentiality.tsv`, `results/essential_core.json`.

## What is wrong with this model — the next phase's work

1. **Too many genes look essential.** 315 of 573 on minimal medium is not
   biology; it is the signature of an over-pruned network with no redundancy
   left. Alternative routes were deleted along with genes whose orthologs went
   undetected. Until this is fixed the essentiality calls cannot be used to
   name drug targets.
2. **The biomass reaction is yeast's.** No *M. mycetomatis* composition data
   has been applied. Every coefficient is currently "related", none
   "measured". This is the single biggest weakness and a referee will open
   with it.
3. **Maintenance costs are yeast's.** GAM and NGAM were inherited unchanged.
4. **58 reactions have no gene evidence** and must be individually justified
   or removed.
5. **188 unbalanced reactions** must be resolved before MEMOTE scoring is
   worth reporting.
6. **The grain medium is invented.** It needs literature support or it must be
   presented explicitly as a sensitivity scenario rather than a condition.
7. **Orthology was single-template.** Adding a closer relative — a curated
   *Aspergillus* or other Sordariomycete model — would recover genes that
   yeast comparison misses at 42.8% identity.

## One methodological note worth keeping

Model state leaks across cobrapy context managers when gene deletions are run:
the same medium gave growth 0.00252 on a fresh load and 0.0 when applied after
a previous deletion scan in the same session. Every medium comparison in this
project reloads the model from file. Had this gone unnoticed it would have
produced a confidently wrong result.
