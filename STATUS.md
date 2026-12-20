# STATUS — v1.2.1 (2026-12-20 16:55 Asia/Taipei)

All seven batches transcribed, built (v0.2, black headings, Georgia 12 pt, OMML math) and uploaded to
Drive folder 16TmhoI1n7iuaOLEDMFogI2ErrgbpQl60. v0.1 copies moved to Drive trash.
**Merged v1.0 built (user requested): Modeling_Welding_Thesis_Sheng_1991_rewritten_v1.2.docx (justified body, left-aligned code; supplement S.4–S.6 self-contained: weld.f, imsl_compat.f, case1, make_inputs.py, build steps — round-trip verified: files extracted from the docx compile and run Study 1), Drive 1wkaorpkR2lOqxx9mYs2xDLbGUlJBDjWb, 332 Word pages = original i–xii, 1–247 in printed order + Supplement (2026): restoration table S.2, verification S.3, full revised weld.f (weld_h.f) S.4.** Built by merge_v1.py from the seven batch sources.

| Batch | Scans | Book pages | File (v0.2) | Drive id | Contents |
|---|---|---|---|---|---|
| 1 | 1–15 | i–xii, 1–14 | Thesis_Batch01_pp_i-xii_1-14_v0.2.docx | 14tpjXgPgJFM5xx8BbDq4xkKssmq5hMzI | front matter, Ch.1, Ch.2 to (2.27) |
| 2 | 16–30 | 15–44 | Thesis_Batch02_pp_15-44_v0.2.docx | 1c4XWFA3TBbg_JJucdrco1xgkZZXkn7fP | (2.28)–(2.59), Ch.3 (3.1)–(3.53), Ch.4 (4.1)–(4.35) |
| 3 | 31–45 | 45–74 | Thesis_Batch03_pp_45-74_v0.2.docx | 1VjxaE8EO3FlkADRrQdFsIxNtuhtBCdHl | Figs 4.1–4.4, 5.1; Ch.5 (5.1)–(5.47); Ch.6 §6.1–6.4 |
| 4 | 46–60 | 75–104 | Thesis_Batch04_pp_75-104_v0.2.docx | 17RguaxmzejGFE3aIvkrIKpFeHoA9EFA8 | flowcharts 6.1–6.4; Ch.7 tables 7.1–7.9; Ch.8 text, Table 8.1 |
| 5 | 61–75 | 105–134 | Thesis_Batch05_pp_105-134_v0.2.docx | 1DGLTTTbYUCi7XeO3k_5936dWOgcnCZIC | Figs 8.1–8.28; §9.1 start |
| 6 | 76–89 | 135–154, 241–247 | Thesis_Batch06_pp_135-154_241-247_v0.2.docx | 1df9C-Fw90_Mgq5CpcC77WdOh72ZbYgde | §9.1 end, §9.2, App. A (A.1–A.21, Table A.1), App. B, App. C title + p.241, Refs [1]–[69], Vita |
| 7 | prog.pdf scans 85–142 | 155–240 | Thesis_Batch07_pp_155-240_v0.4.docx | (see below) | Appendix C listing lines 1–4300, 50 lines/page, 8 pt monospace; verified continuous |

## Source scans
- thesis.pdf (89 spreads): everything except pp. 155–240.
- prog.pdf (146 spreads, second upload 2026-12-20): full book; scans 85–142 supplied pp. 155–240. Scans 97–124 are single-page photos.
- Only remaining defect: p. 199 (prog.pdf scan 119) left edge cut off in the photo → listing line 2201 not visible, 2202–2222 partial (marked <cut>). Same code pattern as lines 2524–2544 (p. 205).

