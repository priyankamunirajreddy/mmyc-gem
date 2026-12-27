import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch

OUT = "/mnt/user-data/outputs/figures"
plt.rcParams.update({"font.family": "DejaVu Sans", "savefig.dpi": 400, "figure.dpi": 150})
TEAL, CORAL = "#1D9E75", "#D85A30"

steps = [
    ("Genomes",     "4 assemblies\nfrom NCBI",            TEAL),
    ("Orthology",   "DIAMOND, paralogue-\naware grouping", TEAL),
    ("Draft model", "iJB1325 template\nGPR rewriting",     TEAL),
    ("Curation",    "gap-fill dossier\nbalance, SBO",      TEAL),
    ("Validation",  "2 benchmarks\nMEMOTE, FROG",          CORAL),
    ("Targets",     "human filter\nconservation",          CORAL),
]

fig, ax = plt.subplots(figsize=(7.2, 2.2))
ax.axis("off"); ax.set_xlim(0, 100); ax.set_ylim(0, 32)

w, gap = 14.6, 1.6
x = (100 - (len(steps)*w + (len(steps)-1)*gap)) / 2
for i, (t, s, c) in enumerate(steps):
    ax.add_patch(FancyBboxPatch((x, 10), w, 14, boxstyle="round,pad=0.25,rounding_size=0.7",
                                linewidth=.7, edgecolor=c, facecolor=c + "22"))
    ax.text(x + w/2, 20.3, t, ha="center", va="center", fontsize=7.0,
            fontweight="bold", color="#222")
    ax.text(x + w/2, 14.6, s, ha="center", va="center", fontsize=5.5,
            color="#555", linespacing=1.35)
    if i < len(steps) - 1:
        ax.add_patch(FancyArrowPatch((x + w + 0.15, 17), (x + w + gap - 0.15, 17),
                                     arrowstyle="-|>", mutation_scale=5.5,
                                     linewidth=.6, color="#888"))
    x += w + gap

ax.text(50, 4.2,
        "iMM1140 and three sibling models   ·   106 essential genes   ·   71 candidates   ·   2 robust targets",
        ha="center", va="center", fontsize=6.6, color="#333")

for ext in ("png", "pdf"):
    fig.savefig(f"{OUT}/Figure1_workflow.{ext}", bbox_inches="tight", facecolor="white")
plt.close(fig)
print("Figure 1 rebuilt")


import json
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

U = "/mnt/user-data/uploads/Documents/mmyc-gem"
OUT = "/mnt/user-data/outputs/figures"
plt.rcParams.update({
    "font.family": "DejaVu Sans", "font.size": 8,
    "axes.linewidth": 0.6, "axes.edgecolor": "#444444",
    "xtick.major.width": 0.6, "ytick.major.width": 0.6,
    "xtick.labelsize": 7.5, "ytick.labelsize": 7.5,
    "axes.titlesize": 9, "axes.labelsize": 8,
    "savefig.dpi": 400, "figure.dpi": 150,
})
TEAL, CORAL = "#1D9E75", "#D85A30"
J = lambda p: json.load(open(f"{U}/{p}"))

ce = J("comparative/bench_par_curated.json")
po = J("comparative/bench_pombe_iMM1140.json")
ag = J("comparative/bench_cross_organism_agreement.json")

for d, nm in ((ce, "cerevisiae"), (po, "pombe")):
    assert abs(d["TP"]/(d["TP"]+d["FP"]) - d["precision"]) < 5e-3, nm
    assert abs(d["TP"]/(d["TP"]+d["FN"]) - d["recall"]) < 5e-3, nm
    print(f"{nm}: predicted essential = TP+FP = {d['TP']}+{d['FP']} = {d['TP']+d['FP']}; "
          f"predicted viable = FN+TN = {d['FN']}+{d['TN']} = {d['FN']+d['TN']}; "
          f"total {d['TP']+d['FP']+d['FN']+d['TN']} (file n = {d['n']})")

fig = plt.figure(figsize=(7.2, 2.9))
gs = fig.add_gridspec(1, 3, width_ratios=[1, 1, 1.25], wspace=.46)

