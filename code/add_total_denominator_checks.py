# -*- coding: utf-8 -*-
"""Compute TOTAL-denominator additions for Manuscript v0.2 from Table_S1_country_year_full.csv.

Outputs additional_total_denominator.json used by check_numbers_v02.py.
Offline only; stdlib only.
"""
import csv
import json
import random
import statistics as st
from pathlib import Path

BASE = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\阶段2-Eurostat伤害部位")
OUT = BASE / "additional_total_denominator.json"
SEED = 20261223
B = 2000
CATS = ["BP1", "BP2", "BP3", "BP4", "BP5", "BP6", "BP7", "OTH"]


def q1q3(v):
    sv = sorted(v)
    n = len(sv)
    return round(sv[int(0.25 * (n - 1))], 4), round(sv[int(0.75 * (n - 1))], 4)


def quant(v, p):
    sv = sorted(v)
    return round(sv[int(p * (len(sv) - 1))], 4)


rows = []
with open(BASE / "Table_S1_country_year_full.csv", encoding="utf-8-sig") as f:
    for r in csv.DictReader(f):
        rows.append(r)


def num(x):
    return float(x) if x not in ("", None) else None


def int_flag(x):
    return int(float(x)) if x not in ("", None) else 0


# sanity: 527 rows
assert len(rows) == 527, len(rows)


def main_rows(sev):
    if sev == "D_GE4":
        return [r for r in rows if int_flag(r["main_ge4"]) == 1]
    return [r for r in rows if int_flag(r["main_fat"]) == 1]


# --- 1. 2024 main-sample TOTAL-denominator medians (Q1-Q3) ---
y2024_main_total = {}
for sev, tag in (("D_GE4", "ge4"), ("FAT", "fat")):
    rs = [r for r in main_rows(sev) if r["year"] == "2024"]
    y2024_main_total[sev] = {"n": len(rs)}
    for c in CATS:
        vals = [num(r[f"shareT_{c.lower()}_{tag}"]) for r in rs]
        vals = [v for v in vals if v is not None]
        med = round(st.median(vals), 4)
        q1, q3 = q1q3(vals)
        y2024_main_total[sev][c] = {"median": med, "q1": q1, "q3": q3, "n": len(vals)}

# --- 2. annual main-sample medians, TOTAL denominator ---
annual_main_total = {"D_GE4": {}, "FAT": {}}
for sev, tag, cats in (("D_GE4", "ge4", ["BP5", "BP6", "BP1", "BP7"]),
                       ("FAT", "fat", ["BP7", "BP1", "BP4"])):
    for yr in range(2008, 2025):
        rs = [r for r in main_rows(sev) if int(r["year"]) == yr]
        rec = {"n": len(rs)}
        for c in cats:
            vals = [num(r[f"shareT_{c.lower()}_{tag}"]) for r in rs]
            rec[c] = round(st.median(vals), 4) if vals else None
        annual_main_total[sev][str(yr)] = rec

# --- 3. paired FAT-D_GE4 TOTAL-denominator differences (pooled & 2024) ---
pairs = []
for r in rows:
    if int_flag(r["main_ge4"]) == 1 and int_flag(r["main_fat"]) == 1:
        pairs.append(r)
pooled00 = pairs
y2024_pairs = [r for r in pairs if r["year"] == "2024"]


def cluster_boot_median(groups, seed=SEED, B=B):
    countries = sorted(groups)
    n = len(countries)
    rng = random.Random(seed)
    out = []
    for _ in range(B):
        pick = [countries[rng.randrange(n)] for _ in range(n)]
        vals = []
        for g in pick:
            vals.extend(groups[g])
        out.append(st.median(vals))
    out.sort()
    return [quant(out, 0.025), quant(out, 0.975)]


def diff_summary(ps):
    rec = {"n_pairs": len(ps), "n_countries": len(set(r["geo"] for r in ps)), "body": {}}
    for c in CATS:
        diffs = []
        groups = {}
        for r in ps:
            v = num(r[f"shareT_{c.lower()}_fat"]) - num(r[f"shareT_{c.lower()}_ge4"])
            diffs.append(v)
            groups.setdefault(r["geo"], []).append(v)
        q1, q3 = q1q3(diffs)
        ci = cluster_boot_median(groups)
        rec["body"][c] = {
            "n": len(diffs),
            "median": round(st.median(diffs), 4),
            "q1": q1,
            "q3": q3,
            "ci95_cluster": ci,
            "n_up": sum(1 for x in diffs if x > 0),
            "n_down": sum(1 for x in diffs if x < 0),
        }
    return rec


pair_total = {"pooled": diff_summary(pooled00), "y2024": diff_summary(y2024_pairs)}

# --- 4. FAT main-sample unknown share stats (check against revision JSON) ---
unk_main = {}
for sev, tag in (("D_GE4", "ge4"), ("FAT", "fat")):
    rs = main_rows(sev)
    r24 = [r for r in rs if r["year"] == "2024"]
    u24 = [num(r[f"unk_share_{tag}"]) for r in r24]
    up = [num(r[f"unk_share_{tag}"]) for r in rs]
    unk_main[sev] = {
        "y2024_median": round(st.median(u24), 4),
        "y2024_max": round(max(u24), 4),
        "pooled_median": round(st.median(up), 4),
        "pooled_max": round(max(up), 4),
    }

out = {
    "generated": "2026-12-24",
    "seed": SEED,
    "bootstrap_B": B,
    "source": "Table_S1_country_year_full.csv",
    "y2024_main_total": y2024_main_total,
    "annual_main_total": annual_main_total,
    "paired_fat_minus_ge4_total": pair_total,
    "unk_main": unk_main,
}
OUT.write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")

print("wrote", OUT)
print("y2024 D_GE4 main total:", {c: y2024_main_total["D_GE4"][c]["median"] for c in CATS})
print("y2024 FAT main total:", {c: y2024_main_total["FAT"][c]["median"] for c in CATS})
print("pooled pairs:", pair_total["pooled"]["n_pairs"], pair_total["pooled"]["n_countries"])
for c in CATS:
    b = pair_total["pooled"]["body"][c]
    print("pooled", c, b["median"], b["q1"], b["q3"], b["ci95_cluster"], b["n_up"], "/", b["n"])
print("2024 pairs:", pair_total["y2024"]["n_pairs"])
for c in CATS:
    b = pair_total["y2024"]["body"][c]
    print("2024", c, b["median"], b["q1"], b["q3"], b["ci95_cluster"], b["n_up"], "/", b["n"])
print("unk_main", unk_main)
print("annual 2008/2015/2024 D_GE4:", {y: annual_main_total["D_GE4"][y] for y in ("2008", "2015", "2024")})
print("annual 2008/2015/2024 FAT:", {y: annual_main_total["FAT"][y] for y in ("2008", "2015", "2024")})
