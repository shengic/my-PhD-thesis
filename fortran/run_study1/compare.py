#!/usr/bin/env python3
"""compare.py v0.1 — plot weld.f Study-1 output next to the thesis figures (8.4, 8.5, 8.7/8.11).
Usage: python3 compare.py <run_dir> <tag>   (reads theta.out, solid.out, weld.dat in run_dir)
"""
import re, sys, os
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from PIL import Image
run = sys.argv[1] if len(sys.argv) > 1 else '.'
tag = sys.argv[2] if len(sys.argv) > 2 else 'thermoelastic'
FIG = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'figs')
NR, NA = 15, 15
# mesh
L = open(os.path.join(run, 'weld.dat')).read().split('\n'); n = int(L[0]); xy = {}
for l in L[1:1+n]:
    k, x, y = l.split(); xy[int(k)] = (float(x), float(y))
ne = int(L[1+n]); el = {}
for l in L[2+n:2+n+ne]:
    k, a, b, c, d = map(int, l.split()); el[k] = (a, b, c, d)
nid = lambda i, j: i*NA + j + 1
top_nodes = [nid(i, 0) for i in range(NR)]          # y = 0 surface
left_nodes = [nid(i, NA-1) for i in range(NR)]      # x = 0 symmetry plane
eid = lambda i, j: i*(NA-1) + j + 1
top_el = [eid(i, 0) for i in range(NR-1)]
left_el = [eid(i, NA-2) for i in range(NR-1)]
cent = {k: (sum(xy[a][0] for a in v)/4, sum(xy[a][1] for a in v)/4) for k, v in el.items()}
# temperature
T = {}; cur = None
for l in open(os.path.join(run, 'theta.out')):
    if 'current time' in l: cur = round(float(l.split()[-1]), 3); T[cur] = {}
    else:
        m = re.match(r'\s*(\d+),\s*([-+0-9.Ee]+)', l)
        if m: T[cur][int(m.group(1))] = float(m.group(2))
# stress (element rows: ne,strnxx,strnyy,strnxy,strsxx,strsyy,strsxy,strszz)
S = {}; cur = None; mode = None
for l in open(os.path.join(run, 'solid.out')):
    if 'The current time' in l: cur = round(float(l.split()[-1]), 3); S[cur] = {}; mode = 'disp'
    elif 'strainxx' in l: mode = 'el'
    elif mode == 'el':
        p = l.strip().split(',')
        if len(p) == 8:
            try: S[cur][int(p[0])] = [float(v) for v in p[1:]]
            except ValueError: pass

def tplot(times, fname, title):
    fig, ax = plt.subplots(2, 1, figsize=(6, 9))
    for t in times:
        if t not in T or len(T[t])<NR*NA: continue
        ax[0].plot([xy[k][0] for k in top_nodes], [T[t][k] for k in top_nodes], label=f'{t:g} s')
        ax[1].plot([-xy[k][1] for k in left_nodes], [T[t][k] for k in left_nodes], label=f'{t:g} s')
    ax[0].set_xlabel('Width (m)'); ax[1].set_xlabel('Depth (m)')
    for a in ax: a.set_ylabel('Temperature (K)'); a.set_ylim(300, 2400); a.grid(alpha=.3); a.legend(fontsize=7, ncol=2)
    ax[0].set_title(title + ' (a) y = 0'); ax[1].set_title('(b) x = 0')
    fig.tight_layout(); fig.savefig(fname, dpi=110); plt.close(fig)

def splot(times_solid, times_dash, fname, title, ylim=(-3000, 2000)):
    fig, ax = plt.subplots(2, 1, figsize=(6, 9))
    for t, ls in [(t, '-') for t in times_solid] + [(t, '--') for t in times_dash]:
        if t not in S or len(S[t])<len(el): continue
        ax[0].plot([cent[k][0] for k in top_el], [S[t][k][3] for k in top_el], ls, label=f'{t:g} s')
        ax[1].plot([-cent[k][1] for k in left_el], [S[t][k][3] for k in left_el], ls, label=f'{t:g} s')
    ax[0].set_xlabel('Width (m)'); ax[1].set_xlabel('Depth (m)')
    for a in ax: a.set_ylabel(r'$\sigma_{xx}$ (MPa)'); a.set_ylim(*ylim); a.grid(alpha=.3); a.legend(fontsize=7, ncol=2)
    ax[0].set_title(title + ' (a) y = 0'); ax[1].set_title('(b) x = 0')
    fig.tight_layout(); fig.savefig(fname, dpi=110); plt.close(fig)

def side(ours, thesis, out):
    a = Image.open(ours).convert('RGB'); b = Image.open(thesis).convert('RGB')
    h = max(a.height, b.height); b = b.resize((int(b.width*h/b.height), h)); a = a.resize((int(a.width*h/a.height), h))
    im = Image.new('RGB', (a.width + b.width + 20, h), 'white'); im.paste(a, (0, 0)); im.paste(b, (a.width + 20, 0)); im.save(out)

os.makedirs(os.path.join(run, 'plots'), exist_ok=True)
P = lambda s: os.path.join(run, 'plots', s)
tplot([2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12], P('T_heating.png'), 'weld.f (this run)')
tplot([13, 14, 15, 16, 17, 18, 19, 20, 25, 30, 35, 40, 50], P('T_cooling.png'), 'weld.f (this run)')
splot([5, 10], [15, 20, 30, max(S)], P('sxx.png'), f'weld.f {tag}')
side(P('T_heating.png'), os.path.join(FIG, 'fig8_4.png'), P('cmp_fig8_4.png'))
side(P('T_cooling.png'), os.path.join(FIG, 'fig8_5.png'), P('cmp_fig8_5.png'))
thesis_fig = 'fig8_7.png' if tag == 'thermoelastic' else 'fig8_11.png'
side(P('sxx.png'), os.path.join(FIG, thesis_fig), P('cmp_sxx.png'))
# numbers
tmax = max((max(v.values()), t) for t, v in T.items() if len(v)==NR*NA)
print(f'peak T = {tmax[0]:.0f} K at t = {tmax[1]:g} s (node 1 at that time {T[tmax[1]][1]:.0f} K)')
for t in (5, 10, 15, 20, 30, max(S)):
    if t in S and len(S[t])==len(el):
        sx = [S[t][k][3] for k in el]
        print(f't={t:g}: sigma_xx min {min(sx):.0f} max {max(sx):.0f} MPa; top-surface min {min(S[t][k][3] for k in top_el):.0f}')
# molten zone extent (T > 1808 K) at peak time
hot = [k for k, v in T[tmax[1]].items() if v > 1808.]
if hot: print(f'nodes above 1535 C at t={tmax[1]:g}: {len(hot)}, max x {max(xy[k][0] for k in hot)*1e3:.2f} mm, max depth {-min(xy[k][1] for k in hot)*1e3:.2f} mm')