for i, (d, title) in enumerate([(ce, "vs $S.\\ cerevisiae$"), (po, "vs $S.\\ pombe$")]):
    ax = fig.add_subplot(gs[0, i])
    # rows = prediction, columns = experiment
    mat = [[d["TP"], d["FP"]],
           [d["FN"], d["TN"]]]
    vmax = max(max(r) for r in mat)
    ax.imshow(mat, cmap="Greens", vmin=0, vmax=vmax * 1.05)
    labels = [["TP", "FP"], ["FN", "TN"]]
    for r in range(2):
        for c in range(2):
            col = "white" if mat[r][c] > vmax * .5 else "#222"
            ax.text(c, r - .13, f"{mat[r][c]}", ha="center", va="center", fontsize=11, color=col)
            ax.text(c, r + .25, labels[r][c], ha="center", va="center", fontsize=6.2, color=col)
    ax.set_xticks([0, 1]); ax.set_xticklabels(["essential", "viable"], fontsize=7)
    ax.set_yticks([0, 1]); ax.set_yticklabels(["predicted\nessential", "predicted\nviable"], fontsize=7)
    ax.set_xlabel("experimental", fontsize=7.5)
    ax.set_title(f"{title}\nn = {d['n']}", fontsize=8.2)
    sub = (f"precision {d['precision']:.3f}   recall {d['recall']:.3f}\n"
           f"base rate {d['base_rate']:.3f}   enrichment {d['enrichment']:.2f}×\n"
           f"Fisher p = {d['fisher_p']:.2e}")
    ax.text(.5, -.52, sub, transform=ax.transAxes, ha="center", va="top", fontsize=6.4, color="#333")

ax = fig.add_subplot(gs[0, 2])
cats = ["essential\nin both", "viable\nin both", "cerevisiae\nonly", "pombe\nonly"]
vals = [ag["essential_both"], ag["viable_both"], ag["cerevisiae_only"], ag["pombe_only"]]
b = ax.bar(range(4), vals, color=[TEAL, TEAL, CORAL, CORAL], alpha=.85, width=.66)
for r, v in zip(b, vals):
    ax.text(r.get_x() + r.get_width()/2, v, str(v), ha="center", va="bottom", fontsize=6.6)
ax.set_xticks(range(4)); ax.set_xticklabels(cats, fontsize=6.4)
ax.set_ylim(0, max(vals) * 1.2); ax.set_ylabel("genes testable in both", fontsize=7.5)
ax.set_title(f"The two references agree on only\n{ag['agreement']}/{ag['n_testable_both']} = {ag['agreement_pct']}%",
             fontsize=8.2)
ax.text(.5, -.42, "inter-reference disagreement: uncertainty in orthology-transferred benchmarking",
        transform=ax.transAxes, ha="center", fontsize=6.3, color="#666")
for s in ("top", "right"): ax.spines[s].set_visible(False)

for ext in ("png", "pdf"):
    fig.savefig(f"{OUT}/Figure3_essentiality_validation.{ext}", bbox_inches="tight", facecolor="white")
plt.close(fig)
print("Figure 3 rebuilt with TP/FP/FN/TN in the correct cells")

import json
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

U = "/mnt/user-data/uploads/Documents/mmyc-gem"
OUT = "/mnt/user-data/outputs/figures"
plt.rcParams.update({
    "font.family": "DejaVu Sans", "font.size": 8,
    "axes.linewidth": 0.6, "axes.edgecolor": "#444444",
    "xtick.labelsize": 7.5, "ytick.labelsize": 7.5,
    "savefig.dpi": 400, "figure.dpi": 150,
})
TEAL, AMBER, CORAL = "#1D9E75", "#BA7517", "#D85A30"
f = json.load(open(f"{U}/comparative/target_funnel_iMM1140.json"))

stages = [
    (f["essential"],   "Essential genes",        "single-gene deletion on iMM1140",                       TEAL),
    (f["candidates"],  "Candidates",             f"minus {f['human_removed']} with a close human orthologue", TEAL),
    (f["grain_observed"], "Detected in grain",   f"hypergeometric p = {f['p']} (not enriched)",           AMBER),
    (2,                "Robust targets",         "essential in all four agents",                          CORAL),
]

fig, ax = plt.subplots(figsize=(5.6, 2.9))
ys = [3, 2, 1, 0]
for (n, name, sub, col), y in zip(stages, ys):
    ax.barh(y, n, height=.52, color=col, alpha=.85, edgecolor=col, linewidth=.6)
    ax.text(n + 2.0, y + .10, f"{n}", va="center", ha="left", fontsize=9.5,
            fontweight="bold", color=col)
    ax.text(n + 2.0, y - .17, name, va="center", ha="left", fontsize=7.4, color="#222")
    ax.text(0.8, y + .40, sub, va="bottom", ha="left", fontsize=6.1, color="#777")

ax.set_xlim(0, 150); ax.set_ylim(-.75, 3.85)
ax.set_yticks([]); ax.set_xlabel("genes", fontsize=7.5)
ax.set_xticks([0, 25, 50, 75, 100])
for s in ("top", "right", "left"): ax.spines[s].set_visible(False)

