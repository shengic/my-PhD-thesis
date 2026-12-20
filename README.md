# Thesis transcription — Modeling Welding (I. C. Sheng, Rutgers 1991)
Version 1.2.1 — 2026-12-20 (PDF edition via merge_pdf.py; supplement self-contained and round-trip tested; merged thesis v1.0 with 2026 supplement; weld.f reconstructed, Study 1 verified)

Pipeline (workspace /home/claude/thesis):
1. `thesis.pdf` (89 two-page spread photos, 340 ppi) → `pdftoppm -r 200` → `pages/h-NN.png`
2. split each spread at the gutter → `halves/sNNL.png`, `halves/sNNR.png` (177 half pages)
3. per batch: visual transcription → `build/batchNN_src.py` (Markdown + LaTeX math) → `mkdocx.build()`
   → pandoc → `.docx` (OMML equations, Georgia 12 pt, `ref.docx` styles) → upload to Drive folder
   16TmhoI1n7iuaOLEDMFogI2ErrgbpQl60
4. figures: `fig.py` crops the region from the half page, deskews (Hough), flattens illumination,
   whitens bleed-through; inserted with caption. Tables rebuilt as Word tables.
Conventions: one Word page per original page, grey `[original page N]` marker top-right;
original spelling preserved verbatim (no corrections).
Program listing: prog.pdf → `ppages/h-085..142.png` (150 dpi) → 4 parallel transcriptions `prog/prog_A..D.md` → `batch7_src.py`.
Batch plan: B1 scans 1–15 (i–xii, 1–14) · B2 16–30 · B3 31–45 · B4 46–60 · B5 61–75 · B6 76–89 · B7 prog.pdf 85–142 (pp.155–240).
Final merge only after the user has reviewed all batches.

Merged document: `merge_v1.py` → `Modeling_Welding_Thesis_Sheng_1991_rewritten_v1.2.docx` (docs/ in the repo; also on Drive).
Repository: https://github.com/shengic/my-phd-thesis
PDF edition: `transcription/merge_pdf.py` (XeLaTeX) → `docs/…_v1.2.pdf`.
