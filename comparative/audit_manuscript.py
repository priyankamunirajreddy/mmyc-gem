import json, warnings, re
warnings.filterwarnings("ignore")
U = "/mnt/user-data/uploads/Documents/mmyc-gem"
J = lambda p: json.load(open(f"{U}/{p}"))

rows = []
def chk(claim, manuscript, actual, source, tol=None):
    if tol is not None and isinstance(manuscript, (int, float)) and isinstance(actual, (int, float)):
        ok = abs(manuscript - actual) <= tol
    else:
        ok = str(manuscript) == str(actual)
    rows.append((("OK " if ok else "!! "), claim, manuscript, actual, source))

ce, po, ag = J("comparative/bench_par_curated.json"), J("comparative/bench_pombe_iMM1140.json"), J("comparative/bench_cross_organism_agreement.json")
fn, cy, fx = J("comparative/target_funnel_iMM1140.json"), J("cyp51/cyp51_pocket_comparison.json"), J("comparative/flex_docking_icl.json")
fr, me, sb = J("comparative/frog_report_iMM1140.json"), J("comparative/melanin_extension.json"), J("results/full_icl_size_bias_test.json")
an = J("comparative/annotation_report.json")
fs = json.load(open("/home/claude/four_species_summary.json"))["per_species"]

# --- benchmarks
chk("cerevisiae n", 473, ce["n"], "bench_par_curated.json")
chk("cerevisiae precision", 0.558, round(ce["precision"], 3), "bench_par_curated.json", 1e-3)
chk("cerevisiae recall", 0.222, round(ce["recall"], 3), "bench_par_curated.json", 1e-3)
chk("cerevisiae base rate", 0.228, round(ce["base_rate"], 3), "bench_par_curated.json", 1e-3)
chk("cerevisiae enrichment", 2.44, round(ce["enrichment"], 2), "bench_par_curated.json", 5e-3)
chk("cerevisiae accuracy 0.782", 0.782, round((ce["TP"]+ce["TN"])/ce["n"], 3), "computed from TP+TN/n", 1e-3)
chk("cerevisiae Fisher p", "8.02e-07", "%.2e" % ce["fisher_p"], "bench_par_curated.json")
chk("pombe n", 734, po["n"], "bench_pombe_iMM1140.json")
chk("pombe precision", 0.638, po["precision"], "bench_pombe_iMM1140.json", 1e-3)
chk("pombe enrichment", 2.32, po["enrichment"], "bench_pombe_iMM1140.json", 5e-3)
chk("pombe accuracy", 0.743, po["accuracy"], "bench_pombe_iMM1140.json", 1e-3)
chk("pombe Fisher p", "7.83e-08", "%.2e" % po["fisher_p"], "bench_pombe_iMM1140.json")
chk("two references agree", "333/432 = 77.1%", f"{ag['agreement']}/{ag['n_testable_both']} = {ag['agreement_pct']}%", "bench_cross_organism_agreement.json")

# --- funnel
chk("essential genes", 106, fn["essential"], "target_funnel_iMM1140.json")
chk("candidates", 71, fn["candidates"], "target_funnel_iMM1140.json")
chk("removed as human", 35, fn["human_removed"], "target_funnel_iMM1140.json")
chk("grain hits", 3, fn["grain_observed"], "target_funnel_iMM1140.json")
chk("grain expected", 2.37, fn["grain_expected"], "target_funnel_iMM1140.json", 5e-3)
chk("grain p", 0.426, fn["p"], "target_funnel_iMM1140.json", 1e-3)
chk("38 of 1140 genes in grain set", 2.37, round(71*38/1140, 2),
    "internal check: 71 x 38/1140 must equal expected", 5e-3)

# --- four species
for r, nm, ess in zip(fs, ["mm55", "fahalii", "pseudomyc", "scedo"], [106, 125, 125, 121]):
    chk(f"{nm} essential", ess, r["essential"], "model + essential_*.json")

