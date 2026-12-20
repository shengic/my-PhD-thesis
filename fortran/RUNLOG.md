# RUNLOG — weld.f dynamic verification (v0.1, 2026-12-20)

## Files
- `listing_numbered.txt` — the 4344 listing lines (transcription, with fixes noted below).
- `weld.f` — fixed-form reformat of the listing, no semantic change.
- `weld_t.f` — compile-only fixes + A1/A3.
- `weld_r.f` — **the runnable source**: weld_t.f + A2, A4, A5, B1, B5 restorations + `c!PORT` items. Every change is marked `c!RESTORED (xx)` or `c!PORT`.
- `imsl_compat.f` — IMSL/system replacements (dl2lrg, dl2lsf, dlslsf → LAPACK dgetrf/dgetrs; divprk → adaptive Dormand–Prince RK5(4); cputime → cpu_time; imod → mod).
- `run_study1/make_inputs.py` — regenerates `case1` + `weld.dat` (mesh, BCs, heat-source data).
- `run_study1/compare.py` — plots vs thesis figures.
- Build: `gfortran -std=legacy -ffixed-line-length-none -O1 -fno-automatic -w weld_r.f imsl_compat.f -o weld -llapack -lblas`

## Source changes in weld_r.f (beyond weld_t.f)
| Tag | Where | Change | Reason |
|---|---|---|---|
| A2 | `chcek` | convergence test now `abs((gtheta-theta)/theta)`; added `do 20 … theta(i)=gtheta(i)` | solution was never copied back to `theta` |
| A4 | `formt` 565 | `heat(1)=0.` → `heat(2)=0.` | duplicate line |
| A5 | main 35 | `read(7,10)eppath` → `read(7,10)eppath,epcase` | thesis §6.1 lists both; without it `epcase` is blank and neither bodner nor walker is ever called (unified 3188–3190). `case1` therefore has an extra record after eppath. |
| B1 | `formt`/`tshape` | nodal `dsf(j)=(sfrac-psfrac)/dtime` (only when id='mixed') passed as 4 extra args; `qlatent += Σ N_i dsf_i · 1.19624e11 · vjacon` | fusion latent heat L_f = 119.624 J/mm³ (p.37) in the same form as the 6.6108e9 transformation term. Note: `psfrac` is refreshed by `volume` inside the temperature iteration, so dsf is the change since the last `volume` call (≈ the time-step change once converged). Zero in Study 1. |
| B5 | `fshape` 2633–2635, `formf` 2346–2351 | `do 270` loop for `fk4` uncommented; `sf3 += beta*fk4*dtime` | SFORCE term, (3.43)/(3.53) with θ̂ → beta. Not exercised in Study 1. |
| PORT | `bodner` 3325 | `print*,'vm*cpwork'` commented out | one line per Bodner call; filled the disk (tens of GB) in the viscoplastic run |

## Transcription errors found by compiling/running (fixed in listing_numbered.txt, prog_*.md, weld*.f)
- 3308 `common/const/` → `common/bconst/` (verified on scan p.221). With the wrong name the Bodner constants never reached `bodner` (cz = vm = 0 → no plastic strain at all).
- 3329, 3343: comment marker `c` dropped.
- 1802/1837/1968 `stmph` → `strnph` (verified on scan p.191).

