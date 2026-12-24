import json, re, warnings, cobra
warnings.filterwarnings("ignore")
from gpr_map import remap
AN="/home/claude/refs/aniger/ncbi_dataset/data/GCF_000002855.3/protein.faa"
# one-way best hits, A. niger -> M. mycetomatis, thresholds only (no reciprocity)
import subprocess, os
if not os.path.exists("an_to_mmyc.tsv"):
    subprocess.run(["/home/claude/tools/diamond","blastp","-q",AN,"-d","/home/claude/refs/mmyc_db.dmnd",
      "-o","an_to_mmyc.tsv","--outfmt","6","qseqid","sseqid","pident","length","qcovhsp","evalue","bitscore",
      "--max-target-seqs","1","--evalue","1e-5","--threads","2","--quiet"],check=True)
best={}
for l in open("an_to_mmyc.tsv"):
    f=l.rstrip("\n").split("\t")
    q,s,pid,qc,bs=f[0],f[1],float(f[2]),float(f[4]),float(f[6])
    if pid<30.0 or qc<50.0: continue
    if q not in best or bs>best[q][1]: best[q]=(s,bs)
best={k:v[0] for k,v in best.items()}
print(f"one-way best hits passing 30% id / 50% cov: {len(best)}")
# A. niger gene id -> protein
gene_old={};child_parent={};prot_parent={}
for line in open("/home/claude/refs/aniger/ncbi_dataset/data/GCF_000002855.3/genomic.gff"):
    if line.startswith("#"): continue
    f=line.rstrip("\n").split("\t")
    if len(f)<9: continue
    a=f[8]
    def g(k):
        m2=re.search(k+r"=([^;]+)",a); return m2.group(1) if m2 else None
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
amap={ang:best[pr] for ang,pr in o2p.items() if pr in best}
print(f"template genes mapped: {len(amap)} (strict RBH gave 4589 pairs / 796 covered)")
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
print(f"reactions kept {len(m.reactions)}, removed {len(drop)}, growth {gr:.4f}")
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
    print(f"gap-filled: {len(kept)}")
orph=[g for g in list(m.genes) if len(g.reactions)==0]
for g in orph: m.genes.remove(g)
m.id="iMM_relaxed"
print(f"FINAL relaxed: {len(m.reactions)} reactions, {len(m.metabolites)} mets, {len(m.genes)} genes, growth {m.optimize().objective_value:.4f}")
cobra.io.write_sbml_model(m,"model_mmyc_relaxed.xml")
json.dump(amap, open("ortho_mmyc_relaxed.json","w"), indent=1)
