# merge_v1.py — v1.0 2026-12-20: merge batches 1-7 in printed page order + 2026 supplement
import importlib, re, sys
import mkdocx
captured = {}
def fake_build(parts, name):
    captured[name] = list(parts)
mkdocx.build = fake_build
sys.argv = ['x']
import builtins
for i in range(1, 8):
    importlib.import_module(f'batch{i}_src')
def get(prefix):
    for k, v in captured.items():
        if k.startswith(prefix): return v
    raise KeyError(prefix)
b = [get(f'Thesis_Batch0{i}_') for i in range(1, 8)]
# split batch 6 at page 241
b6 = b[5]
idx = next(i for i, p in enumerate(b6) if '[original page 241]' in p)
# if a page break sits right before the marker, keep it with the second half
if idx > 0 and b6[idx-1].strip() == mkdocx.PB.strip(): idx -= 1
b6a, b6b = b6[:idx], b6[idx:]
PB = mkdocx.PB
def join(chunks):
    out = []
    for c in chunks:
        if out and out[-1].strip() != PB.strip() and c and c[0].strip() != PB.strip():
            out.append(PB)
        out.extend(c)
    return out
parts = join([b[0], b[1], b[2], b[3], b[4], b6a, b[6], b6b])

# ---- 2026 supplement ----
code = open('fortran/weld_h.f').read().rstrip('\n')
supp = [PB, mkdocx.PAGE('Supplement, 2026'), r"""
# Supplement (2026)  Reconstructed and Revised Source Code

This supplement is not part of the 1991 dissertation. It records the reconstruction of the program listed in Appendix C, carried out in December 2026 from the scanned pages, and the lines that had to be restored or corrected before the program would compile and reproduce the Study 1 results of Chapter 8.

## S.1  Method

1. The 4344 numbered lines of Appendix C (pp. 155–241) were transcribed and re-formatted as fixed-form Fortran 77 (`weld.f`).
2. The source was compiled with `gfortran -std=legacy`; the IMSL routines `dl2lrg`, `dl2lsf`, `dlslsf`, `divprk` and the system functions `cputime`, `imod` were replaced by a compatibility layer (`imsl_compat.f`: LAPACK `dgesv`/`dsysv`, an adaptive Runge–Kutta–Fehlberg integrator, `system_clock`).
3. Every subroutine was compared line by line with the equations of Chapters 2–7 (static audit), and Study 1 (solid model, thermoelastic and Bodner–Partom paths) was re-run and compared with Figures 8.4–8.11 and Table 8.1.

## S.2  Lines restored or corrected

| Tag | Location (listing line) | As printed | Restored | Evidence |
|---|---|---|---|---|
| A1 | `subroutine chcek`, 4328 ff. | no `implicit double precision`, no `parameter(nmax,…)`; called as `check` (393) | both declarations; name `check` | `theta(nmax)` cannot compile without `parameter`; link fails on the name |
| A2 | `temp` 377–396 / `check` | new temperature solved into `gtheta` (392), never copied back to `theta`; `check` compares `theta` with `ptheta` | `check` compares `gtheta` with `theta` and sets `theta(i)=gtheta(i)` | otherwise the temperature never changes on the `'all solid'`/`'mixed'` paths |
| A3 | `soutput` 4048 | `write(10,101)` with no `101 format` | `101 format(i3,2(',',e10.4))` | compile error; same format as `foutput` 4152 |
| A4 | `formt` 564–565 | `heat(1)=0.` twice | second line `heat(2)=0.` | duplicate line; `rad(1,·)/rad(2,·)` zeroed in pairs below |
| A5 | main 25 | `read(7,10)eppath` | `read(7,10)eppath,epcase` | p. 62 control data; with `epcase` blank neither `bodner` nor `walker` is ever selected |
| A6 | `cbodner` 3517–3550 | temperature fits (7.4)/(7.5) always applied; `common/path` declared but unused | `if(matpath.eq.'constant')` → n = 1.055, Z₀ = 2700 MPa | eq. (8.5); the fits extrapolate to n ≈ 0.2, Z₀ < 0 above 1717 °C; with the switch the CPU ratio viscoplastic/thermoelastic is 2.0 vs 1.87 in Table 8.1 |
| B1 | `formt`/`tshape` 553, 770 | no fusion latent heat term | `(c^S − c^S_prev)/Δt · L_f` added to the heat source | (2.15), §4.1; note L_f = 119.624 J/mm³ on p. 37 is ≈ 60× the handbook value for Fe (1.94 J/mm³) |
| B5 | `fshape` 2633–2635, `formf` 2346 | `fk4` (surface-force matrix, (3.43)) computed but its assembly loop commented out | loop restored; `+β·fk4·Δt` added to `sf3` | (3.53) |
| T1 | 3308 | `common/const/` | `common/bconst/` | scan p. 225; otherwise the Bodner constants never reach `bodner` |
| T2 | 1802, 1837, 1968 | `stmph` | `strnph` | scan p. 191 (transcription) |
| T3 | 3329, 3343 | comment marker `c` dropped | restored | transcription |
| P1 | `bodner` 3325 | `print*,'vm*cpwork'` | disabled | one line per call; fills the disk |

Lines 2201–2222 (p. 199), cut off in the scan, were restored from the identical block at lines 2523–2544.

Still open after this work (see `STATUS.md` and `audit_summary.md` in the repository): the mushy-zone interpolation of the thermal expansion coefficient (B3), `fcv` in the non-constant branch of `thermo` (B4), the θ-weighting and duplicated body-force term in `formf` (B6), a missing `*vjacon` on the fluid body force in `fshape`, the missing `matpath` branch for E(T), μ(T) of eq. (7.6) in `smodulus`, and the residual-stress level of the Bodner–Partom run, which with the printed sub-incremental scheme is strongly Δt-dependent.

## S.3  Verification against Chapter 8 (Study 1)

| Quantity | Reconstructed run | Dissertation |
|---|---|---|
| Peak temperature, 12 s | 2422 K | 2306 K |
| σ_xx on y = 0 at 10 s (thermoelastic), maximum compression | −2517 MPa | ≈ −2200 MPa |
| σ_xx at the origin, 10 s | −1100 MPa | ≈ −1000 MPa |
| σ_xx through the depth at 10 s | −2600 → +1100 MPa | −2600 → +1100 MPa |
| Residual σ_xx (thermoelastic) | ≤ 70 MPa, decaying | → 0 |
| CPU ratio Bodner–Partom / thermoelastic | 2.0 | 1.87 (Table 8.1) |

Input decks, mesh generator (15 × 15 nodes, 196 elements per Fig. 8.2), comparison plots and the full change log are in the repository `github.com/shengic/my-phd-thesis` (`fortran/RUNLOG.md`, `fortran/run_study1/`).

## S.4  Revised source `weld.f` (2026)

Changes are marked in the source with `c!RESTORED (…)`, `c!HYP-1` and `c!PORT` comments. The listing below carries no line numbers so that it can be copied directly into a file `weld.f`.
""", PB]
# code in pages of 60 lines to keep Word responsive
lines = code.split('\n')
chunk = 70
for i in range(0, len(lines), chunk):
    supp.append('```\n' + '\n'.join(lines[i:i+chunk]) + '\n```\n')

