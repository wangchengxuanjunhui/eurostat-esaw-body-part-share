# -*- coding: utf-8 -*-
"""Validate key numbers and citation order in Manuscript_draft_v0.2_submission.md against
results_stage2.json, results_v02_revision.json and additional_total_denominator.json."""
import json
import re
from pathlib import Path

BASE = Path(__file__).resolve().parent
P2 = BASE.parent / "阶段2-Eurostat伤害部位"
RES = json.loads((P2 / "results_stage2.json").read_text(encoding="utf-8"))
REV = json.loads((P2 / "results_v02_revision.json").read_text(encoding="utf-8"))
ADD = json.loads((P2 / "additional_total_denominator.json").read_text(encoding="utf-8"))
TXT = (BASE / "Manuscript_draft_v0.2_submission.md").read_text(encoding="utf-8")

fails = []


def close(a, b, tol=0.0005):
    return abs(float(a) - float(b)) <= tol


def expect_text(phrase):
    if phrase not in TXT:
        fails.append(f"draft missing phrase: {phrase}")


# --- Abstract word count (<= 200) ---
m = re.search(r"## Abstract\n\n(.*?)\n\n\*\*Key words", TXT, re.S)
abstract = m.group(1)
n_words = len(abstract.split())
print("abstract words:", n_words)
if n_words > 200:
    fails.append(f"abstract too long: {n_words}")

# --- Stage 2 assertions ---
if RES["assertions_all_ok"] is not True:
    fails.append("stage2 assertions not all ok")
if len(RES["assertions"]) != 20:
    fails.append(f"stage2 assertion count != 20: {len(RES['assertions'])}")

# --- v0.2 revision assertions ---
if REV["assertions_all_ok"] is not True:
    fails.append("revision assertions not all ok")
if len(REV["assertions"]) != 29:
    fails.append(f"revision assertion count != 29: {len(REV['assertions'])}")
if not all(a["ok"] for a in REV["assertions"]):
    fails.append("revision assertion with ok=False present")
if REV["table_s1_rows"] != 527 or REV["table_s1_cols"] != 72:
    fails.append(f"table S1 shape mismatch: {REV['table_s1_rows']}x{REV['table_s1_cols']}")
if (P2 / "Table_S1_country_year_full.csv").exists() is False:
    fails.append("Table_S1_country_year_full.csv missing")

# --- Sample flow ---
sf = RES["sample_flow"]
for key, stated in [
    ("grid_country_years", 527), ("countries", 31), ("ge4_total_pos", 516), ("ge4_valid", 508),
    ("ge4_main", 437), ("ge4_main_countries", 31), ("ge4_main_2024", 27), ("fat_total_pos", 513),
    ("fat_valid", 501), ("fat_main", 276), ("fat_main_countries", 27), ("fat_main_2024", 14),
    ("flag_b_country_years", 42),
]:
    if sf[key] != stated:
        fails.append(f"sample_flow.{key}: {sf[key]} != {stated}")
if sf["flag_b_by_year"].get("2020") != 28 or sum(sf["flag_b_by_year"].values()) != 42:
    fails.append(f"flag_b_by_year mismatch: {sf['flag_b_by_year']}")

# --- Completeness ---
c = RES["completeness"]
g, f = c["D_GE4"], c["FAT"]
for rec, stated, label in [
    (g, (0.9946, 0.9821, 0.9984, 0.876, 0.0054, 0.0177, 0.9244), "D_GE4"),
    (f, (0.9437, 0.7949, 1.0, 0.4893, 0.0556, 0.2041, 0.7446), "FAT"),
]:
    vals = (rec["cov_median"], rec["cov_q1"], rec["cov_q3"], rec["cov_ge_0.95"],
            rec["unk_median"], rec["unk_q3"], rec["frac_unk_le_0.20"])
    for name, got, exp in zip(["cov_median", "cov_q1", "cov_q3", "cov_ge_0.95", "unk_median", "unk_q3", "frac_unk_le_0.20"], vals, stated):
        if not close(got, exp, 0.00015):
            fails.append(f"completeness.{label}.{name}: {got} != {exp}")

