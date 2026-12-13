#!/usr/bin/env python3
# Gambar Bab 11 Kimia Analitik 1: kompleksometri. -> bab11/fig/*.png
import os, numpy as np, matplotlib
matplotlib.use('Agg'); import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter
from scipy import stats
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'bab11', 'fig'); os.makedirs(D, exist_ok=True)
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
pK = [0.0, 1.5, 2.00, 2.69, 6.13, 10.37]
def aY(pH):
    h = 10.0**-np.asarray(pH, float); t = []; pr = 1.0
    for n in range(7):
        t.append(h**(6 - n)*pr)
        if n < 6: pr *= 10**-pK[n]
    t = np.array(t); return t[6]/t.sum(0)
logKf = dict(Mg=8.79, Ca=10.65, Cu=18.78, Zn=16.5, Al=16.4, Fe3=25.1)
def pM_curve(V, CM=0.0100, VM=50, CY=0.0200, K=1e10):
    out = []
    for v in V:
        Vt = VM + v; M = CM*VM/Vt; Y = CY*v/Vt; b = M + Y + 1/K; x = (b - np.sqrt(b*b - 4*M*Y))/2
        m = M - x
        if m < 1e-3*M and Y > M:  # cabang setelah TE: lebih teliti
            m = x/(K*(Y - x))
        out.append(-np.log10(m))
    return np.array(out)

# 1. Cu-NH3
lk = [4.04, 3.43, 2.80, 1.48]; beta = np.cumsum([0] + lk); beta = 10**beta
def frac(Lf): t = beta*Lf**np.arange(5)[:, None] if np.ndim(Lf) else beta*Lf**np.arange(5); return t/t.sum(0)
def bebas(CN, CCu=0.01): return brentq(lambda Lf: Lf + CCu*(np.arange(5)*frac(Lf)).sum() - CN, 1e-12, CN)
Ls = bebas(0.04); print('NH3 bebas 1:4', Ls, frac(Ls))
lL = np.linspace(-6, 0, 400); Fr = frac(10**lL)
f, (a1, a2) = plt.subplots(1, 2, figsize=(7.6, 3.3), gridspec_kw={'width_ratios': [1.35, 1]})
cols = [TUA, BIRU, MUDA, JG, JGT]
for n in range(5): a1.plot(lL, Fr[n], color=cols[n], lw=2, label=['Cu$^{2+}$', 'CuL', 'CuL$_2$', 'CuL$_3$', 'CuL$_4$'][n])
a1.axvline(np.log10(Ls), color=HIJ, lw=1, ls='--'); a1.text(np.log10(Ls) - 0.1, 0.93, 'NH₃ : Cu = 4 : 1', fontsize=7.5, color=HIJ, ha='right')
a1.set_xlabel('log [NH₃] bebas'); a1.set_ylabel('fraksi'); a1.legend(frameon=False, fontsize=7.5, loc='center left'); sumbu(a1)
r = np.linspace(0.02, 2, 300); pc = []
for x in r:
    Lf = bebas(0.04*x); pc.append(-np.log10(0.01*frac(Lf)[0]))
a2.plot(r, pc, color=BIRU, lw=2, label='NH₃ (ligan monodentat)')
Kc = 10**(logKf['Cu'] + np.log10(aY(10))); VV = r*25; a2.plot(r, pM_curve(VV, K=Kc), color=JGT, lw=2, label='EDTA, pH 10')
a2.axvline(1, color=TUA, lw=0.6, ls=':'); a2.set_xlabel('fraksi stoikiometri'); a2.set_ylabel('pCu'); a2.legend(frameon=False, fontsize=7.5, loc='upper left'); sumbu(a2)
f.tight_layout(); simpan(f, 'cu-amonia')

