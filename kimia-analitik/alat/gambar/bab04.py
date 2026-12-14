#!/usr/bin/env python3
# Gambar Bab 4 Kimia Analitik 1: kesetimbangan. -> bab04/fig/*.png
import os, numpy as np, matplotlib
matplotlib.use('Agg'); import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter
from scipy import stats
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'bab04', 'fig'); os.makedirs(D, exist_ok=True)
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

# 1. Energi bebas pelarutan AgCl
f, ax = plt.subplots(figsize=(6.4, 3.2)); lq = np.linspace(-14, -6, 200); dG = 55.67 + 8.314e-3*298.15*np.log(10)*lq
lk = -55.67/(8.314e-3*298.15*np.log(10))
ax.fill_between(lq, dG, 0, where=lq < lk, color=MUDA, alpha=0.5); ax.fill_between(lq, dG, 0, where=lq > lk, color=JG, alpha=0.5)
ax.plot(lq, dG, color=TUA, lw=2); ax.axhline(0, color=TUA, lw=0.8); ax.plot(lk, 0, 'o', color=JGT, ms=7)
ax.annotate(f'log $K_{{sp}}$ = {k(lk)}', (lk, 0), xytext=(-9.4, -9), fontsize=9, color=JGT, arrowprops=dict(arrowstyle='-', color=JGT, lw=0.7))
ax.text(-13.3, 3, 'Q < K: AgCl melarut', color=BIRU, fontsize=9); ax.text(-8.6, -4.2, 'Q > K: AgCl mengendap', color=JGT, fontsize=9)
ax.set_xlabel('log Q'); ax.set_ylabel('ΔG (kJ/mol)'); sumbu(ax); simpan(f, 'energi-bebas')

# 2. Ion senama
f, ax = plt.subplots(figsize=(6.4, 3.6)); lc = np.linspace(-7, -1, 300); c = 10**lc
sAgCl = (-c + np.sqrt(c*c + 4*1.8e-10))/2
def s_cro4(c):  # tambahan CrO4: Ksp=(2s)^2 (c+s)
    return np.array([__import__('scipy.optimize', fromlist=['brentq']).brentq(lambda s: 4*s*s*(ci+s)-1.2e-12, 0, 1e-3) for ci in c])
def s_ag(c):  # tambahan Ag: (c+2s)^2 s
    return np.array([__import__('scipy.optimize', fromlist=['brentq']).brentq(lambda s: (ci+2*s)**2*s-1.2e-12, 0, 1e-3) for ci in c])
ax.plot(lc, L(sAgCl), color=BIRU, lw=2, label='AgCl, tambah Cl$^{-}$')
ax.plot(lc, L(s_cro4(c)), color=JG, lw=2, label='Ag₂CrO₄, tambah CrO₄$^{2-}$')
ax.plot(lc, L(s_ag(c)), color=JGT, lw=2, label='Ag₂CrO₄, tambah Ag$^{+}$')
ax.axhline(L(np.sqrt(1.8e-10)), color=BIRU, lw=0.8, ls='--'); ax.axhline(L((1.2e-12/4)**(1/3)), color=JGT, lw=0.8, ls='--')
ax.set_xlabel('log konsentrasi ion senama tambahan (M)'); ax.set_ylabel('log kelarutan molar s'); ax.legend(frameon=False, fontsize=8.5, loc='lower left')
sumbu(ax); simpan(f, 'ion-senama')

# 3. Pengendapan bertingkat
f, ax = plt.subplots(figsize=(6.4, 3.4)); pAg = np.linspace(16, 4, 500); ag = 10**-pAg
for ksp, nm, cl in ((8.3e-17, 'I$^{-}$', TUA), (5.0e-13, 'Br$^{-}$', BIRU), (1.8e-10, 'Cl$^{-}$', JGT)):
    ax.plot(pAg, 100*np.minimum(1, ksp/ag/0.010), color=cl, lw=2, label=nm)
ax.axvline(-L(1.8e-8), color=JGT, lw=0.9, ls=':'); ax.text(-L(1.8e-8)+0.1, 60, 'AgCl\nmulai\nmengendap', fontsize=8.5, color=JGT, ha='right')
ax.invert_xaxis(); ax.set_xlabel('pAg menurun ke kanan   •   konsentrasi Ag$^{+}$ bebas meningkat'); ax.set_ylabel('% anion tertinggal di larutan'); ax.legend(frameon=False, loc='center',bbox_to_anchor=(.38,.57)); sumbu(ax); simpan(f, 'bertingkat')