ax.text(0.8, -.62, "metE (KXX73795.1)  ·  ASADH (KXX76393.1)",
        fontsize=7.2, color=CORAL, fontweight="bold", va="center")
ax.text(0.8, -.95, "isocitrate lyase passes every single-species filter, then fails conservation",
        fontsize=6.3, color="#777", va="center")
ax.set_ylim(-1.15, 3.9)

fig.tight_layout()
for ext in ("png", "pdf"):
    fig.savefig(f"{OUT}/Figure4_target_funnel.{ext}", bbox_inches="tight", facecolor="white")
plt.close(fig)
print("Figure 4 rebuilt:", [s[0] for s in stages])

import json
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch

U = "/mnt/user-data/uploads/Documents/mmyc-gem"
OUT = "/mnt/user-data/outputs/figures"
plt.rcParams.update({
    "font.family": "DejaVu Sans", "font.size": 8,
    "axes.linewidth": 0.6, "axes.edgecolor": "#444444",
    "xtick.labelsize": 7.5, "ytick.labelsize": 7.5,
    "savefig.dpi": 400, "figure.dpi": 150,
})
TEAL, CORAL = "#1D9E75", "#D85A30"
mel = json.load(open(f"{U}/comparative/melanin_extension.json"))

fig, axes = plt.subplots(1, 2, figsize=(7.2, 3.1), gridspec_kw={"width_ratios": [1, 1.1]})

ax = axes[0]
sp = ["M. mycetomatis", "M. fahalii", "M. pseudomyc.", "S. apiospermum"]
xs, wd = range(4), .36
ax.bar([x - wd/2 for x in xs], [1]*4, wd, color=CORAL, alpha=.9, label="Scytalone dehydratase")
ax.bar([x + wd/2 for x in xs], [2]*4, wd, color=TEAL, alpha=.9, label="THN reductase")
for x in xs:
    ax.text(x - wd/2, 1.02, "1", ha="center", va="bottom", fontsize=7.2)
    ax.text(x + wd/2, 2.02, "2", ha="center", va="bottom", fontsize=7.2)
ax.set_xticks(list(xs)); ax.set_xticklabels(sp, rotation=28, ha="right", fontsize=6.5)
ax.set_ylabel("gene copies"); ax.set_ylim(0, 3.1); ax.set_yticks([0, 1, 2, 3])
ax.legend(fontsize=6.3, frameon=False, loc="upper center", ncol=1, handlelength=1.2)
ax.set_title("Copy number across all four agents", fontsize=8.4)
for s in ("top", "right"): ax.spines[s].set_visible(False)

ax = axes[1]; ax.axis("off"); ax.set_xlim(0, 100); ax.set_ylim(0, 100)
ax.text(50, 99, "Model prediction", ha="center", va="top", fontsize=8.2, fontweight="bold")
for name, pred, col, yy in [("Scytalone dehydratase", "single copy  →  essential for pigment", CORAL, 83),
                            ("THN reductase", "two co-orthologues  →  dispensable", TEAL, 65)]:
    ax.add_patch(FancyBboxPatch((3, yy - 9), 94, 13.5,
                                boxstyle="round,pad=0.2,rounding_size=0.6",
                                linewidth=.7, edgecolor=col, facecolor=col + "22"))
    ax.text(7, yy + .8, name, fontsize=7.1, fontweight="bold", va="center", color="#222")
    ax.text(7, yy - 5.2, pred, fontsize=6.3, va="center", color="#555")

ax.plot([50, 50], [53, 48], color="#999", lw=.7)
ax.text(50, 44, "Reported inhibitor response (Lim et al. 2022)",
        ha="center", va="top", fontsize=8.2, fontweight="bold")
ax.text(50, 33, "carpropamid (SCD inhibitor)\n→ survival increased, synergised with itraconazole",
        ha="center", va="top", fontsize=6.4, color=CORAL)
ax.text(50, 18, "tricyclazole, pyroquilon (THR inhibitors)\n→ survival decreased",
        ha="center", va="top", fontsize=6.4, color=TEAL)
ax.text(50, 3, "retrospective concordance, not demonstrated causation",
        ha="center", va="bottom", fontsize=6.2, color="#777", style="italic")

fig.tight_layout()
for ext in ("png", "pdf"):
    fig.savefig(f"{OUT}/Figure5_DHN_melanin.{ext}", bbox_inches="tight", facecolor="white")
plt.close(fig)
print("Figure 5 rebuilt; growth before/after =", mel["growth_before"], mel["growth_after"],
      "| max melanin flux", mel["max_melanin_flux"])

