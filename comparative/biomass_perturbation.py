import json, warnings, random
warnings.filterwarnings("ignore")
import cobra

SEED = 20261227
MODEL = "/mnt/user-data/uploads/Documents/mmyc-gem/model/model_iMM1140.xml"
POOLS = ["CELLWALL", "DNA", "LIPIDS", "POOL", "Protein", "RNA"]
GAM   = ["ATP", "H2O"]

m0 = cobra.io.read_sbml_model(MODEL)
bio = m0.reactions.get_by_id("GROWTH")

def essential(model):
    base = model.slim_optimize()
    if base is None or base != base or base <= 1e-9:
        return None, base
    out = set()
    for g in model.genes:
        with model:
            g.knock_out()
            v = model.slim_optimize()
            if v is None or v != v or v < 0.01 * base:
                out.add(g.id)
    return out, base

base_ess, base_growth = essential(m0)
N = len(base_ess)
print("baseline: growth %.4f, %d essential of %d genes (%.1f%%)"
      % (base_growth, N, len(m0.genes), 100*N/len(m0.genes)))

orig = {met.id: coef for met, coef in bio.metabolites.items()}

def run(tag, targets, spread, n_draws):
    rng = random.Random(SEED)
    rows = []
    for i in range(n_draws):
        m = cobra.io.read_sbml_model(MODEL)
        r = m.reactions.get_by_id("GROWTH")
        factors = {}
        for met in list(r.metabolites):
            name = met.id.split("[")[0].split("_")[0]
            key = next((t for t in targets if met.id.startswith(t) or name == t), None)
            if key is None:
                continue
            f = rng.uniform(1 - spread, 1 + spread)
            factors[met.id] = round(f, 4)
            cur = r.metabolites[met]
            r.add_metabolites({met: cur * (f - 1)})
        ess, g = essential(m)
        if ess is None:
            rows.append({"draw": i+1, "viable": False, "growth": g, "factors": factors})
            print("  draw %2d  NOT VIABLE" % (i+1))
            continue
        kept = len(base_ess & ess)
        rows.append({"draw": i+1, "viable": True, "growth": round(g, 5),
                     "n_essential": len(ess), "preserved_of_baseline": kept,
                     "lost": sorted(base_ess - ess), "gained": sorted(ess - base_ess),
                     "factors": factors})
        print("  draw %2d  growth %.4f  essential %3d  preserved %3d/%d"
              % (i+1, g, len(ess), kept, N))
    viable = [r for r in rows if r["viable"]]
    pres = [r["preserved_of_baseline"] for r in viable]
    summary = {
        "scenario": tag, "spread": spread, "draws": n_draws, "seed": SEED,
        "baseline_essential": N, "baseline_growth": round(base_growth, 5),
        "n_viable": len(viable),
        "preserved_min": min(pres) if pres else None,
        "preserved_max": max(pres) if pres else None,
        "preserved_mean": round(sum(pres)/len(pres), 1) if pres else None,
        "always_essential": sorted(set.intersection(*[set(base_ess) & set(
            base_ess - set(r["lost"])) for r in viable])) if viable else [],
        "rows": rows,
    }
    return summary

out = {}
print("\nScenario A: six macromolecular pools, +/-30%")
out["A_pools_30"] = run("pools +/-30%", POOLS, 0.30, 20)
print("\nScenario B: pools + growth-associated maintenance (ATP/H2O), +/-30%")
out["B_pools_gam_30"] = run("pools+GAM +/-30%", POOLS + GAM, 0.30, 20)
print("\nScenario C: six macromolecular pools, +/-50%")
out["C_pools_50"] = run("pools +/-50%", POOLS, 0.50, 20)

out["baseline_essential_genes"] = sorted(base_ess)
out["biomass_reaction"] = bio.reaction
json.dump(out, open("/home/claude/biomass_perturbation_iMM1140.json", "w"), indent=1)

print("\n==== SUMMARY ====")
for k in ["A_pools_30", "B_pools_gam_30", "C_pools_50"]:
    s = out[k]
    print("%-16s viable %2d/%d   preserved %s-%s of %d (mean %s)"
          % (k, s["n_viable"], s["draws"], s["preserved_min"], s["preserved_max"],
             s["baseline_essential"], s["preserved_mean"]))
