# -*- coding: utf-8 -*-
"""Make Figures 1-4 for the Eurostat ESAW hsw_mi06 body-part manuscript v0.1.

All plotted values are read from the stage-2 outputs (results_stage2.json,
bodypart_panel.csv) and asserted against the manuscript values.
Outputs: figures/Figure1-4.{png,tif} (600 dpi, TIFF RGB LZW),
figures/figure_sources.json, figures/figure_captions.md.
"""
import json
import statistics as st
from pathlib import Path

import numpy as np
import pandas as pd
from PIL import Image

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch

BASE = Path(__file__).resolve().parent.parent
ST2 = BASE / "阶段2-Eurostat伤害部位"
HERE = Path(__file__).resolve().parent
OUT = HERE / "figures"
OUT.mkdir(parents=True, exist_ok=True)

res = json.loads((ST2 / "results_stage2.json").read_text(encoding="utf-8"))
panel = pd.read_csv(ST2 / "bodypart_panel.csv")

plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "font.size": 9,
    "axes.titlesize": 10.5,
    "axes.labelsize": 9.5,
    "pdf.fonttype": 42,
    "ps.fonttype": 42,
})

BLUE = "#0072B2"
ORANGE = "#D55E00"
GREEN = "#009E73"
GREY = "#8C8C8C"
PURPLE = "#6A3D9A"

sources = {"manuscript": "Manuscript_draft_v0.1.md", "generated_by": "make_figures.py"}


def save(fig, name, meta):
    for ext in ("png", "tif"):
        path = OUT / f"{name}.{ext}"
        fig.savefig(path, dpi=600, bbox_inches="tight", facecolor="white",
                    pil_kwargs={"compression": "tiff_lzw"} if ext == "tif" else None)
    plt.close(fig)
    im = Image.open(OUT / f"{name}.png")
    if im.mode != "RGB":
        im = im.convert("RGB")
        im.save(OUT / f"{name}.png", dpi=(600, 600))
    im.save(OUT / f"{name}.tif", dpi=(600, 600), compression="tiff_lzw")
    im = Image.open(OUT / f"{name}.tif")
    assert im.mode == "RGB" and im.info.get("compression") == "tiff_lzw"
    print(name, im.size, im.info.get("dpi"), im.mode, im.info.get("compression"))
    sources[name] = meta


def q1q3(v):
    sv = sorted(v)
    n = len(sv)
    return round(sv[int(0.25 * (n - 1))], 4), round(sv[int(0.75 * (n - 1))], 4)


# ---------- shared data checks against the manuscript ----------
assert len(panel) == 527 and panel["geo"].nunique() == 31
assert int((panel["total_ge4"] > 0).sum()) == 516
assert int((panel["total_fat"] > 0).sum()) == 513
assert int(panel["valid_ge4"].sum()) == 508
assert int(panel["valid_fat"].sum()) == 501
assert int(panel["main_ge4"].sum()) == 437
assert int(panel["main_ge4_b_incl"].sum()) == 476
assert int(panel["main_fat"].sum()) == 276
assert int(panel["main_fat_b_incl"].sum()) == 300
assert int(panel["flag_b"].sum()) == 42
assert int(((panel["flag_b"] == 1) & (panel["year"] == 2020)).sum()) == 28
ge4_valid = panel[panel["valid_ge4"] == 1]
fat_valid = panel[panel["valid_fat"] == 1]
assert int(((ge4_valid["unk_share_ge4"] <= 0.2)).sum()) == 476
assert int(((fat_valid["unk_share_fat"] <= 0.2)).sum()) == 381
assert int(((fat_valid["unk_share_fat"] <= 0.2) & (fat_valid["total_fat"] >= 20)).sum()) == 300
assert int(((ge4_valid["unk_share_ge4"] <= 0.2) & (ge4_valid["flag_b"] == 0)).sum()) == 437
assert int(((fat_valid["unk_share_fat"] <= 0.2) & (fat_valid["total_fat"] >= 20)
            & (fat_valid["flag_b"] == 0)).sum()) == 276