# --- Exclusions v0.2 ---
ex = REV["exclusion_lists"]
if ex["D_GE4"]["n_excluded_valid"] != 71 or ex["FAT"]["n_excluded_valid"] != 225:
    fails.append("exclusion totals mismatch")
if ex["D_GE4"]["by_reason"] != {"flag_b": 42, "unk_gt20": 32}:
    fails.append(f"D_GE4 exclusion reasons: {ex['D_GE4']['by_reason']}")
if ex["FAT"]["by_reason"] != {"flag_b": 41, "unk_gt20": 120, "total_lt20": 90}:
    fails.append(f"FAT exclusion reasons: {ex['FAT']['by_reason']}")
for phrase in ["71 D_GE4 country-years in 29 countries", "225 FAT country-years in 31 countries",
               "42 with a break-in-series flag, 32 with an unknown share above 20%",
               "41 with a break-in-series flag, 120 with an unknown share above 20%, 90 with fewer than 20"]:
    expect_text(phrase)
for phrase in ["0.45% (maximum 6.24%)", "0.00% (maximum 11.76%)", "0.47% and 2.30%", "19.60% and 20.00%"]:
    expect_text(phrase)
tm = REV["total_denominator_main"]
if not (close(tm["D_GE4"]["fat_unk"]["y2024_median"], 0.0045) and close(tm["D_GE4"]["fat_unk"]["y2024_max"], 0.0624)
        and close(tm["FAT"]["fat_unk"]["y2024_median"], 0.0) and close(tm["FAT"]["fat_unk"]["y2024_max"], 0.1176)
        and close(tm["D_GE4"]["fat_unk"]["pooled_median"], 0.0047) and close(tm["D_GE4"]["fat_unk"]["pooled_max"], 0.196)
        and close(tm["FAT"]["fat_unk"]["pooled_median"], 0.023) and close(tm["FAT"]["fat_unk"]["pooled_max"], 0.2)):
    fails.append("total_denominator_main.fat_unk mismatch")

# --- 2024 cross-section: eight categories, all valid and main (stage 2) ---
y24 = RES["y2024"]
stated_2024 = {
    ("D_GE4", "main"): {"BP1": (8.19, 6.67, 9.67), "BP2": (1.21, 0.67, 1.68), "BP3": (5.48, 3.55, 10.16),
                         "BP4": (4.32, 3.58, 5.11), "BP5": (43.96, 39.83, 45.59), "BP6": (30.83, 27.93, 32.27),
                         "BP7": (2.86, 1.69, 4.47), "OTH": (0.20, 0.01, 0.45)},
    ("FAT", "main"): {"BP1": (23.47, 20.44, 26.09), "BP2": (0.0, 0.0, 2.90), "BP3": (1.22, 0.0, 1.75),
                       "BP4": (13.39, 7.37, 17.36), "BP5": (1.39, 0.0, 2.63), "BP6": (1.92, 0.0, 2.22),
                       "BP7": (49.84, 40.87, 57.89), "OTH": (0.0, 0.0, 1.45)},
}
for (sev, grp), cats in stated_2024.items():
    rec = y24[sev][grp]
    for cat, (med, q1, q3) in cats.items():
        r = rec[cat]
        if not (close(r["median"], med / 100, 0.00015) and close(r["q1"], q1 / 100, 0.00015)
                and close(r["q3"], q3 / 100, 0.00015)):
            fails.append(f"y2024 {sev} {grp} {cat}: {r} vs ({med},{q1},{q3})")

