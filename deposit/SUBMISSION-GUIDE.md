# Deposit guide

Everything machine-readable is prepared. What remains at each site needs your
account, and I cannot create accounts for you.

## Order to do these in

1. **Verify the manuscript DOIs** (below). Nothing else should happen first.
2. **Push to GitHub**, so there is a public URL to point the deposits at.
3. **Zenodo**, which mints the DOI everything else cites.
4. **BioModels**, which is the one that gives the model standing.
5. **bio.tools**, quick, once the repo is public.
6. Preprint, then journal.

## 1. Reference verification — do this first

Nine of the twelve references in `docs/manuscript-draft.md` are marked as
needing verification. They were written from knowledge, not from a checked
record. Earlier in this project three author names were wrong until a check
caught them, so treat this as a real risk, not a formality.

For each: search the title on https://search.crossref.org, open the record,
and confirm the author list, year, journal and DOI. Correct the manuscript
from the record, not from memory. The three marked `[verified]` were checked
during the work and can be left.

## 2. GitHub

Before pushing, add on the repository page (Settings, or the gear beside
"About"):

- **Description**: First genome-scale metabolic model of *Madurella
  mycetomatis* (eumycetoma, WHO NTD), with metabolism-derived antifungal
  target prioritisation
- **Topics**: `systems-biology`, `metabolic-model`, `flux-balance-analysis`,
  `neglected-tropical-diseases`, `eumycetoma`, `cobrapy`, `drug-target-discovery`

Then tag a release, because Zenodo archives tags:

```
git tag -a v1.0.0 -m "iMM776 v1.0.0"
git push origin v1.0.0
```

## 3. Zenodo

`\.zenodo.json` in the repository root is read automatically, so the title,
description, keywords, licence and your affiliation are already filled in.

1. Sign in at https://zenodo.org with your GitHub account.
2. Go to the GitHub tab in your Zenodo settings and switch **on** the toggle
   for `priyankamunirajreddy/mmyc-gem`.
3. Create the release described above. Zenodo archives it and mints a DOI
   within minutes.
4. Add your **ORCID** to the Zenodo record. If you do not have one, get it at
   https://orcid.org — it takes two minutes and it is what links this work to
   your ModelArchive deposit and anything you publish later.
5. Put the resulting DOI into `CITATION.cff` (add a `doi:` field), the
   manuscript's Data availability section, and the README badge.

## 4. BioModels

Submit `model/model_v10_biomodels.xml`. That file is **fully valid SBML: zero
errors and zero warnings** under libSBML 5.22 consistency checking, with units
declared, species initial amounts set, an NCBI taxonomy annotation
(taxonomy:100816) and your name and affiliation in the model history. It solves
to the same growth rate as the working model (0.1386 h⁻¹).

1. Register at https://www.ebi.ac.uk/biomodels.
2. Submit, choosing the **non-curated** branch first. Curation is a separate,
   slower review; getting the model deposited and citable does not wait on it.
3. In the submission form, state plainly that the biomass objective function is
   carried over from *A. niger* and that no measured composition exists for this
   organism. Curators will find this; declaring it yourself reads as competence
   rather than omission.
4. Link the Zenodo DOI and the GitHub repository.

BioModels will ask for a publication. A preprint DOI is acceptable, so the
order is: Zenodo DOI, then preprint, then BioModels referencing both.

## 5. bio.tools

`deposit/biotools.json` is ready and validates as JSON, with EDAM topic and
operation terms filled in.

1. Register at https://bio.tools.
2. Create a new tool and either import the JSON or paste the fields from it.
3. The `collectionID` field puts it in the neglected tropical diseases
   collection, which is where people working on this will look.

## 6. Preprint and journal

Post to **bioRxiv** under Systems Biology or Microbiology. A bioRxiv DOI
arrives in a few days and is what BioModels and Zenodo can cite.

Journals worth considering, in the order a first paper usually goes:

| Journal | Why | Watch out |
|---|---|---|
| *PLOS Neglected Tropical Diseases* | The natural home — both datasets you cross-referenced were published there, so the audience is exactly right | Will expect the biomass limitation stated clearly |
| *Microbiology Spectrum* | Broad, fast, open | Less NTD-focused readership |
| *BMC Bioinformatics* / *Bioinformatics Advances* | If you frame it as the pipeline plus the model | Reviewers will ask what is methodologically new |
| *Journal of Open Source Software* | For the software alone, fast and citable | Does not cover the biology, so it complements rather than replaces the above |

My read: **PLOS NTD**. The two datasets that produced your three prioritised
targets were published there, the disease is in scope, and a first
genome-scale model for a neglected pathogen is the kind of resource paper that
journal takes. Expect to be asked for experimental validation; the answer is
that this is a resource and target-generation paper, and the limitations
section already says so.

## 7. Outreach

Two groups are worth emailing once the preprint is up:

- **MycetOS** (Open Source Mycetoma) — an open consortium working on exactly
  this disease. They work in the open and a metabolic model of the pathogen is
  directly useful to them.
- **The Erasmus MC mycetoma group** (Rotterdam) — they produced the mm55 genome
  your model is built on, and the kinome and grain proteomics datasets you
  cross-referenced.

Keep it short: what the model is, the three prioritised targets, the link, and
an offer to collaborate on validating them. Do not oversell the docking; say it
returned no hit.

## What is prepared, and where

| File | For |
|---|---|
| `model/model_v10_biomodels.xml` | BioModels — valid SBML, 0 errors, 0 warnings |
| `.zenodo.json` | Zenodo, read automatically on release |
| `CITATION.cff` | GitHub citation box, and anyone citing the repo |
| `deposit/biotools.json` | bio.tools registry entry |
| `docs/manuscript-draft.md` | The paper, once you have verified the references |