flow = res["sample_flow"]
assert flow["grid_country_years"] == 527 and flow["countries"] == 31
assert flow["ge4_total_pos"] == 516 and flow["fat_total_pos"] == 513
assert flow["ge4_valid"] == 508 and flow["fat_valid"] == 501
assert flow["ge4_main"] == 437 and flow["ge4_main_countries"] == 31
assert flow["ge4_main_2024"] == 27
assert flow["fat_main"] == 276 and flow["fat_main_countries"] == 27
assert flow["fat_main_2024"] == 14
assert flow["flag_b_country_years"] == 42
assert flow["flag_b_by_year"]["2020"] == 28

y24 = res["y2024"]
assert y24["D_GE4"]["all_valid"]["n_countries"] == 30
assert y24["D_GE4"]["main"]["n_countries"] == 27
assert y24["FAT"]["all_valid"]["n_countries"] == 29
assert y24["FAT"]["main"]["n_countries"] == 14
assert abs(y24["D_GE4"]["main"]["BP5"]["median"] - 0.4396) < 1e-9
assert abs(y24["D_GE4"]["main"]["BP6"]["median"] - 0.3083) < 1e-9
assert abs(y24["D_GE4"]["main"]["BP1"]["median"] - 0.0819) < 1e-9
assert abs(y24["FAT"]["main"]["BP7"]["median"] - 0.4984) < 1e-9
assert abs(y24["FAT"]["main"]["BP1"]["median"] - 0.2347) < 1e-9
assert abs(y24["FAT"]["main"]["BP4"]["median"] - 0.1339) < 1e-9
assert abs(y24["D_GE4"]["all_valid"]["BP5"]["median"] - 0.4372) < 1e-9
assert abs(y24["FAT"]["all_valid"]["BP7"]["median"] - 0.5000) < 1e-9

pool = res["pooled_main"]
assert pool["D_GE4"]["n_countries"] == 31 and pool["D_GE4"]["BP5"]["n"] == 437
assert abs(pool["D_GE4"]["BP5"]["median"] - 0.4424) < 1e-9
assert abs(pool["D_GE4"]["BP6"]["median"] - 0.2936) < 1e-9
assert pool["FAT"]["n_countries"] == 27 and pool["FAT"]["BP7"]["n"] == 276
assert abs(pool["FAT"]["BP7"]["median"] - 0.4333) < 1e-9
assert abs(pool["FAT"]["BP1"]["median"] - 0.2747) < 1e-9

ann = res["annual_medians"]
assert ann["D_GE4"]["2008"]["n"] == 25 and abs(ann["D_GE4"]["2008"]["BP5"] - 0.4521) < 1e-9
assert ann["D_GE4"]["2008"]["BP6"] == 0.2864
assert ann["D_GE4"]["2024"]["n"] == 27 and abs(ann["D_GE4"]["2024"]["BP5"] - 0.4396) < 1e-9
assert ann["D_GE4"]["2024"]["BP6"] == 0.3083
assert ann["D_GE4"]["2020"]["n"] == 1 and ann["D_GE4"]["2020"]["BP5"] == 0.4447
assert ann["FAT"]["2008"]["n"] == 17 and abs(ann["FAT"]["2008"]["BP7"] - 0.4706) < 1e-9
assert ann["FAT"]["2008"]["BP1"] == 0.3285
assert ann["FAT"]["2024"]["n"] == 14 and abs(ann["FAT"]["2024"]["BP7"] - 0.4984) < 1e-9
assert ann["FAT"]["2024"]["BP1"] == 0.2347
assert ann["FAT"]["2020"]["n"] == 1 and ann["FAT"]["2020"]["BP7"] == 0.5714

bs = res["bootstrap"]
assert bs["D_GE4"]["y2024"]["BP5"] == [0.4054, 0.454]
assert bs["D_GE4"]["pooled"]["BP5"] == [0.4233, 0.4561]
assert bs["FAT"]["y2024"]["BP7"] == [0.4087, 0.6]
assert bs["FAT"]["pooled"]["BP7"] == [0.4068, 0.4925]

