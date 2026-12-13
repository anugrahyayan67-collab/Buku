#!/usr/bin/env python3
# Gambar Bab 10 Kimia Analitik 1: titrasi. -> bab10/fig/*.png
import os, numpy as np, matplotlib
matplotlib.use('Agg'); import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter
from scipy import stats
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'bab10', 'fig'); os.makedirs(D, exist_ok=True)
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
import math
from scipy.optimize import brentq
Ksp = dict(AgCl=1.8e-10, AgI=8.3e-17)
def V_from_pAg(pAg, Ca, Va, Cb, K):
    ag = 10**-pAg; d = ag - K/ag; return Va*(Ca + d)/(Cb - d)
def pAg_at(V, K, Ca=0.05, Va=50, Cb=0.1): return brentq(lambda p: V_from_pAg(p, Ca, Va, Cb, K) - V, -math.log10(Cb) + 1e-6, 30)
# 1. pAg dan pCl
V = np.concatenate([np.linspace(0.05, 24.5, 300), np.linspace(24.5, 25.5, 400), np.linspace(25.5, 35, 200)])
pA = np.array([pAg_at(v, Ksp['AgCl']) for v in V]); pC = -np.log10(Ksp['AgCl']) - pA
pek = -np.log10(np.sqrt(Ksp['AgCl'])); print('pAg ek', pek)
f, ax = plt.subplots(figsize=(6.3, 3.6))
ax.plot(V, pA, color=BIRU, lw=2.2, label='pAg'); ax.plot(V, pC, color=HIJ, lw=2.2, label='pCl')
ax.axhline(pek, color=TUA, lw=0.7, ls=':'); ax.text(8, pek + 0.15, f'cermin: pAg = pCl = {k(pek)}', fontsize=8, color=TUA)
ax.plot([25], [pek], 'o', color=JGT, ms=6, zorder=4); ax.annotate('titik ekuivalen\n25,00 mL', (25, pek), (27.5, 6.6), fontsize=8, color=JGT, arrowprops=dict(arrowstyle='->', color=JGT, lw=0.8))
ax.text(12, 9.2, 'Cl$^{-}$ berlebih: [Cl$^{-}$] diatur stoikiometri', fontsize=7.5, color=HIJ, ha='center')
ax.text(31, 3.2, 'Ag$^{+}$ berlebih', fontsize=7.5, color=BIRU, ha='center')
ax.set_xlim(0, 35); ax.set_ylim(0, 10); ax.set_xlabel('volume AgNO₃ 0,1000 M (mL)'); ax.set_ylabel('pAg atau pCl'); ax.legend(frameon=False, fontsize=8.5, loc='lower left', bbox_to_anchor=(0.0, 0.12)); sumbu(ax); simpan(f, 'pag-pcl')
# 2. campuran I- + Cl-
Ca_I, Ca_Cl, Va, Cb = 0.05, 0.08, 50, 0.1
def V_mix(pAg):
    ag = 10**-pAg
    def g(V):
        Vt = V + Va; I0 = Ca_I*Va/Vt; C0 = Ca_Cl*Va/Vt
        return Cb*V/Vt - ag - (I0 - min(Ksp['AgI']/ag, I0)) - (C0 - min(Ksp['AgCl']/ag, C0))
    return brentq(g, 0, 200)
P = np.linspace(1.6, 15.5, 3000); Vm = np.array([V_mix(p) for p in P]); o = np.argsort(Vm); Vm, P = Vm[o], P[o]; s = (Vm <= 75) & (Vm > 0.3)
plat = -np.log10(Ksp['AgCl']/(Ca_Cl*Va/75)); print('dataran', plat)
f, ax = plt.subplots(figsize=(6.3, 3.6))
ax.plot(Vm[s], P[s], color=TUA, lw=2.2)
ax.axhline(plat, color=HIJ, lw=0.8, ls='--'); ax.text(32, plat + 0.25, f'AgCl mulai mengendap: pAg {k(plat)}', fontsize=8, color=HIJ)
for v, lab in ((25, 'TE I$^{-}$\n25,00 mL'), (65, 'TE Cl$^{-}$\n65,00 mL')): ax.axvline(v, color=JGT, lw=0.7, ls=':'); ax.text(v + 0.8, 12.2 if v == 25 else 6.0, lab, fontsize=8, color=JGT)
ax.text(10, 15.2, 'AgI mengendap', fontsize=8, color=BIRU); ax.text(40, 6.9, 'AgCl mengendap', fontsize=8, color=BIRU)
ax.set_xlim(0, 75); ax.set_ylim(0, 16); ax.set_xlabel('volume AgNO₃ 0,1000 M (mL)'); ax.set_ylabel('pAg'); sumbu(ax); simpan(f, 'campuran-halida')