## Items flagged for user review (by batch)
- B1: none beyond verbatim typos.
- B2: p.37 last 3 lines clipped at right edge — completed from context ("transformation temperature", "takes place", "bainite and martensite"); (3.5) and (3.44) matrices wider than a text line; several printed index inconsistencies kept as printed ((3.27), (3.41), (3.46), (4.30)).
- B3: (5.19) printed with no equation; (5.13) parenthesis nesting as printed; p.69 "tstryxy"; p.74 "ssigmaxx…" vs p.69 "ssigmxx…".
- B4: Table 7.4 numeric rows printed one row below their labels — re-aligned, note added; Table 7.2 "−0.35" column placement; p.75 "fsigmaxx" for xy; p.90 K^S for fluid; (7.5) "for ≥ 863.4°K" missing T.
- B5: printed misnumbering Figure 8.10/8.11 on pp.112–113 (List of Figures says 8.9/8.10) kept as printed; captions "(c) 39 sec." kept; residual keystone in some figure crops; Fig 8.15 photomicrograph very dark in scan; figure notes placed after caption.
- B7: p.199 lines 2201–2222 cut (see above); statement labels printed flush with line numbers (e.g. "371360  continue" = line 3713, label 60) kept as printed; indentation approximate on pp. 181–182; original typos kept (aoid, papameter, initilize, fearlite, …); duplicate line 564/565 `heat(1)=0.` as printed.
- B6: p.137 "shown in figure ," blank reference as printed; (A.2) sum limits as printed; Ref [28] "Addisio¡n-Wesley" as printed.

## Known limitations
- LibreOffice preview in this workspace does not render OMML; equations verified via LaTeX re-render of the same source. Word rendering not yet confirmed by user.
- Figures: rotation deskewed; perspective (keystone) from book photography not corrected.
- Georgia font is referenced in styles but not installed in this workspace; renders correctly where Georgia exists (Windows/macOS Word).

## Next step
After user review: apply corrections, then merge B1–B6 into one document (page order by printed page number), version v1.0.

## Fortran reconstruction (build/fortran/, 2026-12-20)
- `listing_numbered.txt`: all 4344 lines (1–4300 + p.241), with p.199 lines 2201–2222 restored from the identical block at 2523–2544.
- `weld.f`: fixed-form reformat of the listing, transcription-faithful. Transcription fixes applied back to prog_B/D: stmph→strnph (4×), comment markers 3329c/3343c.
- `weld_t.f`: compiles with gfortran -std=legacy after NON-semantic fixes (common-block names clashing with subroutine names renamed, `external shape`, cputime variable renamed) and these omissions patched:
  1. subroutine `chcek` (p.241): missing `implicit double precision` and `parameter(nmax=…)`; called as `check` (line 393) — name mismatch.
  2. subroutine `soutput`: FORMAT label 101 used (line 4048) but not defined; patched as `101 format(i3,2(',',e10.4))` (same as foutput).
- Unresolved externals: IMSL dl2lsf/dlslsf/dl2lrg/divprk; platform cputime(), imod().
- Dead code (never called): bstress*, cctcurve, ccurve, walker2 (*bstress is passed to divprk).

## Static audit (2026-12-20) — fortran/audit_summary.md, audit_thermal.md, audit_phase.md, audit_mechanics.md
- Report: weld_f_static_audit_v0.1.docx (Drive 1GQo547lbu6PfNFvW4N3XrINpoKAhRIWV).
- A-level (near-certain removed/altered): A1 chcek declarations + name `check`; A2 temperature solution never copied gtheta→theta (update loop missing in check); A3 soutput FORMAT 101; A4 formt 565 duplicate `heat(1)=0.` (should be heat(2)).
- B-level: fusion latent heat absent (tshape/formt); cctdiag 1019 duplicate `vb(i)=0.`; expcof not interpolated in mushy zone; fcv missing in nonconstant branch; fk4 surface-force term computed but never assembled (formf); beta factor / double-counted body force in formf.
- C-level: constant mismatches vs Ch.7 (cwalker, cbodner, smodulus E const, 0.033 vs 0.044 …) — user to judge.
- weld_r.f = weld_t.f + A2 + A4 restored (c!RESTORED markers), compiles clean.
Next: user decides on B/C items → IMSL compatibility layer → rebuild inputs → run Study 1.