# --- 2024 TOTAL-denominator main sample (additional JSON + revision) ---
add24 = ADD["y2024_main_total"]
for sev, grp, cols in (("D_GE4", "D_GE4", 4), ("FAT", "FAT", 7)):
    if add24[grp]["n"] != (27 if grp == "D_GE4" else 14):
        fails.append(f"add y2024 n mismatch {grp}: {add24[grp]['n']}")
    for cat in ["BP1", "BP2", "BP3", "BP4", "BP5", "BP6", "BP7", "OTH"]:
        r = add24[grp][cat]
        s = f"{r['median']*100:.2f}% ({r['q1']*100:.2f}–{r['q3']*100:.2f})"
        # exact format check only for representative cells (en dash vs hyphen in Q1-Q3)
        if cat in ("BP5",) and sev == "D_GE4":
            expect_text("43.30% (38.24–45.36)")
        if cat in ("BP7",) and sev == "FAT":
            expect_text("47.93% (40.00–57.89)")
# compare y2024 main TOTAL medians with revision total_denominator_main
for sev, cat, val in [("D_GE4", "BP5", 0.4396 - 0.0066), ("FAT", "BP7", 0.4793), ("FAT", "BP1", 0.2329), ("FAT", "BP4", 0.1281)]:
    if not close(add24[sev][cat]["median"], val, 0.00015):
        fails.append(f"add24 {sev} {cat}: {add24[sev][cat]['median']} vs {val}")
for sev, cat in [("D_GE4", "BP5"), ("D_GE4", "BP6"), ("D_GE4", "BP1"), ("FAT", "BP7"), ("FAT", "BP1"), ("FAT", "BP4")]:
    if not close(add24[sev][cat]["median"], tm[sev]["y2024"][cat]["median"], 0.00015):
        fails.append(f"add24 vs revision {sev} {cat}: {add24[sev][cat]['median']} vs {tm[sev]['y2024'][cat]['median']}")

# --- Total-denominator main text phrases ---
for phrase in [
    "43.30% (bootstrap 95% CI 40.11–45.34)", "30.69% (27.74–31.88)", "8.13% (7.18–9.02)",
    "47.93% (40.00–60.00)", "23.29% (18.75–27.45)", "12.81% (7.78–17.65)",
    "0.06 to 1.91 percentage points",
]:
    expect_text(phrase)
if not (close(tm["D_GE4"]["y2024"]["BP5"]["ci95_cluster"][0], 0.4011) and close(tm["D_GE4"]["y2024"]["BP5"]["ci95_cluster"][1], 0.4534)
        and close(tm["FAT"]["y2024"]["BP7"]["ci95_cluster"][0], 0.4) and close(tm["FAT"]["y2024"]["BP7"]["ci95_cluster"][1], 0.6)):
    fails.append("revision y2024 total CI mismatch")

# --- Annual table (Table 3) TOTAL-denominator column check ---
annual_total = ADD["annual_main_total"]
am = RES["annual_medians"]
# locate Table 3 block
t3_start = TXT.index("### Table 3.")
t3_end = TXT.index("### Table 4.")
t3_block = TXT[t3_start:t3_end]
rows_by_year = {}
for line in t3_block.splitlines():
    if line.startswith("| ") and re.match(r"\| (200[89]|201\d|202[1-4]) \|", line):
        cells = [x.strip() for x in line.strip("|").split("|")]
        rows_by_year[cells[0]] = cells
if len(rows_by_year) != 16:
    fails.append(f"Table 3 rows parsed: {len(rows_by_year)} (expected 16)")
