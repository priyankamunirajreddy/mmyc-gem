"""Parse annotation inputs into a single gene table.

Inputs this module expects (Phase 1 outputs):

* eggNOG-mapper annotations TSV (``*.emapper.annotations``), from the web
  service, KBase or WSL2.
* The protein FASTA downloaded from NCBI, used only for the gene/protein id
  list so that genes with no eggNOG hit are still represented.
* Optionally a DIAMOND tabular hit file against the human proteome, for the
  orthologue flag (see :mod:`mmycgem.essentiality`).

Output: one tidy TSV, ``data/annotation/gene_table.tsv``.
"""

from __future__ import annotations

import csv
import gzip
import io
from pathlib import Path

EMAPPER_COLUMNS = [
    "query", "seed_ortholog", "evalue", "score", "eggNOG_OGs", "max_annot_lvl",
    "COG_category", "Description", "Preferred_name", "GOs", "EC",
    "KEGG_ko", "KEGG_Pathway", "KEGG_Module", "KEGG_Reaction", "KEGG_rclass",
    "BRITE", "KEGG_TC", "CAZy", "BiGG_Reaction", "PFAMs",
]


def _open_text(path: Path):
    if str(path).endswith(".gz"):
        return io.TextIOWrapper(gzip.open(path, "rb"), encoding="utf-8")
    return open(path, "r", encoding="utf-8")


def read_protein_ids(fasta_path: str | Path) -> list[str]:
    """Return the identifiers of every protein in a FASTA file, in order."""
    ids: list[str] = []
    with _open_text(Path(fasta_path)) as fh:
        for line in fh:
            if line.startswith(">"):
                ids.append(line[1:].strip().split()[0])
    return ids


def read_emapper(annotations_path: str | Path) -> dict[str, dict]:
    """Parse an eggNOG-mapper annotations file into {query: {column: value}}.

    Lines beginning with ``#`` are comments, except the one that names the
    columns; eggNOG writes ``-`` for an empty field, which becomes ``None``.
    """
    out: dict[str, dict] = {}
    with _open_text(Path(annotations_path)) as fh:
        header: list[str] | None = None
        for line in fh:
            line = line.rstrip("\n")
            if not line:
                continue
            if line.startswith("#"):
                stripped = line.lstrip("#").strip()
                if stripped.split("\t")[0] in ("query", "query_name"):
                    header = stripped.split("\t")
                continue
            cols = line.split("\t")
            keys = header or EMAPPER_COLUMNS
            row = {k: (v if v not in ("-", "") else None)
                   for k, v in zip(keys, cols)}
            query = row.get("query") or row.get("query_name")
            if query:
                out[query] = row
    return out


def split_multi(value: str | None) -> list[str]:
    """eggNOG packs several ECs or KOs into one comma-separated field."""
    if not value:
        return []
    return [v.strip() for v in value.split(",") if v.strip() and v.strip() != "-"]


def build_gene_table(
    protein_fasta: str | Path,
    emapper_annotations: str | Path | None = None,
    human_hits: str | Path | None = None,
    out_tsv: str | Path = "data/annotation/gene_table.tsv",
    human_identity_cutoff: float = 40.0,
    human_evalue_cutoff: float = 1e-10,
) -> Path:
    """Write the Phase 1 gene table and return its path.

    Columns: protein_id, ec_numbers, kegg_ko, kegg_reaction, preferred_name,
    cog_category, description, pfams, cazy, transporter_tc, human_ortholog,
    human_identity, human_evalue.

    ``human_ortholog`` is True when the best human hit clears BOTH cutoffs.
    The defaults are deliberately permissive: a target flagged here is only
    *excluded* after inspection, never silently dropped.
    """
    protein_fasta = Path(protein_fasta)
    ids = read_protein_ids(protein_fasta)
    emap = read_emapper(emapper_annotations) if emapper_annotations else {}
    human = parse_diamond_best_hits(human_hits) if human_hits else {}

    out_tsv = Path(out_tsv)
    out_tsv.parent.mkdir(parents=True, exist_ok=True)
    with open(out_tsv, "w", newline="", encoding="utf-8") as fh:
        writer = csv.writer(fh, delimiter="\t")
        writer.writerow([
            "protein_id", "ec_numbers", "kegg_ko", "kegg_reaction",
            "preferred_name", "cog_category", "description", "pfams", "cazy",
            "transporter_tc", "human_ortholog", "human_identity",
            "human_evalue",
        ])
        for pid in ids:
            row = emap.get(pid, {})
            hit = human.get(pid)
            is_human = bool(
                hit
                and hit["identity"] >= human_identity_cutoff
                and hit["evalue"] <= human_evalue_cutoff
            )
            writer.writerow([
                pid,
                ";".join(split_multi(row.get("EC"))),
                ";".join(split_multi(row.get("KEGG_ko"))),
                ";".join(split_multi(row.get("KEGG_Reaction"))),
                row.get("Preferred_name") or "",
                row.get("COG_category") or "",
                (row.get("Description") or "").replace("\t", " "),
                row.get("PFAMs") or "",
                row.get("CAZy") or "",
                row.get("KEGG_TC") or "",
                "TRUE" if is_human else "FALSE",
                f"{hit['identity']:.1f}" if hit else "",
                f"{hit['evalue']:.3g}" if hit else "",
            ])
    return out_tsv


def parse_diamond_best_hits(path: str | Path) -> dict[str, dict]:
    """Best hit per query from DIAMOND/BLAST tabular output (outfmt 6).

    Expected column order: qseqid sseqid pident length mismatch gapopen
    qstart qend sstart send evalue bitscore
    """
    best: dict[str, dict] = {}
    with _open_text(Path(path)) as fh:
        for line in fh:
            if line.startswith("#") or not line.strip():
                continue
            f = line.rstrip("\n").split("\t")
            if len(f) < 12:
                continue
            q, s, pident, evalue, bits = f[0], f[1], float(f[2]), float(f[10]), float(f[11])
            cur = best.get(q)
            if cur is None or bits > cur["bitscore"]:
                best[q] = {"subject": s, "identity": pident,
                           "evalue": evalue, "bitscore": bits}
    return best


def annotation_summary(gene_table: str | Path) -> dict:
    """Coverage statistics for the gene table — report these in the paper."""
    n = n_ec = n_ko = n_human = 0
    with open(gene_table, "r", encoding="utf-8") as fh:
        reader = csv.DictReader(fh, delimiter="\t")
        for row in reader:
            n += 1
            if row["ec_numbers"]:
                n_ec += 1
            if row["kegg_ko"]:
                n_ko += 1
            if row["human_ortholog"] == "TRUE":
                n_human += 1
    return {
        "proteins": n,
        "with_ec": n_ec,
        "with_ko": n_ko,
        "human_ortholog": n_human,
        "ec_fraction": round(n_ec / n, 4) if n else None,
    }