# 2. log K' vs pH
pH = np.linspace(1, 13, 400); la = np.log10(aY(pH))
f, (a1, a2) = plt.subplots(1, 2, figsize=(7.6, 3.6), gridspec_kw={'width_ratios': [1.6, 1]})
nm = dict(Fe3='Fe$^{3+}$', Cu='Cu$^{2+}$', Zn='Zn$^{2+}$', Al='Al$^{3+}$', Ca='Ca$^{2+}$', Mg='Mg$^{2+}$')
cc = dict(Fe3=JGT, Cu=BIRU, Zn=HIJ, Al=MUDA, Ca=TUA, Mg=JG)
for m in ('Fe3', 'Cu', 'Zn', 'Al', 'Ca', 'Mg'):
    y = logKf[m] + la; a1.plot(pH, y, color=cc[m], lw=2, label=nm[m])
    pmin = brentq(lambda p: logKf[m] + np.log10(aY(p)) - 8, 0.5, 13); a1.plot([pmin], [8], 'o', color=cc[m], ms=5); print(m, 'pH min', round(pmin, 2))
a1.axhline(8, color=TUA, lw=0.8, ls='--'); a1.text(12.9, 8.4, "log K′ = 8", fontsize=8, color=TUA, ha='right')
a1.set_xlim(1, 13); a1.set_ylim(0, 26); a1.set_xlabel('pH'); a1.set_ylabel("log K′f"); a1.legend(frameon=False, fontsize=7.5, ncol=2, loc='upper left'); sumbu(a1)
a2.plot(pH, la, color=TUA, lw=2); a2.set_xlabel('pH'); a2.set_ylabel('log α(Y$^{4-}$)'); a2.set_xlim(1, 13)
for x0, s in ((4.5, 2), (8.2, 1)):
    a2.text(x0, np.log10(aY(x0)) + 1.2, f'kemiringan ≈ {s}', fontsize=7.5, color=BIRU, ha='center')
for p_ in (2.69, 6.13, 10.37): a2.axvline(p_, color=MUDA, lw=0.6, ls=':')
sumbu(a2); f.tight_layout(); simpan(f, 'logk-ph')
for x0 in (2.0, 2.4, 4.5, 8.2): print('slope at', x0, (np.log10(aY(x0 + 0.05)) - np.log10(aY(x0 - 0.05)))/0.1)

# 3. Ca pada beberapa pH
V = np.linspace(0.05, 40, 800)
f, ax = plt.subplots(figsize=(6.3, 3.7))
for p_, c in ((6, MUDA), (8, BIRU), (10, TUA), (12, JGT)):
    K = 10**(logKf['Ca'] + np.log10(aY(p_))); ax.plot(V, pM_curve(V, K=K), color=c, lw=2, label=f'pH {p_} (log K′ {k(np.log10(K))})')
ax.axvline(25, color=TUA, lw=0.6, ls=':'); ax.text(25.4, 1.6, 'titik ekuivalen\n25,00 mL', fontsize=8, color=TUA)
ax.set_xlim(0, 40); ax.set_xlabel('volume EDTA 0,0200 M (mL)'); ax.set_ylabel('pCa'); ax.legend(frameon=False, fontsize=8, loc='upper left'); sumbu(ax); simpan(f, 'ca-ph')

# 4. Mg dan Ca dengan EBT
V = np.linspace(20, 30, 600)
f, ax = plt.subplots(figsize=(6.3, 3.7))
for m, c, mid in (('Mg', BIRU, 5.4), ('Ca', JGT, 3.8)):
    K = 10**(logKf[m] + np.log10(aY(10))); ax.plot(V, pM_curve(V, K=K), color=c, lw=2.2, label=f'{m}$^{{2+}}$')
    ax.axhspan(mid - 1, mid + 1, color=c, alpha=0.15, lw=0); ax.text(20.2, mid, f'transisi EBT–{m}: p{m} {k(mid, 1)} ± 1', fontsize=7.5, color=c, va='center')
ax.axvline(25, color=TUA, lw=0.6, ls=':')
ax.set_xlim(20, 30); ax.set_xlabel('volume EDTA 0,0200 M (mL)'); ax.set_ylabel('pM'); ax.legend(frameon=False, fontsize=8.5, loc='lower right'); sumbu(ax); simpan(f, 'ebt')
