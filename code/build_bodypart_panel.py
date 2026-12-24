# -*- coding: utf-8 -*-
"""round-008 候选 1 · ESAW 伤害部位构成与严重度梯度（hsw_mi06）阶段 2。

离线只读阶段 1 缓存 ../阶段1-Eurostat伤害部位/_cache/hsw_mi06_NR_all.json，
产出：
  bodypart_panel.csv   527 国年 × 两个 severity 的计数/份额/旗标/样本标记
  results_stage2.json  主分析、bootstrap 区间、门槛与旗标敏感性、对账断言

口径：
  八类部位 = BP1..BP7 + OTH，主分母为八类合计，同时报告 UNK 份额与覆盖比。
  main_ge4: valid + UNK 份额 <= 0.20 + 非 b 旗标年
  main_fat: valid + UNK 份额 <= 0.20 + 非 b 旗标年 + TOTAL >= 20
  主配对 2015 -> 2024；同国同年 FAT - D_GE4 配对差。
"""
import csv, json, collections, statistics as st, random
from pathlib import Path

HERE = Path(__file__).resolve().parent
CACHE = HERE.parent / "阶段1-Eurostat伤害部位" / "_cache" / "hsw_mi06_NR_all.json"
PANEL = HERE / "bodypart_panel.csv"
OUT = HERE / "results_stage2.json"

BODY = ["BP1", "BP2", "BP3", "BP4", "BP5", "BP6", "BP7", "OTH"]
SEV = ["D_GE4", "FAT"]
SEED = 20261223
B = 2000


def unpack_index(d):
    ids = d["id"]; sizes = d["size"]
    strides = {}; s = 1
    for dim in reversed(ids):
        strides[dim] = s; s *= sizes[ids.index(dim)]
    rev = {}
    for dim in ids:
        cat = d["dimension"][dim]["category"]; idx = cat.get("index", {})
        if isinstance(idx, list):
            idx = {k: i for i, k in enumerate(idx)}
        rev[dim] = {i: n for n, i in idx.items()}
    return ids, sizes, strides, rev


def med(v):
    return round(st.median(v), 4) if v else None


def q1q3(v):
    if not v:
        return None, None
    sv = sorted(v); n = len(sv)
    return round(sv[int(0.25 * (n - 1))], 4), round(sv[int(0.75 * (n - 1))], 4)


def pctl(v, p):
    sv = sorted(v)
    if not sv:
        return None
    k = int(p * (len(sv) - 1))
    return round(sv[k], 4)


def is_country(g):
    return len(g) == 2 and g.isalpha() and g.isupper()


def boot_median_ci(groups, key_values, seed=SEED, B=B):
    """groups: dict country -> list of values; 整国重抽样计算中位数的 95% CI。"""
    countries = sorted(groups)
    rng = random.Random(seed)
    out = []
    n = len(countries)
    for _ in range(B):
        pick = [countries[rng.randrange(n)] for _ in range(n)]
        vals = []
        for g in pick:
            vals.extend(groups[g])
        out.append(st.median(vals))
    return [pctl(out, 0.025), pctl(out, 0.975)] if out else None


