"""Write pgfplots data files from the JSON results."""
import json
from pathlib import Path

root = Path(__file__).resolve().parents[1]
load = lambda n: json.loads((root / "results" / f"{n}.json").read_text(encoding="utf-8"))


def dat(name, header, rows):
    (root / "generated" / name).write_text(
        header + "\n" + "\n".join(" ".join(f"{v:.6g}" for v in r) for r in rows) + "\n", encoding="utf-8")


dat("horizons.dat", "i h excess minus plus", [
    (i + 1, r["h"], r["gross_excess"][0], r["gross_excess"][0] - r["gross_excess"][1],
     r["gross_excess"][2] - r["gross_excess"][0]) for i, r in enumerate(load("horizons"))])
iv = load("intervals")["5"]
dat("coverage.dat", "fold static recent scaled", [
    (f + 1, *(100 * iv[m + "50"]["folds"][f] for m in ("static", "recent", "scaled"))) for f in range(15)])
