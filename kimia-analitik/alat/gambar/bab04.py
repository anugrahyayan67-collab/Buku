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
f, ax = plt.subplots(figsize=(6.4, 3.2)); lq = np.linspace(-14, -6, 200); dG = 55.67 + 8.31446e-3*298.15*np.log(10)*lq
lk = -55.67/(8.31446e-3*298.15*np.log(10))
ax.fill_between(lq, dG, 0, where=lq < lk, color=MUDA, alpha=0.5); ax.fill_between(lq, dG, 0, where=lq > lk, color=JG, alpha=0.5)
ax.plot(lq, dG, color=TUA, lw=2); ax.axhline(0, color=TUA, lw=0.8); ax.plot(lk, 0, 'o', color=JGT, ms=7)
ax.annotate(f'log $K_{{sp}}$ = {k(lk)}', (lk, 0), xytext=(-10.4, -11), fontsize=9, color=JGT, arrowprops=dict(arrowstyle='-', color=JGT, lw=0.7))
ax.text(-12.2, 3, 'Q < K\nPelarutan diunggulkan', ha='center', color=TUA, fontsize=9)
ax.text(-7.4, -7, 'Q > K\nPengendapan diunggulkan', ha='center', color=TUA, fontsize=9)
for x in [-12,-8]:
    y=55.67 + 8.31446e-3*298.15*np.log(10)*x
    ax.plot([x,x],[0,y],ls='--',lw=0.8,color=TUA)
    ax.plot(x,y,'o',mfc='white',mec=TUA,ms=6)
ax.set_xlabel('log Q'); ax.set_ylabel('ΔG (kJ/mol)'); sumbu(ax); simpan(f, 'energi-bebas')

# 2. Ion senama. Hanya ion bebas, larutan ideal, suhu 25 °C.
from scipy.optimize import brentq
f, ax = plt.subplots(figsize=(6.4, 3.8))
lc = np.linspace(-7, -1, 301)
c = 10**lc
# Akar rasional untuk mencegah pengurangan dua bilangan hampir sama.
sAgCl = 3.6e-10/(c + np.sqrt(c*c + 4*1.8e-10))
sCr = np.array([brentq(lambda s: 4*s*s*(ci+s)-1.2e-12, 0, 1e-3, xtol=1e-21) for ci in c])
sAg = np.array([brentq(lambda s: (ci+2*s)**2*s-1.2e-12, 0, 1e-3, xtol=1e-21) for ci in c])
for q, target in [(sAgCl*(c+sAgCl),1.8e-10), (4*sCr**2*(c+sCr),1.2e-12), ((c+2*sAg)**2*sAg,1.2e-12)]:
    np.testing.assert_allclose(q, target, rtol=1e-9, atol=0)
for y in (np.sqrt(1.8e-10), (1.2e-12/4)**(1/3)):
    ax.axhline(L(y), color=TUA, lw=0.9, ls=':', zorder=0)
ax.axvline(-2, color='0.70', lw=0.85, zorder=0)
for values, ink, style, mark, label in [
        (sAgCl, BIRU, '-', 'o', 'AgCl, tambah Cl$^{-}$'),
        (sCr, HIJ, '--', '^', 'Ag₂CrO₄, tambah CrO₄$^{2-}$'),
        (sAg, JGT, '-.', 's', 'Ag₂CrO₄, tambah Ag$^{+}$')]:
    ax.plot(lc, L(values), color=ink, lw=1.9, ls=style, marker=mark,
            ms=5.5, markevery=[250], markeredgewidth=0.9, markeredgecolor='white', label=label)
ax.set_xlabel('log (c/M), dengan c konsentrasi awal ion senama')
ax.set_ylabel('log (s/M), dengan s kelarutan molar')
ax.legend(frameon=False, fontsize=9, loc='lower left', handlelength=3)
sumbu(ax); simpan(f, 'ion-senama')

