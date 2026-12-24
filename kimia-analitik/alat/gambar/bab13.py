#!/usr/bin/env python3
# Gambar Bab 13 Kimia Analitik 1: titrasi. -> bab13/fig/*.png
import os, numpy as np, matplotlib
matplotlib.use('Agg'); import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter
from scipy import stats
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'bab13', 'fig'); os.makedirs(D, exist_ok=True)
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
s = 0.05916; EFe, ECe, nFe = 0.68, 1.44, 2.5
def E(V):
    n = 0.1*V
    if abs(n - nFe) < 1e-12: return (EFe + ECe)/2
    return EFe + s*np.log10(n/(nFe - n)) if n < nFe else ECe + s*np.log10((n - nFe)/nFe)
V = np.concatenate([np.linspace(0.3, 24.97, 400), [25.0], np.linspace(25.03, 50, 400)]); Ev = [E(v) for v in V]
f, ax = plt.subplots(figsize=(6.3, 3.7))
ax.axhspan(1.06 - s, 1.06 + s, color='#cfe3f5', lw=0); ax.text(1, 1.06, 'feroin: merah → biru pucat', fontsize=8, color=BIRU, va='center')
ax.plot(V, Ev, color=TUA, lw=2.2)
for v, e, lab, dx, dy in ((12.5, 0.68, '½ $V_e$: E = E°′(Fe) = 0,68 V', -11.5, 0.09), (25, 1.06, 'titik ekuivalen: 1,06 V', 1.5, -0.13), (50, 1.44, '2 $V_e$: E = E°′(Ce) = 1,44 V', -24, 0.07)):
    ax.plot([v], [e], 'o', color=JGT, ms=6, zorder=4); ax.text(v + dx, e + dy, lab, fontsize=8, color=JGT)
ax.axvline(25, color=JGT, lw=0.6, ls=':')
ax.set_xlim(0, 52); ax.set_ylim(0.5, 1.6); ax.set_xlabel('volume Ce$^{4+}$ 0,1000 M (mL)'); ax.set_ylabel('E terhadap SHE (V)'); sumbu(ax); simpan(f, 'ce-fe')
