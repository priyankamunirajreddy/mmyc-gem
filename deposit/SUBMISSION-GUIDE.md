# Submission and deposit guide

Updated 26 December 2026 for **iMM1140**. Do them in this order — each step
produces something the next step cites.

## 0. Before anything (30 minutes)

| | |
|---|---|
| **ORCID** | Register at orcid.org. Free. Zenodo, bioRxiv and every journal will ask for it, and adding it afterwards is fiddlier than entering it at the start |
| **Push** | `git push`, so the Zenodo snapshot contains the current work |

## 1. Zenodo — do this first

Zenodo gives you a DOI you can cite in everything that follows.

1. Sign in to zenodo.org with GitHub.
2. Settings → GitHub → switch **on** the `mmyc-gem` repository.
3. On GitHub: Releases → Draft a new release → tag `v2.0.0`, title
   "iMM1140: four eumycetoma agents, melanin extension, retrospective
   validation" → Publish.
4. Zenodo archives it automatically and mints the DOI. `.zenodo.json` in the
   repository root supplies the metadata, so you should not have to retype it.

**Cite the concept DOI, not the version DOI.** Zenodo mints both: the version
DOI points at v2.0.0 for ever, the concept DOI always resolves to the newest
version. Use the concept DOI in the paper so it stays correct when you deposit
again.

## 2. bioRxiv

- Category: **Systems Biology** (Microbiology also fits; Systems Biology gets
  this work a better-matched readership).
- Upload `docs/manuscript-draft.md` converted to PDF, with the Draft-status box
  removed.
- Cite the Zenodo concept DOI in Data availability.
- A preprint does not prevent submission to any journal named below.
- **Expect predatory solicitations within days of posting.** Journals that email
  you asking for a submission, promising fast review, are not the ones to use.

## 3. BioModels

- Submit `model/model_iMM1140_biomodels.xml` — valid SBML, **0 errors, 0
  warnings** under libSBML consistency checking.
- Choose the **non-curated** branch. Curated requires BioModels staff to
  reproduce the figures, which takes months; non-curated gives you an accession
  immediately and can be upgraded later.
- Attach the FROG report: `comparative/frog_report_iMM1140.json`,
  `frog_fva_iMM1140.tsv`, `frog_gene_deletion_iMM1140.json`,
  `frog_reaction_deletion_iMM1140.json`, `frog_blocked_iMM1140.json`.
- Link the Zenodo DOI and the preprint.

## 4. bio.tools

- Submit `deposit/biotools.json` at bio.tools.
- Add the Zenodo DOI under `credit` once you have it.

## 5. Journal

Shortlist, with the cost reality:

| Journal | IF | APC | Notes |
|---|---|---|---|
| **Medical Mycology** (Oxford/ISHAM) | 3.5 | **free** via the subscription route | Hybrid OA — you are not obliged to pay. The mycology readership is exactly right for this work |
| **PLOS Neglected Tropical Diseases** | 3.64 | $2,670, **waiver can reduce it to $940 or zero** | The waiver tier is set **at submission, not at acceptance** — if you miss it you pay in full. Check your eligibility before you submit |
| mSystems (ASM) | 4.92 | $3,500 | Strong fit for the methodological results |
| Microbiology Spectrum (ASM) | 4.03 | — | Broader, easier |
| BMC Bioinformatics | 4.4–5.3 | — | If reframed around the pipeline |
| JOSS | — | free | Software only, not the biology |

**Recommended path:** bioRxiv first, then **Medical Mycology** via the
subscription route (no APC), or PLOS NTD if your waiver tier makes it free.

Also ask DSCE whether there is an institutional publication fund — many Indian
engineering colleges hold one and do not advertise it.

## 6. Tell the people who would care

Email the preprint link to:

- The **Erasmus MC** mycetoma group (van de Sande and colleagues). They
  performed the carpropamid experiment that this model retrospectively
  corroborates, and they generated the grain proteomics the target filter uses.
- **MycetOS** (Mycetoma Open Source), the open drug-discovery consortium for
  this disease.

Keep the email short: what the model is, the one result that would interest them
(the melanin copy-number contrast), and the link.

## What is NOT ready

- **Structures for the two *M. fahalii* orthologues** (A0ABQ0GR13, A0ABQ0GBF3)
  and the corrected ASADH. Run ColabFold in a browser — free, no install.
  *M. pseudomycetomatis* proteins are not in UniProt at all.
- **Flexible-receptor docking** has not been run.
