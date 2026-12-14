#!/usr/bin/env python3
# Gambar Bab 7 Kimia Analitik 1: gravimetri. -> bab07/fig/*.png
import os, numpy as np, matplotlib
matplotlib.use('Agg'); import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter
from scipy import stats
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'bab07', 'fig'); os.makedirs(D, exist_ok=True)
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
Ksp, K1, K2 = 1.7e-9, 10**-1.25, 10**-4.266
def a2(pH): h = 10**-pH; return K1*K2/(h*h + K1*h + K1*K2)
pH = np.linspace(0, 6, 400); S = Ksp/(a2(pH)*0.010); Ca0 = 0.0025
from scipy.optimize import brentq; p0 = brentq(lambda x: Ksp/(a2(x)*0.010) - Ca0, 0, 3); print('pH mulai mengendap', p0)
f, ax = plt.subplots(figsize=(6.4, 3.8))
ax.plot(pH, np.log10(S), color=BIRU, lw=2.2, label='log S bersyarat (oksalat 0,010 M)')
ax.axhline(np.log10(Ca0), color=JGT, lw=1.2, ls='--', label='log Ca total = log 0,0025')
ax.fill_between(pH, np.log10(S), np.log10(Ca0), where=np.log10(S) < np.log10(Ca0), color=MUDA, alpha=0.35, lw=0)
ax.text(3.0, -4.5, 'jarak ke garis jingga\n= log (1 + RSS sesaat)', fontsize=8, color=BIRU, ha='center')
ax.annotate('', (4.5, -0.85), (0.73, -0.85), arrowprops=dict(arrowstyle='->', color=JGT, lw=1.6))
ax.text(2.6, -0.65, 'lonjakan pH sebelum pengendapan', fontsize=8, color=JGT, ha='center')
for x in np.arange(0.9, 4.6, 0.3): ax.plot([x], [-1.35], 'o', color=HIJ, ms=3)
ax.text(2.6, -1.75, 'kenaikan pH bertahap dengan urea', fontsize=8, color=HIJ, ha='center')
ax.axvline(p0, color=TUA, lw=0.6, ls=':'); ax.text(p0 + 0.06, -2.35, f'pH {k(p0)}', fontsize=8, color=TUA)
ax.set_xlim(0, 6); ax.set_ylim(-7, -0.4); ax.set_xlabel('pH'); ax.set_ylabel('log konsentrasi (M)'); ax.legend(frameon=False, fontsize=8, loc='lower left'); sumbu(ax)
a2x = ax.twinx(); a2x.set_ylim(ax.get_ylim()); tk = [1, 10, 100, 1000, 10000]
a2x.set_yticks([np.log10(Ca0/(1 + r)) for r in tk]); a2x.set_yticklabels(['1', '10', '100', '1 000', '10 000']); a2x.set_ylabel('RSS sesaat', color=BIRU); a2x.tick_params(colors=BIRU); a2x.spines['right'].set_visible(True)
simpan(f, 'urea')
# 2. Termogram (skematis)
M = dict(h=146.11, a=128.10, c=100.09, o=56.08); lv = [100, M['a']/M['h']*100, M['c']/M['h']*100, M['o']/M['h']*100]; print([round(v, 2) for v in lv])
T = np.linspace(25, 1000, 1500); Tm = [160, 470, 740]; w = [14, 18, 30]
m = lv[0] - sum((lv[i] - lv[i+1])/(1 + np.exp(-(T - Tm[i])/w[i])) for i in range(3))
f, (a1, a2_) = plt.subplots(2, 1, figsize=(6.3, 4.8), sharex=True, gridspec_kw={'height_ratios': [2.2, 1]})
a1.plot(T, m, color=TUA, lw=2.2)
lab = ['CaC₂O₄·H₂O', 'CaC₂O₄', 'CaCO₃', 'CaO']; xs = [30, 260, 560, 870]
for i in range(4): a1.text(xs[i], lv[i] + 2.0, f'{lab[i]}\n{k(lv[i])} %', fontsize=8, color=BIRU, ha='left' if i < 3 else 'center')
for i, g in enumerate(['− H₂O', '− CO', '− CO₂']): a1.text(Tm[i] + 25, (lv[i] + lv[i+1])/2, g, fontsize=8.5, color=JGT, va='center')
a1.set_ylim(30, 110); a1.set_ylabel('massa (% awal)'); sumbu(a1)
dm = -np.gradient(m, T); a2_.plot(T, dm, color=JGT, lw=1.8); a2_.set_ylabel('−dm/dT (%/°C)'); a2_.set_xlabel('suhu (°C)')
for t in Tm: a2_.axvline(t, color=TUA, lw=0.5, ls=':'); a1.axvline(t, color=TUA, lw=0.5, ls=':')
sumbu(a2_); f.align_ylabels((a1, a2_)); f.tight_layout(); simpan(f, 'termogram')
f, ax=plt.subplots(figsize=(6.4,3.65))
lo,hi=.5*143.318/74.548,.5*143.318/58.44
y=1.0476;x=100*(y-lo)/(hi-lo)
ax.set(xlim=(-1,101),ylim=(.925,1.265),xlabel='NaCl dalam sampel (% massa)',ylabel='Massa AgCl (g)')
ax.set_xticks([0,20,40,60,80,100]);ax.set_yticks([.95,1,1.05,1.10,1.15,1.2,1.25])
sumbu(ax);ax.grid(alpha=.14)
ax.plot([0,100],[lo,hi],color=BIRU,lw=2.3,marker='o')
ax.plot([0,x,x],[y,y,.925],ls='--',color=JGT,lw=1.4)
ax.scatter(x,y,color=JGT,s=55,zorder=5,edgecolor='white')
ax.text(1,lo-.021,'KCl murni',color=TUA)
ax.text(99,hi+.012,'NaCl murni',ha='right',color=TUA)
ax.text(1,y+.010,'1,0476 g',color=JGT,weight='bold')
ax.text(x+1.7,.94,'32,59 %',color=JGT,weight='bold')
ax.text(3,1.222,'Massa sampel 0,5000 g',weight='bold',color=TUA)
simpan(f,'campuran')
