#!/usr/bin/env python3
# Ilustrasi pembuka bab Bengkel Ilmuwan (gaya terang, sesuai isi bab) dan gambar halaman bagian (gaya gelap bercahaya).
# python3 edisi/pembuka2.py -> _kerja/pembuka/b00.png (Pembuka), bNN.png + bNN.txt, bagI.png ...
import os, numpy as np, matplotlib
matplotlib.use('Agg'); import matplotlib.pyplot as plt
from matplotlib.patches import Circle, FancyArrowPatch
E = os.path.dirname(os.path.abspath(__file__)); K = f'{E}/_kerja/pembuka'; os.makedirs(K, exist_ok=True)
TUA, UT, LG, AM, AM2, HJ = '#0f3b44', '#1f7a8c', '#8fd3df', '#c77d1a', '#f0b44c', '#1a8a6a'
NV, BR, BM = '#0e2748', '#1b75bc', '#7fc0f0'
FONT = dict(family='Liberation Sans')
W, H = 8.27, 5.0
def kanvas():
    f = plt.figure(figsize=(W, H), dpi=220); ax = f.add_axes([0, 0, 1, 1]); ax.axis('off')
    ax.set_xlim(0, W); ax.set_ylim(0, H); ax.set_aspect('equal'); return f, ax
def simpan(nama, f, cap=None):
    f.savefig(f'{K}/{nama}.png', transparent=True); plt.close(f)
    if cap: open(f'{K}/{nama}.txt', 'w').write(cap)
def panah(ax, a, b, c, lw=1.6, ms=12, z=5):
    ax.add_patch(FancyArrowPatch(a, b, arrowstyle='-|>', mutation_scale=ms, color=c, lw=lw, zorder=z, shrinkA=0, shrinkB=0))

# ---------- Pembuka: tali bergelombang, titik P naik-turun, puncak maju
f, ax = kanvas()
lam, A0, x0, x1, yb = 2.3, 0.62, 0.55, 7.75, 2.35
x = np.linspace(x0, x1, 600)
for k, (ph, al) in enumerate([(0.9, .16), (0.45, .32), (0.0, 1.0)]):
    y = yb + A0 * np.sin(2 * np.pi * (x - x0) / lam - 2 * np.pi * ph / 1.0 * 0.25 * 0 - ph * 2 * np.pi / 4)
    ax.plot(x, y, color=BR if al == 1 else BM, lw=3.2 if al == 1 else 2.0, alpha=al, solid_capstyle='round', zorder=2 + k)
ax.add_patch(plt.Rectangle((x0 - .28, yb - 1.25), .16, 2.5, fc=TUA, ec='none'))   # tangan/pemegang
ax.plot([x0 - .12, x0], [yb, yb], color=TUA, lw=3)
xp = x0 + 2.0 * lam - 0.08
for yy, al in [(yb + A0, .25), (yb - A0, .25)]:
    ax.add_patch(Circle((xp, yy), .1, fc=AM2, ec='none', alpha=al, zorder=6))
yP = yb + A0 * np.sin(2 * np.pi * (xp - x0) / lam)
ax.add_patch(Circle((xp, yP), .12, fc=AM, ec='white', lw=1.2, zorder=7))
ax.annotate('', (xp, yb + A0 + .25), (xp, yb - A0 - .25), arrowprops=dict(arrowstyle='<|-|>', color=AM, lw=1.6, mutation_scale=12), zorder=6)
ax.text(xp + .2, yb - A0 - .32, 'P', color=AM, fontsize=15, fontweight='bold', **FONT)
xc = x0 + 1.25 * lam
panah(ax, (xc - .45, yb + A0 + .42), (xc + .95, yb + A0 + .42), UT, lw=2.2, ms=15)
ax.text(xc + .25, yb + A0 + .6, 'puncak maju', color=UT, fontsize=10.5, ha='center', **FONT)
ax.text(xp, yb + A0 + .55, 'titik naik-turun', color=AM, fontsize=10.5, ha='center', **FONT)
ax.text(W / 2, 4.62, 'satu tali, dua gerak', ha='center', color=TUA, fontsize=14, fontweight='bold', **FONT)
ax.plot([x0, x1], [yb, yb], color=TUA, lw=.8, ls=(0, (4, 4)), alpha=.5, zorder=1)
simpan('b00', f, 'Titik P hanya bergerak naik-turun di tempatnya, sementara puncak gelombang berpindah ke kanan.')

# ---------- Bab 1: bandul berstrobo A -> B -> A dan jejak x-t satu getaran
f, ax = kanvas()
px, py, L = 2.25, 4.35, 2.6
ax.plot([px - .6, px + .6], [py, py], color=TUA, lw=3)
th0 = np.deg2rad(32)
ts = np.linspace(0, 1, 13)
for i, t in enumerate(ts):
    th = -th0 * np.cos(2 * np.pi * t)
    bx, by = px + L * np.sin(th), py - L * np.cos(th)
    al = .18 if 0 < i < 12 else 1
    ax.plot([px, bx], [py, by], color=TUA, lw=.9, alpha=al * .9, zorder=2)
    c = AM if t <= .5 else BR
    ax.add_patch(Circle((bx, by), .16, fc=c, ec='white', lw=.8, alpha=max(al, .35 if i % 3 == 0 else .2), zorder=3))