# 3. Pengendapan bertingkat
f, ax = plt.subplots(figsize=(6.4, 3.9))
ambang = -L(1.8e-8)
pAg = np.unique(np.r_[np.linspace(4, 16, 600), ambang, -L(5e-11), -L(8.3e-15)])
ag = 10**-pAg
for ksp, nm, cl, ls, mark in ((8.3e-17, 'I$^{-}$', TUA, '-', 'o'),
                              (5.0e-13, 'Br$^{-}$', BIRU, '--', 's'),
                              (1.8e-10, 'Cl$^{-}$', JGT, '-.', '^')):
    ax.semilogy(pAg, 100*np.minimum(1, ksp/ag/0.010), color=cl, lw=2, ls=ls)
    ax.plot(ambang, 100*ksp/1.8e-10, marker=mark, color=cl, ms=6)
    ax.text(-L(ksp/.01)+.18, 9, nm, color=cl, ha='right', weight='bold')
ax.axvline(ambang, color=TUA, lw=.8, ls=':', zorder=0)
ax.axhline(.1, color=TUA, lw=.75, ls=':', zorder=0)
ax.text(15.9,.16,'batas sisa 0,1 %',fontsize=9)
for y, label in [(100,'AgCl tepat jenuh'),(100*5e-13/1.8e-10,'0,28 %'),(100*8.3e-17/1.8e-10,'0,000046 %')]:
    ax.text(ambang-.3, y*1.8, label, fontsize=9)
ax.set_xlim(16.2,3.8)
ax.set_ylim(1e-6,700)
ax.set_yticks(10.**np.arange(-6,3))
ax.set_yticklabels(['0,000001','0,00001','0,0001','0,001','0,01','0,1','1','10','100'])
ax.set_xlabel('pAg menurun ke kanan   •   konsentrasi Ag$^{+}$ bebas meningkat')
ax.set_ylabel('Anion tersisa (%, skala logaritmik)')
sumbu(ax,y=False)
simpan(f, 'bertingkat')

# 4. pH netral vs suhu
T = np.array([0, 5, 10, 15, 20, 25, 30, 35, 37, 40, 45, 50, 100])
pk = np.array([14.938, 14.727, 14.528, 14.340, 14.163, 13.995, 13.836, 13.685, 13.62, 13.542, 13.405, 13.275, 12.265])
f, ax = plt.subplots(figsize=(6.0, 3.2))
ax.plot(T, pk/2, 'o', color=BIRU, ms=4)
ax.axhline(7, color=TUA, lw=0.8, ls='--')
ax.plot(37, 13.62/2, 's', color=JGT, ms=7)
ax.annotate('37 °C, pH 6,81', (37, 6.81), xytext=(55, 7.2), fontsize=10, color=JGT, arrowprops=dict(arrowstyle='-', color=JGT, lw=.9))
ax.annotate('100 °C, pH 6,13', (100, 12.265/2), xytext=(55,6.27),fontsize=10,color=TUA,arrowprops=dict(arrowstyle='-',color=TUA,lw=.9))
ax.set_xlabel('Suhu (°C)'); ax.set_ylabel('pH air netral'); sumbu(ax); simpan(f, 'ph-netral')

