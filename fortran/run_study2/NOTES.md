# Study 2 (solid-fluid) attempt — 2026-12-20 (STUDY-2 fork)

Source: `weld_s2.f` = weld_r.f + the `c!S2` changes below. Executables/variants in this folder:
`weld_s2` (B1 with L_f=1.19624e11), `weld_s2_noB1` (B1 off), `weld_s2_lf194` (L_f=1.94e9 physical, not run),
`weld_s2_pos_noB1` (cften = +0.49e-3). Inputs: `make_inputs.py [eppath] [coupath] [matpath]` → case1, weld.dat
(Study-1 mesh/heat source; fluid BCs: vx=0 on x=0, vy=0 on y=0, no-slip on outer boundary; id='mixed').
All runs thermoelastic solid path (Bodner path too slow, see RUNLOG run 3) — thesis §8.2 uses Bodner-Partom.

## c!S2 changes (all in weld_s2.f, none in weld_r.f)
1. clearup: `psfrac(i)=1.` — the B1 term saw psfrac=0 at the first formt call (before `volume` ran) and injected
   L_f/dt everywhere → T(1)=21556 K at t=0.5 s. (Bug in the B1 restoration; should go into weld_r.f.)
2. temp/formt: B1 uses `sfrac0` frozen at the start of the time step instead of `psfrac` (which `volume`
   refreshes every iteration, so the latent heat was the iterate-to-iterate change).
3. chcek: under-relaxation theta += 0.5*(gtheta-theta) (numerical only).
4. fshape: body force `fsource(2*i) -= sn(2,2*i)*fdensity*9.81*vjacon` — the listing has NO `*vjacon`, i.e. a
   nodal force rho*g per Gauss point (~7e4 N) instead of rho*g*dA (~1e-2 N). This alone drove the fluid solve to
   |v| ~ 8e8 m/s at the first molten step (RHS decomposition: cfk 3e5, fk3 4e5, fin2 7e-6, fk4 2e-7).
   Candidate for the audit's B6 group (body force) — a genuine missing factor, independent of B5/B6.
5. thermo: `fcv=795.` in the 'nonconstant' branch (audit B4) — otherwise fluid heat capacity is 0.
6. pos variant only: `data cften/+0.49e-03/`.

## Findings
- Fusion latent heat value: thesis p.37 "119.624 J/mm^3" = 1.196e11 J/m^3 is ~60x the physical value for Fe
  (247 kJ/kg x 7850 = 1.94e9 J/m^3). With 1.196e11 a node that melts absorbs dT ≈ 3e4 K in one step and the
  Picard iteration can never converge (seen: gtheta = 16 K after melting). With B1 off the iteration at least
  converges through the first mushy steps. Suggest the thesis number is a unit slip (or B1 was removed for
  exactly this reason).
- B5 (fk4 SFORCE) has negligible magnitude (1e-7) — neither helps nor hurts.
- Fluid system conditioning: penalty dlambda=1e10 with mu_fluid ~4e-3..6e-3 (and mu_solid=0.667e10)
  gives cond(A) ≈ 4e15; LU still solves to 7e-4 relative residual, so the solution is usable.
- Viscosity: matpath='constant' gives mu=0.3699e-3 Pa s (Table 7.2 prefactor without the Arrhenius factor);
  'nonconstant' gives 0.3699e-3*exp(41400/(8.3144*T[°C])) ≈ 6e-3..1e-2 Pa s (realistic for Fe).
- dt = 0.5 s (Study-1 value): first fully molten step gives |v| ≈ 10–25 m/s (viscous Marangoni limit, inertia
  negligible at this dt) and the temperature iteration never converges (convective Courant ~1e4).
  Table 8.1 says the solid-fluid case cost only 6 % more CPU than the all-solid Bodner case, so the original
  did NOT take small steps or long iterations — the printed fluid/temperature scheme therefore differs from
  what was run (further removed/changed lines), or the original velocities were orders of magnitude smaller.
- dt = 5 ms, B1 off, nonconstant (neg_dt005/, pos_dt005/): positive-coefficient case reaches |v| = 0.1–0.8 m/s
  at 8.3–8.5 s (physical range) before the temperature iteration stalls at t = 8.495 s; negative case blows up
  (0.03 → 3e5 m/s) at t = 8.335 s. Both killed after ~180k iterations of one step.
- Flow direction is OPPOSITE to the thesis: cften<0 gives surface vx<0 (toward the origin), cften>0 gives vx>0
  (outward). ftension produces const = (dT/dx)*cften*dx/2 > 0 for cften<0 (outward force), so the sign flip is
  in the assembled system (RHS force sign vs LHS), not in ftension — another candidate altered line
  (e.g. sf3 += +cfk vs -cfk, cf. audit B6 "body force counted twice": `+cfk*dtime` and
  `+(beta*cfk+(1-beta)*pfk)*dtime`).

## Status
No Study-2 comparison figures could be produced: no run reached the 13–15 s molten-pool window.
Not tested: B6 (beta factor on fk, removing the duplicate cfk term) as a stabiliser — recommended next,
together with a sign check of the force terms against (3.53), and L_f = 1.94e9 with B1 on.
