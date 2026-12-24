import sys, json, csv, cobra, warnings, math
warnings.filterwarnings("ignore")
from cobra.flux_analysis import single_gene_deletion
model_path=sys.argv[1]; label=sys.argv[2]
inv={l.strip().upper() for l in open("/home/claude/refs/inviable_orfs.txt") if l.strip()}
ver={l.strip().upper() for l in open("/home/claude/refs/verified_orfs.txt") if l.strip()}
y={}
for r in csv.DictReader(open("/mnt/user-data/outputs/mmyc-gem/data/annotation/gene_table.tsv"),delimiter="\t"):
    o=(r.get("yeast_ortholog") or "").strip().upper()
    if o: y[r["protein_id"]]=o
med=json.load(open("/mnt/user-data/outputs/mmyc-gem/model/medium_rich_ypd.json"))
m=cobra.io.read_sbml_model(model_path)
for r in m.reactions:
    if r.boundary: r.lower_bound=0.0
applied=0
for rid,up in med.items():
    try: m.reactions.get_by_id(rid).lower_bound=-abs(up); applied+=1
    except KeyError: pass
wt=m.optimize().objective_value
res=single_gene_deletion(m)
pred={}
for _,row in res.iterrows():
    g=next(iter(row["ids"])); gr=row["growth"]
    pred[g]= (gr is None or gr!=gr or gr<0.01*wt)
TP=FP=FN=TN=0
for g,p in pred.items():
    o=y.get(g)
    if not o or o not in (inv|ver): continue
    actual = o in inv
    if p and actual: TP+=1
    elif p and not actual: FP+=1
    elif not p and actual: FN+=1
    else: TN+=1
n=TP+FP+FN+TN
prec=TP/(TP+FP) if TP+FP else 0.0
rec=TP/(TP+FN) if TP+FN else 0.0
base=(TP+FN)/n if n else 0.0
def logfact(k): return math.lgamma(k+1)
def hyper(a,b,c,d):
    N=a+b+c+d
    return math.exp(logfact(a+b)+logfact(c+d)+logfact(a+c)+logfact(b+d)-logfact(N)-logfact(a)-logfact(b)-logfact(c)-logfact(d))
p_val=0.0
for i in range(0, min(TP+FP, TP+FN)+1):
    a=i; b=TP+FP-i; c=TP+FN-i; d=n-a-b-c
    if b<0 or c<0 or d<0: continue
    pr=hyper(a,b,c,d)
    if pr <= hyper(TP,FP,FN,TN)*(1+1e-9): p_val+=pr
print(f"{label}: medium exchanges applied {applied}/{len(med)}, growth {wt:.4f}, genes {len(m.genes)}")
print(f"   n={n} TP={TP} FP={FP} FN={FN} TN={TN}")
print(f"   accuracy {(TP+TN)/n:.3f}  precision {prec:.3f}  recall {rec:.3f}  base rate {base:.3f}  enrichment {prec/base if base else 0:.2f}x  Fisher p={p_val:.3g}")
json.dump({"label":label,"n":n,"TP":TP,"FP":FP,"FN":FN,"TN":TN,"precision":prec,"recall":rec,
           "base_rate":base,"enrichment":prec/base if base else 0,"fisher_p":p_val},
          open(f"bench_{label}.json","w"), indent=1)