# --- CYP51
chk("CYP51 overall identity", 37.6, cy["overall_identity_pct"], "cyp51_pocket_comparison.json", 5e-2)
chk("CYP51 pocket identity", 44.4, cy["pocket_identity_pct"], "cyp51_pocket_comparison.json", 5e-2)
chk("CYP51 + conservative", 77.8, cy["pocket_plus_conservative_pct"], "cyp51_pocket_comparison.json", 5e-2)
chk("CYP51 pocket residues", 18, cy["pocket_n"], "cyp51_pocket_comparison.json")
chk("CYP51 pocket arithmetic", 44.4, round(100*cy["pocket_identical"]/cy["pocket_n"], 1), "8/18", 5e-2)

# --- flexible docking
chk("flex compounds completed", 25, fx["n"], "flex_docking_icl.json")
chk("flex compounds selected", 26, fx["n_selected"], "flex_docking_icl.json")
chk("flex mean change", 0.053, fx["mean_change"], "flex_docking_icl.json", 1e-3)
chk("flex median change", -0.002, fx["median_change"], "flex_docking_icl.json", 1e-3)
chk("flex improved/worsened", "13/12", f"{fx['improved']}/{fx['worsened']}", "flex_docking_icl.json")
chk("flex Spearman", 0.465, fx["spearman_rigid_vs_flex"], "flex_docking_icl.json", 1e-3)
chk("flex best compound", "MAFENIDE -8.311", f"{fx['best_compound']} {fx['best_flexible_score']}", "flex_docking_icl.json")
chk("flex score spread", 2.72, fx["score_spread_kcal"], "flex_docking_icl.json", 5e-3)
chk("flex torsions", 12, fx["flexible_residues"]["torsions"], "flex_docking_icl.json")

# --- screen counts
tsv = [l.split("\t")[0] for l in open(f"{U}/results/full_icl.tsv") if l.strip()]
rk = J("results/full_icl_ranked.json")
chk("compounds docked", 1489, len(tsv), "full_icl.tsv rows")
chk("compounds in ranking", 1471, len(rk), "full_icl_ranked.json")
chk("prepared = 2352 - 856 - 1", 1495, 2352-856-1, "arithmetic from manuscript")
chk("size-bias enrichment", 2.83, sb["enrichment"], "full_icl_size_bias_test.json", 5e-3)
chk("size-bias in top 50", 23, sb["small_in_top"], "full_icl_size_bias_test.json")
chk("size-bias expected", 8.12, sb["expected"], "full_icl_size_bias_test.json", 5e-3)
chk("size-bias N", 1471, sb["N"], "full_icl_size_bias_test.json")
by_res = sorted(rk, key=lambda r: r["residual"])
cit = next(i for i, r in enumerate(by_res) if r["name"].upper() == "CITRIC ACID")
chk("citrate size-corrected rank", 15, cit+1, "full_icl_ranked.json residual order")

# --- FROG / melanin / annotation
chk("FROG objective", 0.1884, round(fr["objective"]["value"], 4), "frog_report_iMM1140.json", 1e-4)
chk("FROG gene deletions", 1140, fr["gene_deletion"]["n"], "frog_report_iMM1140.json")
chk("FROG lethal genes", 106, fr["gene_deletion"]["n_lethal"], "frog_report_iMM1140.json")
chk("FROG blocked reactions", 719, fr["fva"]["n_blocked_any_condition"], "frog_report_iMM1140.json")
chk("melanin growth unchanged", 0.1884, me["growth_after"], "melanin_extension.json", 1e-4)
chk("max melanin flux 0.877", 0.877, round(me["max_melanin_flux"], 3), "melanin_extension.json", 1e-3)
chk("genes annotated", 1140, an["genes_annotated"], "annotation_report.json")
chk("annotation report model_id", "iMM1140", an["model_id"], "annotation_report.json")

print(f"{'':3}{'claim':<40}{'manuscript':>18}{'file':>22}   source")
print("-"*125)
for st, c, m, a, s in rows:
    print(f"{st}{c:<40}{str(m):>18}{str(a):>22}   {s}")
bad = [r for r in rows if r[0].startswith("!!")]
print("-"*125)
print(f"checked {len(rows)}  |  agree {len(rows)-len(bad)}  |  MISMATCH {len(bad)}")
for r in bad:
    print("   MISMATCH:", r[1], "| manuscript", r[2], "| file", r[3], "|", r[4])
