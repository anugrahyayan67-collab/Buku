#!/usr/bin/env python3
# Ilustrasi pembuka Bab 14 Kimia Analitik 1 (gaya sama dengan pembuka2.py: adegan alat dan sampel).
# python3 audit/akun-B/gambar14.py -> b14.png dan b14.txt di direktori skrip
import os, numpy as np, matplotlib
matplotlib.use('Agg'); import matplotlib.pyplot as plt
from matplotlib.patches import Circle, Rectangle, FancyBboxPatch, Polygon, Ellipse, FancyArrowPatch, Wedge
E = os.path.dirname(os.path.abspath(__file__)); K = E; os.makedirs(K, exist_ok=True)
TUA, UT, MU, EM, AB, PINK = '#0b3a44', '#13808f', '#9ad6de', '#e9b949', '#8a9a90', '#e86fa8'
KACA, KREM, JG, MERAH, UNGU = '#f3fbfc', '#fffaf0', '#e08a3c', '#c0392b', '#7b3f9e'
F = dict(family='Liberation Sans', color=TUA)
import re
from matplotlib.axes import Axes
_SUP = str.maketrans('⁰¹²³⁴⁵⁶⁷⁸⁹⁺⁻', '0123456789+-')
def _mt(t):   # superskrip & panah setimbang -> mathtext (glif tak ada di Liberation Sans)
    t = re.sub('[⁰¹²³⁴⁵⁶⁷⁸⁹⁺⁻]+', lambda m: '$^{' + m.group(0).translate(_SUP) + '}$', t)
    return t.replace('⇌', r'$\rightleftharpoons$')
_text = Axes.text
Axes.text = lambda self, x, y, s, *a, **k: _text(self, x, y, _mt(str(s)), *a, **k)
W, H = 8.27, 5.0

def kanvas(judul):
    f = plt.figure(figsize=(W, H), dpi=220); ax = f.add_axes([0, 0, 1, 1]); ax.axis('off')
    ax.set_xlim(0, W); ax.set_ylim(0, H); ax.set_aspect('equal')
    ax.text(W / 2, 4.65, judul, ha='center', fontsize=14, fontweight='bold', family='Liberation Sans', color=TUA)
    ax.plot([0.3, 7.97], [0.62, 0.62], color=AB, lw=1.5)          # meja
    return f, ax
def simpan(n, f, cap):
    f.savefig(f'{K}/b{n:02d}.png', transparent=True); plt.close(f); open(f'{K}/b{n:02d}.txt', 'w').write(cap); print('ok', n)
def kotak(ax, x, y, w, h, fc, ec=TUA, lw=1.4, r=0.08, z=2, alpha=1):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle=f'round,pad=0,rounding_size={r}', fc=fc, ec=ec, lw=lw, zorder=z, alpha=alpha))
def panah(ax, a, b, c=EM, lw=2.5, ms=18, ls='-'):
    ax.add_patch(FancyArrowPatch(a, b, arrowstyle='-|>', mutation_scale=ms, color=c, lw=lw, ls=ls, zorder=6))
def label(ax, x, y, t, fs=11, **kw): ax.text(x, y, t, ha='center', fontsize=fs, **{**F, **kw})
def gelas(ax, x, w=1.1, h=1.3, isi=0.6, warna=MU, y=0.64, a=0.8):
    ax.add_patch(Rectangle((x - w / 2 + 0.03, y + 0.03), w - 0.06, h * isi, fc=warna, ec='none', alpha=a, zorder=2))
    ax.plot([x - w / 2, x - w / 2, x + w / 2, x + w / 2], [y + h, y, y, y + h], color=TUA, lw=1.4, zorder=3)
    ax.plot([x - w / 2 - 0.06, x - w / 2], [y + h + 0.04, y + h], color=TUA, lw=1.4, zorder=3)
# Bab 14: memisahkan analit dari pengganggu
f, ax = kanvas('memisahkan sebelum mengukur')
gelas(ax, 1.3, w=1.4, h=1.7, isi=.75, warna='#e8f3f5')
xoffset = [0,.04,-.03,.01,.025,-.02]
for i in range(18):
    x, y = 0.8 + .2*(i%6) + xoffset[i//6], .91 + .36*(i//6) + xoffset[i%6]
    ax.add_patch(Circle((x, y), .07, fc=EM if i in (0,4,8,9,13,17) else '#b9c4c7', ec=TUA, lw=.5, zorder=5))
label(ax, 1.3, 2.6, 'sampel campuran', 10)
panah(ax, (2.15, 1.5), (2.9, 1.5))
ax.add_patch(Polygon([[3.2, 2.9], [4.2, 2.9], [3.78, 2.0], [3.62, 2.0]], fc=KACA, ec=TUA, lw=1.2, zorder=3))
ax.add_patch(Polygon([[3.25, 2.85], [4.15, 2.85], [3.95, 2.45], [3.45, 2.45]], fc='#e7d6a8', ec='none', zorder=4))
ax.add_patch(Polygon([[3.45, 2.45], [3.95, 2.45], [3.78, 2.05], [3.62, 2.05]], fc='#bfe3ea', ec='none', zorder=4))
ax.plot([3.65, 3.65], [2.0, 1.55], color=TUA, lw=1.1); ax.plot([3.75, 3.75], [2.0, 1.55], color=TUA, lw=1.1)
label(ax, 3.7, 3.15, 'membagi antarfase', 10)
panah(ax, (4.45, 2.1), (5.2, 2.9)); panah(ax, (4.45, 1.5), (5.2, 1.0), c=AB)
kotak(ax, 5.3, 2.5, 2.6, 1.0, KREM, ec=EM, lw=1.6)
for i in range(6): ax.add_patch(Circle((5.6 + i * .2, 3.0), .07, fc=EM, ec=TUA, lw=.5, zorder=5))
ax.text(7.05, 2.93, 'analit', fontsize=10, **F)
kotak(ax, 5.3, .75, 2.6, 1.0, '#eef1f1', ec=AB, lw=1.2)
for i in range(12): ax.add_patch(Circle((5.6 + (i%6) * .2, 1.12 + .26*(i//6)), .07, fc='#b9c4c7', ec=TUA, lw=.5, zorder=5))
ax.text(6.95, 1.18, 'pengganggu', fontsize=10, **F)
label(ax, 6.4, 3.75, 'R = jumlah terambil / jumlah awal', 9, color=UT)
simpan(14, f, 'Pada pemisahan ideal ini, keenam partikel analit dan kedua belas partikel pengganggu masing-masing terkumpul di tempat berbeda. Perolehan kembali analit 100 % dan tidak ada pengganggu yang ikut dalam fraksi analit.')
