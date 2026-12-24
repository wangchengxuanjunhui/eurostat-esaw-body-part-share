# -*- coding: utf-8 -*-
"""round-008 候选 1 · hsw_mi06 伤害部位 · 阶段 2 v0.2 增补（回应 Gate B P0.1–P0.3、P1.1–P1.2）。

离线只读 bodypart_panel.csv 与 results_stage2.json，产出：
  Table_S1_country_year_full.csv   527 国年 × 两严重度：八类计数、八类分母份额（share）、
                                   TOTAL 分母份额（shareT）、UNK 份额、覆盖度、b 旗标、
                                   主样本纳入旗标、排除原因（status / exclusions）
  results_v02_revision.json        国家整群与配对保持 bootstrap 区间、Wilcoxon 符号秩与配对
                                   置换检验（国家为单元）、TOTAL 分母主结果、EU-27 基准、
                                   逐国排除清单、对账断言

seed = 20261223, B = 2000（bootstrap），B_perm = 20000（符号翻转置换检验）。
"""
import csv, json, collections, statistics as st, random
from math import erf, sqrt
from pathlib import Path

HERE = Path(__file__).resolve().parent
PANEL = HERE / "bodypart_panel.csv"
STAGE2 = HERE / "results_stage2.json"
S1 = HERE / "Table_S1_country_year_full.csv"
OUT = HERE / "results_v02_revision.json"

BODY = ["BP1", "BP2", "BP3", "BP4", "BP5", "BP6", "BP7", "OTH"]
SEV = ["D_GE4", "FAT"]
SUF = {"D_GE4": "ge4", "FAT": "fat"}
SEED = 20261223
B = 2000
B_PERM = 20000
KEY = {"D_GE4": ["BP5", "BP6", "BP1", "BP7", "BP4", "OTH"],
       "FAT": ["BP7", "BP1", "BP4", "BP5", "BP6", "OTH"]}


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


def norm_cdf(z):
    return 0.5 * (1.0 + erf(z / sqrt(2.0)))


def cluster_boot_median(groups, seed=SEED, B=B):
    """groups: country -> list[value]；整国重抽样，返回 [lo, hi, boot_median]。"""
    countries = sorted(groups)
    rng = random.Random(seed)
    out = []
    n = len(countries)
    if n == 0:
        return None
    for _ in range(B):
        pick = [countries[rng.randrange(n)] for _ in range(n)]
        vals = []
        for g in pick:
            vals.extend(groups[g])
        out.append(st.median(vals))
    return [pctl(out, 0.025), pctl(out, 0.975), round(st.median(out), 4)]


def wilcoxon_signed_rank(diffs):
    """Wilcoxon 符号秩检验（去掉零差，平均秩处理并列，正态近似带并列校正）。"""
    d = [x for x in diffs if x != 0]
    n = len(d)
    if n == 0:
        return {"n_nonzero": 0, "W_plus": None, "z": None, "p_two_sided": None}
    absd = sorted((abs(x), i) for i, x in enumerate(d))
    ranks = {}
    ties = []
    i = 0
    while i < n:
        j = i
        while j + 1 < n and absd[j + 1][0] == absd[i][0]:
            j += 1
        avg = ((i + 1) + (j + 1)) / 2.0
        sz = j - i + 1
        if sz > 1:
            ties.append(sz)
        for k in range(i, j + 1):
            ranks[absd[k][1]] = avg
        i = j + 1
    W = sum(ranks[i] for i, x in enumerate(d) if x > 0)
    mu = n * (n + 1) / 4.0
    var = n * (n + 1) * (2 * n + 1) / 24.0 - sum(t * (t * t - 1) / 48.0 for t in ties)
    if var <= 0:
        z = 0.0; p = 1.0
    else:
        z = (W - mu) / sqrt(var)
        p = 2.0 * (1.0 - norm_cdf(abs(z)))
    return {"n_nonzero": n, "W_plus": round(W, 2), "n_ties": len(ties),
            "z": round(z, 3), "p_two_sided": round(min(1.0, p), 4)}