def main():
    d = json.loads(CACHE.read_bytes().decode("utf-8"))
    ids, sizes, strides, rev = unpack_index(d)
    data = collections.defaultdict(dict)  # (geo, time, sev) -> bp -> value
    all_values = collections.defaultdict(dict)  # 含聚合代码，供 EU27 基准用
    flags_geo_year = set()
    for k, v in d["value"].items():
        pos = int(k)
        rec = {dim: rev[dim][pos // strides[dim] % sizes[ids.index(dim)]] for dim in ids}
        g = rec["geo"]
        all_values[(g, rec["time"], rec["severity"])][rec["bodypart"]] = float(v)
        if is_country(g):
            data[(g, rec["time"], rec["severity"])][rec["bodypart"]] = float(v)
    for k, fl in (d.get("status") or {}).items():
        pos = int(k)
        rec = {dim: rev[dim][pos // strides[dim] % sizes[ids.index(dim)]] for dim in ids}
        if is_country(rec["geo"]) and "b" in str(fl):
            flags_geo_year.add((rec["geo"], rec["time"]))
    geos = sorted({g for (g, t, s) in data})
    years = sorted({t for (g, t, s) in data})
    flag_by_year = collections.Counter(t for g, t in flags_geo_year)

    # ---------- 面板 ----------
    rows = []
    for g in geos:
        for y in years:
            row = {"geo": g, "year": y, "flag_b": int((g, y) in flags_geo_year)}
            for sev, suf in (("D_GE4", "ge4"), ("FAT", "fat")):
                dd = data.get((g, y, sev), {})
                total = dd.get("TOTAL")
                vals = {k: dd.get(k) for k in BODY}
                eight = sum(vals[k] or 0.0 for k in BODY)
                unk = dd.get("UNK") or 0.0
                has_total = total is not None and total > 0
                row["total_" + suf] = total
                row["eight_" + suf] = eight if has_total else None
                row["unk_" + suf] = unk if has_total else None
                row["cov_" + suf] = round(eight / total, 6) if has_total else None
                row["unk_share_" + suf] = round(unk / total, 6) if has_total else None
                for k in BODY:
                    row["n_%s_%s" % (k.lower(), suf)] = vals[k]
                    row["share_%s_%s" % (k.lower(), suf)] = (
                        round((vals[k] or 0.0) / eight, 6) if has_total and eight > 0 else None)
                valid = int(has_total and eight > 0)
                row["valid_" + suf] = valid
                if sev == "D_GE4":
                    row["main_ge4"] = int(valid and row["unk_share_" + suf] <= 0.20 and row["flag_b"] == 0)
                    row["main_ge4_b_incl"] = int(valid and row["unk_share_" + suf] <= 0.20)
                else:
                    row["fat_min20"] = int(valid and total >= 20)
                    row["main_fat"] = int(valid and row["unk_share_" + suf] <= 0.20
                                          and row["flag_b"] == 0 and total >= 20)
                    row["main_fat_b_incl"] = int(valid and row["unk_share_" + suf] <= 0.20
                                                 and total >= 20)
            rows.append(row)
    fields = list(rows[0].keys())
    with open(PANEL, "w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fields)
        w.writeheader(); w.writerows(rows)

    # ---------- 辅助 ----------
    def subset(sev, pred):
        suf = "ge4" if sev == "D_GE4" else "fat"
        return [r for r in rows if pred(r, suf)]

    def share_key(sev, k):
        return "share_%s_%s" % (k.lower(), "ge4" if sev == "D_GE4" else "fat")

    def dist(rs, sev, k):
        vals = [r[share_key(sev, k)] for r in rs if r[share_key(sev, k)] is not None]
        q1, q3 = q1q3(vals)
        return {"n": len(vals), "median": med(vals), "q1": q1, "q3": q3,
                "min": round(min(vals), 4) if vals else None,
                "max": round(max(vals), 4) if vals else None}

    def summary_all(rs, sev):
        out = {k: dist(rs, sev, k) for k in BODY}
        out["ranked"] = sorted(BODY, key=lambda k: out[k]["median"] or 0, reverse=True)
        out["n_countries"] = len({r["geo"] for r in rs})
        return out

    def groups_for(rs, sev, k):
        g = collections.defaultdict(list)
        for r in rs:
            v = r[share_key(sev, k)]
            if v is not None:
                g[r["geo"]].append(v)
        return g

    main4 = subset("D_GE4", lambda r, s: r["main_ge4"] == 1)
    mainf = subset("FAT", lambda r, s: r["main_fat"] == 1)
    valid4 = subset("D_GE4", lambda r, s: r["valid_ge4"] == 1)
    validf = subset("FAT", lambda r, s: r["valid_fat"] == 1)

    res = {"generated": "2026-12-24", "dataset": "hsw_mi06 (Eurostat ESAW, NR, NACE A_C-N)",
           "seed": SEED, "bootstrap_B": B, "body_categories": BODY}

    # 样本流
    res["sample_flow"] = {
        "grid_country_years": len(rows), "countries": len(geos), "years": [years[0], years[-1]],
        "ge4_total_pos": len(subset("D_GE4", lambda r, s: r["total_ge4"] is not None and r["total_ge4"] > 0)),
        "ge4_valid": len(valid4), "ge4_main": len(main4), "ge4_main_countries": len({r["geo"] for r in main4}),
        "ge4_main_2024": len([r for r in main4 if r["year"] == "2024"]),
        "fat_total_pos": len(subset("FAT", lambda r, s: r["total_fat"] is not None and r["total_fat"] > 0)),
        "fat_valid": len(validf), "fat_main": len(mainf), "fat_main_countries": len({r["geo"] for r in mainf}),
        "fat_main_2024": len([r for r in mainf if r["year"] == "2024"]),
        "flag_b_country_years": len(flags_geo_year), "flag_b_by_year": dict(sorted(flag_by_year.items())),
    }
    # 覆盖与 UNK 汇总（与阶段 1 同口径：所有 TOTAL>0 的国年）
    res["completeness"] = {}
    for sev, suf in (("D_GE4", "ge4"), ("FAT", "fat")):
        rs = subset(sev, lambda r, s: r["total_" + s] is not None and r["total_" + s] > 0)
        cov = [r["cov_" + suf] for r in rs]
        unk = [r["unk_share_" + suf] for r in rs]
        res["completeness"][sev] = {
            "cov_median": med(cov), "cov_q1": q1q3(cov)[0], "cov_q3": q1q3(cov)[1],
            "cov_ge_0.95": round(sum(1 for x in cov if x >= 0.95) / len(cov), 4),
            "unk_median": med(unk), "unk_q3": q1q3(unk)[1],
            "frac_unk_le_0.20": round(sum(1 for x in unk if x <= 0.20) / len(unk), 4),
        }

    # 2024 全部有效 vs 主样本
    res["y2024"] = {}
    for sev in SEV:
        all_v = subset(sev, lambda r, s: r["valid_" + s] == 1 and r["year"] == "2024")
        main_v = [r for r in (main4 if sev == "D_GE4" else mainf) if r["year"] == "2024"]
        res["y2024"][sev] = {
            "all_valid": summary_all(all_v, sev),
            "main": summary_all(main_v, sev),
        }
        if sev == "FAT":
            m20 = [r for r in all_v if r["total_fat"] >= 20]
            res["y2024"]["FAT"]["all_valid_min20"] = summary_all(m20, "FAT")

    # 合并主样本
    res["pooled_main"] = {"D_GE4": summary_all(main4, "D_GE4"), "FAT": summary_all(mainf, "FAT")}

    # 年度中位
    res["annual_medians"] = {}
    for sev in SEV:
        rs_all = main4 if sev == "D_GE4" else mainf
        annual = {}
        for y in years:
            rs = [r for r in rs_all if r["year"] == y]
            annual[y] = {"n": len(rs)}
            for k in BODY:
                annual[y][k] = dist(rs, sev, k)["median"]
        res["annual_medians"][sev] = annual

    # bootstrap CI：2024 主样本 + 合并主样本
    res["bootstrap"] = {}
    for sev in SEV:
        rs_all = main4 if sev == "D_GE4" else mainf
        rs24 = [r for r in rs_all if r["year"] == "2024"]
        res["bootstrap"][sev] = {"y2024": {}, "pooled": {}}
        for k in ("BP5", "BP6", "BP1", "BP7", "BP4"):
            res["bootstrap"][sev]["y2024"][k] = boot_median_ci(groups_for(rs24, sev, k), k)
            res["bootstrap"][sev]["pooled"][k] = boot_median_ci(groups_for(rs_all, sev, k), k)

    # 2015 -> 2024 同国配对（主样本）
    res["paired_2015_2024"] = {}
    for sev in SEV:
        rs_all = main4 if sev == "D_GE4" else mainf
        by = collections.defaultdict(dict)
        for r in rs_all:
            if r["year"] in ("2015", "2024"):
                by[r["geo"]][r["year"]] = r
        common = sorted(g for g in by if "2015" in by[g] and "2024" in by[g])
        out = {"n_paired": len(common), "countries": common}
        for k in BODY:
            key = share_key(sev, k)
            diffs = [by[g]["2024"][key] - by[g]["2015"][key] for g in common]
            out[k] = {"diff_median": med(diffs), "q1": q1q3(diffs)[0], "q3": q1q3(diffs)[1],
                      "n_up": sum(1 for x in diffs if x > 0), "n_down": sum(1 for x in diffs if x < 0)}
            if k in ("BP5", "BP6", "BP1", "BP7", "BP4"):
                grp = {g: [by[g]["2024"][key] - by[g]["2015"][key]] for g in common}
                out[k]["ci95"] = boot_median_ci(grp, k)
        res["paired_2015_2024"][sev] = out

    # 同国同年 FAT - D_GE4 配对差
    joined = []
    for r4 in main4:
        rf = next((x for x in mainf if x["geo"] == r4["geo"] and x["year"] == r4["year"]), None)
        if rf is not None:
            joined.append((r4, rf))
    res["fat_minus_ge4"] = {"pooled": {"n_pairs": len(joined), "n_countries": len({a["geo"] for a, b in joined})}}
    res["fat_minus_ge4"]["y2024"] = {"n_pairs": len([1 for a, b in joined if a["year"] == "2024"])}
    for k in BODY:
        diffs = [b[share_key("FAT", k)] - a[share_key("D_GE4", k)] for a, b in joined]
        res["fat_minus_ge4"]["pooled"][k] = {
            "diff_median": med(diffs), "q1": q1q3(diffs)[0], "q3": q1q3(diffs)[1],
            "n_up": sum(1 for x in diffs if x > 0), "n_down": sum(1 for x in diffs if x < 0),
        }
        if k in ("BP7", "BP1", "BP4", "BP5"):
            grp = collections.defaultdict(list)
            for (a, b), dv in zip(joined, diffs):
                grp[a["geo"]].append(dv)
            res["fat_minus_ge4"]["pooled"][k]["ci95"] = boot_median_ci(grp, k)
        diffs24 = [b[share_key("FAT", k)] - a[share_key("D_GE4", k)] for a, b in joined if a["year"] == "2024"]
        grp24 = collections.defaultdict(list)
        for a, b in joined:
            if a["year"] == "2024":
                grp24[a["geo"]].append(b[share_key("FAT", k)] - a[share_key("D_GE4", k)])
        res["fat_minus_ge4"]["y2024"][k] = {
            "diff_median": med(diffs24), "n_up": sum(1 for x in diffs24 if x > 0),
            "n_down": sum(1 for x in diffs24 if x < 0),
            "ci95": boot_median_ci(grp24, k),
        }

    # ---------- 敏感性 ----------
    sens = {}
    # 1 FAT 最低计数门槛（UNK<=0.20，非 b）
    fat_pool_base = [r for r in validf if r["unk_share_fat"] <= 0.20 and r["flag_b"] == 0]
    sens["fat_min_count"] = {}
    for thr in [0, 10, 20, 30, 50, 100]:
        rs = [r for r in fat_pool_base if r["total_fat"] >= thr]
        rs24 = [r for r in rs if r["year"] == "2024"]
        sens["fat_min_count"][str(thr)] = {
            "pooled_n": len(rs), "pooled": {k: med([r[share_key("FAT", k)] for r in rs]) for k in ("BP7", "BP1", "BP4", "BP6")},
            "y2024_n": len(rs24), "y2024": {k: med([r[share_key("FAT", k)] for r in rs24]) for k in ("BP7", "BP1", "BP4", "BP6")},
        }
    # 2 UNK 完整度门槛
    sens["unk_threshold"] = {}
    for thr in [0.10, 0.20, 0.30, 0.50, 1.00]:
        rs4 = [r for r in valid4 if r["unk_share_ge4"] <= thr and r["flag_b"] == 0]
        rsf = [r for r in validf if r["unk_share_fat"] <= thr and r["flag_b"] == 0 and r["total_fat"] >= 20]
        rs424 = [r for r in rs4 if r["year"] == "2024"]
        rsf24 = [r for r in rsf if r["year"] == "2024"]
        sens["unk_threshold"][str(thr)] = {
            "ge4_pooled_n": len(rs4), "ge4_pooled_BP5": med([r[share_key("D_GE4", "BP5")] for r in rs4]),
            "ge4_2024_n": len(rs424), "ge4_2024_BP5": med([r[share_key("D_GE4", "BP5")] for r in rs424]),
            "fat_pooled_n": len(rsf), "fat_pooled_BP7": med([r[share_key("FAT", "BP7")] for r in rsf]),
            "fat_2024_n": len(rsf24), "fat_2024_BP7": med([r[share_key("FAT", "BP7")] for r in rsf24]),
        }
    # 3 b 旗标：含 vs 剔
    sens["flag_b"] = {}
    for sev, suf in (("D_GE4", "ge4"), ("FAT", "fat")):
        included = subset(sev, lambda r, s: r["valid_" + s] == 1 and r["unk_share_" + s] <= 0.20
                          and (r["total_fat"] >= 20 if sev == "FAT" else True))
        excluded = [r for r in included if r["flag_b"] == 0]
        inc24 = [r for r in included if r["year"] == "2024"]
        exc24 = [r for r in excluded if r["year"] == "2024"]
        key = "BP5" if sev == "D_GE4" else "BP7"
        sens["flag_b"][sev] = {
            "incl_pooled_n": len(included), "incl_pooled": med([r[share_key(sev, key)] for r in included]),
            "excl_pooled_n": len(excluded), "excl_pooled": med([r[share_key(sev, key)] for r in excluded]),
            "incl_2024_n": len(inc24), "incl_2024": med([r[share_key(sev, key)] for r in inc24]),
            "excl_2024_n": len(exc24), "excl_2024": med([r[share_key(sev, key)] for r in exc24]),
        }
    # 4 2020 单年
    sens["year_2020"] = {}
    for sev in SEV:
        suf = "ge4" if sev == "D_GE4" else "fat"
        rs = [r for r in rows if r["year"] == "2020" and r["valid_" + suf] == 1
              and r["unk_share_" + suf] <= 0.20 and (r["total_fat"] >= 20 if sev == "FAT" else True)]
        sens["year_2020"][sev] = {"n_countries": len(rs),
                                  "medians": {k: med([r[share_key(sev, k)] for r in rs]) for k in BODY}}
    # 5 TOTAL 分母 2024 主样本
    sens["total_denominator_2024"] = {}
    for sev, rs, suf in (("D_GE4", [r for r in main4 if r["year"] == "2024"], "ge4"),
                         ("FAT", [r for r in mainf if r["year"] == "2024"], "fat")):
        out = {}
        for k in ("BP5", "BP6", "BP1", "BP7", "BP4"):
            vals = [(r["n_%s_%s" % (k.lower(), suf)] or 0.0) / r["total_" + suf] for r in rs if r["total_" + suf]]
            out[k] = {"median": med(vals), "n": len(vals)}
        sens["total_denominator_2024"][sev] = out
    res["sensitivity"] = sens

    # EU27 官方聚合基准（2023）
    def eu_val(y, sev):
        dd = all_values.get(("EU27_2020", y, sev), {})
        tot = dd.get("TOTAL", 0) or 0
        eight = sum(dd.get(k, 0) or 0 for k in BODY)
        return {"total": tot, "eight": eight, "unk": dd.get("UNK", 0),
                "share8": {k: round((dd.get(k, 0) or 0) / eight, 4) for k in BODY} if eight else {},
                "share_total": {k: round((dd.get(k, 0) or 0) / tot, 4) for k in BODY} if tot else {}}
    res["eu27_benchmark"] = {"2023": {sev: eu_val("2023", sev) for sev in SEV},
                             "2024": {sev: eu_val("2024", sev) for sev in SEV}}

    # 2024 被 UNK 门槛排除的国家
    res["excluded_2024"] = {}
    for sev, suf in (("D_GE4", "ge4"), ("FAT", "fat")):
        ex = [{"geo": r["geo"], "unk_share": r["unk_share_" + suf], "total": r["total_" + suf]}
              for r in rows if r["year"] == "2024" and r["valid_" + suf] == 1
              and r["unk_share_" + suf] > 0.20]
        res["excluded_2024"][sev] = ex

    # ---------- 对账断言 ----------
    asserts = []
    def A(name, ok, detail=""):
        asserts.append({"name": name, "ok": bool(ok), "detail": str(detail)})
    sf = res["sample_flow"]
    A("ge4_total_pos=516", sf["ge4_total_pos"] == 516, sf["ge4_total_pos"])
    A("fat_total_pos=513", sf["fat_total_pos"] == 513, sf["fat_total_pos"])
    A("flag_b_country_years=42", sf["flag_b_country_years"] == 42, sf["flag_b_country_years"])
    A("flag_b_2020=28", sf["flag_b_by_year"].get("2020") == 28, sf["flag_b_by_year"].get("2020"))
    c = res["completeness"]
    A("ge4_cov_median_stage1", abs(c["D_GE4"]["cov_median"] - 0.9946) <= 0.0006, c["D_GE4"]["cov_median"])
    A("fat_cov_median_stage1", abs(c["FAT"]["cov_median"] - 0.9437) <= 0.0006, c["FAT"]["cov_median"])
    A("ge4_unk_median_stage1", abs(c["D_GE4"]["unk_median"] - 0.0054) <= 0.0006, c["D_GE4"]["unk_median"])
    A("fat_unk_median_stage1", abs(c["FAT"]["unk_median"] - 0.0556) <= 0.0006, c["FAT"]["unk_median"])
    y24 = res["y2024"]
    A("2024_ge4_all_BP5=0.4372", abs(y24["D_GE4"]["all_valid"]["BP5"]["median"] - 0.4372) <= 0.0006,
      y24["D_GE4"]["all_valid"]["BP5"]["median"])
    A("2024_ge4_all_BP6=0.3073", abs(y24["D_GE4"]["all_valid"]["BP6"]["median"] - 0.3073) <= 0.0006,
      y24["D_GE4"]["all_valid"]["BP6"]["median"])
    A("2024_fat_all_BP7=0.5000", abs(y24["FAT"]["all_valid"]["BP7"]["median"] - 0.5000) <= 0.0006,
      y24["FAT"]["all_valid"]["BP7"]["median"])
    A("2024_ge4_all_n=30", y24["D_GE4"]["all_valid"]["n_countries"] == 30, y24["D_GE4"]["all_valid"]["n_countries"])
    A("2024_fat_all_n=29", y24["FAT"]["all_valid"]["n_countries"] == 29, y24["FAT"]["all_valid"]["n_countries"])
    A("2024_fat_min20_n=22", y24["FAT"]["all_valid_min20"]["n_countries"] == 22,
      y24["FAT"]["all_valid_min20"]["n_countries"])
    A("2024_fat_min20_BP7=0.4760", abs(y24["FAT"]["all_valid_min20"]["BP7"]["median"] - 0.4760) <= 0.0006,
      y24["FAT"]["all_valid_min20"]["BP7"]["median"])
    # 阶段 1 全有效 2015->2024 配对
    p_all = {}
    for sev in SEV:
        s0 = {r["geo"]: r for r in valid4 if r["year"] == "2015"} if sev == "D_GE4" else {r["geo"]: r for r in validf if r["year"] == "2015"}
        s1 = {r["geo"]: r for r in valid4 if r["year"] == "2024"} if sev == "D_GE4" else {r["geo"]: r for r in validf if r["year"] == "2024"}
        common = sorted(set(s0) & set(s1))
        p_all[sev] = {"n": len(common)}
        for k in ("BP5", "BP6", "BP7", "BP1", "BP4"):
            diffs = [s1[g][share_key(sev, k)] - s0[g][share_key(sev, k)] for g in common]
            p_all[sev][k] = med(diffs)
    A("stage1_pair_ge4_n=30", p_all["D_GE4"]["n"] == 30, p_all["D_GE4"]["n"])
    A("stage1_pair_ge4_BP6=0.0128", abs(p_all["D_GE4"]["BP6"] - 0.0128) <= 0.0006, p_all["D_GE4"]["BP6"])
    A("stage1_pair_fat_n=29", p_all["FAT"]["n"] == 29, p_all["FAT"]["n"])
    A("stage1_pair_fat_BP7=0.0237", abs(p_all["FAT"]["BP7"] - 0.0237) <= 0.0006, p_all["FAT"]["BP7"])
    A("stage1_pair_fat_BP1=-0.0354", abs(p_all["FAT"]["BP1"] + 0.0354) <= 0.0006, p_all["FAT"]["BP1"])
    res["assertions"] = asserts
    res["assertions_all_ok"] = all(a["ok"] for a in asserts)

    OUT.write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
    print("written", PANEL, OUT)
    print("assertions", sum(a["ok"] for a in asserts), "/", len(asserts))
    for a in asserts:
        if not a["ok"]:
            print("FAIL", a)
    print("sample_flow", json.dumps(sf, ensure_ascii=False))
    print("2024 ge4 main", json.dumps(y24["D_GE4"]["main"]["ranked"], ensure_ascii=False),
          y24["D_GE4"]["main"]["n_countries"], y24["D_GE4"]["main"]["BP5"]["median"])
    print("2024 fat main", json.dumps(y24["FAT"]["main"]["ranked"], ensure_ascii=False),
          y24["FAT"]["main"]["n_countries"], y24["FAT"]["main"]["BP7"]["median"])
    print("paired", json.dumps(res["paired_2015_2024"], ensure_ascii=False)[:1200])
    print("FAT-GE4", json.dumps(res["fat_minus_ge4"], ensure_ascii=False)[:1000])


if __name__ == "__main__":
    main()