# 4. pH netral vs suhu
T = np.array([0, 5, 10, 15, 20, 25, 30, 35, 40, 45, 50, 100]); pk = np.array([14.938, 14.727, 14.528, 14.340, 14.163, 13.995, 13.836, 13.685, 13.542, 13.405, 13.275, 12.265])
f, ax = plt.subplots(figsize=(6.0, 3.2)); ax.plot(T, pk/2, 'o-', color=BIRU, lw=1.8, ms=4); ax.axhline(7, color=TUA, lw=0.8, ls='--')
ax.plot(37, 13.62/2, 's', color=JGT, ms=7); ax.annotate('suhu tubuh: 6,81', (37, 6.81), xytext=(52, 7.05), fontsize=9, color=JGT, arrowprops=dict(arrowstyle='-', color=JGT, lw=0.7))
ax.set_xlabel('suhu (°C)'); ax.set_ylabel('pH air netral'); sumbu(ax); simpan(f, 'ph-netral')

# 5. Asam kuat encer
f, ax = plt.subplots(figsize=(6.0, 3.4)); lc = np.linspace(-10, -2, 300); c = 10**lc; h = (c + np.sqrt(c*c + 4*Kw))/2
ax.plot(lc, -lc, color=JG, lw=1.4, ls='--', label='pendekatan pH = −log c'); ax.plot(lc, -L(h), color=BIRU, lw=2.2, label='penyelesaian lengkap')
ax.axhline(7, color=TUA, lw=0.7, ls=':'); ax.text(-9.9, 7.15, 'netral', fontsize=8.5, color=TUA)
ax.plot(-8, -L((1e-8 + np.sqrt(1e-16 + 4e-14))/2), 'o', color=JGT); ax.annotate('10$^{-8}$ M: pH 6,98', (-8, 6.98), xytext=(-7.6, 9.0), fontsize=9, color=JGT, arrowprops=dict(arrowstyle='-', color=JGT, lw=0.7))
ax.set_xlabel('log c (HCl, M)'); ax.set_ylabel('pH'); ax.legend(frameon=False, fontsize=8.5, loc='upper right'); sumbu(ax); simpan(f, 'asam-encer')

# 6. Asam lemah
Ka=1.75e-5
lF=np.linspace(-4,0,500)
F=10**lF
x=2*Ka*F/(Ka+np.sqrt(Ka**2+4*Ka*F))
f,(a,b)=plt.subplots(1,2,figsize=(8.4,3.65),layout='constrained')
for ax,vs,color,title in [(a,100*x/F,BIRU,'(a) Asam yang terurai'),(b,100*(np.sqrt(Ka*F)/x-1),JGT,'(b) Galat pendekatan akar')]:
    ax.plot(lF,vs,color=color,lw=2)
    ax.set_title(title,color=TUA,fontsize=11)
    ax.axhline(5,color=TUA,ls='--',lw=1)
    ax.text(-.12,5.45,'5 %',color=TUA,ha='right',fontsize=9)
    ax.set(xlim=(-4.05,.07),ylim=(0,max(vs)*1.1),xlabel='Konsentrasi awal F (mol/L)',ylabel='Persen')
    ax.set_xticks([-4,-3,-2,-1,0],['0,0001','0,001','0,01','0,1','1'])
    ax.tick_params(labelsize=9)
    ax.yaxis.set_major_formatter(koma)
    for xx in [-3,-1]:
        yy=np.interp(xx,lF,vs)
        ax.vlines(xx,0,yy,color=color,ls=':',lw=1)
        ax.scatter(xx,yy,c=color,s=34,zorder=4)
        ax.annotate(k(yy,1)+' %',(xx,yy),xytext=(5,7),textcoords='offset points',color=color,fontsize=9)
simpan(f,'asam-lemah')

# 7. Cu-NH3
lb = np.array([4.04, 7.47, 10.27, 11.75]); pL = np.linspace(6, 0, 400); N = 10**-pL
Tt = np.vstack([np.ones_like(N)] + [10**lb[i]*N**(i+1) for i in range(4)]); A = Tt/Tt.sum(0)
f, ax = plt.subplots(figsize=(6.6, 3.4)); nm = ['Cu$^{2+}$', 'Cu(NH₃)$^{2+}$', 'Cu(NH₃)₂$^{2+}$', 'Cu(NH₃)₃$^{2+}$', 'Cu(NH₃)₄$^{2+}$']; cl = [TUA, MUDA, BIRU, JG, JGT]
for i in range(5):
    ax.plot(pL, A[i], color=cl[i], lw=2); j = A[i].argmax(); xx = pL[j] if 0.3 < pL[j] < 5.7 else (5.4 if i == 0 else 0.5); xx = {1: 4.95, 2: 3.2}.get(i, xx)
    ax.text(xx, {1: 0.5, 2: 0.6}.get(i, min(A[i].max(), 1.0) + 0.03), nm[i], ha='center', fontsize=8.5, color=cl[i])
for v in (4.04, 3.43, 2.80, 1.48): ax.axvline(v, color=TUA, lw=0.5, ls=':')
ax.axvline(1,color='#506677',ls='--',lw=.85)
for i in [3,4]:
    val=np.interp(1,pL[::-1],A[i,::-1])
    ax.scatter(1,val,s=30,color=cl[i],zorder=5)
    ax.annotate(k(val*100,1)+' %',(1,val),xytext=(9,3),textcoords='offset points',fontsize=9,color=TUA)