fm = res["fat_minus_ge4"]
assert fm["pooled"]["n_pairs"] == 254 and fm["pooled"]["n_countries"] == 25
assert abs(fm["pooled"]["BP7"]["diff_median"] - 0.4107) < 1e-9
assert abs(fm["pooled"]["BP1"]["diff_median"] - 0.1739) < 1e-9
assert abs(fm["pooled"]["BP5"]["diff_median"] + 0.4333) < 1e-9
assert abs(fm["pooled"]["BP6"]["diff_median"] + 0.2868) < 1e-9
assert fm["y2024"]["n_pairs"] == 12
assert abs(fm["y2024"]["BP7"]["diff_median"] - 0.4765) < 1e-9
assert abs(fm["y2024"]["BP1"]["diff_median"] - 0.1624) < 1e-9
assert abs(fm["y2024"]["BP5"]["diff_median"] + 0.4109) < 1e-9

# 2024 main samples from panel
g24 = panel[(panel["year"] == 2024) & (panel["main_ge4"] == 1)].copy()
f24 = panel[(panel["year"] == 2024) & (panel["main_fat"] == 1)].copy()
assert len(g24) == 27 and len(f24) == 14
g24s = g24.sort_values("share_bp5_ge4")
f24s = f24.sort_values("share_bp7_fat")
assert g24s.iloc[0]["geo"] == "MT" and abs(g24s.iloc[0]["share_bp5_ge4"] - 0.227966) < 1e-5
assert g24s.iloc[-1]["geo"] == "SI" and abs(g24s.iloc[-1]["share_bp5_ge4"] - 0.511744) < 1e-5
assert f24s.iloc[0]["geo"] == "NL" and abs(f24s.iloc[0]["share_bp7_fat"] - 0.045455) < 1e-5
assert f24s.iloc[-1]["geo"] == "ES" and abs(f24s.iloc[-1]["share_bp7_fat"] - 0.705722) < 1e-5

# ---------- Figure 1. Sample construction flow diagram ----------
def box(ax, x, y, w, h, text, fc="#FFFFFF", ec="#333333", fs=9.0, weight="normal"):
    p = FancyBboxPatch((x - w / 2, y - h / 2), w, h,
                       boxstyle="round,pad=0.02,rounding_size=0.18",
                       linewidth=1.1, edgecolor=ec, facecolor=fc)
    ax.add_patch(p)
    ax.text(x, y, text, ha="center", va="center", fontsize=fs, linespacing=1.5,
            fontweight=weight)


def arrow(ax, x1, y1, x2, y2):
    ax.add_patch(FancyArrowPatch((x1, y1), (x2, y2),
                                 arrowstyle="-|>", mutation_scale=11,
                                 linewidth=1.1, color="#333333"))


fig, ax = plt.subplots(figsize=(6.8, 7.7))
ax.set_xlim(0, 10)
ax.set_ylim(0, 12.6)
ax.axis("off")

box(ax, 5.0, 11.55, 8.9, 1.45,
    "Eurostat ESAW hsw_mi06 · recorded accidents by part of body injured\n"
    "NACE A–C–N · 31 European countries, 2008–2024\n"
    "527 potential country-years (31 countries × 17 years)",
    fc="#EAF2FA", fs=8.4, weight="bold")
arrow(ax, 5.0, 10.82, 5.0, 10.25)
box(ax, 5.0, 9.62, 8.9, 1.15,
    "Country-years with a total count reported\n"
    "D_GE4: 516 · FAT: 513 (total not reported in 11 / 14 country-years)",
    fc="#FFFFFF", fs=8.4)
arrow(ax, 5.0, 9.04, 5.0, 8.45)
box(ax, 5.0, 7.78, 8.9, 1.25,
    "Valid body-part composition (eight categories sum > 0)\n"
    "D_GE4: 508 · FAT: 501\n"
    "excluded (all counts coded as unknown body part): D_GE4 8, FAT 12",
    fc="#FFFFFF", fs=7.9)
