import sys, json, re, warnings, cobra, subprocess, os
warnings.filterwarnings("ignore")
from gpr_map import remap
tag=sys.argv[1]; dbtag=sys.argv[2] if len(sys.argv)>2 else tag
AN="/home/claude/refs/aniger/ncbi_dataset/data/GCF_000002855.3/protein.faa"
multi_f=f"an_to_{tag}_multi.tsv"
if not os.path.exists(multi_f):
    db = f"{dbtag}_db" if os.path.exists(f"{dbtag}_db.dmnd") else f"/home/claude/refs/{dbtag}_db.dmnd"
    subprocess.run(["/home/claude/tools/diamond","blastp","-q",AN,"-d",db,"-o",multi_f,
      "--outfmt","6","qseqid","sseqid","pident","length","qcovhsp","evalue","bitscore",
      "--max-target-seqs","8","--evalue","1e-5","--threads","2","--quiet"],check=True)
from collections import defaultdict
hits=defaultdict(list)
for l in open(multi_f):
    f=l.rstrip("\n").split("\t")
    q,s,pid,qc,bs=f[0],f[1],float(f[2]),float(f[4]),float(f[6])
    if pid<30.0 or qc<50.0: continue
    hits[q].append((s,bs))
groups={}
for q,hs in hits.items():
    hs.sort(key=lambda x:-x[1]); top=hs[0][1]
    groups[q]=[h[0] for h in hs if h[1] >= 0.6*top]
# template gene id -> protein accession
gene_old={};child_parent={};prot_parent={}
for line in open("/home/claude/refs/aniger/ncbi_dataset/data/GCF_000002855.3/genomic.gff"):
    if line.startswith("#"): continue
    f=line.rstrip("\n").split("\t")
    if len(f)<9: continue
    a=f[8]
    def g(k):
        m=re.search(k+r"=([^;]+)",a); return m.group(1) if m else None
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
o2p={}
for p,par in prot_parent.items():
    r=root(par)
    if r in gene_old:
        for t in gene_old[r].split(","): o2p.setdefault(t.strip(), p)
# map template gene -> an OR group of species genes
amap={}
ndup=0
for ang,prot in o2p.items():
    gs=groups.get(prot)
    if not gs: continue
    if len(gs)==1: amap[ang]=gs[0]
    else:
        amap[ang]="("+" or ".join(sorted(gs))+")"; ndup+=1
print(f"{tag}: template genes mapped {len(amap)}, of which duplications {ndup}")
m=cobra.io.read_sbml_model("/home/claude/refs/aniger_3.xml")
drop=[]
for r in list(m.reactions):
    g=r.gene_reaction_rule
    if not g or not re.search(r"An\d+g\d+",g): continue
    new=remap(g, amap)
    if not new: drop.append(r.id); continue
    r.gene_reaction_rule=new
cand=list(drop); m.remove_reactions(drop, remove_orphans=True)
gr=m.optimize().objective_value or 0.0
print(f"   kept {len(m.reactions)}, removed {len(drop)}, growth {gr:.4f}")
if gr<1e-6:
    full=cobra.io.read_sbml_model("/home/claude/refs/aniger_3.xml")
    for r in list(full.reactions):
        g=r.gene_reaction_rule
        if g and re.search(r"An\d+g\d+",g):
            new=remap(g,amap); r.gene_reaction_rule=new if new else ""
    thr=0.10*(full.optimize().objective_value or 0.0)
    removed=[];kept=[]
    for rid in cand:
        try: rr=full.reactions.get_by_id(rid)
        except KeyError: continue
        lb,ub=rr.lower_bound,rr.upper_bound
        rr.lower_bound=rr.upper_bound=0.0
        if (full.optimize().objective_value or 0.0)>=thr: removed.append(rid)
        else: rr.lower_bound,rr.upper_bound=lb,ub; kept.append(rid)
    full.remove_reactions(removed, remove_orphans=True); m=full
    print(f"   gap-filled {len(kept)}")
orph=[g for g in list(m.genes) if len(g.reactions)==0]
for g in orph: m.genes.remove(g)
m.id=f"iMM_{tag}_par"
print(f"   FINAL {len(m.reactions)} reactions, {len(m.genes)} genes, growth {m.optimize().objective_value:.4f}")
cobra.io.write_sbml_model(m, f"model_{tag}_par.xml")
json.dump(amap, open(f"ortho_{tag}_par.json","w"), indent=1)
