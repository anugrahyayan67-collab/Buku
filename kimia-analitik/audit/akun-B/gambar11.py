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
    V = np.asarray(V, dtype=float)
    M = CM*VM/(VM+V)
    Y = CY*V/(VM+V)
    # m² + (Y - M + 1/K)m - M/K = 0; hindari selisih dua angka hampir sama
    b = Y - M + 1/K
    r = np.hypot(b, 2*np.sqrt(M/K))
    m = (r-b)/2
    j = b>=0
    m[j] = 2*M[j]/K/(r[j]+b[j])
    assert np.all(m>0)
    return -np.log10(m)

# 1. Cu-NH3
lk = [4.04, 3.43, 2.80, 1.48]; beta = np.cumsum([0] + lk); beta = 10**beta
def frac(Lf): t = beta[:, None]*Lf**np.arange(5)[:, None] if np.ndim(Lf) else beta*Lf**np.arange(5); return t/t.sum(0)
def bebas(CN, CCu=0.01): return brentq(lambda Lf: Lf + CCu*(np.arange(5)*frac(Lf)).sum() - CN, 1e-12, CN)
Ls = bebas(0.04); print('NH3 bebas 1:4', Ls, frac(Ls))
lL = np.linspace(-6, 0, 400); Fr = frac(10**lL)
f, (a1, a2) = plt.subplots(1, 2, figsize=(7.6, 3.3), gridspec_kw={'width_ratios': [1.35, 1]})
cols = [TUA, BIRU, HIJ, JG, JGT]
for n in range(5): a1.plot(lL, Fr[n], color=cols[n], ls=["-","--","-.",(0,(5,1,1,1)),":" ][n], lw=2, label=['Cu$^{2+}$', 'CuL', 'CuL$_2$', 'CuL$_3$', 'CuL$_4$'][n])
a1.axvline(np.log10(Ls), color=HIJ, lw=1, ls='--'); a1.text(np.log10(Ls) - 0.1, 0.93, 'NH₃ total : Cu = 4 : 1', fontsize=7.5, color=HIJ, ha='right',bbox=dict(facecolor='white',edgecolor='none',alpha=.9))
a1.set_xlabel('log ([NH₃] bebas / M)'); a1.set_ylabel('fraksi'); a1.legend(frameon=False, fontsize=7.5, loc='upper center',bbox_to_anchor=(.5,-.19),ncol=5); sumbu(a1)
r = np.unique(np.r_[np.linspace(0.02, 2, 300),1.,1.+np.r_[-1,1][:,None].__mul__(np.geomspace(1e-10,.01,100)).ravel()]); pc = []
for x in r:
    Lf = bebas(0.04*x); pc.append(-np.log10(0.01*frac(Lf)[0]))
a2.plot(r, pc, color=BIRU, lw=2, label='NH₃')
Kc = 10**(logKf['Cu'] + np.log10(aY(10))); VV = r*25; a2.plot(r, pM_curve(VV, K=Kc), color=JGT, lw=2, label='EDTA, pH 10')
a2.axvline(1, color=TUA, lw=0.6, ls=':'); a2.set_xlabel('fraksi stoikiometri'); a2.set_ylabel('pCu'); a2.legend(frameon=False, fontsize=7.5, loc='upper center',bbox_to_anchor=(.5,-.19)); sumbu(a2)
f.tight_layout(); simpan(f, 'cu-amonia')

# 2. log K' vs pH
pH = np.linspace(1, 13, 400); la = np.log10(aY(pH))
f, (a1, a2) = plt.subplots(1, 2, figsize=(7.6, 3.6), gridspec_kw={'width_ratios': [1.6, 1]})
nm = dict(Fe3='Fe$^{3+}$', Cu='Cu$^{2+}$', Zn='Zn$^{2+}$', Al='Al$^{3+}$', Ca='Ca$^{2+}$', Mg='Mg$^{2+}$')
cc = dict(Fe3=JGT, Cu=BIRU, Zn=HIJ, Al=MUDA, Ca=TUA, Mg=JG)
for m in ('Fe3', 'Cu', 'Zn', 'Al', 'Ca', 'Mg'):
    y = logKf[m] + la; a1.plot(pH, y, color=cc[m], lw=1.3 if m=='Al' else 2.2, label=nm[m], ls=dict(Al='--',Zn='-',Ca='-.',Cu=':',Mg=(0,(5,1)),Fe3='-')[m])
    pmin = brentq(lambda p: logKf[m] + np.log10(aY(p)) - 8, 0.5, 13); a1.plot([pmin], [8], 'o', color=cc[m], ms=5); print(m, 'pH min', round(pmin, 2))