for yr in range(2008, 2025):
    if yr == 2020:
        continue
    cells = rows_by_year.get(str(yr))
    if not cells:
        fails.append(f"Table 3 missing year {yr}")
        continue
    g = am["D_GE4"][str(yr)]
    ft = am["FAT"][str(yr)]
    gt = annual_total["D_GE4"][str(yr)]
    ftt = annual_total["FAT"][str(yr)]
    exp = [
        str(yr), str(g["n"]), f"{g['BP5']*100:.2f}%", f"{gt['BP5']*100:.2f}%",
        f"{g['BP6']*100:.2f}%", f"{g['BP1']*100:.2f}%", f"{g['BP7']*100:.2f}%",
        str(ft["n"]), f"{ft['BP7']*100:.2f}%", f"{ftt['BP7']*100:.2f}%",
        f"{ft['BP1']*100:.2f}%", f"{ft['BP4']*100:.2f}%",
    ]
    if [c.replace("−", "-") for c in cells] != [e.replace("−", "-") for e in exp]:
        fails.append(f"Table 3 row {yr} mismatch:\n  got {cells}\n  exp {exp}")

# --- Pooled main & bootstrap (stage 2) ---
pm = RES["pooled_main"]
stated_pooled = {
    ("D_GE4", "BP1"): (8.25,), ("D_GE4", "BP2"): (1.33,), ("D_GE4", "BP3"): (5.23,), ("D_GE4", "BP4"): (4.28,),
    ("D_GE4", "BP5"): (44.24,), ("D_GE4", "BP6"): (29.36,), ("D_GE4", "BP7"): (2.58,), ("D_GE4", "OTH"): (0.21,),
    ("FAT", "BP1"): (27.47,), ("FAT", "BP2"): (1.55,), ("FAT", "BP3"): (0.0,), ("FAT", "BP4"): (15.71,),
    ("FAT", "BP5"): (0.0,), ("FAT", "BP6"): (1.13,), ("FAT", "BP7"): (43.33,), ("FAT", "OTH"): (0.0,),
}
for (sev, cat), (med,) in stated_pooled.items():
    r = pm[sev][cat]
    if not close(r["median"], med / 100, 0.00015):
        fails.append(f"pooled {sev} {cat}: {r['median']} vs {med/100}")
for sev, val in (("D_GE4", (0.4424, 0.4233, 0.4561)), ("FAT", (0.4333, 0.4068, 0.4925))):
    b = REV["bootstrap_eight_denominator"][sev]["pooled"]["BP5" if sev == "D_GE4" else "BP7"]
    if not (close(b[2], val[0], 0.00015) and close(b[0], val[1], 0.00015) and close(b[1], val[2], 0.00015)):
        fails.append(f"revision pooled bootstrap {sev}: {b} vs {val}")

# --- Paired 2015-2024 tests (revision) ---
p = REV["paired_2015_2024"]
dg, ft = p["D_GE4"]["body"], p["FAT"]["body"]
if p["D_GE4"]["n_paired"] != 27 or p["FAT"]["n_paired"] != 14:
    fails.append("paired n mismatch")
for cat, med, up, down, wil, pmed in [
    ("BP5", -1.15, 10, 17, 0.0345, 0.0596), ("BP6", 1.53, 24, 3, 0.0003, 0.0004),
    ("BP1", 0.14, 15, 12, 0.7731, 0.689), ("BP4", -0.02, 12, 15, 1.0, 0.8397),
    ("BP7", 0.23, 16, 10, 0.0865, 0.2788), ("BP2", -0.27, 5, 22, 0.0004, 0.001),
    ("BP3", -0.15, 13, 14, 0.442, 0.6821), ("OTH", 0.0, 12, 13, 0.5098, 1.0),
]:
    r = dg[cat]
    if not (close(r["median"], med / 100, 0.00015) and r["n_up"] == up and r["n_down"] == down
            and close(r["wilcoxon"]["p_two_sided"], wil, 0.0001) and close(r["permutation_median"]["p_two_sided"], pmed, 0.0001)):
        fails.append(f"paired D_GE4 {cat} mismatch: {r}")