arc = np.linspace(-th0, th0, 100)
ax.plot(px + (L + .38) * np.sin(arc), py - (L + .38) * np.cos(arc), color=UT, lw=1, ls=(0, (3, 3)), alpha=.6)
for th, lb in [(-th0, 'A'), (0, 'O'), (th0, 'B')]:
    ax.text(px + (L + .62) * np.sin(th), py - (L + .62) * np.cos(th) - .08, lb, ha='center', va='center', color=TUA, fontsize=12, fontweight='bold', **FONT)
# grafik x-t
gx0, gx1, gy = 4.55, 7.85, 2.55; amp = .95
ax.plot([gx0, gx1 + .1], [gy, gy], color=TUA, lw=1); ax.plot([gx0, gx0], [gy - amp - .25, gy + amp + .35], color=TUA, lw=1)
tt = np.linspace(0, 1.25, 300); xx = gx0 + (gx1 - gx0 - .15) * tt / 1.25
ax.plot(xx, gy - amp * np.cos(2 * np.pi * tt), color=BR, lw=2.6, zorder=3)
xT = gx0 + (gx1 - gx0 - .15) / 1.25
for xv in (gx0, xT): ax.add_patch(Circle((xv, gy - amp), .09, fc=AM, ec='white', lw=.8, zorder=4))
ax.annotate('', (gx0, gy - amp - .45), (xT, gy - amp - .45), arrowprops=dict(arrowstyle='<|-|>', color=AM, lw=1.5, mutation_scale=11))
ax.text((gx0 + xT) / 2, gy - amp - .72, 'satu getaran: T', ha='center', color=AM, fontsize=10.5, fontweight='bold', **FONT)
ax.text(gx0 - .12, gy + amp + .2, 'x', ha='right', color=TUA, fontsize=11, style='italic', **FONT)
ax.text(gx1 + .12, gy - .25, 't', color=TUA, fontsize=11, style='italic', **FONT)
ax.text(W / 2, 4.62, 'kapan satu getaran selesai?', ha='center', color=TUA, fontsize=14, fontweight='bold', **FONT)
simpan('b01', f, 'Bandul yang dilepas dari A baru mengulang keadaannya setelah kembali ke A: A → B → A, satu periode T pada grafik.')

# ---------- Halaman bagian (gaya gelap bercahaya)
def glow(ax, x, y, c, lw, z=2):
    for k, a in [(7, .05), (3.5, .12), (1.6, .3), (1, 1)]:
        ax.plot(x, y, color=c, lw=lw * k, alpha=a, solid_capstyle='round', zorder=z)
def bagian(nama, gambar):
    f = plt.figure(figsize=(8.27, 5.9), dpi=200); ax = f.add_axes([0, 0, 1, 1]); ax.axis('off')
    ax.set_xlim(0, 8.27); ax.set_ylim(0, 5.9); gambar(ax); f.savefig(f'{K}/{nama}.png', transparent=True); plt.close(f)
def g1(ax):   # tiga bandul berbeda fase, jejak sinus memanjang ke kanan
    for i, (ph, c) in enumerate([(0, '#8fd3df'), (.9, '#f0b44c'), (1.8, '#7fc0f0')]):
        t = np.linspace(0, 7.2, 500); y = 3.0 + .55 * np.cos(2 * np.pi * t / 2.4 + ph) - i * 0 + (i - 1) * 1.25
        glow(ax, 0.9 + t, y, c, .9 * (1 - .15 * i))
        ax.scatter([0.9], [y[0]], s=90, color='white', zorder=5); ax.scatter([0.9], [y[0]], s=500, color=c, alpha=.25, zorder=4, lw=0)
def g2(ax):   # dua pulsa bertemu dan bersuperposisi
    x = np.linspace(0.3, 8.0, 800)
    for xc, c in [(2.6, '#8fd3df'), (5.7, '#f0b44c')]:
        glow(ax, x, 2.9 + 1.1 * np.exp(-((x - xc) / .45) ** 2), c, 1.0)
    glow(ax, x, 2.9 + 0 * x, '#7fc0f0', .4, 1)
def g3(ax):   # celah ganda: muka gelombang melingkar dan pola terang-gelap
    for r in np.arange(.5, 5.5, .55):
        for cy in (2.45, 3.45):
            a = np.linspace(-1.1, 1.1, 200); glow(ax, 1.3 + r * np.cos(a), cy + r * np.sin(a), '#8fd3df', .35)
    y = np.linspace(.4, 5.5, 400); I = np.cos(np.pi * (y - 2.95) / .55) ** 2 * np.exp(-((y - 2.95) / 2.2) ** 2)
    for yy, ii in zip(y[::4], I[::4]): ax.plot([7.3, 7.7], [yy, yy], color='#f0b44c', alpha=float(ii), lw=3)
    ax.plot([1.3, 1.3], [0, 2.3], color='white', lw=3); ax.plot([1.3, 1.3], [2.6, 3.3], color='white', lw=3); ax.plot([1.3, 1.3], [3.6, 5.9], color='white', lw=3)
bagian('bagI', g1); bagian('bagII', g2); bagian('bagIII', g3)
print('ok pembuka2')
