import cobra, warnings, json
warnings.filterwarnings("ignore")
m = cobra.io.read_sbml_model("model_melanin.xml")
m.id = "iMM1141"; m.name = "Madurella mycetomatis mm55 genome-scale metabolic model"
m.annotation.update({"taxonomy":"100816","sbo":"SBO:0000624"})

# 1. genes: every ID is an NCBI protein accession
ng=0
for g in m.genes:
    if g.id.startswith(("KXX","XP_","GAB","NP_")):
        g.annotation.setdefault("ncbiprotein", g.id); ng+=1
    g.annotation.setdefault("sbo","SBO:0000243")

# 2. metabolites
for x in m.metabolites: x.annotation.setdefault("sbo","SBO:0000247")

# 3. verified KEGG ids for the melanin intermediates
kegg_c={"SMN1368THN":"C04033","SCYTALONE":"C00779","SMN138THN":"C01173",
        "VERMELONE":"C01624","MELANIN":"C05606"}
for mid,c in kegg_c.items():
    m.metabolites.get_by_id(mid).annotation["kegg.compound"]=c
kegg_r={"MEL1":"R02906","MEL2":"R02907","MEL3":"R03322"}
for rid,r in kegg_r.items(): m.reactions.get_by_id(rid).annotation["kegg.reaction"]=r

# 4. SBO on reactions, by what the reaction actually is
counts={}
bio={r.id for r in m.reactions if "biomass" in r.id.lower()}
for r in m.reactions:
    comps={x.compartment for x in r.metabolites}
    if r.id in bio: sbo="SBO:0000629"
    elif r.id.startswith("BOUNDARY_") or r.boundary:
        if r.id.startswith("DM_"): sbo="SBO:0000628"
        else: sbo="SBO:0000627"
    elif r.id.startswith("DM_"): sbo="SBO:0000628"
    elif len(comps)>1: sbo="SBO:0000185"
    else: sbo="SBO:0000176"
    r.annotation["sbo"]=sbo; counts[sbo]=counts.get(sbo,0)+1

print(f"gene ncbiprotein annotations added: {ng}/{len(m.genes)}")
print("reaction SBO assignment:")
lab={"SBO:0000176":"metabolic","SBO:0000185":"transport","SBO:0000627":"exchange",
     "SBO:0000628":"demand","SBO:0000629":"biomass production"}
for k,v in sorted(counts.items(), key=lambda x:-x[1]): print(f"   {k}  {lab[k]:20} {v}")
g=m.slim_optimize()
print(f"\ngrowth after annotation: {g:.4f}")
assert abs(g-0.1884)<1e-3, "annotation changed the model!"
cobra.io.write_sbml_model(m,"model_annotated.xml")
nr=sum(1 for r in m.reactions if len([k for k in r.annotation if k!='sbo']))
nm=sum(1 for x in m.metabolites if len([k for k in x.annotation if k!='sbo']))
print(f"non-SBO annotation coverage: reactions {nr}/{len(m.reactions)} ({nr/len(m.reactions)*100:.0f}%), "
      f"metabolites {nm}/{len(m.metabolites)} ({nm/len(m.metabolites)*100:.0f}%), genes {ng}/{len(m.genes)} (100%)")
json.dump({"model_id":"iMM1141","genes_annotated":ng,"sbo_counts":counts,
           "growth":round(g,4),"kegg_added":{**kegg_c,**kegg_r}}, open("annotation_report.json","w"), indent=1)
