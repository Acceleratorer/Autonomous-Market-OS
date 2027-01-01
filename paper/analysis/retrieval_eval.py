"""Phân tích log truy hồi 40 câu và phiên 42 mốc. Chỉ đọc log có sẵn.

Chạy: python retrieval_eval.py <thư mục log truy hồi> <Evidence/B3> <file json kết quả>
"""
import csv
import json
import sys
from math import comb, sqrt
from pathlib import Path

import numpy as np

logs, ev, out = map(Path, sys.argv[1:4])
hold = list(csv.DictReader(open(logs / "holdout.csv", encoding="utf-8-sig")))
run = {m: json.load(open(logs / f"{m}.json", encoding="utf-8-sig"))["rows"] for m in ("keyword", "rag", "jev")}
exp = [None if q["expected"] == "NONE" else q["expected"] for q in hold]


def e2e(rows):  # đúng toàn phần: đúng nguồn đầu, hoặc từ chối đúng
    return np.array([(r["retrieved"][:1] == [e]) if e else not r["retrieved"] for r, e in zip(rows, exp)])


def mcnemar(a, b):
    x, y = int((a & ~b).sum()), int((~a & b).sum())
    n = x + y
    return {"only_a": x, "only_b": y, "p": min(1.0, 2 * sum(comb(n, i) for i in range(min(x, y) + 1)) / 2**n) if n else 1.0}


def wilson(k, n, z=1.959964):
    p = k / n
    c, h = (p + z * z / 2 / n) / (1 + z * z / n), z * sqrt(p * (1 - p) / n + z * z / 4 / n / n) / (1 + z * z / n)
    return [k, n, p, c - h, c + h]


ok = {m: e2e(r) for m, r in run.items()}
R = {"end_to_end": {m: int(v.sum()) for m, v in ok.items()}, "jev_vs_keyword": mcnemar(ok["jev"], ok["keyword"]), "jev_vs_rag": mcnemar(ok["jev"], ok["rag"])}
R["by_category"] = {m: {c: [int(v[[q["category"] == c for q in hold]].sum()), sum(q["category"] == c for q in hold)] for c in ("paraphrase", "unaccented", "distractor", "ambiguous")} for m, v in ok.items()}
R["jev_api_latency_ms"] = {"n": 34, "median": float(np.median([r["latency_us"] / 1e3 for r in run["jev"] if r["api_attempted"]])), "min": min(r["latency_us"] / 1e3 for r in run["jev"] if r["api_attempted"])}
sweep = []
for t in (0, .25, .35, .45, .5, .55, .6, .7, .8, .9):
    good = top1 = rej = 0
    for r, e in zip(run["jev"], exp):
        d = r["decision"].split(" · ")
        pred = None
        if r["router"] == "Jev" and d[0] != "OTHER" and int(d[1].rstrip("%")) / 100 >= t:
            pred = d[0]
        top1 += bool(e) and pred == e
        rej += e is None and pred is None
    sweep.append({"thr": t, "top1": top1, "reject": rej, "e2e": top1 + rej})
R["threshold_sweep"] = sweep
S = list(csv.DictReader(open(ev / "comparison.csv", encoding="utf-8-sig")))
R["session"] = {f"{m} {k}": {"wilson": wilson(sum(int(r["correct"]) for r in g), len(g)), "median_abs_bp": float(np.median([abs(float(r["exit_price"]) / float(r["ticker"]) - 1) * 1e4 for r in g])),
                "gross_bp_mean": float(np.mean([(1 if r["forced"] == "LONG" else -1) * (float(r["exit_price"]) / float(r["ticker"]) - 1) * 1e4 for r in g])), "net": round(sum(float(r["forced_net"]) for r in g), 4)}
                for m in ("LIVE", "REPLAY") for k in ("B2", "B3") for g in [[r for r in S if r["mode"] == m and r["model"] == k]]}
d = np.loadtxt(ev / "earlier.csv", delimiter=",", skiprows=1)
d = np.vstack([d, np.loadtxt(ev / "bars.csv", delimiter=",", skiprows=1)])
wf = json.load(open(ev / "walk-forward.json"))
R["fold_abs_move_bp_median"] = []
for i in range(15):
    c = d[i * 10000 : i * 10000 + 159789, 4]
    m = np.abs(c[5:] / c[:-5] - 1) * 1e4
    R["fold_abs_move_bp_median"].append([float(np.median(m[:-10000])), float(np.median(m[-10000:]))])
out.write_text(json.dumps(R, ensure_ascii=False, indent=1), encoding="utf-8")