arrow(ax, 4.65, 7.15, 2.75, 6.55)
arrow(ax, 5.35, 7.15, 7.25, 6.55)

box(ax, 2.55, 5.85, 4.45, 1.15,
    "Unknown body-part share ≤ 0.20\n476 country-years\nexcluded: 32 above 0.20",
    fc="#E8F5EF", ec=GREEN, fs=8.0)
box(ax, 7.45, 5.85, 4.45, 1.15,
    "Unknown body-part share ≤ 0.20\n381 country-years\nexcluded: 120 above 0.20",
    fc="#E8F5EF", ec=GREEN, fs=8.0)
arrow(ax, 2.55, 5.27, 2.55, 4.62)
arrow(ax, 7.45, 5.27, 7.45, 4.87)
box(ax, 2.55, 4.08, 4.45, 1.05,
    "Exclude break-in-series flag\n39 flagged country-years excluded",
    fc="#FBEEE6", fs=7.9)
box(ax, 7.45, 4.42, 4.45, 0.88,
    "≥ 20 fatal accidents: 300 country-years\n81 country-years below 20 excluded",
    fc="#FBEEE6", fs=7.9)
arrow(ax, 7.45, 3.98, 7.45, 3.58)
box(ax, 7.45, 3.22, 4.45, 0.72,
    "Exclude break-in-series flag: 24 excluded",
    fc="#FBEEE6", fs=7.9)
arrow(ax, 2.55, 3.55, 2.55, 2.62)
arrow(ax, 7.45, 2.86, 7.45, 2.62)
box(ax, 2.55, 1.95, 4.45, 1.32,
    "Main sample D_GE4\n437 country-years · 31 countries\n2024: 27 countries",
    fc="#E8F5EF", ec=GREEN, fs=8.5, weight="bold")
box(ax, 7.45, 1.95, 4.45, 1.32,
    "Main sample FAT\n≥ 20 fatal accidents, no break flag\n276 country-years · 27 countries\n2024: 14 countries",
    fc="#E8F5EF", ec=GREEN, fs=7.8, weight="bold")
ax.text(5.0, 0.55,
        "Break-in-series flag (b): 42 country-years — 2020 (28 countries) and 14 in other years.\n"
        "Body-part shares use the eight-category sum as denominator; 2020 retains one country per severity in the main sample.\n"
        "2024 exclusions: D_GE4 CH (95.1%), NO (86.1%), NL (22.3%);\n"
        "FAT Ireland (all unknown), 9 countries unknown > 20%, 6 countries < 20 fatal accidents.",
        ha="center", va="center", fontsize=7.0, color="#444444", linespacing=1.45)
save(fig, "Figure1", {
    "kind": "flow_diagram",
    "data": "bodypart_panel.csv (valid_ge4, valid_fat, main_ge4, main_ge4_b_incl, main_fat, main_fat_b_incl, flag_b, fat_min20) and results_stage2.json (sample_flow)",
    "nodes": {
        "potential_country_years": 527,
        "total_ge4_reported": 516,
        "total_fat_reported": 513,
        "valid_ge4": 508,
        "valid_fat": 501,
        "excluded_all_unknown_ge4": 8,
        "excluded_all_unknown_fat": 12,
        "ge4_unknown_le_0.20": 476,
        "ge4_excluded_unk": 32,
        "fat_unknown_le_0.20": 381,
        "fat_excluded_unk": 120,
        "fat_ge20": 300,
        "fat_excluded_below20": 81,
        "ge4_main": 437,
        "fat_main": 276,
        "ge4_flag_excluded": 39,
        "fat_flag_excluded": 24,
        "main_ge4_countries": 31,
        "main_fat_countries": 27,
        "main_ge4_2024": 27,
        "main_fat_2024": 14,
        "flag_b_country_years": 42,
        "flag_b_2020_countries": 28,
    },
})

