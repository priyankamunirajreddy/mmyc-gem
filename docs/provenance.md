# Data provenance

Every file in `data/raw/` is recorded here, so the work can be re-run from
accessions alone.

## Genome and proteome — the model's basis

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
| Annotation | "Annotation submitted by ErasmusMC", 10,707 protein-coding genes |
| Downloaded | 2026-12-24, NCBI Datasets v2alpha |
| Files | `protein.faa` (10,707 records), `GCA_001275765.2_ASM127576v2_genomic.fna` (804 records), `genomic.gff` |

SHA-256:

| File | Digest |
|---|---|
| GCA_001275765.2_ASM127576v2_genomic.fna | 5131a993e0522fc99a76146391a5dd47bcf0ff9ecd8428d07e6c4aa08bb3deaa |
| genomic.gff | ad3d1bbe2606d29594b2569c53bb1b191cadbdf7608c45426e95dc6dcf4eea7c |
| protein.faa | 88db62403225dc9f901fa48e0bf0437d5c8e2a6221e0b4983159a960985519df |

### Why this assembly and not the reference

NCBI lists nine *M. mycetomatis* assemblies. GCA_022530565.1 (strain Mmyc_Sud5,
NCBI reference genome, 5 contigs, N50 9.4 Mb) is far more contiguous, but it
carries no annotation. A metabolic model needs protein sequences tied to gene
identifiers, so the annotated mm55 assembly is the only usable starting point.
Remapping the model onto Mmyc_Sud5 after independent gene prediction is the
obvious upgrade, and is recorded as future work rather than done here.

Assemblies considered and rejected: GCA_022530565.1 (unannotated reference),
GCA_954510435.1, GCA_953966695.1, GCA_954171985.1, GCA_954279275.1 (Erasmus
2023, unannotated, 540–665 contigs), GCA_009859445.1, GCA_009861565.1,
GCA_009861465.1 (Umm Al Qura 2020, unannotated, 3,947–16,915 contigs).

## Reference data used for reconstruction

| Resource | Accession / source | Retrieved | Use |
|---|---|---|---|
| Yeast8 (*Saccharomyces cerevisiae* GEM) | SysBioChalmers/yeast-GEM, `model/yeast-GEM.xml`, main branch | 2026-12-24 | Template model: 4,105 reactions, 2,748 metabolites, 1,143 genes, 14 compartments |
| *S. cerevisiae* S288C proteome and GFF | GCF_000146045.2 | 2026-12-24 | Orthology mapping; 6,021 protein-to-locus_tag links |
| Human proteome | GCF_000001405.40 | 2026-12-24 | Human-orthologue filtering; 137,108 proteins |
| DIAMOND | v2.1.9 | 2026-12-24 | Homology searches |
| cobrapy | 0.32.1 | 2026-12-24 | Model handling, FBA, deletions |

## Notes

- `data/raw/` is never edited; derived files go to `data/annotation/`.
- If NCBI updates GCA_001275765, do not silently switch versions: record both
  and state in the manuscript which the model was built from.
