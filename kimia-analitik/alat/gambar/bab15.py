#!/usr/bin/env python3
# Gambar Bab 15 Kimia Analitik 1: distilasi. -> bab15/fig/*.png
import os, numpy as np, matplotlib
matplotlib.use('Agg'); import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter
from scipy import stats
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'bab15', 'fig'); os.makedirs(D, exist_ok=True)
plt.rcParams.update({'font.family': 'Liberation Sans', 'font.size': 10, 'axes.edgecolor': '#0e2748', 'axes.labelcolor': '#0e2748',
                     'xtick.color': '#0e2748', 'ytick.color': '#0e2748', 'axes.spines.top': False, 'axes.spines.right': False,
                     'mathtext.fontset': 'custom', 'mathtext.rm': 'Liberation Sans', 'mathtext.it': 'Liberation Sans:italic', 'mathtext.default': 'regular'})
TUA, BIRU, MUDA, JG, JGT, HIJ = '#0e2748', '#1b75bc', '#7fc0f0', '#f0a060', '#b5541c', '#1a8a6a'
koma = FuncFormatter(lambda v, p: (f'{v:g}').replace('.', ',').replace('-', '−'))
def k(v, d=2): return f'{v:.{d}f}'.replace('.', ',').replace('-', '−')
def simpan(f, nama): f.savefig(f'{D}/{nama}.png', dpi=220, bbox_inches='tight'); plt.close(f); print('ok', nama)
def sumbu(ax, x=True, y=True):
    if x: ax.xaxis.set_major_formatter(FuncFormatter(lambda v, p: (f'{v:g}').replace('.', ',').replace('-', '−')))
    if y: ax.yaxis.set_major_formatter(FuncFormatter(lambda v, p: (f'{v:g}').replace('.', ',').replace('-', '−')))
from scipy.optimize import brentq
ANT = dict(benzena=(6.90565, 1211.033, 220.790), toluena=(6.95464, 1344.8, 219.482))
def p(s, T): A, B, C = ANT[s]; return 10**(A - B/(C + T))
def bubble(x): return brentq(lambda T: x*p('benzena', T) + (1 - x)*p('toluena', T) - 760, 60, 130)
x = np.linspace(0, 1, 201); T = np.array([bubble(v) for v in x]); y = x*np.array([p('benzena', t) for t in T])/760
f, ax = plt.subplots(figsize=(6.0, 4.0))
ax.plot(x, T, color=BIRU, lw=2.2, label='titik gelembung (cair)'); ax.plot(y, T, color=JGT, lw=2.2, label='titik embun (uap)')
# anak tangga
xs = 0.50; pts = []
for i in range(2):
    t = bubble(xs); ys = xs*p('benzena', t)/760; pts.append((xs, t, ys))
    ax.plot([xs, ys], [t, t], color=TUA, lw=1.3); ax.plot([xs], [t], 'o', color=BIRU, ms=5); ax.plot([ys], [t], 'o', color=JGT, ms=5)
    t2 = bubble(ys); ax.plot([ys, ys], [t, t2], color=TUA, lw=1, ls=':'); xs = ys
    print('tangga', i+1, round(pts[-1][0], 3), round(t, 2), round(pts[-1][2], 3))
ax.annotate(f'garis hubung {k(pts[0][1], 1)} °C:\nx = 0,50 → y = {k(pts[0][2], 3)}', (0.6, pts[0][1]), (0.06, 86), fontsize=8, color=TUA, arrowprops=dict(arrowstyle='->', color=TUA, lw=0.8))
ax.text(0.30, 81.5, 'cair', fontsize=9, color=BIRU); ax.text(0.355, 97.8, 'cair + uap', fontsize=8.5, color=TUA); ax.text(0.62, 103, 'uap', fontsize=9, color=JGT)
ax.set_xlim(0, 1); ax.set_ylim(78, 113); ax.set_xlabel('fraksi mol benzena (x atau y)'); ax.set_ylabel('suhu (°C)')
ax.legend(frameon=False, fontsize=8, loc='upper right'); sumbu(ax); simpan(f, 'txy')
