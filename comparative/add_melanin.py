import cobra, warnings, json
from cobra import Metabolite, Reaction
warnings.filterwarnings("ignore")
m = cobra.io.read_sbml_model("model_final.xml")
before = (len(m.reactions), len(m.genes), m.slim_optimize())

newmets = {
 "SCYTALONE": ("Scytalone", "C10H10O4"),
 "SMN138THN": ("1,3,8-Trihydroxynaphthalene", "C10H8O3"),
 "VERMELONE": ("Vermelone", "C10H10O3"),
 "DHN18":     ("1,8-Dihydroxynaphthalene", "C10H8O2"),
 "MELANIN":   ("DHN-melanin (monomer unit)", "C10H6O2"),
}
for mid,(nm,f) in newmets.items():
    met = Metabolite(mid, name=nm, formula=f, charge=0, compartment="c")
    m.add_metabolites([met])

G = m.metabolites.get_by_id
rxns = [
 ("MEL1","1,3,6,8-trihydroxynaphthalene reductase (arp2/4HNR)","1.1.1.252",
  {"SMN1368THN":-1,"NADPH":-1,"SCYTALONE":1,"NADP":1},
  "KXX75671.1 or KXX73930.1"),
 ("MEL2","Scytalone dehydratase (arp1)","4.2.1.94",
  {"SCYTALONE":-1,"SMN138THN":1,"H2O":1},
  "KXX74649.1"),
 ("MEL3","1,3,8-trihydroxynaphthalene reductase (arp2/3HNR)","1.1.1.252",
  {"SMN138THN":-1,"NADPH":-1,"VERMELONE":1,"NADP":1},
  "KXX75671.1 or KXX73930.1"),
 ("MEL4","Vermelone dehydratase (arp1)","4.2.1.94",
  {"VERMELONE":-1,"DHN18":1,"H2O":1},
  "KXX74649.1"),
 ("MEL5","DHN oxidative polymerisation to melanin (abr1/abr2 laccase)","1.10.3.2",
  {"DHN18":-1,"O2":-0.5,"MELANIN":1,"H2O":1},
  "KXX76282.1 or KXX77798.1"),
]
added=[]
for rid,nm,ec,st,gpr in rxns:
    r = Reaction(rid, name=nm, lower_bound=0.0, upper_bound=1000.0)
    m.add_reactions([r])
    r.add_metabolites({G(k):v for k,v in st.items()})
    r.gene_reaction_rule = gpr
    r.annotation["ec-code"] = ec
    added.append(r)
dm = Reaction("DM_MELANIN", name="Melanin demand", lower_bound=0.0, upper_bound=1000.0)
m.add_reactions([dm]); dm.add_metabolites({G("MELANIN"):-1})
added.append(dm)

print("mass balance of the new reactions:")
bad=0
for r in added:
    b=r.check_mass_balance()
    if r.id=="DM_MELANIN": print(f"  {r.id:12} (demand, unbalanced by design)"); continue
    print(f"  {r.id:12} {'BALANCED' if not b else 'UNBALANCED '+str(b)}")
    bad += bool(b)
after_growth = m.slim_optimize()
print(f"\ngrowth before {before[2]:.4f} -> after {after_growth:.4f}")
print(f"reactions {before[0]} -> {len(m.reactions)} | genes {before[1]} -> {len(m.genes)}")
if bad: raise SystemExit("ABORT: unbalanced reaction introduced")

# can it actually make melanin?
with m:
    m.objective = "DM_MELANIN"
    mx = m.slim_optimize()
print(f"max melanin flux (mmol/gDW/h): {mx:.4f}")
cobra.io.write_sbml_model(m, "model_melanin.xml")
json.dump({"added_reactions":[r.id for r in added],
           "new_genes":["KXX75671.1","KXX74649.1","KXX77798.1"],
           "growth_before":round(before[2],4),"growth_after":round(after_growth,4),
           "max_melanin_flux":round(mx,4),"all_balanced":bad==0},
          open("melanin_extension.json","w"), indent=1)