def sign_flip_permutation(diffs, seed=SEED, Bp=B_PERM):
    """配对符号翻转置换检验：统计量取均值差，双侧 p。"""
    if not diffs:
        return {"n": 0, "p_two_sided": None}
    obs = sum(diffs) / len(diffs)
    rng = random.Random(seed)
    ge = 0
    n = len(diffs)
    for _ in range(Bp):
        s = 0.0
        for x in diffs:
            if rng.random() < 0.5:
                s -= x
            else:
                s += x
        if abs(s / n) >= abs(obs) - 1e-15:
            ge += 1
    return {"n": n, "p_two_sided": round((ge + 1) / (Bp + 1), 4)}


def sign_flip_permutation_median(diffs, seed=SEED, Bp=B_PERM):
    """配对符号翻转置换检验：统计量取中位差（与 Wilcoxon 符号秩同向），双侧 p。"""
    if not diffs:
        return {"n": 0, "p_two_sided": None}
    obs = st.median(diffs)
    rng = random.Random(seed + 1)
    ge = 0
    n = len(diffs)
    for _ in range(Bp):
        vals = [(-x if rng.random() < 0.5 else x) for x in diffs]
        if abs(st.median(vals)) >= abs(obs) - 1e-15:
            ge += 1
    return {"n": n, "p_two_sided": round((ge + 1) / (Bp + 1), 4)}


def sign_test(diffs):
    pos = sum(1 for x in diffs if x > 0)
    neg = sum(1 for x in diffs if x < 0)
    n = pos + neg
    if n == 0:
        return {"n_nonzero": 0, "n_pos": 0, "n_neg": 0, "p_two_sided": None}
    # 二项检验双侧：sum_{k=0}^{min(pos,neg)} C(n,k) * 2 / 2^n
    from math import comb
    p = 0.0
    for k in range(0, min(pos, neg) + 1):
        p += comb(n, k)
    p = min(1.0, 2.0 * p / (2 ** n))
    return {"n_nonzero": n, "n_pos": pos, "n_neg": neg, "p_two_sided": round(p, 4)}


def test_bundle(diffs, seed=SEED):
    out = {
        "n": len(diffs),
        "median": med(diffs),
        "mean": round(sum(diffs) / len(diffs), 4) if diffs else None,
        "wilcoxon": wilcoxon_signed_rank(diffs),
        "permutation": sign_flip_permutation(diffs, seed=seed),
        "permutation_median": sign_flip_permutation_median(diffs, seed=seed),
        "sign_test": sign_test(diffs),
    }
    return out