for cat, med, up, down, wil, permmean, pmed, sign in [
    ("BP7", 5.46, 10, 4, 0.0258, 0.0208, 0.0564, 0.1796), ("BP1", -1.07, 5, 9, 0.1578, 0.1267, 0.3013, 0.424),
    ("BP4", -2.11, 6, 8, 0.4326, 0.5192, 0.317, 0.7905), ("BP5", 0.02, 7, 5, 0.3076, 0.3077, 0.7732, 0.7744),
    ("BP6", 0.0, 6, 5, 0.7897, 0.7158, 1.0, 1.0), ("BP2", -1.95, 2, 11, 0.0277, 0.0286, 0.0414, 0.0225),
    ("BP3", 0.0, 4, 5, 0.2135, 0.2023, 1.0, 1.0), ("OTH", 0.0, 4, 3, 0.499, 0.9539, 1.0, 1.0),
]:
    r = ft[cat]
    if not (close(r["median"], med / 100, 0.00015) and r["n_up"] == up and r["n_down"] == down
            and close(r["wilcoxon"]["p_two_sided"], wil, 0.0001) and close(r["permutation"]["p_two_sided"], permmean, 0.0001)
            and close(r["permutation_median"]["p_two_sided"], pmed, 0.0001) and close(r["sign_test"]["p_two_sided"], sign, 0.0001)):
        fails.append(f"paired FAT {cat} mismatch: {r}")
for phrase in ["p = 0.0003", "p = 0.0004", "p = 0.0345", "p = 0.0596", "0.3132",
               "p = 0.0258", "p = 0.0208", "0.0564", "0.1796", "p = 0.0277"]:
    expect_text(phrase)

# --- FAT minus D_GE4 (stage 2 + revision) ---
fm = RES["fat_minus_ge4"]
if fm["pooled"]["n_pairs"] != 254 or fm["pooled"]["n_countries"] != 25 or fm["y2024"]["n_pairs"] != 12:
    fails.append("fat_minus_ge4 n mismatch")
fmr = REV["fat_minus_ge4"]
for cat, med, up in [("BP7", 41.07, 247), ("BP1", 17.39, 249), ("BP4", 11.12, 241), ("BP2", 0.10, 130),
                     ("BP3", -3.28, 32), ("BP5", -43.33, 2), ("BP6", -28.68, 2), ("OTH", 0.0, 111)]:
    r = fmr["pooled"]["body"][cat]
    if not (close(r["year_level_median"], med / 100, 0.00015) and r["year_level_up"] == up):
        fails.append(f"rev pooled {cat}: {r}")
for cat in ["BP7", "BP1", "BP4", "BP5", "BP6", "BP3"]:
    r = fmr["pooled"]["body"][cat]
    if not (r["wilcoxon_country"]["p_two_sided"] < 0.001 and r["permutation_median_country"]["p_two_sided"] <= 0.0015):
        fails.append(f"rev pooled country test {cat}: {r['wilcoxon_country']} {r['permutation_median_country']}")
for cat, med, up in [("BP7", 47.65, 12), ("BP1", 16.24, 12), ("BP4", 9.72, 12), ("BP2", -0.50, 5),
                     ("BP3", -2.85, 1), ("BP5", -41.09, 0), ("BP6", -30.52, 0), ("OTH", 0.0, 5)]:
    r = fmr["y2024"]["body"][cat]
    if not (close(r["median"], med / 100, 0.00015) and r["n_up"] == up):
        fails.append(f"rev y2024 {cat}: {r}")
for cat in ["BP7", "BP1", "BP4", "BP5", "BP6"]:
    r = fmr["y2024"]["body"][cat]
    if not (close(r["wilcoxon"]["p_two_sided"], 0.0022, 0.0001) and close(r["permutation"]["p_two_sided"], 0.0009, 0.0001)
            and 0.0158 <= r["permutation_median"]["p_two_sided"] <= 0.0163):
        fails.append(f"rev y2024 test {cat}: {r}")
if not (close(fmr["pooled"]["body"]["BP7"]["country_mean_median"], 0.4084) and close(fmr["pooled"]["body"]["BP5"]["country_mean_median"], -0.4322)
        and close(fmr["pooled"]["body"]["BP6"]["country_mean_median"], -0.2824)):
    fails.append("rev country mean medians mismatch")