# ---------- Figure 2. Annual median body-part share with IQR, main sample ----------
years = list(range(2008, 2025))
breaks = [2020]


def annual_stats(sev, col, flag, prefix, cats):
    d = panel[panel[flag] == 1]
    out = {"n": [], "median": [], "q1": [], "q3": []}
    for k in cats:
        out[k] = {"median": [], "q1": [], "q3": []}
    for y in years:
        sub = d[d["year"] == y]
        out["n"].append(len(sub))
        ref = ann[sev][str(y)]
        assert len(sub) == ref["n"]
        for k in cats:
            vals = sub[prefix + k.lower() + ("_ge4" if sev == "D_GE4" else "_fat")].tolist()
            m = round(st.median(vals), 4)
            assert abs(m - ref[k]) < 1e-9, (sev, y, k, m, ref[k])
            q1, q3 = q1q3(vals)
            out[k]["median"].append(m)
            out[k]["q1"].append(q1)
            out[k]["q3"].append(q3)
    return out


g4a = annual_stats("D_GE4", "ge4", "main_ge4", "share_", ["BP5", "BP6"])
fata = annual_stats("FAT", "fat", "main_fat", "share_", ["BP7", "BP1"])
assert g4a["n"][0] == 25 and g4a["n"][-1] == 27 and g4a["n"][12] == 1
assert fata["n"][0] == 17 and fata["n"][-1] == 14 and fata["n"][12] == 1

fig, ax = plt.subplots(figsize=(7.0, 4.8))
for y in breaks:
    ax.axvspan(y - 0.45, y + 0.45, color="#EDEDED", zorder=0)

series_specs = (
    (g4a["BP5"], BLUE, "o", "D_GE4 · BP5 upper extremities"),
    (g4a["BP6"], GREEN, "^", "D_GE4 · BP6 lower extremities"),
    (fata["BP7"], ORANGE, "s", "FAT · BP7 whole body and multiple sites"),
    (fata["BP1"], PURPLE, "D", "FAT · BP1 head"),
)
isbreak = np.array([y in breaks for y in years])
for s, col, mk, lab in series_specs:
    med = np.array(s["median"])
    q1 = np.array(s["q1"])
    q3 = np.array(s["q3"])
    xx = np.array(years)[~isbreak]
    ax.errorbar(xx, med[~isbreak],
                yerr=[med[~isbreak] - q1[~isbreak], q3[~isbreak] - med[~isbreak]],
                fmt=mk + "-", color=col, ecolor=col, elinewidth=1.1, capsize=2.4,
                markersize=4.0, linewidth=1.35, zorder=3, label=lab)
    ax.plot(np.array(years)[isbreak], med[isbreak], marker=mk, mfc="white", mec=col,
            markersize=5.0, linestyle="none", zorder=4)
ax.plot([], [], marker="o", mfc="white", mec="#444444", linestyle="none",
        markersize=5.0, label="2020: one country per severity (not connected)")

ax.set_xlabel("Year (number of countries below each tick: D_GE4 / FAT)")
ax.set_ylabel("Share of the eight body-part categories (proportion)")
ax.set_xticks(years)
ax.set_xticklabels([f"{y}\n{nd}/{nf}" for y, nd, nf in zip(years, g4a["n"], fata["n"])],
                   fontsize=6.2)
ax.set_ylim(0.12, 0.78)
ax.set_yticks(np.arange(0.15, 0.76, 0.05))
ax.tick_params(axis="y", labelsize=7.4)
ax.grid(axis="y", color="#E0E0E0", linewidth=0.6)
ax.set_title("Median body-part share with interquartile range, main sample, 2008–2024",
             fontsize=9.8, pad=26)
ax.text(0.5, 1.015,
        "2008 → 2024 median:  D_GE4 BP5 45.21% → 43.96% · BP6 28.64% → 30.83%  ·  "
        "FAT BP7 47.06% → 49.84% · BP1 32.85% → 23.47%",
        transform=ax.transAxes, ha="center", va="bottom", fontsize=6.5, color="#333333")