a1.axhline(8, color=TUA, lw=0.8, ls='--'); a1.text(11.75, 5.8, "log K′ = 8", fontsize=8, color=TUA, ha='right')
a1.set_xlim(1, 13); a1.set_ylim(0, 26); a1.set_xlabel('pH'); a1.set_ylabel("log K′f"); a1.legend(frameon=False, fontsize=8, ncol=3, loc='upper center',bbox_to_anchor=(.5,-.19)); sumbu(a1)
a2.plot(pH, la, color=TUA, lw=2); a2.set_xlabel('pH'); a2.set_ylabel('log α(Y$^{4-}$)'); a2.set_xlim(1, 13)
for x0, s in ((4.5, 2), (8.2, 1)):
    a2.text(x0, np.log10(aY(x0)) - 4, f'lereng ≈ {s}', fontsize=7.5, color=BIRU, ha='left')
for p_ in (2.69, 6.13, 10.37): a2.axvline(p_, color=MUDA, lw=0.6, ls=':')
sumbu(a2); f.tight_layout(); simpan(f, 'logk-ph')
for x0 in (2.0, 2.4, 4.5, 8.2): print('slope at', x0, (np.log10(aY(x0 + 0.05)) - np.log10(aY(x0 - 0.05)))/0.1)

# 3. Ca pada beberapa pH
V = np.unique(np.r_[np.linspace(0,40,801),np.linspace(24.85,25.15,601)])
f, ax = plt.subplots(figsize=(6.3, 3.7))
for p_, c in ((6, MUDA), (8, BIRU), (10, TUA), (12, JGT)):
    K = 10**(logKf['Ca'] + np.log10(aY(p_))); ax.plot(V, pM_curve(V, K=K), color=c, ls={6:':',8:'--',10:'-',12:'-.'}[p_], lw=2, label=f'pH {p_} (log K′ {k(np.log10(K))})')
ax.axvline(25, color=TUA, lw=0.6, ls=':'); ax.text(25.4, 2.25, 'titik ekuivalen\n25,00 mL', fontsize=8, color=TUA)
ax.set_xlim(0, 40); ax.set_xlabel('volume EDTA 0,0200 M (mL)'); ax.set_ylabel('pCa'); ax.legend(frameon=False, fontsize=8, loc='upper left'); sumbu(ax); simpan(f, 'ca-ph')

# 4. Mg dan Ca dengan EBT
V = np.unique(np.r_[np.linspace(23.5,26.5,601),np.linspace(24.95,25.05,501)])
f, axes = plt.subplots(1,2,figsize=(7.7,3.65),sharey=True)
alpha=1/(1+10**(11.6-10)+10**(11.6+6.3-20))
for ax,(m,c,lk) in zip(axes,[('Ca',JGT,5.4),('Mg',BIRU,7.0)]):
    mid=lk+np.log10(alpha)
    K=10**logKf[m]*aY(10)
    t=10**(-mid)
    g=1+1/(K*t)
    v=50*g*(.01-t)/(.02+g*t)
    ax.axhspan(mid-1,mid+1,color=c,alpha=.16,lw=0)
    ax.axhline(mid,color=c,ls='--',lw=1)
    ax.axvline(25,color=TUA,ls=':',lw=1.25)
    ax.plot(V,pM_curve(V,K=K),color=c,lw=2)
    ax.plot(v,mid,'o',color=c,mec='white',ms=7)
    ax.set_title(f'{m}  ·  pusat transisi EBT',color=c,fontsize=11)
    ax.text(.04,.94,f'p{m} = {k(mid)}\n{k(v,3)} mL',transform=ax.transAxes,va='top',color=TUA)
    ax.set(xlim=(23.5,26.5),ylim=(2.5,9.25),xticks=[24,25,26],xlabel='volume EDTA 0,0200 M (mL)')
    ax.tick_params(labelleft=True)
    sumbu(ax)
axes[0].set_ylabel('pM')
f.tight_layout()
simpan(f,'ebt')