import json, os
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

U = "/mnt/user-data/uploads/Documents/mmyc-gem"
OUT = "/mnt/user-data/outputs/figures"
plt.rcParams.update({
    "font.family": "DejaVu Sans", "font.size": 8,
    "axes.linewidth": 0.6, "axes.edgecolor": "#444444",
    "xtick.major.width": 0.6, "ytick.major.width": 0.6,
    "xtick.labelsize": 7.5, "ytick.labelsize": 7.5,
    "axes.titlesize": 9, "axes.labelsize": 8,
    "savefig.dpi": 400, "figure.dpi": 150,
})
TEAL, CORAL, GREY = "#1D9E75", "#D85A30", "#878787"

rk = json.load(open(f"{U}/results/full_icl_ranked.json"))
sb = json.load(open(f"{U}/results/full_icl_size_bias_test.json"))
scores = np.array([r["score"] for r in rk], float)
ha = np.array([r["heavy_atoms"] for r in rk], float)

by_resid = sorted(rk, key=lambda r: r["residual"])
cit_i = next(i for i, r in enumerate(by_resid) if r["name"].upper() == "CITRIC ACID")
cit = by_resid[cit_i]
by_raw = sorted(rk, key=lambda r: r["score"])
cit_raw = next(i for i, r in enumerate(by_raw) if r["name"].upper() == "CITRIC ACID")

fig, axes = plt.subplots(1, 3, figsize=(7.2, 2.6))

ax = axes[0]
ax.hist(scores, bins=45, color=TEAL, alpha=.85, edgecolor="white", linewidth=.3)
ax.axvline(by_raw[0]["score"], color="#444", lw=.8, ls="--")
ax.text(by_raw[0]["score"] + .18, ax.get_ylim()[1]*.88,
        f"best {by_raw[0]['score']:.2f}", fontsize=6.2, color="#444", va="top", ha="left")
ax.set_xlabel("Vina score (kcal/mol)"); ax.set_ylabel("compounds")
ax.set_title(f"No hit emerges\nn = {len(rk):,} docked", fontsize=8.2)
for s in ("top", "right"): ax.spines[s].set_visible(False)

ax = axes[1]
ax.scatter(ha, scores, s=3.0, color=GREY, alpha=.38, linewidths=0)
co = np.polyfit(ha, scores, 1)
xs = np.linspace(ha.min(), ha.max(), 50)
ax.plot(xs, np.polyval(co, xs), color="#444", lw=.9, ls="--")
ax.scatter([cit["heavy_atoms"]], [cit["score"]], s=30, color=CORAL, zorder=5,
           edgecolor="white", linewidth=.5)
ax.annotate("citric acid", (cit["heavy_atoms"], cit["score"]),
            textcoords="offset points", xytext=(9, -2), fontsize=6.6, color=CORAL)
ax.set_xlabel("heavy atoms"); ax.set_ylabel("Vina score (kcal/mol)")
ax.set_title("Raw score tracks size\n(dashed: fitted trend)", fontsize=8.2)
for s in ("top", "right"): ax.spines[s].set_visible(False)

ax = axes[2]
resid = np.array([r["residual"] for r in rk], float)
ax.hist(resid, bins=45, color=TEAL, alpha=.85, edgecolor="white", linewidth=.3)
ax.axvline(cit["residual"], color=CORAL, lw=1.1)
ax.text(cit["residual"] + .18, ax.get_ylim()[1]*.80,
        f"citric acid\nrank {cit_i+1} of {len(rk):,}", fontsize=6.4, color=CORAL,
        va="top", ha="left")
ax.set_xlabel("size-corrected residual (kcal/mol)"); ax.set_ylabel("compounds")
ax.set_title(f"After size correction\n≤16 heavy atoms enriched {sb['enrichment']}×, p = {sb['p']:.1e}",
             fontsize=8.2)
for s in ("top", "right"): ax.spines[s].set_visible(False)

fig.tight_layout()
for ext in ("png", "pdf"):
    fig.savefig(f"{OUT}/Figure6_virtual_screening.{ext}", bbox_inches="tight", facecolor="white")
plt.close(fig)
print("Figure 6 rebuilt")
print("citric acid: size-corrected rank %d, raw-score rank %d, of %d"
      % (cit_i+1, cit_raw+1, len(rk)))
print("size-bias: %d of top %d are small, expected %.2f, enrichment %s, p %.2e"
      % (sb["small_in_top"], sb["top_n"], sb["expected"], sb["enrichment"], sb["p"]))