## Dynamic verification (2026-12-20) — fortran/RUNLOG.md, git commits 82d1a4e, 4339e88, 5c42ca2
- B1 (fusion latent heat) and B5 (fk4 surface-force assembly) restored; A5 new: `read(7,10)eppath,epcase` (p.62) — without epcase the constitutive routines were never called.
- Transcription fix found by running: line 3308 `common/const/` → `common/bconst/` (verified on scan). Batch 7 rebuilt as v0.4.
- IMSL layer imsl_compat.f (LAPACK + RK45 + cputime); inputs run_study1/make_inputs.py (15×15 mesh, Tables 7.1/7.3/7.4/7.9).
- Study 1 thermoelastic: runs 0–60 s in 1.6 s CPU; peak T 2422 K @12 s (thesis 2306 K); σxx @10 s −2517/−1100(origin)/+1100 MPa vs thesis ≈ −2200/−1000/+1100; residual ≤70 MPa. Plots: run_study1/plots/cmp_fig8_4.png, cmp_fig8_5.png, cmp_sxx.png.
- Cooling slower than Fig 8.5 after 25 s → supports C14 (bottom-boundary coefficient line 839 commented).
- Study 1 viscoplastic (Bodner–Partom): stable at dt=0.1 s, 5 s profile matches Fig 8.11, but >20 CPU-min per step once core >2000 K (cbodner fits give n≈0.2, Z0<0 above 1717 °C). Table 8.1 CPU times imply the original did not → candidate for a further removed/changed line (comment 3142 "dt0/3", or a Z0/n floor). Open.

## Bodner slowdown traced (fortran/HYP_NOTES.md, commit fd33377)
- A6 (high confidence): `cbodner` declares common/path (matpath) but never uses it — the `if(matpath.eq.'constant')` branch giving n=1.055, Z0=2700 MPa (eq 8.5, Study 1) was removed; as printed the T-dependent fits (7.4)/(7.5) extrapolate to n≈0.2, Z0<0 above 1717 °C.
- With it restored (weld_h.f, c!HYP-1): Study-1 Bodner 0–60 s in 3.2 s CPU; CPU ratio viscoplastic/thermoelastic 2.0 vs Table 8.1 1.87. Fig 8.11 qualitative match (5 s, tensile max off-origin); residual tensile ~+100 MPa vs thesis ≈ +800–1000 — sub-incremental scheme strongly dt-dependent; something in `unified`/constants still differs. Open.
- HYP-2 (Z0 floor) and HYP-3 (dt0/3) alone do not cure the slowdown.
- smodulus likely lost the same kind of matpath-switched E(T)/μ(T) block (audit C4).

## Study 2 attempt (fortran/run_study2/NOTES.md, commit 627b72c) — NOT achieved
- Solid phase runs to ~8.3 s; once melting starts the temperature Picard iteration stalls / fluid velocities blow up (dt 0.5 s and 5 ms, both signs).
- New genuine findings: fshape body-force term lacks `*vjacon` (nodal force ρg per Gauss point) — A-level candidate; `clearup` must set psfrac=1 for the B1 term; B4 fcv=795 applied.
- L_f = 119.624 J/mm³ (p.37) is ~60× the physical Fe value (≈1.94 J/mm³ = 1.94e9 J/m³) — unit slip; with it melting nodes cannot converge. Runs done with B1 off.
- Flow direction opposite to thesis for both signs → sign inversion in the assembled fluid RHS near the B6 duplicate `+cfk*dtime` term — candidate altered line.
- Table 8.1 (solid-fluid only +6 % CPU) implies the original scheme was benign → further changed lines in formf/temp likely.
- Next: apply B6 (β on fk, remove duplicate cfk), check force signs vs (3.53), rerun at dt ≤ 5 ms with L_f=1.94e9.

## PDF edition (2026-12-20)
- LibreOffice drops OMML, so the PDF is typeset from the same Markdown/LaTeX source with XeLaTeX: `transcription/merge_pdf.py` → `Modeling_Welding_Thesis_Sheng_1991_rewritten_v1.2.pdf` (342 pages, Liberation Serif / Latin Modern Math; figures pinned to their original page; same supplement).
- Drive 1ogtcRGggi1nxvwKE_xXrtfomAj85BDoZ; repo docs/.
- batch1_src.py: removed its duplicate local helper definitions (now uses mkdocx only). Known: a few wide matrices ((3.5), (3.44)) overflow the text width in both editions, as noted in the B2 review.
