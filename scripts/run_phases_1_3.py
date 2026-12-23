#!/usr/bin/env python3
"""Reproduce Phases 1-3 end to end.

Usage (from the repository root, with the conda environment active):

    python scripts/run_phases_1_3.py --step all

Prerequisites placed by `scripts/fetch_data.sh`:
    data/raw/mmyc/protein.faa
    data/raw/refs/yeast-GEM.xml
    data/raw/refs/yeast_protein.faa
    data/raw/refs/yeast_genomic.gff
    data/raw/refs/human_protein.faa
    bin/diamond  (or diamond on PATH)

Every step writes its output and prints the numbers quoted in
docs/phase1-3-report.md, so a rerun either reproduces them or shows what moved.
"""

from __future__ import annotations

import argparse
import csv
import json
import os
import shutil
import subprocess
import sys
import warnings
from pathlib import Path

warnings.filterwarnings("ignore")

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw"
ANN = ROOT / "data" / "annotation"
MODEL = ROOT / "model"
RESULTS = ROOT / "results"
WORK = ROOT / "work"

MMYC_PROT = RAW / "mmyc" / "protein.faa"
YEAST_PROT = RAW / "refs" / "yeast_protein.faa"
YEAST_GFF = RAW / "refs" / "yeast_genomic.gff"
HUMAN_PROT = RAW / "refs" / "human_protein.faa"
YEAST8 = RAW / "refs" / "yeast-GEM.xml"

COVERAGE_MIN = 50.0          # % query and subject coverage for a confident ortholog
HUMAN_IDENTITY = 40.0        # % identity for the human-orthologue flag
HUMAN_EVALUE = 1e-10
GAPFILL_GROWTH_FRACTION = 0.10   # of the template's wild-type growth
ESSENTIAL_FRACTION = 0.01        # of wild-type growth


def diamond_bin() -> str:
    local = ROOT / "bin" / "diamond"
    if local.exists():
        return str(local)
    found = shutil.which("diamond")
    if not found:
        sys.exit("diamond not found: put it in bin/diamond or on PATH")
    return found


def run(cmd: list[str]) -> None:
    print("  $", " ".join(cmd[:6]), "...", flush=True)
    subprocess.run(cmd, check=True)


# ----------------------------------------------------------------- Phase 1

def step_orthology() -> None:
    WORK.mkdir(exist_ok=True)
    dmnd = diamond_bin()
    fields = ("qseqid sseqid pident length mismatch gapopen qstart qend sstart "
              "send evalue bitscore qcovhsp scovhsp").split()
    for name, db_in, db_out in [("yeast", YEAST_PROT, WORK / "yeast_db"),
                                ("mmyc", MMYC_PROT, WORK / "mmyc_db"),
                                ("human", HUMAN_PROT, WORK / "human_db")]:
        run([dmnd, "makedb", "--quiet", "--in", str(db_in), "-d", str(db_out)])
    for q, db, out in [(MMYC_PROT, WORK / "yeast_db", WORK / "m2y.tsv"),
                       (YEAST_PROT, WORK / "mmyc_db", WORK / "y2m.tsv"),
                       (MMYC_PROT, WORK / "human_db", WORK / "m2h.tsv")]:
        run([dmnd, "blastp", "--quiet", "-q", str(q), "-d", str(db), "-o", str(out),
             "--max-target-seqs", "1", "--evalue", "1e-5", "--threads", "2",
             "--outfmt", "6", *fields])


def _best(path: Path) -> dict:
    best: dict[str, dict] = {}
    for row in csv.reader(open(path), delimiter="\t"):
        q, s = row[0], row[1]
        rec = {"s": s, "pid": float(row[2]), "ev": float(row[10]),
               "bits": float(row[11]), "qcov": float(row[12]), "scov": float(row[13])}
        if q not in best or rec["bits"] > best[q]["bits"]:
            best[q] = rec
    return best


def _protein_to_locus(gff: Path) -> dict[str, str]:
    out = {}
    for line in open(gff):
        if line.startswith("#"):
            continue
        f = line.rstrip("\n").split("\t")
        if len(f) < 9 or f[2] != "CDS":
            continue
        attrs = dict(kv.split("=", 1) for kv in f[8].split(";") if "=" in kv)
        if attrs.get("protein_id") and attrs.get("locus_tag"):
            out[attrs["protein_id"]] = attrs["locus_tag"]
    return out


