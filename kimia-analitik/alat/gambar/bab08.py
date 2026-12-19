#!/usr/bin/env python3
# Gambar Bab 8 Kimia Analitik 1: titrimetri. -> bab08/fig/*.png
import os, numpy as np, matplotlib
matplotlib.use('Agg'); import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter
from scipy import stats
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'bab08', 'fig'); os.makedirs(D, exist_ok=True)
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
Kw = 1e-14
def pH_sa(Ca, Va, Cb, Vb):
    d=(Ca*Va-Cb*Vb)/(Va+Vb)
    l=-math.log10((abs(d)+math.hypot(d,2e-7))/2)
    return l if d>=0 else 14-l

f,axes=plt.subplots(1,2,figsize=(8.1,3.8),sharey=True,gridspec_kw={'wspace':.11})
for i,ax in enumerate(axes):
    V=np.unique(np.r_[np.linspace(0,70,701),np.linspace(49.6,50.4,1601),50.])
    ax.axhspan(8,9.8,color='#f3c6d8',alpha=.56,lw=0)
    ax.axhspan(4.4,6.2,color='#f7dca8',alpha=.62,lw=0)
    for C,c in ((.1,TUA),(.001,BIRU)):
        ax.plot(V,[pH_sa(C,50,C,v) for v in V],color=c,lw=1.8,label='0,1000 M' if C==.1 else '0,001000 M')
        if i:
            for v in (49.9,50.1):ax.scatter(v,pH_sa(C,50,C,v),s=26,c=c,edgecolor='white',lw=.6,zorder=6)
    ax.set_ylim(0,14);ax.set_xlabel('Volume NaOH (mL)');sumbu(ax)
    ax.set_title(['Seluruh titrasi','Sekitar titik ekuivalen'][i],fontsize=11,color=TUA)
    if not i:
        ax.set_xlim(0,70);ax.set_ylabel('pH')
        ax.text(2,8.65,'Fenolftalein',color='#973155',fontsize=9)
        ax.text(2,5.02,'Merah metil',color=JGT,fontsize=9)
        ax.legend(fontsize=8,frameon=False,loc='upper left')
    else:
        ax.set_xticks([49.8,49.9,50,50.1,50.2]);ax.set_xlim(49.785,50.215);ax.tick_params(labelsize=8)
        for x in (49.9,50.1):ax.axvline(x,color=JGT,ls='--',lw=.9)
        ax.scatter(50,7,c=JGT,s=30,zorder=7)
        ax.annotate('pH 7,00',(50,7),(50.06,6.8),color=JGT,fontsize=8,arrowprops=dict(arrowstyle='-',color=JGT))
simpan(f,'kurva-asam-kuat')
lam = dict(H=349.65, Na=50.08, Cl=76.31, OH=198.0, OAc=40.9)
def kap1(v):
    Vt = 100 + v; nCl = 1.0; nNa = 0.1*v; nH = max(nCl - nNa, 0); nOH = max(nNa - nCl, 0)
    k_ = (lam['H']*nH + lam['Na']*nNa + lam['Cl']*nCl + lam['OH']*nOH)/Vt; return k_, k_*Vt/100
Ka = 10**-4.756
def kap2(v):
    Vt = 100 + v; Cl = 0.5/Vt; Ac = 0.5/Vt; Na = 0.1*v/Vt
    g = lambda p: 10**-p + Na - (Cl + Ac*Ka/(Ka + 10**-p) + Kw/10**-p)
    h = 10**-brentq(g, 0, 14, xtol=1e-12)
    k_ = lam['H']*h + lam['Na']*Na + lam['Cl']*Cl + lam['OAc']*Ac*Ka/(Ka + h) + lam['OH']*Kw/h; return k_*Vt/100
f, (a1, a2) = plt.subplots(1, 2, figsize=(7.4, 3.2))
v1 = np.arange(0, 17, 2); r = np.array([kap1(v) for v in v1])
a1.plot(v1, r[:, 0], 'o', mfc='white', mec=MUDA, ms=5, label='apa adanya')
a1.plot(v1, r[:, 1], 'o', color=TUA, ms=4.5, label='terkoreksi pengenceran')
for sel in (v1 <= 10, v1 >= 10):
    p = np.polyfit(v1[sel], r[sel, 1], 1); xx = np.array([v1[sel][0], v1[sel][-1]]); a1.plot(xx, np.polyval(p, xx), color=BIRU, lw=1.3)
