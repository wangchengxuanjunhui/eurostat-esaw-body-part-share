# -*- coding: utf-8 -*-
"""round-008 候选 1 · ESAW 伤害部位构成与严重度梯度（hsw_mi06）阶段 1 数据核查。

只读 Eurostat dissemination API，原始响应缓存 _cache/，结果写 stage1_bodypart_check.json。
核查：
  1. 维度、时间范围、bodypart / severity 标签、unit、nace_r2；
  2. 2015–2024（或实际可用年份）国家年覆盖（NR，severity TOTAL/D_GE4/FAT）；
  3. 八类部位合计与 TOTAL 的覆盖比、UNK 份额；
  4. 2024 年各部位份额（D_GE4 与 FAT）：中位、IQR、最小最大国家；
  5. 2015→2024 同国配对份额变化；
  6. 2024 年 FAT/D_GE4 TOTAL 计数分布与最低门槛；
  7. status 旗标逐年统计；
  8. 2024 年逐国 D_GE4/FAT 主要部位份额与排序。
"""
import json, urllib.request, urllib.parse, collections, statistics as st
from pathlib import Path

HERE = Path(__file__).resolve().parent
CACHE = HERE / "_cache"
OUT = HERE / "stage1_bodypart_check.json"
CACHE.mkdir(exist_ok=True)

BODY = ["BP1", "BP2", "BP3", "BP4", "BP5", "BP6", "BP7", "OTH"]
ALL_BODY = BODY + ["TOTAL", "UNK"]
SEV = ["TOTAL", "D_GE4", "FAT"]


def ea(ds, params, tag=None):
    if tag and (CACHE / (tag + ".json")).exists():
        return json.loads((CACHE / (tag + ".json")).read_bytes().decode("utf-8"))
    q = {"format": "JSON", "lang": "EN"}
    q.update(params)
    url = "https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/%s?%s" % (
        ds, urllib.parse.urlencode(q, doseq=True))
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=180) as r:
        raw = r.read()
    if tag:
        (CACHE / (tag + ".json")).write_bytes(raw)
    return json.loads(raw.decode("utf-8"))


