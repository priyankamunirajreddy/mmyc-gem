# Data provenance

Every external input used to build, curate, benchmark and screen the models is
recorded here, so the work can be re-run from accessions alone.

> **Revision note (2026-12-27).** The previous version of this file recorded
> only the Phase 1-3 inputs, when Yeast8 was still the template. The published
> model *i*MM1140 is built from *A. niger* iJB1325, and the inputs for that
> pipeline, for the three sibling species, for the second benchmark and for the
> docking work were not listed. They are added below. `scripts/fetch_data.sh`
> has been updated to match.

## 1. Genomes and proteomes

### Model organism

| Field | Value |
|---|---|
| Organism | *Madurella mycetomatis* |
| Strain | mm55 |
| Assembly accession | **GCA_001275765.2** (ASM127576v2) |
| Submitter | ErasmusMC |
| Release date | 2016-03-09 |
| Assembly level | Scaffold |
| Scaffolds / contigs | 804 / 829 |
| Total length | 36,704,944 bp |
| Scaffold N50 | 81,844 bp |
| GC | 55% |
| BioProject / BioSample | PRJNA267680 / SAMN03252690 |
| Annotation | ErasmusMC, 10,707 protein-coding genes |
| Downloaded | 2026-12-24, NCBI Datasets v2alpha |
| Re-verified | 2026-12-27: re-download returned 10,707 protein records |

SHA-256:

| File | Digest |
|---|---|
| GCA_001275765.2_ASM127576v2_genomic.fna | 5131a993e0522fc99a76146391a5dd47bcf0ff9ecd8428d07e6c4aa08bb3deaa |
| genomic.gff | ad3d1bbe2606d29594b2569c53bb1b191cadbdf7608c45426e95dc6dcf4eea7c |
| protein.faa | 88db62403225dc9f901fa48e0bf0437d5c8e2a6221e0b4983159a960985519df |

Note on the two N50 figures: this table reports **scaffold** N50 (81,844 bp);
the manuscript Methods table reports **contig** N50 (77 kb). Both are correct
for this assembly. Quote one consistently.

### Sibling species

| Species | Assembly | Proteins | Contig N50 | Use |
|---|---|---|---|---|
| *M. fahalii* | GCF_045866475.1 | 11,573 | 5.6 Mb | Comparative model, conservation, annotation-asymmetry test |
| *M. pseudomycetomatis* | GCA_059726095.1 | 11,073 | 8.8 Mb | Comparative model |
| *S. apiospermum* | GCF_000732125.1 | 10,920 | 1.0 Mb | Comparative model (outgroup agent) |

Not modelled: *Falciformispora senegalensis* (assembly, no annotation),
*Medicopsis romeroi* (neither).

### Second *M. mycetomatis* assembly, used only for the gene-model correction

| Field | Value |
|---|---|
| Assembly | **GCA_022530565.1** (strain Mmyc_Sud5) |
| Status | NCBI reference genome, 5 contigs, N50 9.4 Mb, **unannotated** |
| Use | Recovering the complete aspartate-semialdehyde dehydrogenase gene, whose N-terminus runs off a scaffold edge in mm55 |

### Why mm55 and not the reference

NCBI lists nine *M. mycetomatis* assemblies. GCA_022530565.1 is far more
contiguous but carries no annotation. A metabolic model needs protein sequences
tied to gene identifiers, so the annotated mm55 assembly is the only usable
starting point. Remapping onto Mmyc_Sud5 after independent gene prediction is
recorded as future work.

Considered and rejected: GCA_022530565.1 (unannotated reference),
GCA_954510435.1, GCA_953966695.1, GCA_954171985.1, GCA_954279275.1 (Erasmus
2023, unannotated, 540-665 contigs), GCA_009859445.1, GCA_009861565.1,
GCA_009861465.1 (Umm Al Qura 2020, unannotated, 3,947-16,915 contigs).

### Reference proteomes

| Resource | Accession | Count | Use |
|---|---|---|---|
| *A. niger* CBS 513.88 proteome + GFF | **GCF_000002855.3** | 10,609 proteins | Template organism for *i*MM1140; `old_locus_tag` links iJB1325 gene IDs to RefSeq proteins |
| *S. cerevisiae* S288C proteome + GFF | GCF_000146045.2 | 6,021 protein-to-locus_tag links | Orthology mapping for the Yeast8 draft and the first benchmark |
| Human proteome | GCF_000001405.40 | 137,108 proteins | Human-orthologue filtering and selectivity checks |
| *S. pombe* proteome | Ensembl Fungi | — | Matching DEG entries by exact sequence for the second benchmark |

