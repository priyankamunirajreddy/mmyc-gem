import sys, json, re, warnings, cobra
warnings.filterwarnings("ignore")
from gpr_map import remap
tag=sys.argv[1]
def best(path, ident=30.0, qcov=50.0):
    out={}
    for l in open(path):
        f=l.rstrip("\n").split("\t")
        q,s,pid,qc,bs=f[0],f[1],float(f[2]),float(f[4]),float(f[6])
        if pid<ident or qc<qcov: continue
        if q not in out or bs>out[q][1]: out[q]=(s,bs)
    return {k:v[0] for k,v in out.items()}
a2s=best(f"an_to_{tag}.tsv"); s2a=best(f"{tag}_to_an.tsv")
rbh={a:s for a,s in a2s.items() if s2a.get(s)==a}
gene_old={};child_parent={};prot_parent={}
for line in open("/home/claude/refs/aniger/ncbi_dataset/data/GCF_000002855.3/genomic.gff"):
    if line.startswith("#"): continue
    f=line.rstrip("\n").split("\t")
    if len(f)<9: continue
    a=f[8]
    def g(k):
        mm=re.search(k+r"=([^;]+)",a); return mm.group(1) if mm else None
    ID,P=g("ID"),g("Parent")
    if f[2]=="gene":
        old=g("old_locus_tag") or g("locus_tag")
        if ID and old: gene_old[ID]=old
    else:
        if ID and P: child_parent[ID]=P
        pid=g("protein_id")
        if pid and P: prot_parent[pid]=P
def root(x,d=0):
    while x in child_parent and d<8: x=child_parent[x]; d+=1
    return x
old2prot={}
for p,par in prot_parent.items():
    r=root(par)
    if r in gene_old:
        for t in gene_old[r].split(","): old2prot.setdefault(t.strip(), p)
amap={ang:rbh[pr] for ang,pr in old2prot.items() if pr in rbh}
print(f"{tag}: RBH {len(rbh)}, template genes mapped {len(amap)}")
m=cobra.io.read_sbml_model("/home/claude/refs/aniger_3.xml")
drop=[]
for r in list(m.reactions):
    g=r.gene_reaction_rule
    if not g or not re.search(r"An\d+g\d+", g): continue
    new=remap(g, amap)
    if not new: drop.append(r.id); continue
    r.gene_reaction_rule=new
cand=list(drop)
m.remove_reactions(drop, remove_orphans=True)
print(f"   kept {len(m.reactions)}, removed {len(drop)}")
gr=m.optimize().objective_value or 0.0
print(f"   growth before gap-fill: {gr:.4f}")
if gr < 1e-6:
    full=cobra.io.read_sbml_model("/home/claude/refs/aniger_3.xml")
    for r in list(full.reactions):
        g=r.gene_reaction_rule
        if g and re.search(r"An\d+g\d+", g):
            new=remap(g, amap)
            if new: r.gene_reaction_rule=new
            else: r.gene_reaction_rule=""
    thr=0.10*(full.optimize().objective_value or 0.0)
    removed=[]; keptgf=[]
    for rid in cand:
        try: rr=full.reactions.get_by_id(rid)
        except KeyError: continue
        lb,ub=rr.lower_bound,rr.upper_bound
        rr.lower_bound=rr.upper_bound=0.0
        if (full.optimize().objective_value or 0.0) >= thr: removed.append(rid)
        else: rr.lower_bound,rr.upper_bound=lb,ub; keptgf.append(rid)
    full.remove_reactions(removed, remove_orphans=True)
    m=full
    print(f"   gap-filled: {len(keptgf)} reactions restored (no GPR)")
    json.dump(keptgf, open(f"gapfill_{tag}.json","w"), indent=1)

# purge orphan template genes left behind by GPR rewriting
orphans=[g for g in list(m.genes) if len(g.reactions)==0]
for g in orphans: m.genes.remove(g)
print(f"   purged {len(orphans)} orphan template genes")
m.id=f"iMM_{tag}"
gr=m.optimize().objective_value or 0.0
print(f"   FINAL: {len(m.reactions)} reactions, {len(m.metabolites)} metabolites, {len(m.genes)} genes, growth {gr:.4f}")
cobra.io.write_sbml_model(m, f"model_{tag}.xml")
json.dump(amap, open(f"ortho_{tag}.json","w"), indent=1)