ax.legend(loc="upper center", frameon=True, framealpha=0.96, edgecolor="#D0D0D0",
          fontsize=6.4, ncol=2, borderpad=0.5, labelspacing=0.35, columnspacing=1.2)
save(fig, "Figure2", {
    "kind": "annual_distribution",
    "data": "bodypart_panel.csv (main_ge4, main_fat) and results_stage2.json (annual_medians)",
    "years": years,
    "n_d_ge4": g4a["n"],
    "n_fat": fata["n"],
    "D_GE4": {k: {kk: [round(float(v), 4) for v in g4a[k][kk]] for kk in ("median", "q1", "q3")}
              for k in ("BP5", "BP6")},
    "FAT": {k: {kk: [round(float(v), 4) for v in fata[k][kk]] for kk in ("median", "q1", "q3")}
            for k in ("BP7", "BP1")},
    "separate_year": 2020,
})
# trim source payload to plain lists (no arrays)
sources["Figure2"]["D_GE4"] = {k: {kk: list(map(float, v)) for kk, v in g4a[k].items()}
                               for k in ("BP5", "BP6")}
sources["Figure2"]["FAT"] = {k: {kk: list(map(float, v)) for kk, v in fata[k].items()}
                             for k in ("BP7", "BP1")}

# ---------- Figure 3. Country-specific body-part share, 2024 ----------
d3 = g24s.reset_index(drop=True)
f3 = f24s.reset_index(drop=True)
fig, (axa, axb) = plt.subplots(1, 2, figsize=(7.2, 7.4), sharex=True,
                               gridspec_kw={"width_ratios": [1.0, 0.9], "wspace": 0.28})

ypos = np.arange(len(d3))
axa.hlines(ypos, 0, d3["share_bp5_ge4"], color="#DCE7F1", linewidth=1.2, zorder=1)
axa.scatter(d3["share_bp5_ge4"], ypos, s=28, color=BLUE, edgecolor="white",
            linewidth=0.5, zorder=4)
med5 = float(d3["share_bp5_ge4"].median())
axa.axvline(med5, color=BLUE, linestyle="--", linewidth=0.9, alpha=0.7, zorder=2)
axa.set_yticks(ypos)
axa.set_yticklabels(d3["geo"].tolist(), fontsize=7.0)
axa.set_xlim(0, 0.72)
axa.set_ylim(-0.7, len(d3) - 0.3)
axa.set_xlabel("Share of the eight-category total, 2024 (proportion)", fontsize=8.4)
axa.set_title("A. D_GE4 · BP5 upper extremities\nn = 27 · dashed line = median 43.96%", fontsize=8.8)
axa.grid(axis="x", color="#E0E0E0", linewidth=0.6)
axa.annotate("MT 22.8%", (0.227966, 0), textcoords="offset points", xytext=(6, 0),
             va="center", fontsize=6.4, color=BLUE)
axa.annotate("SI 51.2%", (0.511744, len(d3) - 1), textcoords="offset points", xytext=(-6, 0),
             ha="right", va="center", fontsize=6.4, color=BLUE)

yposf = np.arange(len(f3))
axb.hlines(yposf, 0, f3["share_bp7_fat"], color="#F7E1D3", linewidth=1.2, zorder=1)
axb.scatter(f3["share_bp7_fat"], yposf, s=30, color=ORANGE, marker="D",
            edgecolor="white", linewidth=0.5, zorder=4)
med7 = float(f3["share_bp7_fat"].median())
axb.axvline(med7, color=ORANGE, linestyle="--", linewidth=0.9, alpha=0.7, zorder=2)
axb.set_yticks(yposf)
axb.set_yticklabels(f3["geo"].tolist(), fontsize=7.0)
axb.set_xlim(0, 0.72)
axb.set_ylim(-0.7, len(f3) - 0.3)
axb.set_xlabel("Share of the eight-category total, 2024 (proportion)", fontsize=8.4)
axb.set_title("B. FAT · BP7 whole body and multiple sites\nn = 14 · dashed line = median 49.84%", fontsize=8.8)
axb.grid(axis="x", color="#E0E0E0", linewidth=0.6)
axb.annotate("NL 4.5%", (0.045455, 0), textcoords="offset points", xytext=(6, 0),
             va="center", fontsize=6.4, color=ORANGE)