# --- TOTAL-denominator paired differences (additional JSON + table + text) ---
pt = ADD["paired_fat_minus_ge4_total"]
if pt["pooled"]["n_pairs"] != 254 or pt["pooled"]["n_countries"] != 25 or pt["y2024"]["n_pairs"] != 12:
    fails.append("total paired diff n mismatch")
for grp, cat, val in [("pooled", "BP7", 38.53), ("pooled", "BP1", 15.92), ("pooled", "BP4", 10.09),
                      ("pooled", "BP5", -43.07), ("pooled", "BP6", -28.58), ("y2024", "BP7", 45.74),
                      ("y2024", "BP1", 15.20), ("y2024", "BP4", 9.16), ("y2024", "BP5", -41.02), ("y2024", "BP6", -30.09)]:
    if not close(pt[grp]["body"][cat]["median"], val / 100, 0.00015):
        fails.append(f"total paired diff {grp} {cat}: {pt[grp]['body'][cat]['median']} vs {val/100}")
for phrase in ["+38.53", "+15.92", "+10.09", "−43.07", "−28.58", "+45.74", "+15.20", "+9.16", "−41.02", "−30.09",
               "34.83–46.89", "14.14–19.38", "6.69–13.00", "−45.31 to −40.10", "−29.51 to −27.42",
               "36.31–58.19", "12.15–17.37", "4.15–14.40", "−43.74 to −39.31", "−34.10 to −29.18"]:
    expect_text(phrase)

# --- Sensitivity (stage 2) ---
sm = RES["sensitivity"]["fat_min_count"]
for k, (pn, p7, p1, yn, y7, y1) in {
    "0": (351, 43.33, 26.83, 20, 50.93, 23.47), "10": (310, 44.83, 26.34, 16, 52.44, 23.47),
    "20": (276, 43.33, 27.47, 14, 49.84, 23.47), "30": (230, 43.33, 27.78, 13, 51.85, 23.68),
    "50": (164, 44.17, 26.91, 9, 53.02, 23.68), "100": (103, 45.10, 26.83, 5, 53.02, 23.26),
}.items():
    r = sm[k]
    if not (r["pooled_n"] == pn and close(r["pooled"]["BP7"], p7 / 100, 0.00015)
            and close(r["pooled"]["BP1"], p1 / 100, 0.00015)
            and r["y2024_n"] == yn and close(r["y2024"]["BP7"], y7 / 100, 0.00015)
            and close(r["y2024"]["BP1"], y1 / 100, 0.00015)):
        fails.append(f"sensitivity fat_min {k} mismatch: {r}")
su = RES["sensitivity"]["unk_threshold"]
for k, (gpn, gpm, gyn, gym, fyn, fym) in {
    "0.1": (432, 44.26, 27, 43.96, 13, 51.85), "0.2": (437, 44.24, 27, 43.96, 14, 49.84),
    "0.3": (449, 44.14, 28, 43.72, 16, 49.84), "0.5": (450, 44.13, 28, 43.72, 18, 47.60),
    "1.0": (466, 44.24, 30, 43.72, 22, 47.60),
}.items():
    r = su[k]
    if not (r["ge4_pooled_n"] == gpn and close(r["ge4_pooled_BP5"], gpm / 100, 0.00015)
            and r["ge4_2024_n"] == gyn and close(r["ge4_2024_BP5"], gym / 100, 0.00015)
            and r["fat_2024_n"] == fyn and close(r["fat_2024_BP7"], fym / 100, 0.00015)):
        fails.append(f"sensitivity unk {k} mismatch: {r}")
