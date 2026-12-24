#!/usr/bin/env python3
# Gambar Bab 5 Kimia Analitik 1: kesetimbangan ganda. -> bab05/fig/*.png
import os, numpy as np, matplotlib
matplotlib.use('Agg'); import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter
from scipy import stats
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'bab05', 'fig'); os.makedirs(D, exist_ok=True)
plt.rcParams.update({'font.family': 'Liberation Sans', 'font.size': 10, 'axes.edgecolor': '#0e2748', 'axes.labelcolor': '#0e2748',
                     'xtick.color': '#0e2748', 'ytick.color': '#0e2748', 'axes.spines.top': False, 'axes.spines.right': False,
                     'mathtext.fontset': 'custom', 'mathtext.rm': 'Liberation Sans', 'mathtext.it': 'Liberation Sans:italic', 'mathtext.default': 'regular'})
TUA, BIRU, MUDA, JG, JGT, HIJ = '#0e2748', '#1b75bc', '#7fc0f0', '#f0a060', '#b5541c', '#1a8a6a'
koma = FuncFormatter(lambda v, p: (f'{v:g}').replace('.', ',').replace('-', '−'))
def k(v, d=2): return f'{v:.{d}f}'.replace('.', ',').replace('-', '−')
def simpan(f, nama): f.savefig(f'{D}/{nama}.png', dpi=220, bbox_inches='tight'); plt.close(f); print('ok', nama)
def sumbu(ax, x=True, y=True):
    if x: ax.xaxis.set_major_formatter(koma)
    if y: ax.yaxis.set_major_formatter(koma)

Kw = 1.0e-14; L = np.log10
def alfa(pH, pks):
    h = 10.0**-np.asarray(pH, float); K = [10.0**-p for p in pks]; t = [np.ones_like(h)]; pr = 1.0
    for i, kk in enumerate(K): pr = pr*kk; t.append(pr/h**(i+1))
    t = np.array(t); return t/t.sum(0)

# 1. CaCO3: tiga model kelarutan dan sebaran karbon
f, (a1, a2) = plt.subplots(1, 2, figsize=(7.0, 3.0), gridspec_kw={'width_ratios': [1.25, 1]})
mod = ['satu\npersamaan', 'sistematis\n(tertutup)', 'terbuka\nke udara']; val = [np.sqrt(4.5e-9)*100.09e3, 1.2417e-4*100.09e3, 5.4064e-4*100.09e3]
b = a1.bar(mod, val, color=[MUDA, BIRU, TUA], width=0.6)
for r, v in zip(b, val): a1.text(r.get_x()+r.get_width()/2, v+1.2, k(v, 1), ha='center', fontsize=9, color=TUA)
a1.set_ylim(0,62); a1.set_ylabel('kelarutan CaCO₃ (mg/L)'); sumbu(a1, x=False)
sp = ['H₂CO₃', 'HCO₃$^{-}$', 'CO₃$^{2-}$']; fr = [0.02, 70.8, 29.2]
b = a2.bar(sp, fr, color=[MUDA, BIRU, JG], width=0.6)
for r, v in zip(b, fr): a2.text(r.get_x()+r.get_width()/2, v+1.5, k(v, 1 if v > 1 else 2)+' %', ha='center', fontsize=9, color=TUA)
a2.set_ylabel('% karbon terlarut (pH 9,94)'); a2.set_ylim(0, 85); sumbu(a2, x=False); f.tight_layout(); simpan(f, 'caco3')

# 2. log kelarutan CaF2 dan CaC2O4 terhadap pH
pH = np.linspace(0, 10, 400)
aF = alfa(pH, [3.17])[1]; sF = (3.9e-11/(4*aF**2))**(1/3)
aO = alfa(pH, [1.250, 4.266])[2]; sO = np.sqrt(1.7e-9/aO)
f, ax = plt.subplots(figsize=(6.4, 3.4))
ax.plot(pH, L(sF), color=BIRU, lw=2, label='CaF₂'); ax.plot(pH, L(sO), color=JGT, lw=2, label='CaC₂O₄')
ax.axhline(L((3.9e-11/4)**(1/3)), color=BIRU, lw=0.8, ls='--'); ax.axhline(L(np.sqrt(1.7e-9)), color=JGT, lw=0.8, ls='--')
for x, c in ((3.17, BIRU), (4.266, JGT), (1.25, JGT)): ax.axvline(x, color=c, lw=0.6, ls=':')
ax.text(3.25, -4.25, 'p$K_a$ HF', fontsize=8, color=BIRU); ax.text(4.35, -4.1, 'p$K_{a2}$ oksalat', fontsize=8, color=JGT)
ax.set_xlabel('pH'); ax.set_ylabel('log kelarutan molar s'); ax.legend(frameon=False); sumbu(ax); simpan(f, 'kelarutan-ph')

# 3. Kapasitas penyangga
pH = np.linspace(1, 13, 600); h = 10**-pH
f, (a1, a2) = plt.subplots(1, 2, figsize=(7.2, 3.2), sharey=False)
Ka = 10**-4.756; C = 0.10; tH = 2.303*h; tOH = 2.303*Kw/h; tP = 2.303*C*Ka*h/(Ka+h)**2
a1.plot(pH, tH+tOH+tP, color=TUA, lw=2, label='β total'); a1.plot(pH, tH, color=JG, lw=1.4, ls='--', label='suku H$^{+}$')
a1.plot(pH, tOH, color=MUDA, lw=1.4, ls='--', label='suku OH$^{-}$'); a1.plot(pH, tP, color=HIJ, lw=1.4, ls='--', label='suku HA/A$^{-}$')
a1.set_ylim(0, 0.1); a1.set_xlabel('pH'); a1.set_ylabel('β (M per satuan pH)'); a1.legend(frameon=False, fontsize=7.5, loc='upper center'); a1.set_title('asetat 0,10 M', fontsize=9.5, color=TUA); sumbu(a1)
def bvar(pH, Ct, pks):
    al = alfa(pH, pks); j = np.arange(len(pks)+1)[:, None]; nb = (j*al).sum(0); return 2.303*Ct*(al*(j-nb)**2).sum(0)