axb.annotate("ES 70.6%", (0.705722, len(f3) - 1), textcoords="offset points", xytext=(-6, 0),
             ha="right", va="center", fontsize=6.4, color=ORANGE)
for a in (axa, axb):
    a.tick_params(axis="x", labelsize=7.0)
    a.set_xticks(np.arange(0, 0.71, 0.1))
fig.suptitle("Country-specific body-part share in 2024, ordered by country-specific share",
             fontsize=9.8, y=0.995)
save(fig, "Figure3", {
    "kind": "country_dot_plot",
    "data": "bodypart_panel.csv 2024 main_ge4 rows (27) and main_fat rows (14)",
    "panel_A": {
        "metric": "share_bp5_ge4", "n": 27,
        "countries_ordered": d3["geo"].tolist(),
        "values": [round(float(v), 4) for v in d3["share_bp5_ge4"]],
        "median": round(med5, 4),
        "min": ["MT", 0.227966], "max": ["SI", 0.511744],
    },
    "panel_B": {
        "metric": "share_bp7_fat", "n": 14,
        "countries_ordered": f3["geo"].tolist(),
        "values": [round(float(v), 4) for v in f3["share_bp7_fat"]],
        "median": round(med7, 4),
        "min": ["NL", 0.045455], "max": ["ES", 0.705722],
    },
})

# ---------- Figure 4. FAT minus D_GE4 difference by category, pooled and 2024 ----------
cats = ["BP1", "BP2", "BP3", "BP4", "BP5", "BP6", "BP7", "OTH"]
names = {
    "BP1": "Head",
    "BP2": "Neck",
    "BP3": "Back",
    "BP4": "Trunk & internal organs",
    "BP5": "Upper extremities",
    "BP6": "Lower extremities",
    "BP7": "Whole body & multiple sites",
    "OTH": "Other",
}
fmp = fm["pooled"]
fm24 = fm["y2024"]
order = sorted(cats, key=lambda c: fmp[c]["diff_median"])
ypos = np.arange(len(order))

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(7.4, 4.4), sharey=True,
                               gridspec_kw={"width_ratios": [1.0, 1.0], "wspace": 0.10})


def plot_diff(ax, block, col, mk, title):
    for i, c in enumerate(order):
        d = block[c]
        med = d["diff_median"]
        ci = d.get("ci95")
        if ci is not None:
            ax.errorbar(med, i, xerr=[[med - ci[0]], [ci[1] - med]],
                        fmt=mk, color=col, ecolor=col, elinewidth=1.2,
                        capsize=2.6, markersize=5.0, zorder=4)
            hi, lo = ci[1], ci[0]
        else:
            ax.plot(med, i, marker=mk, color=col, linestyle="none",
                    markersize=5.0, zorder=4)
            hi = lo = med
        lab = f"{med * 100:+.1f}"
        if med >= 0:
            ax.text(hi + 0.014, i, lab, ha="left", va="center", fontsize=6.0,
                    color="#333333")
        else:
            ax.text(lo - 0.014, i, lab, ha="right", va="center", fontsize=6.0,
                    color="#333333")
    ax.axvline(0, color="#333333", linewidth=0.9)
    ax.set_xlim(-0.64, 0.80)
    ax.set_xticks(np.arange(-0.6, 0.61, 0.2))
    ax.set_xticklabels([f"{x * 100:.0f}" for x in np.arange(-0.6, 0.61, 0.2)], fontsize=7.2)
    ax.set_title(title, fontsize=8.8)
    ax.grid(axis="x", color="#E0E0E0", linewidth=0.6)


