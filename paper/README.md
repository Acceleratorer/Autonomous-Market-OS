# Accuracy Is Not Edge (arXiv-style manuscript)

- `main.tex`, `sections/body.tex`, `references.bib`: manuscript. PDF: `Accuracy-Is-Not-Edge.pdf`.
- Build: `powershell -ExecutionPolicy Bypass -File build.ps1` (tectonic).
- Experiments (Python 3.12, NumPy). Set `B3_DATA` to the folder with `b3.py`, `earlier.csv`, `bars.csv`:
  `python analysis/horizons.py`, `intervals.py`, `baselines.py`; then `make_figs.py` and `check_numbers.py`.
- Figure data `generated/folds.dat` and `reliability.dat` come from the course analysis (`analysis/extended_eval.py`).

## Before any submission
1. All three authors must read it and agree to be listed; ask the instructor about the acknowledgement.
2. arXiv first-time submitters may need an endorsement (q-fin / cs.CE / cs.LG).
3. Built here with XeTeX (tectonic) only; the pdfLaTeX path is written but **not tested**. Include `main.bbl` (in `build/`) when uploading source.
4. The new experiments are exploratory and reuse the evaluation period.
5. Keep or edit the "Use of AI tools" statement so that it is accurate.
6. The paper says the experiment scripts, retrieval logs and results accompany it: upload `analysis/`, `results/`, `evidence/` as arXiv ancillary files (`anc/`), or commit them and cite the commit.