ax.invert_xaxis(); ax.set_ylim(0, 1.12); ax.set_xlabel('p[NH₃] (amonia bebas makin banyak →)'); ax.set_ylabel('fraksi α'); sumbu(ax); simpan(f, 'kompleks-cu')

# 8. Tangga
f, (a, b) = plt.subplots(1, 2, figsize=(7.2, 4.4))
def tangga(ax, x0, ys, labs, cl, lo, hi):
    ax.plot([x0, x0], [lo, hi], color=TUA, lw=1)
    for y in ys: ax.plot([x0-0.35, x0+0.35], [y, y], color=cl, lw=2); ax.text(x0+0.4, y, k(y), va='center', fontsize=8, color=cl)
    edges = [lo] + list(ys) + [hi]
    for i, t in enumerate(labs): ax.text(x0-0.45, (edges[i]+edges[i+1])/2, t, ha='right', va='center', fontsize=8.5, color=cl)
tangga(a, 1.4, [4.76], ['CH₃COOH', 'CH₃COO$^{-}$'], BIRU, 0, 14)
tangga(a, 3.6, [2.15, 7.20, 12.35], ['H₃PO₄', 'H₂PO₄$^{-}$', 'HPO₄$^{2-}$', 'PO₄$^{3-}$'], JGT, 0, 14)
a.add_patch(plt.Rectangle((0.95, 0), 0.45, 4.76, color=MUDA, alpha=0.35)); a.add_patch(plt.Rectangle((3.15, 7.20), 0.45, 12.35-7.20, color=JG, alpha=0.35))
a.set_xlim(0, 4.6); a.set_ylim(0, 14); a.set_ylabel('pH'); a.set_xticks([]); a.spines['bottom'].set_visible(False); sumbu(a, x=False); a.set_title('(a) asam–basa', fontsize=10, color=TUA)
tangga(b, 2.2, [1.48, 2.80, 3.43, 4.04], ['Cu(NH₃)₄$^{2+}$', 'Cu(NH₃)₃$^{2+}$', 'Cu(NH₃)₂$^{2+}$', 'Cu(NH₃)$^{2+}$', 'Cu$^{2+}$'], JGT, 0, 6)
b.set_xlim(0, 3.2); b.set_ylim(0, 6); b.set_ylabel('p[NH₃]'); b.set_xticks([]); b.spines['bottom'].set_visible(False); sumbu(b, x=False); b.set_title('(b) kompleks', fontsize=10, color=TUA)
f.tight_layout(); simpan(f, 'tangga')

# 9. Koefisien aktivitas
f, ax = plt.subplots(figsize=(6.6, 3.8)); sm = np.linspace(0, 0.5, 300); mu = sm**2
for z, a_, cl in ((1, 450, BIRU), (2, 600, JGT), (3, 900, HIJ)):
    ax.plot(sm, 10**(-0.51*z*z*sm), color=cl, lw=1, ls='--')
    ax.plot(sm, 10**(-0.51*z*z*sm/(1 + a_*sm/305)), color=cl, lw=2.2, label=f'z = {z} (α = {a_} pm)')
    ax.plot(sm, 10**(-0.51*z*z*(sm/(1 + sm) - 0.3*mu)), color=cl, lw=1.2, ls=':')
ax.set_ylim(0, 1.02); ax.set_xlabel('√μ (μ dalam M)'); ax.set_ylabel('koefisien aktivitas γ'); ax.legend(frameon=False, fontsize=8.5, loc='upper right')
ax.text(0.30, 0.47, 'garis tebal: diperluas\nputus-putus: pembatas\ntitik-titik: Davies', fontsize=8, color=TUA)
sumbu(ax); simpan(f, 'aktivitas')

# 10. Efek garam
def g(z, a_, mu): return 10**(-0.51*z*z*np.sqrt(mu)/(1 + a_*np.sqrt(mu)/305))
mu = np.linspace(0, 0.1, 300)
f, ax = plt.subplots(figsize=(6.0, 3.4)); ax.plot(mu, 1/np.sqrt(g(2, 500, mu)*g(2, 400, mu)), color=JGT, lw=2.2, label='BaSO₄')
ax.plot(mu, 1/np.sqrt(g(1, 250, mu)*g(1, 300, mu)), color=BIRU, lw=2, label='AgCl')
ax.plot(0.05, 1/np.sqrt(g(2, 500, 0.05)*g(2, 400, 0.05)), 'o', color=JGT); ax.annotate('KNO₃ 0,050 M: 2,2×', (0.05, 2.20), xytext=(0.053, 1.72), fontsize=9, color=JGT, arrowprops=dict(arrowstyle='-', color=JGT, lw=0.7))
ax.set_xlabel('kekuatan ion μ (M)'); ax.set_ylabel('s / s ideal dalam air'); ax.legend(frameon=False, loc='upper left'); sumbu(ax); simpan(f, 'efek-garam')