imsl = open('fortran/imsl_compat.f').read().rstrip('\n')
mk = open('fortran/run_study1/make_inputs.py').read().rstrip('\n')
case1 = open('fortran/run_study1/case1').read().rstrip('\n')
supp.append(PB)
supp.append(r"""
## S.5  Compatibility layer `imsl_compat.f` (2026)

Replacements for the IMSL routines `dl2lrg`, `dlslrg`, `dl2lsf`, `dlslsf` (LAPACK `dgesv`/`dsysv`), for `divprk` (adaptive Runge–Kutta–Fehlberg 4(5) honouring the `ido` protocol as used by `walker`), and for the system functions `cputime` and `imod`.
""")
supp.append('```\n' + imsl + '\n```\n')
supp.append(PB)
supp.append(r"""
## S.6  Building and running Study 1

Requirements: gfortran (≥ 9), LAPACK/BLAS (`liblapack-dev`), Python 3 with NumPy for the input generator.

1. Save S.4 as `weld.f` and S.5 as `imsl_compat.f`.
2. Compile: `gfortran -std=legacy -ffixed-line-length-none -O1 -fno-automatic -w weld.f imsl_compat.f -llapack -lblas -o weld`
   (`-fno-automatic` is required: several routines rely on local variables retaining their values between calls, as was the default on the 1990 compiler.)
3. Generate the Study 1 input deck with the script below (`python3 make_inputs.py`), which writes `weld.dat` (15 × 15 nodes, 196 four-node elements, boundary node lists, Tables 7.1/7.3/7.4/7.9) in the format read by the control-data section of §6.1.
4. Control file `case1` (the program reads it from unit 7):
""")
supp.append('```\n' + case1 + '\n```\n')
supp.append(r"""
Line 1: time step, end time, output interval, θ-method parameter; lines 2–3: restart and CPU-limit switches; then the data file name, `id`, `tpath`, `eppath`, `epcase`, `cctpath`, `coupath`, `pcase`, `matpath`, `nrun` (see §6.1 for the meaning of each path indicator). For the Bodner–Partom run change `thermoelastic` to `thermoviscoplastic`; `matpath = constant` selects the Study 1 constants of eq. (8.5).

5. Run: `./weld` in the directory holding `case1` and `weld.dat`. Output files are those of §6.4 (`theta.out`, `solid.out`, …). Run time for 0–60 s: about 2 s (thermoelastic) and 3 s (Bodner–Partom) on a 2026 desktop CPU.

`make_inputs.py`:
""")
supp.append('```\n' + mk + '\n```\n')
parts += supp
mkdocx.build = importlib.reload(mkdocx).build
mkdocx.build(parts, 'Modeling_Welding_Thesis_Sheng_1991_rewritten_v1.2')
