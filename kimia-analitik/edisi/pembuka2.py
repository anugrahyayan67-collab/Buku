#!/usr/bin/env python3
# Ilustrasi pembuka bab Kimia Analitik 1 (gaya terang, sesuai isi bab).
# python3 edisi/pembuka2.py -> _kerja/pembuka/bNN.png, bNN.txt
import os, numpy as np, matplotlib
matplotlib.use('Agg'); import matplotlib.pyplot as plt
from matplotlib.patches import Circle, Rectangle, FancyBboxPatch, Polygon, Ellipse, FancyArrowPatch
E = os.path.dirname(os.path.abspath(__file__)); K = f'{E}/_kerja/pembuka'; os.makedirs(K, exist_ok=True)
TUA, UT, MU, EM, AB, PINK = '#0b3a44', '#13808f', '#9ad6de', '#e9b949', '#8a9a90', '#e86fa8'
F = dict(family='Liberation Sans', color=TUA)
W, H = 8.27, 5.0
def kanvas():
    f = plt.figure(figsize=(W, H), dpi=220); ax = f.add_axes([0, 0, 1, 1]); ax.axis('off'); ax.set_xlim(0, W); ax.set_ylim(0, H); ax.set_aspect('equal'); return f, ax
def simpan(n, f, cap):
    f.savefig(f'{K}/b{n:02d}.png', transparent=True); plt.close(f); open(f'{K}/b{n:02d}.txt', 'w').write(cap)
def kotak(ax, x, y, w, h, fc, ec=TUA, lw=1.4, r=0.08, z=2, alpha=1):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle=f'round,pad=0,rounding_size={r}', fc=fc, ec=ec, lw=lw, zorder=z, alpha=alpha))

# Bab 1: dari sampel sampai angka — neraca analitik, buret dan erlenmeyer, angka hasil
f, ax = kanvas()
# meja
ax.plot([0.3, 7.97], [0.62, 0.62], color=AB, lw=1.5)
# neraca analitik
kotak(ax, 0.55, 0.62, 2.5, 0.55, '#e6f4f6')                          # badan
kotak(ax, 0.75, 0.74, 0.95, 0.3, TUA, r=0.04, z=3)                  # layar
ax.text(1.22, 0.89, '0,5105 g', ha='center', va='center', fontsize=10, color='#7fffd4', family='Liberation Mono', zorder=4)
for i in range(3): ax.add_patch(Circle((2.15 + 0.28 * i, 0.89), 0.08, fc=MU, ec=TUA, lw=0.8, zorder=3))
kotak(ax, 0.7, 1.17, 2.2, 1.75, '#f3fbfc', ec=UT, lw=1.2, r=0.05, alpha=0.9)   # pelindung angin kaca
ax.plot([1.8, 1.8], [1.17, 2.92], color=UT, lw=0.8, alpha=0.6)
ax.add_patch(Ellipse((1.8, 1.33), 1.0, 0.12, fc=AB, ec=TUA, lw=1, zorder=4))   # piringan
kotak(ax, 1.55, 1.38, 0.5, 0.55, '#fdfdfd', ec=TUA, lw=1.1, r=0.04, z=5)      # botol timbang
ax.add_patch(Rectangle((1.58, 1.4), 0.44, 0.22, fc='#f6e6b8', ec='none', zorder=6))
ax.add_patch(Rectangle((1.5, 1.93), 0.6, 0.1, fc=TUA, ec='none', zorder=6))
ax.text(1.8, 3.15, 'menimbang', ha='center', fontsize=11, **F)
# panah 1
ax.add_patch(FancyArrowPatch((3.25, 1.9), (4.05, 1.9), arrowstyle='-|>', mutation_scale=18, color=EM, lw=2.5))
# statif + buret
ax.plot([4.55, 4.55], [0.62, 4.15], color=AB, lw=3); ax.plot([4.25, 4.85], [0.62, 0.62], color=AB, lw=5)
ax.plot([4.55, 5.25], [3.25, 3.25], color=AB, lw=2.5)
bx = 5.3
ax.add_patch(Rectangle((bx - 0.09, 1.95), 0.18, 2.2, fc='#f3fbfc', ec=TUA, lw=1.1, zorder=3))
ax.add_patch(Rectangle((bx - 0.07, 1.95), 0.14, 1.35, fc=MU, ec='none', zorder=4))
for i in range(12): ax.plot([bx - 0.09, bx - 0.02], [4.05 - i * 0.18] * 2, color=TUA, lw=0.6, zorder=5)
ax.add_patch(Rectangle((bx - 0.2, 1.82), 0.4, 0.1, fc=EM, ec=TUA, lw=0.8, zorder=5))
ax.add_patch(Polygon([[bx - 0.04, 1.82], [bx + 0.04, 1.82], [bx, 1.62]], fc='#f3fbfc', ec=TUA, lw=0.8, zorder=5))
ax.add_patch(Ellipse((bx, 1.47), 0.07, 0.1, fc=MU, ec=UT, lw=0.6, zorder=5))   # tetes
# erlenmeyer berwarna merah muda (titik akhir fenolftalein)
ax.add_patch(Polygon([[bx - 0.12, 1.38], [bx + 0.12, 1.38], [bx + 0.12, 1.15], [bx + 0.55, 0.64], [bx - 0.55, 0.64], [bx - 0.12, 1.15]], fc='#f3fbfc', ec=TUA, lw=1.2, zorder=3))
ax.add_patch(Polygon([[bx - 0.3, 0.94], [bx + 0.3, 0.94], [bx + 0.53, 0.66], [bx - 0.53, 0.66]], fc=PINK, ec='none', alpha=0.75, zorder=4))
for k, a in [(1.0, .25), (0.6, .35)]: ax.add_patch(Ellipse((bx, 0.8), 1.3 * k, 0.4 * k, fc=PINK, ec='none', alpha=a * 0.4, zorder=2))
ax.text(4.95, 4.35, 'menitrasi', ha='center', fontsize=11, **F)
# panah 2
ax.add_patch(FancyArrowPatch((6.0, 1.9), (6.6, 1.9), arrowstyle='-|>', mutation_scale=18, color=EM, lw=2.5))
# kartu hasil
kotak(ax, 6.65, 1.25, 1.45, 1.35, '#fffaf0', ec=EM, lw=1.6, r=0.1)
ax.text(7.375, 2.2, 'kadar Fe', ha='center', fontsize=9.5, **F)
ax.text(7.375, 1.78, '35,24 %', ha='center', fontsize=15, fontweight='bold', family='Liberation Sans', color=UT)
ax.text(7.375, 1.45, '± 0,05 %', ha='center', fontsize=10, **F)
ax.text(7.375, 3.0, 'angka yang\ndapat dipercaya', ha='center', fontsize=10.5, **F)
ax.text(W / 2, 4.65, 'dari sampel sampai angka', ha='center', fontsize=14, fontweight='bold', family='Liberation Sans', color=TUA)
simpan(1, f, 'Proses analisis klasik dalam tiga langkah: sampel ditimbang dengan neraca analitik, dititrasi sampai titik akhir, lalu hasilnya dilaporkan sebagai angka beserta ketidakpastiannya.')
print('ok1')
