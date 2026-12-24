#!/usr/bin/env python3
"""
Full-library virtual screen, runnable on a laptop.

Screens the complete approved-drug library against one or more targets,
resuming where it left off if interrupted.

SETUP (once):
    pip install rdkit meeko
    Download AutoDock Vina for Windows from
      https://github.com/ccsb-scripps/AutoDock-Vina/releases
    and put vina.exe somewhere on PATH (or pass --vina C:\\path\\to\\vina.exe)

RUN:
    python scripts/full_screen.py --target icl
    python scripts/full_screen.py --target metE

Stop it any time with Ctrl+C; re-run the same command and it continues.
Results go to results/full_<target>.tsv as it goes, so partial runs are usable.
"""
import argparse, json, os, subprocess, sys, time, shutil
from concurrent.futures import ThreadPoolExecutor

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

TARGETS = {
    "icl":  {"receptor": "structures/icl_A0A175VZY6.pdbqt",
             "pdb": "structures/AF-A0A175VZY6-F1-v6.pdb",
             "box_key": "icl_A0A175VZY6"},
    "metE": {"receptor": "structures/metE_A0A175VRB1.pdbqt",
             "pdb": "structures/AF-A0A175VRB1-F1-v6.pdb",
             "box_key": "metE_A0A175VRB1"},
}

def prepare_ligands(lib_path, outdir, workers):
    from rdkit import Chem, RDLogger
    from rdkit.Chem import AllChem
    RDLogger.DisableLog("rdApp.*")
    from meeko import MoleculePreparation
    try:
        from meeko import PDBQTWriterLegacy
    except ImportError:
        PDBQTWriterLegacy = None
    lib = json.load(open(lib_path))
    os.makedirs(outdir, exist_ok=True)
    todo = [(c, r) for c, r in sorted(lib.items())
            if not os.path.exists(os.path.join(outdir, c + ".pdbqt"))]
    if not todo:
        print(f"ligands: all {len(lib)} already prepared")
        return len(lib)
    print(f"ligands: preparing {len(todo)} of {len(lib)} (this is the slow part, ~1-2 s each)")
    prep = MoleculePreparation()
    ok = fail = 0
    for i, (cid, rec) in enumerate(todo, 1):
        try:
            m = Chem.MolFromSmiles(rec["smiles"])
            if m is None:
                fail += 1; continue
            m = Chem.AddHs(m)
            if AllChem.EmbedMolecule(m, randomSeed=0xf00d, maxAttempts=20) != 0:
                fail += 1; continue
            AllChem.MMFFOptimizeMolecule(m, maxIters=400)
            setups = prep.prepare(m)
            s = setups[0]
            if hasattr(s, "write_pdbqt_string"):
                txt = s.write_pdbqt_string()
            elif PDBQTWriterLegacy is not None:
                txt, good, _ = PDBQTWriterLegacy.write_string(s)
                if not good:
                    fail += 1; continue
            else:
                fail += 1; continue
            open(os.path.join(outdir, cid + ".pdbqt"), "w").write(txt)
            ok += 1
        except Exception:
            fail += 1
        if i % 100 == 0:
            print(f"   {i}/{len(todo)}  prepared={ok} failed={fail}", flush=True)
    print(f"ligands ready: {ok} new, {fail} failed to embed")
    return ok

def dock_one(args):
    vina, receptor, box, lig, ex, out_path, lock = args
    cid = os.path.splitext(os.path.basename(lig))[0]
    cmd = [vina, "--receptor", receptor, "--ligand", lig,
           "--center_x", str(box["center"][0]), "--center_y", str(box["center"][1]),
           "--center_z", str(box["center"][2]),
           "--size_x", str(box["size"][0]), "--size_y", str(box["size"][1]),
           "--size_z", str(box["size"][2]),
           "--exhaustiveness", str(ex), "--cpu", "1", "--num_modes", "1",
           "--seed", "42", "--out", os.devnull]
    try:
        r = subprocess.run(cmd, capture_output=True, text=True, timeout=900)
    except Exception:
        return None
    score = None
    for line in r.stdout.splitlines():
        p = line.split()
        if len(p) >= 2 and p[0] == "1":
            try: score = float(p[1])
            except ValueError: pass
            break
    if score is None:
        return None
    with lock:
        with open(out_path, "a") as f:
            f.write(f"{cid}\t{score}\n")
    return cid

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--target", required=True, choices=sorted(TARGETS))
    ap.add_argument("--library", default="data/screening_library.json")
    ap.add_argument("--exhaustiveness", type=int, default=4)
    ap.add_argument("--workers", type=int, default=0, help="0 = all CPU cores")
    ap.add_argument("--vina", default="vina")
    ap.add_argument("--ligdir", default="lig_full")
    args = ap.parse_args()

    os.chdir(ROOT)
    vina = shutil.which(args.vina) or args.vina
    if not (os.path.exists(vina) or shutil.which(args.vina)):
        sys.exit(f"AutoDock Vina not found as {args.vina!r}. Pass --vina with the full path.")

    t = TARGETS[args.target]
    if not os.path.exists(t["receptor"]):
        sys.exit(f"Missing receptor {t['receptor']}. It is in the repository under structures/.")
    boxes = json.load(open("model/docking_boxes.json"))
    box = boxes[t["box_key"]]

    prepare_ligands(args.library, args.ligdir, args.workers)

    out_path = os.path.join("results", f"full_{args.target}.tsv")
    os.makedirs("results", exist_ok=True)
    done = set()
    if os.path.exists(out_path):
        done = {l.split("\t")[0] for l in open(out_path) if l.strip()}
    ligs = [os.path.join(args.ligdir, f) for f in sorted(os.listdir(args.ligdir))
            if f.endswith(".pdbqt") and f[:-6] not in done]
    workers = args.workers or (os.cpu_count() or 2)
    print(f"\ndocking {len(ligs)} ligands against {args.target} "
          f"(exhaustiveness {args.exhaustiveness}, {workers} workers, {len(done)} already done)")
    print(f"writing to {out_path} as it goes — safe to stop and resume\n")

    import threading
    lock = threading.Lock()
    t0 = time.time()
    payload = [(vina, t["receptor"], box, l, args.exhaustiveness, out_path, lock) for l in ligs]
    n = 0
    with ThreadPoolExecutor(max_workers=workers) as ex:
        for res in ex.map(dock_one, payload):
            n += 1
            if n % 25 == 0:
                el = time.time() - t0
                rate = el / n
                print(f"   {n}/{len(ligs)}  {el/60:.1f} min elapsed, "
                      f"{rate:.1f} s/ligand, ~{rate*(len(ligs)-n)/60:.0f} min left", flush=True)
    print(f"\ndone: {n} docked in {(time.time()-t0)/60:.1f} min -> {out_path}")

if __name__ == "__main__":
    main()