a1.axvline(10, color=JGT, lw=0.8, ls='--'); a1.text(10.3, 3.9, '10,0 mL', fontsize=8, color=JGT)
a1.set_title('HCl 0,0100 M', fontsize=9.5, color=TUA); a1.set_xlabel('volume NaOH 0,100 M (mL)'); a1.set_ylabel('κ (mS/cm)'); a1.legend(frameon=False, fontsize=7.5, loc='lower left'); sumbu(a1)
v2 = np.arange(0, 16); K2 = np.array([kap2(v) for v in v2])
a2.plot(v2, K2, 'o', color=TUA, ms=4.5)
fits = [np.polyfit(v2[0:5], K2[0:5], 1), np.polyfit(v2[7:10], K2[7:10], 1), np.polyfit(v2[11:16], K2[11:16], 1)]
x12 = (fits[1][1] - fits[0][1])/(fits[0][0] - fits[1][0]); x23 = (fits[2][1] - fits[1][1])/(fits[1][0] - fits[2][0])
for p, (x0, x1) in zip(fits, ((0, x12 + 0.8), (x12 - 0.8, x23 + 0.8), (x23 - 0.8, 15))):
    xx = np.array([x0, x1]); a2.plot(xx, np.polyval(p, xx), color=BIRU, lw=1.3)
for x in (x12, x23): a2.axvline(x, color=JGT, lw=0.8, ls='--')
a2.text(x12 + 0.25, K2.max()*0.97, k(x12)+' mL', fontsize=8, color=JGT); a2.text(x23 + 0.25, K2.max()*0.97, k(x23)+' mL', fontsize=8, color=JGT)
a2.set_title('HCl + asam asetat, masing-masing 0,0050 M', fontsize=9.5, color=TUA); a2.set_xlabel('volume NaOH 0,100 M (mL)'); a2.set_ylabel('κ terkoreksi (mS/cm)'); sumbu(a2)
f.tight_layout(); simpan(f, 'konduktometri'); print('TE', x12, x23)

# 3. Turunan pertama dan kedua (Contoh 8.19)
Ka = 1.75e-5
def pH_wa(v):
    def g(p):
        h = 10**-p; Vt = 25 + v; return 0.1*v/Vt + h - Kw/h - (0.1*25/Vt)*Ka/(Ka + h)
    return brentq(g, 0, 14)
vs = [24.00, 24.50, 24.80, 24.90, 25.00, 25.10, 25.20, 25.50, 26.00]
pp = [round(pH_wa(v), 2) for v in vs]
d1 = [((vs[i] + vs[i+1])/2, (pp[i+1] - pp[i])/(vs[i+1] - vs[i])) for i in range(len(vs) - 1)]
d2 = [((d1[i][0] + d1[i+1][0])/2, (d1[i+1][1] - d1[i][1])/(d1[i+1][0] - d1[i][0])) for i in range(len(d1) - 1)]
for i in range(len(d2) - 1):
    if d2[i][1] > 0 and d2[i+1][1] < 0: x0 = d2[i][0] - d2[i][1]*(d2[i+1][0] - d2[i][0])/(d2[i+1][1] - d2[i][1])
print('d2=0', x0)
f, ax = plt.subplots(3, 1, figsize=(6.0, 6.4), sharex=True)
vv = np.linspace(23.9, 26.1, 400); ax[0].plot(vv, [pH_wa(v) for v in vv], color=MUDA, lw=1.2); ax[0].plot(vs, pp, 'o', color=TUA, ms=4.5)
ax[0].set_ylabel('pH')
ax[1].plot(*zip(*d1), '-o', color=BIRU, ms=4.5); ax[1].set_ylabel('ΔpH/ΔV (mL$^{-1}$)')
ax[2].plot(*zip(*d2), '-o', color=JGT, ms=4.5); ax[2].axhline(0, color=TUA, lw=0.7); ax[2].set_ylabel('Δ²pH/ΔV² (mL$^{-2}$)')
for a in ax: a.axvline(x0, color=HIJ, lw=0.9, ls='--'); sumbu(a)
ax[2].text(x0 + 0.04, max(b for _, b in d2)*0.6, k(x0, 3)+' mL', fontsize=8, color=HIJ)
ax[2].set_xlabel('volume NaOH (mL)'); f.align_ylabels(ax); f.tight_layout(); simpan(f, 'turunan')

# 4. Plot Gran (Contoh 8.20)
gv = np.array([10, 12, 14, 16, 18, 20, 22]); gp = [round(pH_wa(v), 2) for v in gv]
G = gv*10.0**-np.array(gp)*1e5; b, a = np.polyfit(gv, G, 1); Ve = -a/b; print('Gran Ve', Ve)
f, ax = plt.subplots(figsize=(6.2, 3.4))
xx = np.array([8, Ve]); ax.plot(xx, a + b*xx, color=BIRU, lw=1.4, ls='--'); ax.plot(gv, a + b*gv, color=BIRU, lw=1.8)
ax.plot(gv, G, 'o', color=TUA, ms=5, zorder=3); ax.plot([Ve], [0], 'o', color=JGT, ms=7, zorder=3)
ax.annotate(f'V$_e$ = {k(Ve)} mL', (Ve, 0), (21.5, 15), fontsize=9, color=JGT, arrowprops=dict(arrowstyle='->', color=JGT, lw=0.9))
ax.axhline(0, color=TUA, lw=0.7); ax.set_xlim(8, 27); ax.set_ylim(-1, None)
ax.set_xlabel('volume NaOH, V$_b$ (mL)'); ax.set_ylabel('G = V$_b$·10$^{-pH}$ (×10$^{-5}$ mL)'); sumbu(ax); simpan(f, 'gran')