bP = bvar(pH, 0.10, [2.148, 7.199, 12.35]) + 2.303*(h+Kw/h)
bBR = sum(bvar(pH, 0.04, p) for p in ([4.756], [2.148, 7.199, 12.35], [9.24])) + 2.303*(h+Kw/h)
a2.plot(pH, bP, color=BIRU, lw=2, label='fosfat 0,10 M'); a2.plot(pH, bBR, color=JGT, lw=2, label='Britton–Robinson')
for x in (2.148, 7.199, 12.35): a2.axvline(x, color=BIRU, lw=0.6, ls=':')
a2.set_ylim(0, 0.1); a2.set_xlabel('pH'); a2.legend(frameon=False, fontsize=8, loc='upper center'); a2.set_title('fosfat dan campuran', fontsize=9.5, color=TUA); sumbu(a2)
f.tight_layout(); simpan(f, 'kapasitas')

# 4. Diagram spesiasi karbonat dan fosfat
f, (a1, a2) = plt.subplots(1, 2, figsize=(7.2, 3.0))
pH = np.linspace(0, 14, 600)
for ax, pks, nm, cl, tt in ((a1, [6.351, 10.329], ['H₂CO₃', 'HCO₃$^{-}$', 'CO₃$^{2-}$'], [TUA, BIRU, JG], 'karbonat'),
                            (a2, [2.148, 7.199, 12.35], ['H₃PO₄', 'H₂PO₄$^{-}$', 'HPO₄$^{2-}$', 'PO₄$^{3-}$'], [TUA, BIRU, JG, JGT], 'fosfat')):
    al = alfa(pH, pks)
    for i in range(len(nm)):
        ax.plot(pH, al[i], color=cl[i], lw=2); j = al[i].argmax(); ax.text(pH[j], min(al[i].max(), 1)+0.04, nm[i], ha='center', fontsize=8.5, color=cl[i])
    for p in pks: ax.plot(p, 0.5, 'o', color=TUA, ms=4); ax.axvline(p, color=TUA, lw=0.5, ls=':')
    ax.set_ylim(0, 1.15); ax.set_xlabel('pH'); ax.set_title(tt, fontsize=9.5, color=TUA); sumbu(ax)
a1.set_ylabel('fraksi α'); f.tight_layout(); simpan(f, 'spesiasi')

# 5. Diagram log konsentrasi asetat dan karbonat
f, (a1, a2) = plt.subplots(1, 2, figsize=(7.2, 3.5))
pH = np.linspace(0, 14, 600); h = 10**-pH
for ax in (a1, a2):
    ax.plot(pH, -pH, color=TUA, lw=1, ls='--'); ax.plot(pH, pH-14, color=TUA, lw=1, ls='-.')
    ax.set_ylim(-12, -1); ax.set_xlim(0, 14); ax.set_xlabel('pH'); sumbu(ax)
al = alfa(pH, [4.756]); a1.plot(pH, L(0.01*al[0]), color=BIRU, lw=2); a1.plot(pH, L(0.01*al[1]), color=JG, lw=2)
a1.text(1.65, -1.75, 'HOAc', color=BIRU, fontsize=8.5); a1.text(9.5, -1.75, 'OAc$^{-}$', color=JG, fontsize=8.5)
a1.text(4.6, -10.4, 'OH$^{-}$', fontsize=8, color=TUA); a1.text(9.6, -10.8, 'H$^{+}$', fontsize=8, color=TUA)
a1.plot(4.756, -2, 's', color=TUA, ms=5); a1.plot(3.387, -3.387, 'o', color=JGT, ms=6); a1.plot(8.38, -5.62, 'o', color=JGT, ms=6)
a1.text(1.0, -3.3, '(a) 3,39', fontsize=8, color=JGT); a1.text(8.7, -5.4, '(b) 8,38', fontsize=8, color=JGT)
a1.set_ylabel('log konsentrasi (M)'); a1.set_title('asetat, F = 0,010 M', fontsize=9.5, color=TUA)
al = alfa(pH, [6.351, 10.329])
for i, (nm, cl) in enumerate((('H₂CO₃', BIRU), ('HCO₃$^{-}$', HIJ), ('CO₃$^{2-}$', JG))): a2.plot(pH, L(0.01*al[i]), color=cl, lw=2)
a2.text(1.7, -1.75, 'H₂CO₃', color=BIRU, fontsize=8.5); a2.text(7.3, -1.75, 'HCO₃$^{-}$', color=HIJ, fontsize=8.5); a2.text(10.85, -1.75, 'CO₃$^{2-}$', color=JG, fontsize=8.5)
for x, y, t in ((4.18, -4.18, '4,18'), (8.34, -4.0, '8,34'), (11.133, -2.867, '11,13')): a2.plot(x, y, 'o', color=JGT, ms=6); a2.text(x+0.35, y+0.02, t, fontsize=8, color=JGT)
for v in (6.351,10.329): a2.plot(v,-2,'s',color=TUA,ms=5)
a2.set_title('karbonat, F = 0,010 M', fontsize=9.5, color=TUA)
f.tight_layout(); simpan(f, 'diagram-log')