# 5. Asam kuat encer
f, ax = plt.subplots(figsize=(6.0, 3.4)); lc = np.linspace(-10, -2, 300); c = 10**lc; h = (c + np.sqrt(c*c + 4*Kw))/2
ax.plot(lc, -lc, color=JGT, lw=1.6, ls='--', label='tanpa autoionisasi air'); ax.plot(lc, -L(h), color=BIRU, lw=2.2, label='dengan autoionisasi air')
ax.axhline(7, color=TUA, lw=0.7, ls=':'); ax.text(-9.9, 7.15, 'netral', fontsize=8.5, color=TUA)
ax.plot(-8, -L((1e-8 + np.sqrt(1e-16 + 4e-14))/2), 'o', color=JGT); ax.annotate('10$^{-8}$ M: pH 6,98', (-8, 6.98), xytext=(-7.6, 9.0), fontsize=9, color=JGT, arrowprops=dict(arrowstyle='-', color=JGT, lw=0.7))
ax.set_xlabel('log (c / c°) untuk HCl     •     c° = 1 mol/L'); ax.set_ylabel('pH'); ax.legend(frameon=False, fontsize=8.5, loc='upper right'); sumbu(ax); simpan(f, 'asam-encer')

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
    ax.set(xlim=(-4.05,.07),ylim=(0,max(vs)*1.1),xlabel='Konsentrasi analitis F (mol/L)',ylabel='Persen')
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
lk_cu = [4.04,3.43,2.80,1.48]
lb = np.cumsum(lk_cu)
pL = np.linspace(6, 0, 601)
N = 10**-pL
Tt = np.vstack([np.ones_like(N)] + [10**lb[i]*N**(i+1) for i in range(4)])
A = Tt/Tt.sum(0)
assert np.allclose(A.sum(0),1)
f, ax = plt.subplots(figsize=(6.6, 3.6))
nm = [r'$\mathrm{Cu^{2+}}$'] + [r'$\mathrm{Cu(NH_3)}'+(f'_{n}' if n>1 else '')+r'^{2+}$' for n in range(1,5)]
cl = [TUA,'#287e81',BIRU,'#a0630d',JGT]
for v in lk_cu: ax.axvline(v, color='#89989d', lw=0.65, ls=':',zorder=0)
for i,(xx,yy) in enumerate([(5.35,1.02),(3.95,.69),(3.02,.55),(2.12,.76),(.50,1.02)]):
    ax.plot(pL,A[i],color=cl[i],lw=2,ls=['-','--','-.',(0,(4,1,1,1,1,1)),'-'][i])
    j=A[i].argmax()
    ax.annotate(nm[i],(pL[j],A[i,j]),xytext=(xx,yy),ha='center',fontsize=9,color=cl[i],
                bbox=dict(facecolor='white',edgecolor='none',pad=.5),
                arrowprops=dict(arrowstyle='-',lw=.75,color=cl[i]) if i in (1,2) else None)

ax.axvline(1,color='#506677',ls='--',lw=.85)
for i in [3,4]:
    val=np.interp(1,pL[::-1],A[i,::-1])
    ax.scatter(1,val,s=30,marker='o' if i==4 else 's',color=cl[i],zorder=5)
    ax.annotate(k(val*100,1)+' %',(1,val),xytext=(8,-6 if i==4 else 4),textcoords='offset points',fontsize=9,color=TUA)
ax.invert_xaxis(); ax.set_ylim(0, 1.12); ax.set_xlabel('p[NH₃] (amonia bebas makin banyak →)'); ax.set_ylabel('fraksi α'); sumbu(ax); simpan(f, 'kompleks-cu')

# 8. Tangga
f, (a, b) = plt.subplots(1, 2, figsize=(7.2, 4.4))
def tangga(ax, x0, ys, labs, cl, lo, hi):
    ax.plot([x0, x0], [lo, hi], color=TUA, lw=1)
    for y in ys: ax.plot([x0-0.35, x0+0.35], [y, y], color=cl, lw=2); ax.text(x0+0.4, y, k(y), va='center', fontsize=9, color=cl)
    edges = [lo] + list(ys) + [hi]
    for i, t in enumerate(labs): ax.text(x0-0.45, (edges[i]+edges[i+1])/2, t, ha='right', va='center', fontsize=9.5, color=cl)
