# Medical Mycology — upload checklist

Revised 28 December 2026. All files are in `Documents\mmyc-gem\submission\`.

## What to upload

| Slot in the submission system | File |
|---|---|
| Manuscript | `Manuscript.docx` |
| Supplementary material | `Supplementary_Material.docx` |
| Figure 1 | `Figure1_workflow.tif` |
| Figure 2 | `Figure2_model_characteristics.tif` |
| Figure 3 | `Figure3_essentiality_validation.tif` |
| Figure 4 | `Figure4_target_funnel.tif` |
| Figure 5 | `Figure5_DHN_melanin.tif` |
| Figure 6 | `Figure6_virtual_screening.tif` |

EPS versions of all six figures are in the same folder if the system prefers them.

`Manuscript_with_figures.docx` is for reading only. **Do not upload it** — the
journal requires figures as separate files.

## In the submission form

- **Do not tick the Open Access option.** Subscription publication is free;
  open access is $4,477 ($3,582 for ISHAM members).
- Select your CRediT roles: conceptualization, methodology, software, formal
  analysis, investigation, data curation, writing (original draft), writing
  (review and editing), visualization.
- Paste the AI-disclosure paragraph from `COVER-LETTER-AI-PARAGRAPH.md` into
  your cover letter, and attest to AI-policy compliance when asked.

## Verified in this version

| | |
|---|---|
| Body | 4,999 / 5,000 words |
| Abstract | 245 / 250 words |
| Lay summary | 265 / 300 characters |
| Keywords | 5 |
| References | 20, numbered in order of first appearance |
| Tables | 13, each on its own page after the figure legends |
| Figure legends | after the References section |
| Formatting | double-spaced, 12 pt, 1-inch margins, continuous line numbers |
| Figures | 600 dpi TIFF and EPS, six separate files |
| Numbers | every headline statistic reproduces from the deposited result files |

## Before you click submit

1. **Confirm the funding statement.** It currently says no specific grant was
   received. Only you can confirm that.
2. **Confirm the conflicts declaration.** It says "None."
3. **Confirm the author list.** Currently sole author.
4. **Confirm the AI-disclosure dates.** It says July–December 2026; check the
   July start against your own records.
5. **Check Table 13's third MIC value.** de Hoog et al. 2012 Table 2 shows 0.03
   for *M. pseudomycetomatis* with 0.06 in parentheses. Confirm which figure
   your 0.06 means. The other two values (0.25 and >16 ug/mL) are verified.
6. **Read the manuscript end to end.** The declaration you sign says you
   verified the reported values against the output files and checked every
   reference against its source.

## Still outstanding in the repository

- `aniger_3.xml` (Brandl 2018 Additional file 3, CBS 513.88) is not in the
  repo. Download it, save to `data/raw/refs/`, verify it loads with 1,325
  genes, commit it and record its SHA-256 in `docs/provenance.md`.
- Push the repository — it is behind on the BioModels model file and tonight's
  changes to `comparative/make_figures.py`, `docs/manuscript-draft.md` and
  `docs/supplementary.md`.
- bio.tools submission, after the repo runs from a clean clone.
- Free ~17 GB of disk space so the laptop's Linux workspace will start.
