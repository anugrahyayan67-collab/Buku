#!/usr/bin/env python3
# Gambar Bab 9 Kimia Analitik 1: titrasi asam–basa. -> bab09/fig/*.png
import os, numpy as np, matplotlib
matplotlib.use('Agg'); import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter
from scipy import stats
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'bab09', 'fig'); os.makedirs(D, exist_ok=True)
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
Kw = 1e-14
def alfa(h, pks):
    K = [10.0**-p for p in pks]; t = [1.0]; pr = 1.0
    for i, kk in enumerate(K): pr *= kk; t.append(pr/h**(i+1))
    t = np.array(t); return t/t.sum()
def pH_at(V, Ca, Va, pks, Cb):
    Vt = Va + V; C = Ca*Va/Vt; Na = Cb*V/Vt
    def g(p):
        h = 10**-p; a = alfa(h, pks); return h + Na - Kw/h - C*sum(j*a[j] for j in range(len(a)))
    return brentq(g, -1, 15, xtol=1e-10)
def pH_sa(V, C=0.1, Va=50):
    d = (C*V - C*Va)/(Va + V); oh = (d + np.sqrt(d*d + 4*Kw))/2; return 14 + np.log10(oh)

# 1. HOAc vs HCl
V = np.linspace(0, 70, 1401)
f, ax = plt.subplots(figsize=(6.4, 3.7))
ax.axhspan(8.0, 9.8, color='#f3c6d8', alpha=0.6, lw=0); ax.text(61, 8.9, 'fenolftalein', fontsize=8, color='#a0305e', va='center')
ax.axhspan(4.4, 6.2, color='#f7dca8', alpha=0.7, lw=0); ax.text(61, 5.3, 'merah metil', fontsize=8, color=JGT, va='center')
ax.axvspan(5, 45, ymin=0, ymax=0.05, color=MUDA, alpha=0.5, lw=0); ax.text(25, 0.25, 'daerah penyangga (≈ 10–90 % ternetralkan)', fontsize=7.5, color=BIRU, ha='center')
ax.plot(V, pH_sa(V), color=TUA, lw=1.6, ls='--', label='HCl 0,1000 M')
pw = [pH_at(v, 0.1, 50, [4.756], 0.1) for v in V]; ax.plot(V, pw, color=BIRU, lw=2.2, label='HOAc 0,1000 M')
ph_half = pH_at(25, 0.1, 50, [4.756], 0.1); ph_eq = pH_at(50, 0.1, 50, [4.756], 0.1); print('half', ph_half, 'eq', ph_eq)
ax.plot([25], [ph_half], 'o', color=HIJ, ms=6, zorder=4); ax.annotate(f'setengah ekuivalen\npH = p$K_a$ = {k(ph_half)}', (25, ph_half), (12, 7.2), fontsize=8, color=HIJ, arrowprops=dict(arrowstyle='->', color=HIJ, lw=0.8))
ax.plot([50], [ph_eq], 'o', color=JGT, ms=6, zorder=4); ax.annotate(f'titik ekuivalen\npH {k(ph_eq)}', (50, ph_eq), (52, 3.2), fontsize=8, color=JGT, arrowprops=dict(arrowstyle='->', color=JGT, lw=0.8))
ax.set_xlim(0, 70); ax.set_ylim(0, 14); ax.set_xlabel('volume NaOH 0,1000 M (mL)'); ax.set_ylabel('pH')
ax.legend(frameon=False, fontsize=8, loc='upper left'); sumbu(ax); simpan(f, 'asam-lemah')

# 2. H3PO4 + fraksi
pks = [2.148, 7.199, 12.35]; V = np.linspace(0, 80, 1601)
pp = np.array([pH_at(v, 0.1, 25, pks, 0.1) for v in V]); A = np.array([alfa(10**-p, pks) for p in pp])
f, (a1, a2) = plt.subplots(2, 1, figsize=(6.2, 5.6), sharex=True, gridspec_kw={'height_ratios': [1.4, 1]})
a1.plot(V, pp, color=TUA, lw=2)
for v, lab in ((25, 'TE 1'), (50, 'TE 2')):
    p = pH_at(v, 0.1, 25, pks, 0.1); a1.plot([v], [p], 'o', color=JGT, ms=6, zorder=4); a1.text(v + 1.5, p - 0.9, f'{lab}\npH {k(p)}', fontsize=8, color=JGT)
for v, pk, lab in ((12.5, 2.148, 'p$K_{a1}$'), (37.5, 7.199, 'p$K_{a2}$')):
    p = pH_at(v, 0.1, 25, pks, 0.1); a1.plot([v], [p], 'o', color=HIJ, ms=5, zorder=4); a1.text(v - 1, p + 0.7, f'pH {k(p)}\n({lab} {k(pk)})', fontsize=7.5, color=HIJ, ha='right')
a1.axvline(75, color=TUA, lw=0.6, ls=':'); a1.text(74, 2.2, 'TE 3 (75 mL)\ntak terlihat', fontsize=7.5, color=TUA, ha='right')
a1.set_ylim(0, 14); a1.set_ylabel('pH'); sumbu(a1)
for j, (c, lab) in enumerate(zip((MUDA, BIRU, JG, JGT), ('H₃PO₄', 'H₂PO₄$^{-}$', 'HPO₄$^{2-}$', 'PO₄$^{3-}$'))): a2.plot(V, A[:, j], color=c, lw=2, label=lab)
for v in (25, 50): a2.axvline(v, color=JGT, lw=0.7, ls='--'); a1.axvline(v, color=JGT, lw=0.7, ls='--')
a2.set_ylabel('fraksi α'); a2.set_xlabel('volume NaOH 0,1000 M (mL)'); a2.set_xlim(0, 80); a2.legend(frameon=False, fontsize=8, ncol=4, loc='upper center', bbox_to_anchor=(0.5, 1.18)); sumbu(a2)
f.align_ylabels((a1, a2)); f.tight_layout(); simpan(f, 'fosfat')