def step_gene_table() -> None:
    import cobra
    ANN.mkdir(parents=True, exist_ok=True)
    p2l = _protein_to_locus(YEAST_GFF)
    m2y, y2m_hits, human = _best(WORK / "m2y.tsv"), _best(WORK / "y2m.tsv"), _best(WORK / "m2h.tsv")
    rbh = {q: v for q, v in m2y.items() if y2m_hits.get(v["s"], {}).get("s") == q}
    confident = {}
    for mprot, v in rbh.items():
        locus = p2l.get(v["s"])
        if locus and v["qcov"] >= COVERAGE_MIN and v["scov"] >= COVERAGE_MIN:
            confident.setdefault(locus, mprot)
    json.dump(confident, open(WORK / "yeast_to_mmyc.json", "w"))
    print(f"  RBH={len(rbh)}  confident orthologs={len(confident)}")

    y8 = cobra.io.read_sbml_model(str(YEAST8))
    gene2rxn, gene2ec = {}, {}
    for r in y8.reactions:
        ecs = r.annotation.get("ec-code") if isinstance(r.annotation, dict) else None
        if isinstance(ecs, str):
            ecs = [ecs]
        for g in r.genes:
            mp = confident.get(g.id)
            if not mp:
                continue
            gene2rxn.setdefault(mp, set()).add(r.id)
            if ecs:
                gene2ec.setdefault(mp, set()).update(ecs)

    m2yeast = {v: k for k, v in confident.items()}
    ids = [l[1:].split()[0] for l in open(MMYC_PROT) if l.startswith(">")]
    n_ec = n_rxn = n_hum = 0
    with open(ANN / "gene_table.tsv", "w", newline="") as fh:
        w = csv.writer(fh, delimiter="\t")
        w.writerow(["protein_id", "yeast_ortholog", "ec_numbers", "yeast8_reactions",
                    "human_ortholog", "human_identity", "human_evalue", "human_qcov"])
        for pid in ids:
            ec = ";".join(sorted(gene2ec.get(pid, [])))
            rx = ";".join(sorted(gene2rxn.get(pid, [])))
            h = human.get(pid)
            is_h = bool(h and h["pid"] >= HUMAN_IDENTITY and h["ev"] <= HUMAN_EVALUE
                        and h["qcov"] >= COVERAGE_MIN)
            n_ec += bool(ec); n_rxn += bool(rx); n_hum += is_h
            w.writerow([pid, m2yeast.get(pid, ""), ec, rx, "TRUE" if is_h else "FALSE",
                        f"{h['pid']:.1f}" if h else "", f"{h['ev']:.3g}" if h else "",
                        f"{h['qcov']:.1f}" if h else ""])
    print(f"  proteins={len(ids)} with_EC={n_ec} mapped_to_Yeast8={n_rxn} human_ortholog={n_hum}")


# ----------------------------------------------------------------- Phase 2

def step_draft() -> None:
    import cobra
    from cobra.manipulation import remove_genes, rename_genes
    MODEL.mkdir(exist_ok=True)
    confident = json.load(open(WORK / "yeast_to_mmyc.json"))
    m = cobra.io.read_sbml_model(str(YEAST8))
    wt = m.optimize().objective_value
    absent = sorted({g.id for g in m.genes} - set(confident))
    remove_genes(m, absent, remove_reactions=True)
    rename_genes(m, {g: confident[g] for g in [x.id for x in m.genes] if g in confident})
    m.id = "Mmyc_draft_v0"
    m.name = "Madurella mycetomatis draft metabolic model (orthology from Yeast8)"
    cobra.io.write_sbml_model(m, str(MODEL / "model_draft_v0.xml"))
    s = m.optimize()
    print(f"  template growth={wt:.4f} | draft rxns={len(m.reactions)} genes={len(m.genes)} "
          f"growth={s.objective_value or 0:.4f} status={s.status}")


# ----------------------------------------------------------------- Phase 3

def step_gapfill() -> None:
    import cobra
    draft = cobra.io.read_sbml_model(str(MODEL / "model_draft_v0.xml"))
    full = cobra.io.read_sbml_model(str(YEAST8))
    keep = {r.id for r in draft.reactions}
    candidates = [r.id for r in full.reactions if r.id not in keep]
    m = full.copy()
    threshold = GAPFILL_GROWTH_FRACTION * m.optimize().objective_value
    kept, removed = [], []
    for rid in candidates:
        r = m.reactions.get_by_id(rid)
        lb, ub = r.lower_bound, r.upper_bound
        r.lower_bound = r.upper_bound = 0.0
        s = m.optimize()
        g = s.objective_value if s.status == "optimal" else 0.0
        if g is not None and g >= threshold:
            removed.append(rid)
        else:
            r.lower_bound, r.upper_bound = lb, ub
            kept.append(rid)
    for rid in removed:
        m.remove_reactions([m.reactions.get_by_id(rid)])
    RESULTS.mkdir(exist_ok=True)
    json.dump(kept, open(RESULTS / "gapfill_reactions.json", "w"), indent=1)
    print(f"  candidates={len(candidates)} gapfill_set={len(kept)} "
          f"growth={m.optimize().objective_value:.4f}")
    cobra.io.write_sbml_model(m, str(MODEL / "model_v1_gapfilled.xml"))


