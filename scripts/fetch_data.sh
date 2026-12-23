#!/usr/bin/env bash
# Fetch everything Phases 1-3 need. Run from the repository root.
# On Windows, run this under WSL2 or Git Bash, or follow the URLs by hand.
set -euo pipefail

mkdir -p data/raw/mmyc data/raw/refs bin

echo "== Madurella mycetomatis GCA_001275765.2 =="
curl -sSL -o data/raw/mmyc.zip \
  "https://api.ncbi.nlm.nih.gov/datasets/v2alpha/genome/accession/GCA_001275765.2/download?include_annotation_type=PROT_FASTA&include_annotation_type=GENOME_FASTA&include_annotation_type=GENOME_GFF&filename=mmyc.zip"
unzip -o -q data/raw/mmyc.zip -d data/raw/mmyc_zip
cp data/raw/mmyc_zip/ncbi_dataset/data/GCA_001275765.2/protein.faa  data/raw/mmyc/protein.faa
cp data/raw/mmyc_zip/ncbi_dataset/data/GCA_001275765.2/genomic.gff  data/raw/mmyc/genomic.gff
cp data/raw/mmyc_zip/ncbi_dataset/data/GCA_001275765.2/*_genomic.fna data/raw/mmyc/genomic.fna

echo "== Saccharomyces cerevisiae S288C GCF_000146045.2 (template organism) =="
curl -sSL -o data/raw/yeast_p.zip \
  "https://api.ncbi.nlm.nih.gov/datasets/v2alpha/genome/accession/GCF_000146045.2/download?include_annotation_type=PROT_FASTA&filename=y.zip"
curl -sSL -o data/raw/yeast_g.zip \
  "https://api.ncbi.nlm.nih.gov/datasets/v2alpha/genome/accession/GCF_000146045.2/download?include_annotation_type=GENOME_GFF&filename=yg.zip"
unzip -o -q data/raw/yeast_p.zip -d data/raw/yp && unzip -o -q data/raw/yeast_g.zip -d data/raw/yg
cp data/raw/yp/ncbi_dataset/data/GCF_000146045.2/protein.faa data/raw/refs/yeast_protein.faa
cp data/raw/yg/ncbi_dataset/data/GCF_000146045.2/genomic.gff data/raw/refs/yeast_genomic.gff

echo "== Human proteome GCF_000001405.40 (orthologue filter) =="
curl -sSL -o data/raw/human.zip \
  "https://api.ncbi.nlm.nih.gov/datasets/v2alpha/genome/accession/GCF_000001405.40/download?include_annotation_type=PROT_FASTA&filename=h.zip"
unzip -o -q data/raw/human.zip -d data/raw/hp
cp "$(find data/raw/hp -name protein.faa | head -1)" data/raw/refs/human_protein.faa

echo "== Yeast8 template model =="
curl -sSL -o data/raw/refs/yeast-GEM.xml \
  "https://raw.githubusercontent.com/SysBioChalmers/yeast-GEM/main/model/yeast-GEM.xml"

echo "== DIAMOND =="
curl -sSL -o /tmp/diamond.tar.gz \
  "https://github.com/bbuchfink/diamond/releases/download/v2.1.9/diamond-linux64.tar.gz"
tar xzf /tmp/diamond.tar.gz -C bin && chmod +x bin/diamond

echo
echo "Record the checksums in docs/provenance.md:"
sha256sum data/raw/mmyc/* || shasum -a 256 data/raw/mmyc/*
