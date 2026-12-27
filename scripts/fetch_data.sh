#!/usr/bin/env bash
# Fetch every external input the published pipeline needs.
# Run from the repository root.
# On Windows, run this under WSL2 or Git Bash, or follow the URLs by hand.
#
# Revised 2026-12-27: the previous version fetched only the Phase 1-3 inputs,
# when Yeast8 was still the template. The published model iMM1140 is built from
# A. niger iJB1325, so the A. niger proteome, the three sibling assemblies and
# the contiguous M. mycetomatis assembly are added here. See docs/provenance.md.
set -euo pipefail

mkdir -p data/raw/mmyc data/raw/refs data/raw/species bin

ncbi () {  # $1 accession, $2 annotation types, $3 output dir
  echo "== $1 =="
  curl -sSL -o "data/raw/_tmp.zip" \
    "https://api.ncbi.nlm.nih.gov/datasets/v2alpha/genome/accession/$1/download?include_annotation_type=$2&filename=d.zip"
  unzip -o -q "data/raw/_tmp.zip" -d "$3"
  rm -f "data/raw/_tmp.zip"
}

# ---------------------------------------------------------------- model organism
ncbi GCA_001275765.2 "PROT_FASTA,GENOME_FASTA,GENOME_GFF" data/raw/mmyc_zip
cp data/raw/mmyc_zip/ncbi_dataset/data/GCA_001275765.2/protein.faa   data/raw/mmyc/protein.faa
cp data/raw/mmyc_zip/ncbi_dataset/data/GCA_001275765.2/genomic.gff   data/raw/mmyc/genomic.gff
cp data/raw/mmyc_zip/ncbi_dataset/data/GCA_001275765.2/*_genomic.fna data/raw/mmyc/genomic.fna

# ------------------------------------------------- template organism (iMM1140)
# Required by comparative/build_model.py and comparative/build_paralog.py.
# iJB1325 gene IDs map onto this assembly through old_locus_tag.
ncbi GCF_000002855.3 "PROT_FASTA,GENOME_GFF" data/raw/aniger
cp data/raw/aniger/ncbi_dataset/data/GCF_000002855.3/protein.faa data/raw/refs/aniger_protein.faa
cp data/raw/aniger/ncbi_dataset/data/GCF_000002855.3/genomic.gff data/raw/refs/aniger_genomic.gff

# ------------------------------------------------------------- sibling species
for ACC in GCF_045866475.1 GCA_059726095.1 GCF_000732125.1; do
  ncbi "$ACC" "PROT_FASTA" "data/raw/species/$ACC"
  cp "data/raw/species/$ACC/ncbi_dataset/data/$ACC/protein.faa" "data/raw/species/${ACC}.faa"
done
# GCF_045866475.1 = M. fahalii
# GCA_059726095.1 = M. pseudomycetomatis
# GCF_000732125.1 = S. apiospermum

# --------------------- contiguous M. mycetomatis assembly (ASADH gene fix only)
# Unannotated; used only to recover the ASADH N-terminus that runs off a
# scaffold edge in mm55.
ncbi GCA_022530565.1 "GENOME_FASTA" data/raw/mmyc_sud5
cp data/raw/mmyc_sud5/ncbi_dataset/data/GCA_022530565.1/*_genomic.fna data/raw/refs/mmyc_sud5_genomic.fna

# ------------------------------------------------------- comparison / filtering
ncbi GCF_000146045.2 "PROT_FASTA,GENOME_GFF" data/raw/yeast
cp data/raw/yeast/ncbi_dataset/data/GCF_000146045.2/protein.faa data/raw/refs/yeast_protein.faa
cp data/raw/yeast/ncbi_dataset/data/GCF_000146045.2/genomic.gff data/raw/refs/yeast_genomic.gff

ncbi GCF_000001405.40 "PROT_FASTA" data/raw/human
cp "$(find data/raw/human -name protein.faa | head -1)" data/raw/refs/human_protein.faa

# ------------------------------------------------------------- template models
echo "== Yeast8 (rejected template, retained for the comparison result) =="
curl -sSL -o data/raw/refs/yeast-GEM.xml \
  "https://raw.githubusercontent.com/SysBioChalmers/yeast-GEM/main/model/yeast-GEM.xml"

echo
echo "== iJB1325 (A. niger) - MANUAL STEP =="
cat <<'EOF'
  The A. niger template could not be scripted: Brandl et al. 2018 distribute it
  only as a supplementary file, with no repository or BioModels accession.

    Paper : https://doi.org/10.1186/s40694-018-0060-7
    File  : Additional file 3 (MOESM3), "Genome-scale model for A. niger
            CBS 513.88", SBML L3V1, ~6.4 MB

  Use Additional file 3 (CBS 513.88), NOT Additional file 2 (ATCC 1015):
  only the CBS 513.88 gene identifiers map onto GCF_000002855.3.

  Save it as:  data/raw/refs/aniger_3.xml

  Then check it loaded correctly:
    python -c "import cobra; m=cobra.io.read_sbml_model('data/raw/refs/aniger_3.xml'); print(len(m.genes),'genes')"
  Expect 1325 genes. Record its SHA-256 in docs/provenance.md.
EOF

# -------------------------------------------------------------------- software
echo
echo "== DIAMOND v2.1.9 =="
curl -sSL -o /tmp/diamond.tar.gz \
  "https://github.com/bbuchfink/diamond/releases/download/v2.1.9/diamond-linux64.tar.gz"
tar xzf /tmp/diamond.tar.gz -C bin && chmod +x bin/diamond

echo
echo "Record the checksums in docs/provenance.md:"
sha256sum data/raw/mmyc/* data/raw/refs/* 2>/dev/null \
  || shasum -a 256 data/raw/mmyc/* data/raw/refs/*