## Input deck (run_study1)
- Geometry/mesh: 0.02 × 0.01 m quarter plane, fan mesh 15 rays × 15 rings, graded (q = 1.32), innermost ring r0 = 0.1 mm (tiny notch instead of 15 coincident nodes at the corner). Fig 8.2 is a similar fan but its exact node positions are not recoverable.
- Heat source (eq 8.1): qmax 3685 W, rb 0.006 m, v 0.002 m/s. **z0 = +0.02** because `qlaser` uses z = z0 − v·t (thesis text says −0.02 with +z travel; with the code's sign convention −0.02 moves the source away — first run stayed at 300 K).
- BCs (8.3): x=0 ux=0; y=−0.01 uy=0; y=0 'weld' edges (Gaussian flux + air cooling); x=0.02 'radi'; y=−0.01 'butt'. No prescribed temperatures.
- Materials: `matpath='constant'` → K 46.1, c 477, ρ 7850, E 3e5 MPa, ν 0.3, α 1.17e-5 (code constants, = eqs 8.2/8.4).
- case1: `all solid / theta / thermoelastic|thermoviscoplastic / bodner / no phase / no coupling / plane strain / constant / initial run`.

## Runs
1. **Thermoelastic, dt = 0.5 s, 0.5–60 s** (`run_study1/`): 1.6 s CPU. Peak T 2422 K at t = 12 s (thesis 2306 K, t = 12–13 s). σxx at 10 s: −2517 MPa on y=0 (min at x≈1.7 mm, dip to −1100 at the origin), −2600 → +1100 MPa through the depth (thesis Fig 8.7: ≈ −2200, −1000 dip, −2600 → +1100). 5 s: −660 (thesis ≈ −500). 20 s: +300 (thesis +500). Residual σxx at 60 s ≤ 70 MPa and decaying (thesis: 1e-3–1e-4 MPa at ∞). Plots: `run_study1/plots/cmp_fig8_4.png`, `cmp_fig8_5.png`, `cmp_sxx.png`.
   - Cooling after 25 s is slower than Fig 8.5 (30 s: 1200 K vs ≈800 K). Experiments `exp_484.1`, `exp_2904.63` (bottom coefficient raised after 25 s) and `exp_2904always` (bottom coefrad = 2904.63 throughout, i.e. the commented line 839 active) show the thesis curves lie between "2904.63 after 25 s" and "2904.63 always"; peak T with 2904.63-always is 2348 K (closer to 2306). This supports audit item C14 (bottom boundary coefficient) having been different when the thesis runs were made. weld_r.f left as printed.
2. **Thermoviscoplastic (Bodner–Partom), dt = 0.5 s**: diverges at t ≈ 8 s — the explicit sub-incremental fixed-point iteration in `unified` oscillates at sub-steps ≥ ~0.1 s (dt is doubled after every fast-converging sub-step with no cap below dt0; comment 3142 says "use dt0/3" but code 3143 caps at dt0 — candidate altered line), then hits the 5-CPU-minute `stop` (which also crashes on `format(e10.4)` applied to the integer `ireset`, line 4264/3265 — original bug).
3. **Thermoviscoplastic, dt = 0.1 s** (`tvp_dt01/`): numerically stable (no blow-up through t ≈ 10.5 s; σxx min −880 MPa at 7 s, −264 MPa at 10 s vs −1390 / −2517 MPa thermoelastic — plastic relaxation as in Fig 8.11), **but extremely slow once the core exceeds ~2000 K**: minutes of CPU per 0.1 s global step. Cause: in `cbodner` the fits n(T) = −1.0524+2394.74/T and Z0(T) = −4950+8.5e6/T give n ≈ 0.2 and Z0 < 0 above 1717 °C (Study 1 keeps the molten core "solid"), the Bodner flow law becomes almost purely viscous, and the explicit fixed-point sub-stepping in `unified` is only stable for sub-steps ≈ 1e-5 s, each one paid for with a double → 4 failed iterations → halve cycle (thousands of `ireset` per Gauss point per step). Table 8.1 (Bodner case only 2.6× the thermoelastic CPU time) says the original did not suffer this, so either the original limited the sub-step growth (comment 3142 "use dt0/3" vs code `dt0`), floored Z0/n at high temperature, or lowered E in the hot zone — all candidates for the removed/changed lines. Experiments that did NOT cure it: Z0 floor at 100 MPa (`weld_exp3.f`, `tvp_z0floor/`), cputime via system_clock (removed the getrusage overhead that dominated profiles), -O0.
   - Note: stdout is block-buffered when redirected, so `time` lines in run.log lag; progress is best read from `solid.out`.
   - Partial results of the long run are reported in the final report (see parent summary); the run was left to proceed for the session's background limit.
4. **Original bug**: `unified` 3264 writes the integer `ireset` with `format(e10.4)` → runtime error when the 5-minute guard fires. Not fixed (listing-faithful); fix would be `i10` or `float(ireset)`.

## Study 2 attempt (STUDY-2 fork, 2026-12-20) — see run_study2/NOTES.md
- weld_s2.f (c!S2 markers): psfrac init, frozen-sfrac latent heat, under-relaxation, body-force Jacobian, fcv=795.
- Result: no run reached the molten-pool window (13–15 s). Blockers: (1) L_f = 1.196e11 J/m^3 (thesis p.37) makes
  the melting iteration non-convergent (dT ~ 3e4 K per melted node); (2) at dt = 0.5 s fluid |v| ~ 10–25 m/s and
  the convective temperature iteration never converges; at dt = 5 ms |v| ~ 0.1–0.8 m/s but the iteration still
  stalls / the negative case blows up; (3) flow direction opposite to the thesis for both signs of cften.
- Table 8.1 (solid-fluid only +6 % CPU over all-solid) implies the original scheme was far more benign than the
  printed one → more removed/changed lines likely in formf/temp.