def step_finalise() -> None:
    import cobra
    from cobra.manipulation import remove_genes, rename_genes
    confident = json.load(open(WORK / "yeast_to_mmyc.json"))
    gap = set(json.load(open(RESULTS / "gapfill_reactions.json")))
    m = cobra.io.read_sbml_model(str(MODEL / "model_v1_gapfilled.xml"))
    for rid in gap:
        if rid in m.reactions:
            r = m.reactions.get_by_id(rid)
            r.gene_reaction_rule = ""
            r.notes["evidence"] = ("gap-filled from Yeast8; no ortholog detected "
                                   "in M. mycetomatis")
    orphan = [g.id for g in m.genes if len(g.reactions) == 0]
    if orphan:
        remove_genes(m, orphan, remove_reactions=False)
    rename_genes(m, {g: confident[g] for g in [x.id for x in m.genes] if g in confident})
    leftover = [g.id for g in m.genes if g.id.startswith(("Y", "Q0")) and len(g.id) <= 8]
    if leftover:
        remove_genes(m, leftover, remove_reactions=False)
    m.id = "Mmyc_v1"
    m.name = ("Madurella mycetomatis metabolic model v1 "
              "(orthology from Yeast8 + minimal gap-fill)")
    cobra.io.write_sbml_model(m, str(MODEL / "model_v1.xml"))

    unbalanced = [r.id for r in m.reactions
                  if not r.boundary and len(r.metabolites) > 1
                  and not any(x.formula in (None, "") for x in r.metabolites)
                  and r.check_mass_balance()]
    missing = sum(1 for r in m.reactions if not r.boundary and len(r.metabolites) > 1
                  and any(x.formula in (None, "") for x in r.metabolites))
    fba = m.optimize().objective_value
    obj = [r.id for r in m.reactions if r.objective_coefficient][0]
    loopless = cobra.flux_analysis.loopless_solution(m).fluxes[obj]
    summary = {"reactions": len(m.reactions), "metabolites": len(m.metabolites),
               "genes": len(m.genes), "growth": float(fba), "gapfilled": len(gap),
               "unbalanced": len(unbalanced), "missing_formula": missing,
               "fba": float(fba), "loopless": float(loopless)}
    json.dump(summary, open(RESULTS / "model_v1_summary.json", "w"), indent=1)
    print("  " + json.dumps(summary))


def step_media_essentiality() -> None:
    import cobra
    from cobra.flux_analysis import single_gene_deletion
    m = cobra.io.read_sbml_model(str(MODEL / "model_v1.xml"))
    base = {r.id: float(-r.lower_bound) for r in m.reactions
            if r.boundary and r.lower_bound < 0}
    grain = dict(base)
    grain.update({"r_1714": 0.5, "r_1654": 1.0, "r_1861": 0.1, "r_1992": 10.0})
    media = {"minimal_glucose_inherited_from_yeast8": base, "grain_limited": grain}
    json.dump(media, open(MODEL / "media.json", "w"), indent=1)

    results = {}
    for name, med in media.items():
        # IMPORTANT: reload from file for every medium. cobrapy context managers
        # do not fully restore state after a deletion scan, which silently
        # produced a zero-growth result during development.
        mm = cobra.io.read_sbml_model(str(MODEL / "model_v1.xml"))
        for r in mm.reactions:
            if r.boundary:
                r.lower_bound = 0.0
        for rid, up in med.items():
            mm.reactions.get_by_id(rid).lower_bound = -abs(up)
        wt = mm.optimize().objective_value
        table = single_gene_deletion(mm)
        calls = {}
        for ids, row in table.iterrows():
            g = next(iter(ids)) if isinstance(ids, frozenset) else ids
            gr = row["growth"]
            gr = float(gr) if gr == gr and gr is not None else 0.0
            calls[str(g)] = (gr, gr < ESSENTIAL_FRACTION * wt)
        results[name] = (wt, calls)
        print(f"  {name}: wt={wt:.5f} essential="
              f"{sum(1 for v in calls.values() if v[1])}/{len(calls)}")

    mn = results["minimal_glucose_inherited_from_yeast8"][1]
    gr = results["grain_limited"][1]
    with open(RESULTS / "essentiality.tsv", "w", newline="") as fh:
        w = csv.writer(fh, delimiter="\t")
        w.writerow(["gene", "growth_minimal", "essential_minimal",
                    "growth_grain", "essential_grain"])
        for g in sorted(mn):
            w.writerow([g, f"{mn[g][0]:.6g}", mn[g][1], f"{gr[g][0]:.6g}", gr[g][1]])
    core = sorted(g for g in mn if mn[g][1] and gr[g][1])
    json.dump(core, open(RESULTS / "essential_core.json", "w"), indent=1)
    print(f"  essential in both media: {len(core)}")


STEPS = {
    "orthology": step_orthology,
    "gene_table": step_gene_table,
    "draft": step_draft,
    "gapfill": step_gapfill,
    "finalise": step_finalise,
    "media": step_media_essentiality,
}


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--step", default="all", choices=["all", *STEPS])
    args = ap.parse_args()
    steps = STEPS.items() if args.step == "all" else [(args.step, STEPS[args.step])]
    for name, fn in steps:
        print(f"[{name}]", flush=True)
        fn()


if __name__ == "__main__":
    main()
