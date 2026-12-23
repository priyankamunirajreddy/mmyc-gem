"""Essentiality, variability and target filtering — Phase 5.

Essentiality here means: deleting the gene drops the objective below a
fraction of the wild-type value. The threshold is explicit and recorded,
because "essential" is a modelling choice, not a fact.
"""

from __future__ import annotations

import csv
from pathlib import Path

import cobra
from cobra.flux_analysis import (
    single_gene_deletion,
    double_gene_deletion,
    flux_variability_analysis,
)

DEFAULT_THRESHOLD = 0.01  # objective below 1% of wild type counts as essential


def _iter_deletion_rows(results):
    """Yield (ids, growth) from a cobrapy deletion result.

    cobrapy has moved the knocked-out ids between the DataFrame index and an
    ``ids`` column across versions, so both layouts are handled here rather
    than pinning a version.
    """
    if "ids" in getattr(results, "columns", []):
        for _, row in results.iterrows():
            ids = row["ids"]
            ids = set(ids) if isinstance(ids, (frozenset, set, list, tuple)) else {ids}
            yield ids, row["growth"]
    else:
        for index, row in results.iterrows():
            ids = set(index) if isinstance(index, (frozenset, set, tuple)) else {index}
            yield ids, row["growth"]


def _as_float(growth) -> float:
    """NaN and None both mean 'no feasible solution', i.e. no growth."""
    try:
        value = float(growth)
    except (TypeError, ValueError):
        return 0.0
    return 0.0 if value != value else value


def wild_type_objective(model: cobra.Model) -> float:
    sol = model.optimize()
    if sol.objective_value is None:
        raise RuntimeError("Model has no feasible solution; curate before scanning.")
    return float(sol.objective_value)


def essential_genes(model: cobra.Model,
                    threshold: float = DEFAULT_THRESHOLD) -> set[str]:
    """Genes whose single deletion drops growth below ``threshold`` x wild type."""
    wt = wild_type_objective(model)
    if wt <= 0:
        raise RuntimeError("Wild-type growth is zero; the model cannot be scanned.")
    results = single_gene_deletion(model)
    out: set[str] = set()
    for ids, growth in _iter_deletion_rows(results):
        if _as_float(growth) < threshold * wt:
            out.update(ids)
    return out


def single_deletion_table(model: cobra.Model, out_tsv: str | Path,
                          threshold: float = DEFAULT_THRESHOLD) -> Path:
    """Write every gene with its deletion growth and essentiality call."""
    wt = wild_type_objective(model)
    results = single_gene_deletion(model)
    out_tsv = Path(out_tsv)
    out_tsv.parent.mkdir(parents=True, exist_ok=True)
    with open(out_tsv, "w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh, delimiter="\t")
        w.writerow(["gene", "growth", "growth_ratio", "essential", "threshold",
                    "wild_type_growth"])
        for ids, growth in _iter_deletion_rows(results):
            gene = next(iter(sorted(map(str, ids))))
            growth = _as_float(growth)
            ratio = growth / wt if wt else float("nan")
            w.writerow([gene, f"{growth:.6g}", f"{ratio:.6g}",
                        "TRUE" if ratio < threshold else "FALSE",
                        threshold, f"{wt:.6g}"])
    return out_tsv


def synthetic_lethal_pairs(model: cobra.Model, genes: list[str],
                           threshold: float = DEFAULT_THRESHOLD) -> list[dict]:
    """Double deletions among a restricted gene set (task 5.2).

    Restricted on purpose: an all-pairs scan over a fungal genome is not
    laptop work with an open-source solver. Pass the essential-adjacent set.
    """
    wt = wild_type_objective(model)
    res = double_gene_deletion(model, gene_list1=genes, gene_list2=genes)
    pairs = []
    for ids, growth in _iter_deletion_rows(res):
        members = sorted(map(str, ids))
        if len(members) != 2:
            continue
        growth = _as_float(growth)
        if growth < threshold * wt:
            pairs.append({"gene_a": members[0], "gene_b": members[1],
                          "growth": growth, "growth_ratio": growth / wt if wt else None})
    return pairs


def obligatory_flux_reactions(model: cobra.Model, fraction: float = 0.9,
                              tolerance: float = 1e-9) -> list[str]:
    """Reactions that must carry flux for near-optimal growth (task 5.3)."""
    fva = flux_variability_analysis(model, fraction_of_optimum=fraction)
    out = []
    for rxn_id, row in fva.iterrows():
        lo, hi = float(row["minimum"]), float(row["maximum"])
        if lo > tolerance or hi < -tolerance:
            out.append(rxn_id)
    return sorted(out)


def filter_targets(essential: set[str], gene_table_tsv: str | Path,
                   drop_human_orthologs: bool = True) -> list[dict]:
    """Join essential genes to the annotation table and apply the human filter.

    Genes with a close human orthologue are not deleted from the output; they
    are returned with ``excluded=True`` and a reason, so the shortlist and the
    reason for every exclusion are both visible.
    """
    rows: list[dict] = []
    with open(gene_table_tsv, "r", encoding="utf-8") as fh:
        for row in csv.DictReader(fh, delimiter="\t"):
            if row["protein_id"] not in essential:
                continue
            human = row.get("human_ortholog") == "TRUE"
            rows.append({
                "protein_id": row["protein_id"],
                "preferred_name": row.get("preferred_name", ""),
                "ec_numbers": row.get("ec_numbers", ""),
                "description": row.get("description", ""),
                "human_ortholog": human,
                "human_identity": row.get("human_identity", ""),
                "excluded": bool(human and drop_human_orthologs),
                "exclusion_reason": ("close human orthologue"
                                     if human and drop_human_orthologs else ""),
            })
    rows.sort(key=lambda r: (r["excluded"], r["protein_id"]))
    return rows


def write_target_shortlist(rows: list[dict], out_tsv: str | Path) -> Path:
    out_tsv = Path(out_tsv)
    out_tsv.parent.mkdir(parents=True, exist_ok=True)
    fields = ["protein_id", "preferred_name", "ec_numbers", "description",
              "human_ortholog", "human_identity", "excluded", "exclusion_reason"]
    with open(out_tsv, "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=fields, delimiter="\t")
        w.writeheader()
        for r in rows:
            w.writerow(r)
    return out_tsv