def unpack(d):
    ids = d["id"]; sizes = d["size"]
    strides = {}
    s = 1
    for dim in reversed(ids):
        strides[dim] = s
        s *= sizes[ids.index(dim)]
    rev = {}
    for dim in ids:
        cat = d["dimension"][dim]["category"]
        idx = cat.get("index", {})
        if isinstance(idx, list):
            idx = {k: i for i, k in enumerate(idx)}
        rev[dim] = {i: n for n, i in idx.items()}
    rows = []
    for k, v in d.get("value", {}).items():
        pos = int(k)
        rec = {dim: rev[dim][pos // strides[dim] % sizes[ids.index(dim)]] for dim in ids}
        rows.append((pos, rec, v))
    return rows


def is_country(g):
    return len(g) == 2 and g.isalpha() and g.isupper()


def q1q3(vals):
    sv = sorted(vals); n = len(sv)
    if n == 0:
        return None, None
    return round(sv[int(0.25 * (n - 1))], 4), round(sv[int(0.75 * (n - 1))], 4)


def med(vals):
    return round(st.median(vals), 4) if vals else None


def main():
    out = {"generated": "2026-12-24", "source": "Eurostat dissemination API (JSON-stat 2.0), hsw_mi06"}

    # ---------- 1. 主查询：NR, 全部 bodypart, 三 severity, 全部可用年份 ----------
    d = ea("hsw_mi06", {
        "unit": "NR", "severity": SEV, "bodypart": ALL_BODY,
        "nace_r2": "A_C-N"}, "hsw_mi06_NR_all")
    body_lbl = d["dimension"]["bodypart"]["category"].get("label", {})
    sev_lbl = d["dimension"]["severity"]["category"].get("label", {})
    time_cat = d["dimension"]["time"]["category"]
    time_idx = time_cat.get("index", {})
    if isinstance(time_idx, list):
        time_idx = {k: i for i, k in enumerate(time_idx)}
    years = sorted(time_idx, key=lambda k: time_idx[k])
    out["dataset"] = {
        "id": d.get("extension", {}).get("id"),
        "label": d.get("label"),
        "updated": d.get("updated"),
        "doi": "10.2908/HSW_MI06",
        "dimensions": d["id"],
        "sizes": d["size"],
        "years_returned": years,
        "severity_labels_returned": sev_lbl,
        "bodypart_labels": {k: body_lbl.get(k) for k in ALL_BODY},
        "nace_label": d["dimension"]["nace_r2"]["category"].get("label", {}),
        "geo_labels": {k: v for k, v in d["dimension"]["geo"]["category"].get("label", {}).items()
                       if is_country(k)},
    }

    rows = unpack(d)
    data = collections.defaultdict(dict)   # (geo, time, severity) -> bodypart -> value
    for _pos, rec, v in rows:
        g = rec["geo"]
        if is_country(g):
            data[(g, rec["time"], rec["severity"])][rec["bodypart"]] = float(v)

    status = d.get("status") or {}
    pos2rec = {p: rec for p, rec, _ in rows}
    flag_year = collections.Counter()
    flag_geo_year = collections.defaultdict(set)
    country_status = 0
    agg_status = 0
    for k, fl in status.items():
        rec = pos2rec[int(k)]
        if is_country(rec["geo"]):
            country_status += 1
            flag_year[(rec["time"], fl)] += 1
            flag_geo_year[fl].add((rec["geo"], rec["time"]))
        else:
            agg_status += 1
    out["status_flags"] = {
        "total_status_cells": len(status),
        "country_status_cells": country_status,
        "agg_status_cells": agg_status,
        "by_flag_country_cells": {fl: len(v) for fl, v in sorted(flag_geo_year.items())},
        "by_year_flag": {"%s|%s" % k: v for k, v in sorted(flag_year.items())},
    }

    # ---------- 2. 覆盖与份额 ----------
    yrs_int = [int(y) for y in years]
    y_first, y_last = str(min(yrs_int)), str(max(yrs_int))
    cov = {}
    per_year_share = collections.defaultdict(list)  # (year,severity) -> [(geo, shares dict)]

    for sev in SEV:
        ratios = []
        unk_shares = []
        n_by_year = {}
        for y in years:
            n = 0
            for (g, t, s), dd in data.items():
                if s != sev or t != y:
                    continue
                total = dd.get("TOTAL")
                if total and total > 0:
                    n += 1
                eight = sum(dd.get(k, 0.0) or 0.0 for k in BODY)
                if total and total > 0:
                    ratios.append(eight / total)
                    unk_shares.append((dd.get("UNK", 0.0) or 0.0) / total)
                if eight > 0:
                    sh = {k: (dd.get(k, 0.0) or 0.0) / eight for k in BODY}
                    per_year_share[(t, s)].append((g, sh))
            n_by_year[y] = n
        out.setdefault("coverage", {})[sev] = {
            "n_country_years_with_TOTAL": len(ratios),
            "eight_over_total_median": med(ratios),
            "eight_over_total_q1": q1q3(ratios)[0],
            "eight_over_total_q3": q1q3(ratios)[1],
            "frac_ge_0.95": round(sum(1 for x in ratios if x >= 0.95) / len(ratios), 4) if ratios else None,
            "unk_share_median": med(unk_shares),
            "unk_share_q3": q1q3(unk_shares)[1],
            "n_by_year": n_by_year,
        }

    # ---------- 3. 2024 年份额（与 2015 对照） ----------
    def year_summary(y, sev, min_total=None):
        rows_y = per_year_share.get((y, sev), [])
        if min_total is not None:
            rows_y = [(g, sh) for g, sh in rows_y
                      if (data.get((g, y, sev), {}).get("TOTAL") or 0) >= min_total]
        summary = {}
        for k in BODY:
            vals = [sh[k] for _, sh in rows_y]
            summary[k] = {
                "median": med(vals), "q1": q1q3(vals)[0], "q3": q1q3(vals)[1],
                "min": round(min(vals), 4) if vals else None,
                "max": round(max(vals), 4) if vals else None,
                "min_geo": min(rows_y, key=lambda r: r[1][k])[0] if vals else None,
                "max_geo": max(rows_y, key=lambda r: r[1][k])[0] if vals else None,
            }
        ranked = sorted(BODY, key=lambda k: summary[k]["median"] or 0, reverse=True)
        return {"n_countries": len(rows_y), "ranked": ranked, "by_cat": summary,
                "shares": {g: {k: round(v, 4) for k, v in sh.items()} for g, sh in rows_y}}

    out["y_summary"] = {}
    for y in [y_first, "2015", "2020", y_last]:
        if y not in years:
            continue
        out["y_summary"][y] = {}
        for sev in ["D_GE4", "FAT"]:
            out["y_summary"][y][sev] = year_summary(y, sev)

    # 2024 FAT 且 TOTAL >= 20 的子集
    if y_last in years:
        out["y_last_fat_min20"] = year_summary(y_last, "FAT", min_total=20)
        out["y_last_ge4_min50"] = year_summary(y_last, "D_GE4", min_total=50)

    # ---------- 4. 具体部位的时间序列（中位） ----------
    trend = {}
    for sev in ["D_GE4", "FAT"]:
        trend[sev] = {}
        for y in years:
            rows_y = per_year_share.get((y, sev), [])
            if not rows_y:
                continue
            trend[sev][y] = {
                "n": len(rows_y),
                "BP5_median": med([sh["BP5"] for _, sh in rows_y]),
                "BP6_median": med([sh["BP6"] for _, sh in rows_y]),
                "BP7_median": med([sh["BP7"] for _, sh in rows_y]),
                "BP1_median": med([sh["BP1"] for _, sh in rows_y]),
                "BP4_median": med([sh["BP4"] for _, sh in rows_y]),
                "BP3_median": med([sh["BP3"] for _, sh in rows_y]),
            }
    out["trend_medians"] = trend

    # ---------- 5. 2015→2024 同国配对变化 ----------
    if y_first in years and y_last in years:
        pair = {}
        for sev in ["D_GE4", "FAT"]:
            s0 = {g: sh for g, sh in per_year_share.get((y_first, sev), [])}
            s1 = {g: sh for g, sh in per_year_share.get((y_last, sev), [])}
            common = sorted(set(s0) & set(s1))
            pair[sev] = {"n_paired": len(common), "countries": common}
            for k in ["BP5", "BP6", "BP7", "BP1", "BP4"]:
                diffs = [s1[g][k] - s0[g][k] for g in common]
                pair[sev][k] = {
                    "diff_median": med(diffs),
                    "n_up": sum(1 for d in diffs if d > 0),
                    "n_down": sum(1 for d in diffs if d < 0),
                }
        out["paired_first_last"] = {"y0": y_first, "y1": y_last, "by_sev": pair}
    if "2015" in years and y_last in years:
        pair15 = {}
        for sev in ["D_GE4", "FAT"]:
            s0 = {g: sh for g, sh in per_year_share.get(("2015", sev), [])}
            s1 = {g: sh for g, sh in per_year_share.get((y_last, sev), [])}
            common = sorted(set(s0) & set(s1))
            pair15[sev] = {"n_paired": len(common), "countries": common}
            for k in ["BP5", "BP6", "BP7", "BP1", "BP4"]:
                diffs = [s1[g][k] - s0[g][k] for g in common]
                pair15[sev][k] = {
                    "diff_median": med(diffs),
                    "n_up": sum(1 for d in diffs if d > 0),
                    "n_down": sum(1 for d in diffs if d < 0),
                }
        out["paired_2015_last"] = {"y0": "2015", "y1": y_last, "by_sev": pair15}

    # ---------- 6. 计数分布与门槛 ----------
    counts = {}
    for sev in ["D_GE4", "FAT"]:
        by_year = {}
        for y in [y_first, "2015", "2020", y_last]:
            if y not in years:
                continue
            tot = {}
            for (g, t, s), dd in data.items():
                if s == sev and t == y and dd.get("TOTAL") is not None:
                    tot[g] = dd["TOTAL"]
            vals = sorted(tot.values())
            by_year[y] = {
                "n": len(vals),
                "median": med(vals),
                "min": min(vals) if vals else None,
                "max": max(vals) if vals else None,
                "lt10": sum(1 for v in vals if v < 10),
                "lt20": sum(1 for v in vals if v < 20),
                "lt30": sum(1 for v in vals if v < 30),
                "lt50": sum(1 for v in vals if v < 50),
                "smallest": sorted(tot.items(), key=lambda kv: kv[1])[:6],
            }
        counts[sev] = by_year
    out["counts"] = counts

    # ---------- 7. 2024 逐国主要部位份额 ----------
    if y_last in years:
        out["country_last"] = {}
        for sev in ["D_GE4", "FAT"]:
            out["country_last"][sev] = {}
            for g, sh in per_year_share.get((y_last, sev), []):
                total = data.get((g, y_last, sev), {}).get("TOTAL")
                top = sorted(BODY, key=lambda k: sh[k], reverse=True)[:3]
                out["country_last"][sev][g] = {
                    "total": total,
                    "top3": [{"cat": k, "share": round(sh[k], 4)} for k in top],
                    "shares": {k: round(sh[k], 4) for k in BODY},
                }

    with open(OUT, "w", encoding="utf-8") as f:
        json.dump(out, f, ensure_ascii=False, indent=1)
    print("written", OUT)
    print("years", years[0], "-", years[-1], "n_years", len(years))
    print("updated", out["dataset"]["updated"])
    for sev in ["D_GE4", "FAT"]:
        c = out["coverage"][sev]
        print(sev, "n_TOTAL", c["n_country_years_with_TOTAL"],
              "ratio_med", c["eight_over_total_median"],
              "unk_med", c["unk_share_median"], "ge95", c["frac_ge_0.95"])
    for sev in ["D_GE4", "FAT"]:
        ys = out["y_summary"][y_last][sev]
        print(y_last, sev, "n", ys["n_countries"], "rank", ys["ranked"][:5])
        for k in ys["ranked"][:5]:
            print("   ", k, ys["by_cat"][k]["median"], ys["by_cat"][k]["q1"], ys["by_cat"][k]["q3"])
    print("fat min20 n", out.get("y_last_fat_min20", {}).get("n_countries"))
    print("counts", json.dumps(out["counts"], ensure_ascii=False)[:1200])
    print("flags", json.dumps(out["status_flags"]["by_flag_country_cells"], ensure_ascii=False))


if __name__ == "__main__":
    main()