sb = RES["sensitivity"]["flag_b"]
for sev, exp in (("D_GE4", (476, 44.16, 437, 44.24)), ("FAT", (300, 43.33, 276, 43.33))):
    r = sb[sev]
    if not (r["incl_pooled_n"] == exp[0] and close(r["incl_pooled"], exp[1] / 100, 0.00015)
            and r["excl_pooled_n"] == exp[2] and close(r["excl_pooled"], exp[3] / 100, 0.00015)):
        fails.append(f"sensitivity flag_b {sev} mismatch: {r}")
y20 = RES["sensitivity"]["year_2020"]
if not (y20["D_GE4"]["n_countries"] == 28 and close(y20["D_GE4"]["medians"]["BP5"], 0.4377)
        and close(y20["D_GE4"]["medians"]["BP6"], 0.3077) and close(y20["D_GE4"]["medians"]["BP1"], 0.0797)):
    fails.append(f"sensitivity 2020 D_GE4 mismatch: {y20['D_GE4']}")
if not (y20["FAT"]["n_countries"] == 16 and close(y20["FAT"]["medians"]["BP7"], 0.48)
        and close(y20["FAT"]["medians"]["BP1"], 0.2453) and close(y20["FAT"]["medians"]["BP4"], 0.1501)):
    fails.append(f"sensitivity 2020 FAT mismatch: {y20['FAT']}")
td = RES["sensitivity"]["total_denominator_2024"]
for sev, cat, val in [("D_GE4", "BP5", 43.30), ("D_GE4", "BP6", 30.69), ("D_GE4", "BP1", 8.13),
                      ("FAT", "BP7", 47.93), ("FAT", "BP1", 23.29), ("FAT", "BP4", 12.81)]:
    if not close(td[sev][cat]["median"], val / 100, 0.00015):
        fails.append(f"total_denominator_2024 {sev} {cat}: {td[sev][cat]}")

# --- Pooled TOTAL denominator (revision) ---
if not (close(tm["D_GE4"]["pooled"]["BP5"]["median"], 0.4361) and close(tm["FAT"]["pooled"]["BP7"]["median"], 0.4071)
        and close(tm["FAT"]["pooled"]["BP1"]["median"], 0.2538) and close(tm["FAT"]["pooled"]["BP4"]["median"], 0.1464)):
    fails.append("pooled total denominator mismatch")
for phrase in ["43.61%", "40.71%"]:
    expect_text(phrase)

# --- EU-27 benchmark ---
eu = RES["eu27_benchmark"]
if not (close(eu["2023"]["D_GE4"]["share8"]["BP5"], 0.4338) and close(eu["2023"]["D_GE4"]["share_total"]["BP5"], 0.4246)
        and close(eu["2023"]["D_GE4"]["share8"]["BP6"], 0.3003) and close(eu["2023"]["D_GE4"]["share_total"]["BP6"], 0.2939)
        and close(eu["2023"]["FAT"]["share8"]["BP7"], 0.4455) and close(eu["2023"]["FAT"]["share_total"]["BP7"], 0.3314)
        and close(eu["2023"]["FAT"]["share8"]["BP1"], 0.2956) and close(eu["2023"]["FAT"]["share_total"]["BP1"], 0.2200)):
    fails.append("eu27 2023 mismatch")
if not (eu["2023"]["FAT"]["total"] == 2996 and eu["2023"]["FAT"]["unk"] == 767):
    fails.append("eu27 2023 unknown weight mismatch")
if not (close(eu["2024"]["D_GE4"]["share8"]["BP5"], 0.4341) and close(eu["2024"]["D_GE4"]["share_total"]["BP5"], 0.4241)
        and close(eu["2024"]["FAT"]["share8"]["BP7"], 0.4436) and close(eu["2024"]["FAT"]["share_total"]["BP7"], 0.3287)
        and close(eu["2024"]["FAT"]["share8"]["BP1"], 0.2769) and close(eu["2024"]["FAT"]["share_total"]["BP1"], 0.2052)):
    fails.append("eu27 2024 mismatch")