def main():
    rows = []
    with open(PANEL, encoding="utf-8-sig", newline="") as f:
        for r in csv.DictReader(f):
            rows.append(r)
    stage2 = json.loads(STAGE2.read_text(encoding="utf-8"))

    def f(r, k):
        v = r.get(k)
        if v is None or v == "" or v == "None":
            return None
        return float(v)

    # ---------- 1. Table S1：补 TOTAL 分母份额、status、exclusions ----------
    s1_rows = []
    for r in rows:
        out = {"geo": r["geo"], "year": r["year"], "flag_b": int(r["flag_b"])}
        for sev in SEV:
            suf = SUF[sev]
            total = f(r, "total_" + suf)
            eight = f(r, "eight_" + suf)
            unk = f(r, "unk_" + suf)
            out["total_" + suf] = r["total_" + suf]
            out["eight_" + suf] = r["eight_" + suf]
            out["unk_" + suf] = r["unk_" + suf]
            out["cov_" + suf] = r["cov_" + suf]
            out["unk_share_" + suf] = r["unk_share_" + suf]
            for k in BODY:
                lk = k.lower()
                out["n_%s_%s" % (lk, suf)] = r["n_%s_%s" % (lk, suf)]
                out["share_%s_%s" % (lk, suf)] = r["share_%s_%s" % (lk, suf)]
                nv = f(r, "n_%s_%s" % (lk, suf))
                out["shareT_%s_%s" % (lk, suf)] = (
                    round((nv or 0.0) / total, 6) if total and total > 0 else None)
            out["valid_" + suf] = int(r["valid_" + suf])
            out["main_" + suf] = int(r["main_" + suf])
            out["main_%s_b_incl" % suf] = int(r["main_%s_b_incl" % suf])
            if sev == "FAT":
                out["fat_min20"] = int(r["fat_min20"])
            # status 与 exclusions（按优先级：无总数 / 八类合计为 0 / 旗标 b / UNK>20% / FAT<20 起）
            reasons = []
            if total is None or total <= 0:
                status = "no_total"
                reasons = ["no_total"]
            elif eight is None or eight <= 0:
                status = "zero_eight"
                reasons = ["zero_eight"]
            else:
                if int(r["flag_b"]) == 1:
                    reasons.append("flag_b")
                if (f(r, "unk_share_" + suf) or 0.0) > 0.20:
                    reasons.append("unk_gt20")
                if sev == "FAT" and total < 20:
                    reasons.append("total_lt20")
                status = "included_main" if not reasons else "excluded"
            out["status_" + suf] = status
            out["exclusions_" + suf] = "|".join(reasons)
        s1_rows.append(out)
    fields = list(s1_rows[0].keys())
    with open(S1, "w", encoding="utf-8-sig", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=fields)
        w.writeheader(); w.writerows(s1_rows)

    # 用 S1 的行做后续计算（与主面板一一对应）
    def in_main(r, sev):
        suf = SUF[sev]
        return r["valid_" + suf] == 1 and r["main_" + suf] == 1

    def share_of(r, sev, k, denom="eight"):
        suf = SUF[sev]
        col = ("shareT_%s_%s" if denom == "total" else "share_%s_%s") % (k.lower(), suf)
        v = r[col]
        return None if v in (None, "") else float(v)

    res = {"generated": "2026-12-24", "dataset": "hsw_mi06 (Eurostat ESAW, NR, NACE A_C-N)",
           "seed": SEED, "bootstrap_B": B, "permutation_B": B_PERM,
           "revision_of": "stage2 results_stage2.json",
           "table_s1_rows": len(s1_rows), "table_s1_cols": len(fields)}

    # ---------- 2. 主样本（八类分母）国家整群 bootstrap，复核阶段 2 ----------
    def groups(rs, sev, k, denom="eight"):
        g = collections.defaultdict(list)
        for r in rs:
            v = share_of(r, sev, k, denom)
            if v is not None:
                g[r["geo"]].append(v)
        return g

    main_rows = {sev: [r for r in s1_rows if in_main(r, sev)] for sev in SEV}
    res["bootstrap_eight_denominator"] = {}
    for sev in SEV:
        rs_all = main_rows[sev]
        rs24 = [r for r in rs_all if r["year"] == "2024"]
        out = {"y2024": {}, "pooled": {}}
        for k in KEY[sev]:
            out["y2024"][k] = cluster_boot_median(groups(rs24, sev, k))
            out["pooled"][k] = cluster_boot_median(groups(rs_all, sev, k))
        res["bootstrap_eight_denominator"][sev] = out

    # ---------- 3. 2015→2024 配对保持 bootstrap + 配对检验（国家为单元） ----------
    res["paired_2015_2024"] = {}
    for sev in SEV:
        by = collections.defaultdict(dict)
        for r in main_rows[sev]:
            if r["year"] in ("2015", "2024"):
                by[r["geo"]][r["year"]] = r
        common = sorted(g for g in by if "2015" in by[g] and "2024" in by[g])
        out = {"n_paired": len(common), "countries": common, "body": {}}
        for k in BODY:
            diffs = [share_of(by[g]["2024"], sev, k) - share_of(by[g]["2015"], sev, k) for g in common]
            grp = {g: [dv] for g, dv in zip(common, diffs)}
            d = test_bundle(diffs)
            d["ci95_cluster"] = cluster_boot_median(grp)
            d["n_up"] = sum(1 for x in diffs if x > 0)
            d["n_down"] = sum(1 for x in diffs if x < 0)
            out["body"][k] = d
        res["paired_2015_2024"][sev] = out

    # ---------- 4. 同国同年 FAT − D_GE4 配对差：国家整群 bootstrap + 国家单元检验 ----------
    by4 = {(r["geo"], r["year"]): r for r in main_rows["D_GE4"]}
    byf = {(r["geo"], r["year"]): r for r in main_rows["FAT"]}
    pairs = sorted(set(by4) & set(byf))
    res["fat_minus_ge4"] = {"pooled": {"n_pairs": len(pairs),
                                       "n_countries": len({g for g, _ in pairs}), "body": {}},
                            "y2024": {"n_pairs": len([1 for g, y in pairs if y == "2024"]), "body": {}}}
    for k in BODY:
        pd = [(b, a) for (g, y) in pairs for a, b in [(by4[(g, y)], byf[(g, y)])]]
        # 逐国聚合成国家均值（国家为单元），同时保留国年层配对差
        country_diffs = collections.defaultdict(list)
        year_diffs = []
        for a, b in pd:
            dv = share_of(b, "FAT", k) - share_of(a, "D_GE4", k)
            country_diffs[a["geo"]].append(dv)
            year_diffs.append(dv)
        cdiff = [sum(v) / len(v) for g, v in sorted(country_diffs.items())]
        grp = {g: v for g, v in country_diffs.items()}
        pooled = {
            "n_pairs": len(year_diffs), "n_countries": len(country_diffs),
            "year_level_median": med(year_diffs),
            "year_level_up": sum(1 for x in year_diffs if x > 0),
            "year_level_down": sum(1 for x in year_diffs if x < 0),
            "country_mean_median": med(cdiff),
            "country_level_n_pos": sum(1 for x in cdiff if x > 0),
            "country_level_n_neg": sum(1 for x in cdiff if x < 0),
            "ci95_cluster": cluster_boot_median(grp),
            "wilcoxon_country": wilcoxon_signed_rank(cdiff),
            "permutation_country": sign_flip_permutation(cdiff),
            "permutation_median_country": sign_flip_permutation_median(cdiff),
            "sign_test_country": sign_test(cdiff),
        }
        res["fat_minus_ge4"]["pooled"]["body"][k] = pooled
        d24 = [share_of(byf[(g, y)], "FAT", k) - share_of(by4[(g, y)], "D_GE4", k)
               for g, y in pairs if y == "2024"]
        g24 = {g: [dv] for (g, y), dv in zip([p for p in pairs if p[1] == "2024"], d24)}
        b24 = test_bundle(d24)
        b24["ci95_cluster"] = cluster_boot_median(g24)
        b24["n_up"] = sum(1 for x in d24 if x > 0)
        b24["n_down"] = sum(1 for x in d24 if x < 0)
        res["fat_minus_ge4"]["y2024"]["body"][k] = b24

    # ---------- 5. TOTAL 分母进主结果（FAT 与 D_GE4 中心分析） ----------
    res["total_denominator_main"] = {}
    for sev in SEV:
        rs_all = main_rows[sev]
        rs24 = [r for r in rs_all if r["year"] == "2024"]
        out = {"y2024": {}, "pooled": {}, "fat_unk": {}}
        for k in KEY[sev]:
            out["y2024"][k] = {"median": med([share_of(r, sev, k, "total") for r in rs24 if share_of(r, sev, k, "total") is not None]),
                               "n": len(rs24),
                               "ci95_cluster": cluster_boot_median(groups(rs24, sev, k, "total"))}
            out["pooled"][k] = {"median": med([share_of(r, sev, k, "total") for r in rs_all if share_of(r, sev, k, "total") is not None]),
                                "n": len(rs_all),
                                "ci95_cluster": cluster_boot_median(groups(rs_all, sev, k, "total"))}
        # 主样本内 UNK 份额（八类分母与 TOTAL 分母的分母差来源）
        unk24 = [float(r["unk_share_" + SUF[sev]]) for r in rs24 if r.get("unk_share_" + SUF[sev]) not in (None, "")]
        unkp = [float(r["unk_share_" + SUF[sev]]) for r in rs_all if r.get("unk_share_" + SUF[sev]) not in (None, "")]
        out["fat_unk"] = {"y2024_median": med(unk24), "y2024_max": round(max(unk24), 4) if unk24 else None,
                          "pooled_median": med(unkp), "pooled_max": round(max(unkp), 4) if unkp else None,
                          "y2024_n": len(unk24)}
        res["total_denominator_main"][sev] = out

    # ---------- 6. EU-27 基准（同分母同限制口径） ----------
    eu = stage2["eu27_benchmark"]
    res["eu27_benchmark"] = {}
    for y in ("2023", "2024"):
        res["eu27_benchmark"][y] = {}
        for sev in SEV:
            e = eu[y][sev]
            tot = e["total"]; unk = e["unk"]; eight = e["eight"]
            res["eu27_benchmark"][y][sev] = {
                "total": tot, "eight": eight, "unk": unk,
                "unk_share_of_total": round(unk / tot, 4) if tot else None,
                "cov_eight_over_total": round(eight / tot, 4) if tot else None,
                "share8": e["share8"], "share_total": e["share_total"],
            }

    # ---------- 7. 逐国排除清单（P1.2） ----------
    res["exclusion_lists"] = {}
    for sev in SEV:
        suf = SUF[sev]
        ex = [r for r in s1_rows if r["valid_" + suf] == 1 and r["main_" + suf] == 0]
        by_reason = collections.Counter()
        for r in ex:
            for reason in (r["exclusions_" + suf] or "").split("|"):
                if reason:
                    by_reason[reason] += 1
        by_country = collections.defaultdict(list)
        for r in ex:
            by_country[r["geo"]].append({"year": r["year"], "exclusions": r["exclusions_" + suf],
                                         "unk_share": r["unk_share_" + suf], "total": r["total_" + suf]})
        res["exclusion_lists"][sev] = {
            "n_excluded_valid": len(ex),
            "by_reason": dict(sorted(by_reason.items())),
            "by_country": {g: v for g, v in sorted(by_country.items())},
            "y2024": [{"geo": r["geo"], "exclusions": r["exclusions_" + suf],
                       "unk_share": r["unk_share_" + suf], "total": r["total_" + suf]}
                      for r in ex if r["year"] == "2024"],
        }

    # ---------- 8. 对账断言 ----------
    asserts = []
    def A(name, ok, detail=""):
        asserts.append({"name": name, "ok": bool(ok), "detail": str(detail)})
    A("table_s1_rows=527", len(s1_rows) == 527, len(s1_rows))
    A("countries=31", len({r["geo"] for r in s1_rows}) == 31, len({r["geo"] for r in s1_rows}))
    A("years=2008-2024", sorted({r["year"] for r in s1_rows}) == [str(y) for y in range(2008, 2025)], "")
    A("main_ge4=437", len(main_rows["D_GE4"]) == 437, len(main_rows["D_GE4"]))
    A("main_fat=276", len(main_rows["FAT"]) == 276, len(main_rows["FAT"]))
    A("main_ge4_2024=27", len([r for r in main_rows["D_GE4"] if r["year"] == "2024"]) == 27,
      len([r for r in main_rows["D_GE4"] if r["year"] == "2024"]))
    A("main_fat_2024=14", len([r for r in main_rows["FAT"] if r["year"] == "2024"]) == 14,
      len([r for r in main_rows["FAT"] if r["year"] == "2024"]))
    # 与阶段 2 对账：2024 主样本中位与 bootstrap 区间、合并主样本、配对
    s2_boot = stage2["bootstrap"]
    b8 = res["bootstrap_eight_denominator"]
    for sev in SEV:
        for k in ("BP5", "BP6", "BP1", "BP7", "BP4"):
            A("boot_2024_%s_%s_reproduce" % (sev, k),
              b8[sev]["y2024"][k] is not None and s2_boot[sev]["y2024"][k] is not None
              and abs(b8[sev]["y2024"][k][0] - s2_boot[sev]["y2024"][k][0]) <= 0.0002
              and abs(b8[sev]["y2024"][k][1] - s2_boot[sev]["y2024"][k][1]) <= 0.0002,
              (b8[sev]["y2024"][k], s2_boot[sev]["y2024"][k]))
    y24 = stage2["y2024"]
    A("stage2_ge4_2024_BP5=0.4396", abs(y24["D_GE4"]["main"]["BP5"]["median"] - 0.4396) <= 0.0006,
      y24["D_GE4"]["main"]["BP5"]["median"])
    A("stage2_fat_2024_BP7=0.4984", abs(y24["FAT"]["main"]["BP7"]["median"] - 0.4984) <= 0.0006,
      y24["FAT"]["main"]["BP7"]["median"])
    A("paired_ge4_2015_2024=27", res["paired_2015_2024"]["D_GE4"]["n_paired"] == 27,
      res["paired_2015_2024"]["D_GE4"]["n_paired"])
    A("paired_fat_2015_2024=14", res["paired_2015_2024"]["FAT"]["n_paired"] == 14,
      res["paired_2015_2024"]["FAT"]["n_paired"])
    A("fat_minus_ge4_254/25", res["fat_minus_ge4"]["pooled"]["n_pairs"] == 254 and res["fat_minus_ge4"]["pooled"]["n_countries"] == 25,
      (res["fat_minus_ge4"]["pooled"]["n_pairs"], res["fat_minus_ge4"]["pooled"]["n_countries"]))
    A("fat_minus_ge4_2024=12", res["fat_minus_ge4"]["y2024"]["n_pairs"] == 12, res["fat_minus_ge4"]["y2024"]["n_pairs"])
    # TOTAL 分母与阶段 2 敏感性一致
    s2_td = stage2["sensitivity"]["total_denominator_2024"]
    td = res["total_denominator_main"]
    A("total_denom_2024_ge4_BP5=0.4330", abs(td["D_GE4"]["y2024"]["BP5"]["median"] - s2_td["D_GE4"]["BP5"]["median"]) <= 0.0001,
      (td["D_GE4"]["y2024"]["BP5"]["median"], s2_td["D_GE4"]["BP5"]["median"]))
    A("total_denom_2024_fat_BP7=0.4793", abs(td["FAT"]["y2024"]["BP7"]["median"] - s2_td["FAT"]["BP7"]["median"]) <= 0.0001,
      (td["FAT"]["y2024"]["BP7"]["median"], s2_td["FAT"]["BP7"]["median"]))
    # EU-27 2024 FAT UNK 与 BP7
    e24 = res["eu27_benchmark"]["2024"]["FAT"]
    A("eu27_2024_fat_unk_share=0.2593", abs(e24["unk_share_of_total"] - 0.2593) <= 0.0005, e24["unk_share_of_total"])
    A("eu27_2024_fat_share_total_BP7=0.3287", abs(e24["share_total"]["BP7"] - 0.3287) <= 0.0002, e24["share_total"]["BP7"])
    A("eu27_2024_fat_share8_BP7=0.4436", abs(e24["share8"]["BP7"] - 0.4436) <= 0.0002, e24["share8"]["BP7"])
    # S1 行级一致：2024 主样本 BP5 中位与阶段 2 同
    v24 = sorted(share_of(r, "D_GE4", "BP5") for r in main_rows["D_GE4"] if r["year"] == "2024")
    A("s1_2024_ge4_BP5_median=0.4396", abs(round(st.median(v24), 4) - 0.4396) <= 0.0006, round(st.median(v24), 4))
    res["assertions"] = asserts
    res["assertions_all_ok"] = all(a["ok"] for a in asserts)

    OUT.write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
    print("written", S1, OUT)
    print("assertions", sum(a["ok"] for a in asserts), "/", len(asserts))
    for a in asserts:
        if not a["ok"]:
            print("FAIL", a)
    print("S1 cols", len(fields))
    print("paired tests 2015-2024:")
    for sev in SEV:
        for k in ("BP5", "BP6", "BP1", "BP7", "BP4"):
            d = res["paired_2015_2024"][sev]["body"][k]
            print(" ", sev, k, "med", d["median"], "W", d["wilcoxon"]["p_two_sided"],
                  "perm", d["permutation"]["p_two_sided"], "sign", d["sign_test"]["p_two_sided"],
                  "CI", d["ci95_cluster"], "up/down", d["n_up"], d["n_down"])
    print("FAT-GE4 2024:")
    for k in ("BP7", "BP1", "BP4", "BP5", "BP6"):
        d = res["fat_minus_ge4"]["y2024"]["body"][k]
        print(" ", k, "med", d["median"], "W", d["wilcoxon"]["p_two_sided"],
              "perm", d["permutation"]["p_two_sided"], "CI", d["ci95_cluster"])
    print("FAT-GE4 pooled country:")
    for k in ("BP7", "BP1", "BP4", "BP5", "BP6"):
        d = res["fat_minus_ge4"]["pooled"]["body"][k]
        print(" ", k, "yl_med", d["year_level_median"], "c_med", d["country_mean_median"],
              "Wc", d["wilcoxon_country"]["p_two_sided"], "perm", d["permutation_country"]["p_two_sided"],
              "CI", d["ci95_cluster"])
    print("total denom 2024:", json.dumps({sev: {k: td[sev]["y2024"][k]["median"] for k in KEY[sev]} for sev in SEV}, ensure_ascii=False))
    print("eu27 2024 FAT:", json.dumps(res["eu27_benchmark"]["2024"]["FAT"], ensure_ascii=False))


if __name__ == "__main__":
    main()