plot_diff(ax1, fmp, BLUE, "o", "A. Pooled main sample\n254 paired country-years, 25 countries")
plot_diff(ax2, fm24, ORANGE, "D", "B. 2024\n12 paired country-years")
ax1.set_yticks(ypos)
ax1.set_yticklabels([f"{c} {names[c]}" for c in order], fontsize=7.2)
ax1.set_ylim(-0.6, len(order) - 0.4)
ax2.tick_params(axis="y", labelleft=False)
fig.text(0.5, 0.135, "FAT − D_GE4 difference in share (percentage points)",
         ha="center", va="bottom", fontsize=8.6)
fig.text(0.5, 0.015,
         "Points are median differences; horizontal lines are bootstrap 95% CIs where estimated "
         "(pooled CI not estimated for BP2, BP3, BP6, OTH).",
         ha="center", va="bottom", fontsize=6.2, color="#555555")
fig.subplots_adjust(bottom=0.23, top=0.88)
save(fig, "Figure4", {
    "kind": "paired_difference_by_category",
    "data": "results_stage2.json (fat_minus_ge4.pooled, fat_minus_ge4.y2024)",
    "pooled": {c: fmp[c] for c in order},
    "y2024": {c: fm24[c] for c in order},
    "order": order,
})

# ---------- captions & sources ----------
caps = """# Figure captions (Manuscript_draft_v0.1.md)

- **Figure 1.** Flow diagram of sample construction: Eurostat ESAW hsw_mi06 country-years for 31 countries, 2008–2024 (527 potential country-years), 516 country-years with a D_GE4 total and 513 with a FAT total, 508 valid D_GE4 and 501 valid FAT country-years, main-sample selection (unknown body-part share ≤ 0.20 and no break-in-series flag; FAT additionally ≥ 20 fatal accidents), and the 2024 main samples (27 countries for D_GE4; 14 countries for FAT).
- **Figure 2.** Annual median body-part share with interquartile range and number of countries, 2008–2024, main sample: D_GE4 upper extremities (BP5) and lower extremities (BP6), and FAT whole body and multiple sites (BP7) and head (BP1); 2020 is shown separately.
- **Figure 3.** Country-specific body-part share in 2024: D_GE4 upper extremities (BP5) for the 27 main-sample countries and FAT whole body and multiple sites (BP7) for the 14 main-sample countries, ordered by the country-specific share.
- **Figure 4.** Within-country-year difference between FAT and D_GE4 body-part shares (FAT minus D_GE4), pooled main sample and 2024, by body-part category.
"""
(OUT / "figure_captions.md").write_text(caps, encoding="utf-8")
sources["captions_file"] = "figure_captions.md"
sources["asserts"] = {
    "panel_rows": int(len(panel)),
    "valid_ge4": int(panel["valid_ge4"].sum()),
    "valid_fat": int(panel["valid_fat"].sum()),
    "main_ge4": int(panel["main_ge4"].sum()),
    "main_fat": int(panel["main_fat"].sum()),
    "flag_b_country_years": int(panel["flag_b"].sum()),
    "main_ge4_2024": 27,
    "main_fat_2024": 14,
    "d_ge4_bp5_2024_median": 0.4396,
    "fat_bp7_2024_median": 0.4984,
    "paired_2024_n": 12,
    "paired_pooled_n": 254,
    "paired_pooled_bp7_diff": 0.4107,
}
(OUT / "figure_sources.json").write_text(
    json.dumps(sources, ensure_ascii=False, indent=2), encoding="utf-8")

# ---------- console check ----------
print("Figure1 nodes:", sources["Figure1"]["nodes"])
print("Figure2 n:", g4a["n"], fata["n"])
print("Figure3 A median/min/max:", med5, d3.iloc[0]["geo"], d3.iloc[-1]["geo"])
print("Figure3 B median/min/max:", med7, f3.iloc[0]["geo"], f3.iloc[-1]["geo"])
print("Figure4 pooled BP7/BP5:", fmp["BP7"]["diff_median"], fmp["BP5"]["diff_median"])
print("ALL ASSERTIONS PASSED")
