#!/bin/bash
set -eu
ACC=$1; TAG=$2
DIA=/home/claude/tools/diamond
AN=/home/claude/refs/aniger/ncbi_dataset/data/GCF_000002855.3/protein.faa
FAA=$(find $ACC -name protein.faa | head -1)
$DIA makedb --in "$FAA" -d ${TAG}_db --quiet
$DIA blastp -q "$AN" -d ${TAG}_db -o an_to_${TAG}.tsv --outfmt 6 qseqid sseqid pident length qcovhsp evalue bitscore \
  --max-target-seqs 1 --evalue 1e-5 --threads 2 --quiet
$DIA blastp -q "$FAA" -d /home/claude/refs/an_db.dmnd -o ${TAG}_to_an.tsv --outfmt 6 qseqid sseqid pident length qcovhsp evalue bitscore \
  --max-target-seqs 1 --evalue 1e-5 --threads 2 --quiet
echo "$TAG: an->sp $(wc -l < an_to_${TAG}.tsv) hits, sp->an $(wc -l < ${TAG}_to_an.tsv) hits"
