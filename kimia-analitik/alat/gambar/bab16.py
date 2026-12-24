#!/usr/bin/env python3
# Gambar Bab 16 Kimia Analitik 1: ekstraksi. -> bab16/fig/*.png
import os, numpy as np, matplotlib
matplotlib.use('Agg'); import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter
from scipy import stats
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'bab16', 'fig'); os.makedirs(D, exist_ok=True)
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
from scipy.stats import binom
# 1. log D vs pH
pH = np.linspace(0, 14, 500); h = 10**-pH
Da = 100*h/(h + 10**-4.20); Db = 50*10**-9.5/(h + 10**-9.5)
f, ax = plt.subplots(figsize=(6.3, 3.6))
ax.axvspan(0.8, 3.2, color='#d8ecf8', lw=0); ax.axvspan(10.8, 13.2, color='#fbe3cf', lw=0)
ax.plot(pH, np.log10(Da), color=BIRU, lw=2.2, label='asam benzoat ($K_D$ 100, p$K_a$ 4,20)')
ax.plot(pH, np.log10(Db), color=JGT, lw=2.2, label='amina ($K_D$ 50, p$K_a$ BH$^{+}$ 9,5)')
ax.axhline(0, color=TUA, lw=0.6, ls=':')
ax.text(2, -1.8, 'asam ke organik,\nbasa tertahan', fontsize=7.5, color=BIRU, ha='center'); ax.text(12, -1.8, 'basa ke organik,\nasam tertahan', fontsize=7.5, color=JGT, ha='center')
ax.text(7, -4.9, 'keduanya sebagian\nbesar di fase air', fontsize=7.5, color=TUA, ha='center')
for x0 in (4.20, 9.5): ax.axvline(x0, color=TUA, lw=0.5, ls='--')
ax.set_xlim(0, 14); ax.set_ylim(-6, 3); ax.set_xlabel('pH fase air'); ax.set_ylabel('log D'); ax.legend(frameon=False, fontsize=8, loc='upper center', ncol=1, bbox_to_anchor=(0.5, 1.02)); sumbu(ax); simpan(f, 'logd-ph')
print('pH2 logDa', np.log10(100*1e-2/(1e-2 + 10**-4.2)), 'logDb', np.log10(50*10**-9.5/(1e-2 + 10**-9.5)))
print('pH12 logDa', np.log10(100*1e-12/(1e-12 + 10**-4.2)), 'logDb', np.log10(50*10**-9.5/(1e-12 + 10**-9.5)))
# 2. Craig
f, axs = plt.subplots(1, 2, figsize=(7.4, 3.0), gridspec_kw={'width_ratios': [1, 2.4]})
for ax, n in zip(axs, (20, 100)):
    r = np.arange(n + 1)
    for Dk, c, lab, off in ((1, BIRU, 'D = 1 (p = 0,50)', -0.2), (2, JGT, 'D = 2 (p = 0,67)', 0.2)):
        p = Dk/(1 + Dk); ax.bar(r + off*(1 if n == 20 else 2), binom.pmf(r, n, p), width=0.4 if n == 20 else 0.8, color=c, alpha=0.85, label=lab)
        print('n', n, 'D', Dk, 'puncak', n*p, 'sd', np.sqrt(n*p*(1 - p)))
    ax.set_title(f'n = {n}', fontsize=9.5, color=TUA); ax.set_xlabel('nomor tabung r'); sumbu(ax)
axs[0].set_ylabel('fraksi zat'); axs[1].set_xlim(25, 90); axs[1].legend(frameon=False, fontsize=8)
f.tight_layout(); simpan(f, 'craig')
