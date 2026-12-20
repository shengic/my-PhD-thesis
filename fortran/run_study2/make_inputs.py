#!/usr/bin/env python3
"""make_inputs.py (Study 2) v0.1 (2026-12-20) — solid-fluid deck for weld.f; derived from Study-1 deck for weld.f
Geometry (thesis §8, Fig 8.1/8.2): quarter-plane x in [0,0.02] m, y in [-0.01,0] m,
welding source at the upper-left corner (0,0). Fan mesh: 15 rays x 15 rings = 225 nodes,
14 x 14 = 196 quadrilaterals, graded toward the corner (innermost ring at r0, leaving a
negligible notch of area ~pi r0^2/4 so that no two nodes coincide).
Files written: case1 (control data, §6.1), weld.dat (mesh + BC, read by sfinput/tinput).
Usage: python3 make_inputs.py [thermoelastic|thermoviscoplastic] [coupling|no coupling] [constant|nonconstant]
"""
import sys, math
eppath = sys.argv[1] if len(sys.argv) > 1 else 'thermoelastic'
coupath = sys.argv[2] if len(sys.argv) > 2 else 'no coupling'
matpath = sys.argv[3] if len(sys.argv) > 3 else 'constant'
W, D = 0.02, 0.01            # width (x), depth (|y|)
NR, NA = 15, 15              # rings, rays
r0 = 1.0e-4                  # innermost ring radius [m]
q = 1.32                     # geometric grading ratio
thc = math.atan2(D, W)       # ray through the far corner (0.02,-0.01)
# rays: 9 from 0 to thc (right wall gets 8 edges), 6 more to pi/2 (bottom gets 6 edges)
ang = [thc * k / 8 for k in range(9)] + [thc + (math.pi/2 - thc) * k / 6 for k in range(1, 7)]
assert len(ang) == NA
def L(th):                   # distance from corner to the boundary along a ray
    c, s = math.cos(th), math.sin(th)
    return min(W / c if c > 1e-12 else 9e9, D / s if s > 1e-12 else 9e9)
nodes = {}                   # (i ring, j ray) -> (x, y)
for j, th in enumerate(ang):
    Lj = L(th)
    for i in range(NR):
        if i == 0: r = r0
        else: r = r0 + (Lj - r0) * (q**i - 1) / (q**(NR-1) - 1)
        nodes[(i, j)] = (r * math.cos(th), -r * math.sin(th))
nid = lambda i, j: i * NA + j + 1
elems = []
for i in range(NR-1):
    for j in range(NA-1):
        a, b, c, d = nid(i, j), nid(i+1, j), nid(i+1, j+1), nid(i, j+1)
        P = {n: nodes[k] for k, n in [((i,j),a),((i+1,j),b),((i+1,j+1),c),((i,j+1),d)]}
        # counter-clockwise check (shoelace > 0)
        xs = [P[a], P[b], P[c], P[d]]
        area = 0.5 * sum(xs[k][0]*xs[(k+1)%4][1] - xs[(k+1)%4][0]*xs[k][1] for k in range(4))
        elems.append((a, b, c, d) if area > 0 else (a, d, c, b))
# ---- solid BC (sfinput): k, nsbcx, vx, nsbcy, vy, nfbcx, fvx, nfbcy, fvy ; 0 = displ/velocity, 1 = force
sbc = {}                                  # [nsbcx,vx,nsbcy,vy,nfbcx,fvx,nfbcy,fvy]
def ent(k): return sbc.setdefault(k, [1, 0.0, 1, 0.0, 1, 0.0, 1, 0.0])
for i in range(NR):
    v = ent(nid(i, NA-1)); v[0] = 0; v[4] = 0        # x = 0 symmetry: ux = 0, fluid vx = 0
    v = ent(nid(i, 0));    v[6] = 0                  # y = 0 free surface: fluid vy = 0 (flat surface), tangential Marangoni traction via ftension
for j in range(NA):
    x, y = nodes[(NR-1, j)]
    v = ent(nid(NR-1, j)); v[4] = 0; v[6] = 0        # outer boundary (right wall, bottom): fluid no-slip (solid there anyway)
    if abs(y + D) < 1e-9: v[2] = 0                   # bottom y = -0.01: uy = 0
# ---- thermal boundary edges (tinput): k, n1, n2, type(1 heat,2 radi,3 weld,4 butt), v1, v2
tb = []
for i in range(NR-1):                     # welding surface y = 0 (ray j = 0)
    tb.append((nid(i, 0), nid(i+1, 0), 3))
for j in range(NA-1):                     # outer ring: right wall (radi) / bottom (butt)
    x1, y1 = nodes[(NR-1, j)]; x2, y2 = nodes[(NR-1, j+1)]
    typ = 4 if (abs(y1 + D) < 1e-9 and abs(y2 + D) < 1e-9) else 2
    tb.append((nid(NR-1, j), nid(NR-1, j+1), typ))
assert len(tb) <= 60
with open('weld.dat', 'w') as f:
    f.write(f'{NR*NA}\n')
    for i in range(NR):
        for j in range(NA):
            x, y = nodes[(i, j)]; f.write(f'{nid(i,j)} {x:.8e} {y:.8e}\n')
    f.write(f'{len(elems)}\n')
    for n, e in enumerate(elems, 1): f.write(f'{n} {e[0]} {e[1]} {e[2]} {e[3]}\n')
    f.write(f'{len(sbc)}\n')
    for k in sorted(sbc):
        a, vx, b, vy, c, fvx, d, fvy = sbc[k]; f.write(f'{k} {a} {vx} {b} {vy} {c} {fvx} {d} {fvy}\n')
    # tinput: qmax rb v z0 (eq 8.1)
    f.write('3685. 0.006 0.002 0.02\n')          # z0: code uses z = z0 - v t, so +0.02 reaches the origin at t = 10 s
    f.write(f'{len(tb)}\n')
    for n, (a, b, t) in enumerate(tb, 1): f.write(f'{n} {a} {b} {t} 0. 0.\n')
    f.write('0\n')                        # no prescribed temperatures
with open('case1', 'w') as f:
    f.write('Study 2 solid-fluid model - regenerated input deck 2026-12-20\n')
    f.write('0.5 60. 0.5 1.\n')           # begin end dtime ptime
    f.write('off 100.\n')                 # switch1 cputime(h)
    f.write('off 1000.\n')                # switch2 weldtime
    f.write('weld.dat\n')
    f.write('mixed\n')
    f.write('theta\n')
    f.write(f'{eppath}\n')
    f.write('bodner\n')                   # epcase (record read together with eppath, format a50)
    f.write('no phase\n')
    f.write(f'{coupath}\n')
    f.write('plane strain\n')
    f.write(f'{matpath}\n')
    f.write('initial run\n')
print('nodes', NR*NA, 'elems', len(elems), 'solid bc nodes', len(sbc), 'thermal edges', len(tb))