if not (eu["2024"]["FAT"]["total"] == 3027 and eu["2024"]["FAT"]["unk"] == 785
        and close(eu["2024"]["FAT"]["unk"] / eu["2024"]["FAT"]["total"], 0.2593, 0.0005)):
    fails.append(f"eu27 2024 unknown weight mismatch: {eu['2024']['FAT']}")
for phrase in ["EU-27", "25.93% (785 of 3,027)", "25.6% of fatal counts coded as unknown body part (767 of 2,996)", "27.69% and 20.52%"]:
    expect_text(phrase)

# --- Citation order and reference count ---
cites = []
refs_start = TXT.index("## References")
for mm in re.finditer(r"\[(\d+(?:[,–-]\s*\d+)*)\]", TXT[:refs_start]):
    for part in re.split(r"[, ]+", mm.group(1)):
        part = part.strip()
        if not part:
            continue
        if "–" in part or "-" in part:
            a, b = re.split(r"[–-]", part)
            cites.extend(range(int(a), int(b) + 1))
        else:
            cites.append(int(part))
seen = []
for cnum in cites:
    if cnum not in seen:
        seen.append(cnum)
print("first-appearance order:", seen)
N_REFS = 16
if seen != list(range(1, N_REFS + 1)):
    fails.append(f"citation first-appearance order not 1..{N_REFS}: {seen}")
refs_block = TXT[refs_start:]
if len(re.findall(r"^\d+\. ", refs_block, re.M)) != N_REFS:
    fails.append("reference count mismatch")
ih = re.findall(r"Ind Health", refs_block)
print("Industrial Health self-citations:", len(ih))
if not (2 <= len(ih) <= 3):
    fails.append(f"Industrial Health self-citation count {len(ih)} not in 2..3")
if "2 Industrial Health self-citations" not in TXT:
    fails.append("header self-citation count phrase missing/incorrect")

# --- Required phrases ---
for phrase in [
    "Table S1", "country-cluster", "Wilcoxon signed-rank", "sign-flip permutation",
    "43.96%", "30.83%", "8.19%", "49.84%", "23.47%", "13.39%", "41.07", "17.39",
    "43.33", "1.53 percentage points", "24 of 27 paired countries", "49.84% to 53.02%",
    "14 countries", "27 countries", "254 paired country-years", "437 non-fatal country-years",
    "276 fatal country-years in 27 countries",
]:
    expect_text(phrase)


# --- Submission-version specific assertions ---
SUBMISSION_EXTRA = [
    "Submission version (v0.2)",
    "Chengxuan WANG1)",
    "School of Safety Engineering, China University of Mining and Technology, Xuzhou 221116, Jiangsu, China",
    "16263597@cumt.edu.cn",
    "ORCID: 0009-0002-9609-2968",
    "Ethics approval and consent to participate:** Not applicable",
    "Consent for publication:** Not applicable (no individual-level data)",
    "Availability of data and materials:** Eurostat ESAW table hsw_mi06 (DOI 10.2908/HSW_MI06",
    "https://github.com/wangchengxuanjunhui/eurostat-esaw-body-part-share",
    "Competing interests:** The author declares no competing interests",
    "Funding:** This research received no specific grant",
    "Authors' contributions:** C.W. designed the study",
    "Acknowledgements:** None",
    "Use of artificial intelligence or AI-assisted technologies:** An AI-based assistant",
    "Reporting guideline:** The study is reported in line with the STROBE statement [16]",
]
for phrase in SUBMISSION_EXTRA:
    expect_text(phrase)
for ph in ["[To be confirmed]", "[To be completed", "remove before submission", "DRAFT v0.2",
           "internal review draft", "will be deposited", "to be finalised"]:
    if ph in TXT:
        fails.append(f"placeholder left: {ph}")

print("FAILS:", len(fails))
for f in fails:
    print(" -", f)
raise SystemExit(1 if fails else 0)
