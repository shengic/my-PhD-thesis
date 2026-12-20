# Bodner high-temperature slowdown — hypothesis tests (2026-12-20)
Baseline (weld_r.f, cbodner as printed): Study-1 Bodner, dt=0.1 → minutes of CPU per step above ~2000 K (n≈0.2, Z0<0 from the T-fits).
Evidence: thesis §8.1.3 eq (8.5) states Study 1 used CONSTANT n=1.05, Z0=2700; p.96 states Study 2 uses the T-dependent fits (7.4)/(7.5);
cbodner declares common/path (matpath) but, as printed, never tests it — every other routine that declares common/path uses it.
HYP-1 (weld_h.f): if(matpath.eq.'constant') n=1.055, z0=2700 (functional content of the removed switch).
  dt=0.5: 3.2 s CPU to 60 s (thermoelastic 1.6 s → ratio 2.0; Table 8.1 Convex 2.97/1.59 = 1.87). dt=0.1: 10.6 s. 400 s runs: 13 s / 58 s.
  σxx: 5 s −459/−601 (top, dt .1/.5) vs Fig 8.11 ≈ −400…−500; 10 s −271/−451 vs ≈ −600…−1000; 15–20 s tensile max +690/+1616 vs ≈ +1500…+2000;
  residual (400 s) +98 (dt .5) / ≈0…−60 (dt .1) vs thesis ∞ ≈ +800…+1000 tensile. Shape qualitatively right (relaxation, tensile on cooling,
  max away from origin), magnitudes on cooling and the residual NOT reproduced; strong dt-sensitivity of the sub-incremental scheme.
HYP-3 (weld_h3.f): dt0/3 cap per comment 3142, cbodner as printed → still only t≈10 s after 10 CPU-min. Does not cure the slowdown.
HYP-2 (Z0 floor, parent's weld_exp3.f): did not cure.
HYP-(i) skip plasticity where molten: not applicable to Study 1 (all solid, stemp=ftemp=5000).
Related (out of scope): smodulus has no (7.6) E(T) branch although p.96 says Study 2 used it → same kind of matpath-switched block probably removed there.