tangga(a, 1.4, [4.76], ['CH₃COOH', 'CH₃COO$^{-}$'], BIRU, 0, 14)
tangga(a, 3.6, [2.15, 7.20, 12.35], ['H₃PO₄', 'H₂PO₄$^{-}$', 'HPO₄$^{2-}$', 'PO₄$^{3-}$'], JGT, 0, 14)
a.add_patch(plt.Rectangle((0.95, 0), 0.45, 4.76, color=MUDA, alpha=0.35)); a.add_patch(plt.Rectangle((3.15, 7.20), 0.45, 12.35-7.20, color=JG, alpha=0.35))
a.set_xlim(-0.25, 4.6); a.set_ylim(0, 14); a.set_ylabel('pH'); a.set_xticks([]); a.spines['bottom'].set_visible(False); sumbu(a, x=False); a.set_title('(a) asam–basa', fontsize=10, color=TUA)
tangga(b, 2.2, [1.48, 2.80, 3.43, 4.04], ['Cu(NH₃)₄$^{2+}$', 'Cu(NH₃)₃$^{2+}$', 'Cu(NH₃)₂$^{2+}$', 'Cu(NH₃)$^{2+}$', 'Cu$^{2+}$'], JGT, 0, 6)
b.set_xlim(0, 3.2); b.set_ylim(0, 6); b.set_ylabel('p[NH₃]'); b.set_xticks([]); b.spines['bottom'].set_visible(False); sumbu(b, x=False); b.set_title('(b) kompleks', fontsize=10, color=TUA)
a.axhline(5.98,ls=':',color=TUA,lw=1)
a.text(2.04,6.15,'pH 5,98',ha='center',color=TUA,fontsize=9)
b.axhline(1.00,ls=':',color=TUA,lw=1)
b.text(2.28,1.08,'1,00',color=TUA,fontsize=9)
f.tight_layout(); simpan(f, 'tangga')

# 9. Koefisien aktivitas
f, axes = plt.subplots(1, 3, figsize=(6.8, 3.3), sharey=True)
sm = np.linspace(0, np.sqrt(.1), 400)
mu = sm**2
for ax, z, a_ in zip(axes, (1, 2, 3), (450, 600, 900)):
    ax.plot(sm, 10**(-0.51*z*z*sm), color=TUA, lw=1.3, ls='--', label='Hukum pembatas')
    ax.plot(sm, 10**(-0.51*z*z*sm/(1 + a_*sm/305)), color=BIRU, lw=2.2, label='Diperluas')
    ax.plot(sm, 10**(-0.51*z*z*(sm/(1 + sm) - 0.3*mu)), color=JGT, lw=1.7, ls=':', label='Davies')
    ax.plot(.1,10**(-.051*z*z/(1+a_*.1/305)), 'o',color=BIRU,ms=5)
    ax.set_xticks([0, .1, .2, .3])
    ax.set_xlim(0,sm[-1])
    ax.set_ylim(0,1.02)
    ax.set_title(f'|z| = {z}   ·   α = {a_} pm', fontsize=9, color=TUA)
    ax.grid(axis='y',color='#cccccc',lw=.5)
    sumbu(ax)
axes[0].set_ylabel('Koefisien aktivitas γ')
axes[1].set_xlabel('√(μ / M)')
f.legend(*axes[0].get_legend_handles_labels(), ncol=3, loc='lower center', fontsize=9,frameon=False)
f.subplots_adjust(bottom=.27,wspace=.14,left=.1,right=.99)
simpan(f, 'aktivitas')

# 10. Efek garam
def g(z, a_, mu): return 10**(-0.51*z*z*np.sqrt(mu)/(1 + a_*np.sqrt(mu)/305))
mu = np.linspace(0, np.sqrt(.1), 600)**2
f, ax = plt.subplots(figsize=(6.0, 3.4))
for label,z,a1,a2,ls,mk,col,x,y in [('BaSO₄',2,500,400,'-','o',JGT,.024,2.36), ('AgCl',1,250,300,'--','s',BIRU,.055,1.5)]:
    ratio = 1/np.sqrt(g(z,a1,mu)*g(z,a2,mu))
    r = 1/np.sqrt(g(z,a1,.05)*g(z,a2,.05))
    ax.plot(mu,ratio,color=col,lw=2,ls=ls)
    ax.plot(.05,r,mk,color=col)
    ax.annotate(label+'   '+k(r)+'×', (.05,r), xytext=(x,y), fontsize=10, color=col, arrowprops=dict(arrowstyle='-', color=col, lw=.8))
ax.axvline(.05,ls=':',lw=1,color='gray',zorder=0)
ax.set_xticks([0,.02,.04,.05,.06,.08,.1])
ax.set_xlabel('Kekuatan ion garam latar (M)')
ax.set_ylabel('Kelarutan relatif terhadap nilai ideal')
sumbu(ax)
simpan(f, 'efek-garam')