## 2. Template models

| Model | Source | Use |
|---|---|---|
| **iJB1325** (*A. niger*) | Brandl et al. 2018, *Fungal Biology and Biotechnology* 5:16, doi:10.1186/s40694-018-0060-7 — **Additional file 3 (MOESM3)**, "Genome-scale model for *A. niger* CBS 513.88", SBML L3V1, 6.4 MB | Template for *i*MM1140 and all four species models |
| Yeast8 | SysBioChalmers/yeast-GEM, `model/yeast-GEM.xml`, main branch, retrieved 2026-12-24 | Rejected template; retained for the template-comparison result |

**On the file named `aniger_3.xml`.** The reconstruction scripts
(`comparative/build_model.py`, `comparative/build_paralog.py`) read a template
at `aniger_3.xml`. This is Additional file 3 of Brandl 2018, the CBS 513.88
model — the `_3` is the supplementary file number. The CBS 513.88 version was
chosen over the ATCC 1015 version (Additional file 2) because its gene
identifiers map cleanly onto GCF_000002855.3 via `old_locus_tag`.

The paper states that all data and materials are available with the article and
gives no repository or BioModels accession, so the supplementary file is the
canonical source. Download it from the article's supplementary section.

> **To do before submission:** download Additional file 3, confirm it loads in
> cobrapy with 1,325 genes, commit it to the repository (or add it to
> `fetch_data.sh` with a verified URL), and record its SHA-256 below. Until
> this is done the main reconstruction script cannot be run from a clean clone.

| File | Digest |
|---|---|
| aniger_3.xml (Brandl 2018 Additional file 3) | *not yet recorded* |

## 3. Experimental data used for benchmarking

| Resource | Source | Use |
|---|---|---|
| *S. cerevisiae* deletion phenotypes | Mapped through orthologues; rich-medium phenotypes, matched with a defined YPD-like medium | First essentiality benchmark (n = 473) |
| *S. pombe* deletion collection | DEG 15.0 eukaryote archive; Kim et al. 2010, *Nature Biotechnology* 28:617-623, doi:10.1038/nbt.1628. 1,252 of 1,260 entries matched to the Ensembl Fungi proteome by exact sequence, avoiding deprecated GI numbers | Second, independent essentiality benchmark (n = 734) |
| Grain proteomics | Sheehan et al. 2020, *PLOS NTD* 14(4):e0008190, doi:10.1371/journal.pntd.0008190 | "Detected during infection" filter for target prioritisation |
| *Galleria* melanin-inhibitor experiment | Lim et al. 2022, *Medical Mycology* 60(1):myac003, doi:10.1093/mmy/myac003 | Retrospective validation of the redundancy prediction |

## 4. Structures and screening

| Resource | Identifier / version | Use |
|---|---|---|
| AlphaFold DB | model version 6 | Target structures |
| PDB **3LD6** | Human CYP51A1 with ketoconazole, 2.8 A | Azole pocket definition (18 residues within 5.0 A of ligand) |
| UniProt Q16850 | Human CYP51A1 | Pocket numbering; PDB runs 6 residues behind, offset confirmed at all 18 positions |
| ChEMBL | Approved ATC class J and P small molecules, plus reference antifungals; full approved library for the isocitrate lyase screen | Virtual screening |

## 5. Software

| Tool | Version | Use |
|---|---|---|
| DIAMOND | v2.1.9 | All homology searches |
| cobrapy | 0.32.1 | Model handling, FBA, deletions |
| MEMOTE | — | Model quality scoring |
| AutoDock Vina | 1.2.5 | Docking and virtual screening |
| Meeko | 0.9.0 | Receptor and ligand preparation |
| RDKit | — | Ligand preparation |
| ProDy | — | Flexible-residue selection |
| miniprot | — | Spliced protein-to-genome alignment for the ASADH gene-model correction |
| libSBML | — | Deposit file validation |

Record exact versions for the tools left blank above before submission.

## 6. Notes

- `data/raw/` is never edited; derived files go to `data/annotation/`.
- `data/raw/` is excluded by `.gitignore`, so this file is the **only** route
  back to the raw inputs. An input missing here is an input nobody can recover.
- If NCBI updates GCA_001275765, do not silently switch versions: record both
  and state in the manuscript which the model was built from.
