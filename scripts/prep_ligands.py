import json, sys, os
from rdkit import Chem
from rdkit.Chem import AllChem
from rdkit import RDLogger
RDLogger.DisableLog('rdApp.*')
from meeko import MoleculePreparation

lib = json.load(open(sys.argv[1]))
outdir = sys.argv[2]
shard, nshard = int(sys.argv[3]), int(sys.argv[4])
os.makedirs(outdir, exist_ok=True)
prep = MoleculePreparation()
ok = fail = 0
for i, (cid, rec) in enumerate(sorted(lib.items())):
    if i % nshard != shard: continue
    out = os.path.join(outdir, cid + ".pdbqt")
    if os.path.exists(out): ok += 1; continue
    try:
        m = Chem.MolFromSmiles(rec["smiles"])
        if m is None: fail += 1; continue
        m = Chem.AddHs(m)
        if AllChem.EmbedMolecule(m, randomSeed=0xf00d, maxAttempts=20) != 0:
            fail += 1; continue
        AllChem.MMFFOptimizeMolecule(m, maxIters=400)
        setups = prep.prepare(m)
        txt = setups[0].write_pdbqt_string() if hasattr(setups[0], "write_pdbqt_string") else None
        if txt is None:
            from meeko import PDBQTWriterLegacy
            txt, isok, err = PDBQTWriterLegacy.write_string(setups[0])
            if not isok: fail += 1; continue
        open(out, "w").write(txt)
        ok += 1
    except Exception:
        fail += 1
print(f"shard {shard}: ok={ok} fail={fail}")
