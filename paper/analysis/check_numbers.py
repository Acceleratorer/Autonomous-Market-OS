"""Check the manuscript's tables and headline figures against the JSON results.
Run from the paper directory: python analysis/check_numbers.py"""
import json
import sys
from pathlib import Path

root = Path(__file__).resolve().parents[1]
load = lambda n: json.loads((root / "results" / f"{n}.json").read_text(encoding="utf-8"))
tex = (root / "sections/body.tex").read_text(encoding="utf-8") + (root / "main.tex").read_text(encoding="utf-8")
H, I, M, A, Q = (load(n) for n in ("horizons", "intervals", "baselines", "ablation-and-calibration", "retrieval"))


def f(x, d):
    s = f"{abs(x):,.{d}f}".replace(",", "{,}")
    return ("$-$" if x < 0 else "") + s


def ci(v, d=2, k=1):
    return f"[{f(k * v[1], d)}, {f(k * v[2], d)}]"


want = []
for k, v in M.items():
    if k in ("ridge 0.05", "logistic", "reversal 5m"):
        want.append(f"{f(v['correct'], 0)} & {f(100 * v['acc'], 2)} & {f(v['brier'], 6)}")
        if k != "ridge 0.05":
            want.append(f"{f(100 * v['b3_minus'][0], 2)} {ci(v['b3_minus'], k=100)}")
for r in H:
    want.append(f"{r['h']} & {f(100 * r['acc'][0], 2)} & {f(100 * r['acc_down'], 2)} & {f(r['gross'][0], 2)} & "
                f"{f(r['gross_short'], 2)} & {f(r['gross_excess'][0], 2)} {ci(r['gross_excess'])} & {f(r['abs_move'], 1)}")
for h, d in I.items():
    for m in ("static", "recent", "scaled"):
        if m == "recent" and h != "5":
            continue
        a, b = d[m + "50"], d[m + "80"]
        lo, hi = min(a["folds"]), max(a["folds"])
        delta = "---" if m == "static" else f(a["loss_vs_static"][0], 3)
        want.append(f"{f(100 * a['coverage'][0], 1)} ({f(100 * lo, 1)}--{f(100 * hi, 1)}) & "
                    f"{f(100 * b['coverage'][0], 1)} & {delta} & {f(a['width'], 1)}")
h5, h240 = H[1], H[-1]
want += [f"{f(h5['gross'][0], 3)}~bp (interval {ci(h5['gross'], 3)})", f"$-{abs(h5['gross_excess'][0]):.3f}$~bp {ci(h5['gross_excess'], 3)}",
         f"short {f(100 * (1 - h5['long_share']), 1)}\\%", f"{f(h5['gross_top1'], 2)}~bp", f"{f(h5['top1_excess'][0], 2)}~bp has interval {ci(h5['top1_excess'])}",
         f"fires {f(h240['trades'], 0)} times", f"lose {f(-h240['trade_net_usdt'], 2)}~USDT", f"{f(100 * h240['trade_win'], 0)}\\% win rate",
         f"expected calibration error~\\cite{{guo2017calibration}} of {f(100 * A['ece'], 2)}~pp",
         f"between {f(A['p3_quantiles'][2], 3)} and {f(A['p3_quantiles'][6], 3)}",
         f"on {Q['end_to_end']['keyword']}, {Q['end_to_end']['rag']} and {Q['end_to_end']['jev']}", f"$p={f(Q['jev_vs_keyword']['p'], 2)}$"]
bad = [w for w in want if w not in tex]
for w in bad:
    print("MISSING", w)
print(f"{len(want) - len(bad)}/{len(want)} numbers match")
sys.exit(bool(bad))
