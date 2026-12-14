#!/usr/bin/env python3
# Gambar Bab 3 Kimia Analitik 1: sampling, kalibrasi, jaminan mutu. -> bab03/fig/*.png
import os, numpy as np, matplotlib
matplotlib.use('Agg'); import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter
from scipy import stats
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'bab03', 'fig'); os.makedirs(D, exist_ok=True)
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

# 1. Galat tetap dan sebanding
f, (a, b) = plt.subplots(1, 2, figsize=(8.6, 3.4))
x = np.linspace(0, 100, 50)
a.plot(x, x, color=TUA, lw=1.6, label='tanpa galat')
from matplotlib.patches import Rectangle, Circle, FancyArrowPatch, Polygon

# 1. s_o terhadap s_m
f, ax = plt.subplots(figsize=(6.4, 3.4)); sm = np.linspace(0, 8, 200)
for ss, c in ((6.0, JGT), (3.0, BIRU)):
    ax.plot(sm, np.hypot(sm, ss), color=c, lw=2, label=f'$s_s$ = {k(ss,0)} %')
    ax.plot([0, 8], [ss, ss], color=c, lw=0.8, ls=':')
    ax.plot(ss/3, np.hypot(ss/3, ss), 'o', color=c, ms=7)
ax.plot(sm, sm, color=TUA, lw=0.8, ls='--'); ax.text(7.0, 6.2, '$s_o = s_m$', fontsize=8.5, color=TUA, rotation=33)
ax.annotate('$s_m = s_s/3$', (2.0, np.hypot(2, 6)), xytext=(2.6, 8.4), fontsize=9, color=JGT, arrowprops=dict(arrowstyle='-', color=JGT, lw=0.8))
ax.set_xlabel('simpangan baku metode $s_m$ (%)'); ax.set_ylabel('simpangan baku keseluruhan $s_o$ (%)')
ax.set_xlim(0, 8); ax.set_ylim(0, 10.5); ax.legend(frameon=False, loc='lower right'); sumbu(ax); simpan(f, 'sampling-analisis')

# 2. R terhadap massa, model partikel
f, ax = plt.subplots(figsize=(6.4, 3.6)); m = np.logspace(-3, 1.5, 200); p = 0.01
for d, c in ((0.1, JGT), (0.05, BIRU), (0.02, HIJ)):
    mp = np.pi/6*(d/10)**3*2.6; n = m/mp; R = np.sqrt((1-p)/(n*p))*100
    ax.loglog(m, R, color=c, lw=2, label=f'partikel {k(d, 2)} mm')
    m1 = 9.9e5*mp; ax.plot(m1, 1.0, 'o', color=c, ms=6)
ax.axhline(1, color=TUA, lw=0.8, ls=':'); ax.text(1.2e-3, 1.12, 'R = 1 %', fontsize=8.5, color=TUA)
ax.set_xlabel('massa sampel (g)'); ax.set_ylabel('simpangan baku relatif sampling R (%)')
ax.xaxis.set_major_formatter(koma); ax.yaxis.set_major_formatter(koma); ax.legend(frameon=False); simpan(f, 'ukuran-sampel')

# 3. Rancangan sampling
f, axs = plt.subplots(2, 2, figsize=(7.1, 5.0),layout='constrained'); axs=axs.ravel(); rng = np.random.default_rng(7)
judul = ['acak', 'sistematik', 'berlapis', 'pertimbangan']
for a, j in zip(axs, judul):
    a.add_patch(Rectangle((0, 0), 10, 6, fc='#eef6fb', ec=TUA, lw=1.2)); a.set_xlim(-0.5, 10.5); a.set_ylim(-1.6, 6.5); a.axis('off'); a.set_aspect('equal')
    a.set_title(j, fontsize=10, color=TUA)
axs[0].plot(rng.uniform(0.4, 9.6, 12), rng.uniform(0.4, 5.6, 12), 'o', color=JGT, ms=5)
X, Y = np.meshgrid(np.linspace(1.25, 8.75, 4), np.linspace(1, 5, 3)); axs[1].plot(X.ravel(), Y.ravel(), 'o', color=JGT, ms=5)
for i, c in enumerate(['#cfe6f6', '#a9d3f1', '#7fc0f0']): axs[2].add_patch(Rectangle((0, i*2), 10, 2, fc=c, ec=TUA, lw=0.6))
for i in range(3): axs[2].plot(rng.uniform(0.4, 9.6, 4), rng.uniform(i*2+0.3, i*2+1.7, 4), 'o', color=JGT, ms=5)
axs[2].text(5, -0.9, 'jalan', ha='center', fontsize=8, color=TUA); axs[2].plot([0, 10], [-0.35, -0.35], color=TUA, lw=2.5)
axs[3].add_patch(Rectangle((9.6, 2.6), 0.9, 0.8, fc=TUA)); axs[3].text(9.6, 4.08, 'pipa', ha='center', fontsize=8, color=TUA)
axs[3].plot([8.6, 8.9, 9.1, 8.3, 7.9], [3.0, 2.4, 3.6, 3.3, 2.7], 'o', color=JGT, ms=5)
simpan(f, 'rancangan')

# 4. Kalibrasi + residu
x = np.array([0, 1, 2, 3, 4, 5.]); y = np.array([0.004, 0.201, 0.397, 0.603, 0.792, 0.998])
mm, b = np.polyfit(x, y, 1); res = y-(mm*x+b); sy = np.sqrt((res**2).sum()/4)
f, (a, r) = plt.subplots(2, 1, figsize=(6.0, 4.6), gridspec_kw={'height_ratios': [2.3, 1]}, sharex=True)
xx = np.linspace(0, 5.3, 10); a.plot(xx, mm*xx+b, color=BIRU, lw=1.6); a.plot(x, y, 'o', color=TUA, ms=6)
a.text(0.2, 0.85, f'A = {k(mm, 4)} c + {k(b, 4)}', fontsize=9.5, color=TUA); a.set_ylabel('absorbansi A'); sumbu(a)
r.axhline(0, color=TUA, lw=0.8); r.axhline(2000*sy, color=JGT, lw=0.8, ls='--'); r.axhline(-2000*sy, color=JGT, lw=0.8, ls='--')
r.vlines(x, 0, res*1000, color=BIRU, lw=1.2); r.plot(x, res*1000, 'o', color=BIRU, ms=5)
r.set_ylabel(r'residu ($\times 10^{-3}$)'); r.set_xlabel('Fe (mg/L)'); r.set_ylim(-9, 9); sumbu(r)
r.yaxis.set_major_formatter(koma); simpan(f, 'kalibrasi')

# 5. Pita kepercayaan dan s_x
n = 6; xb = x.mean(); yb = y.mean(); Sxx = ((x-xb)**2).sum(); t4 = stats.t.ppf(0.975, 4)
f, (a, c) = plt.subplots(1, 2, figsize=(8.8, 3.4),layout='constrained'); xx = np.linspace(-1, 6.5, 200)
band = t4*sy*np.sqrt(1/n+(xx-xb)**2/Sxx)*20
a.plot(xx, mm*xx+b, color=BIRU, lw=1.4); a.fill_between(xx, mm*xx+b-band, mm*xx+b+band, color=MUDA, alpha=0.45, lw=0)
a.plot(x, y, 'o', color=TUA, ms=5); a.axvspan(0, 5, color='#f4f4f4', zorder=-1); a.plot(xb, yb, '+', color=JGT, ms=12, mew=2)
a.set_xlabel('Fe (mg/L)'); a.set_ylabel('absorbansi A'); a.set_title('pita 95 % (diperbesar 20×)', fontsize=9.5, color=TUA); sumbu(a)
ys = np.linspace(-0.2, 1.3, 200); sx = sy/mm*np.sqrt(1/3+1/n+(ys-yb)**2/(mm**2*Sxx))
c.set_title('Ketidakpastian konsentrasi (k = 3)',fontsize=9.5,color=TUA); c.plot(ys, sx, color=JGT, lw=2); c.axvspan(y[0], y[-1], color='#f4f4f4', zorder=-1)
c.plot(0.4513, sy/mm*np.sqrt(1/3+1/n+(0.4513-yb)**2/(mm**2*Sxx)), 'o', color=TUA); c.annotate('sampel\nContoh 3.9', (0.4513, 0.01405), xytext=(0.55, 0.0175), fontsize=8.5, color=TUA, arrowprops=dict(arrowstyle='-', color=TUA, lw=0.7))
c.text(0.5, 0.0128, 'rentang standar', ha='center', fontsize=8.5, color='#777777')
c.set_xlabel('sinyal sampel $\\bar{y}_s$'); c.set_ylabel('$s_x$ (mg/L)'); c.set_ylim(0.0125, 0.024); sumbu(c); simpan(f, 'pita')

# 6. Adisi standar
xa = np.array([0, 0.4, 0.8, 1.2, 1.6]); S = np.array([0.218, 0.316, 0.415, 0.509, 0.611]); m2, b2 = np.polyfit(xa, S, 1)
f, ax = plt.subplots(figsize=(6.4, 3.6)); xx = np.linspace(-b2/m2, 1.75, 50)
ax.plot(xx, m2*xx+b2, color=BIRU, lw=1.8, label='adisi standar dalam sampel'); ax.plot(xa, S, 'o', color=BIRU, ms=6)
xx2 = np.linspace(0, 1.75, 50); ax.plot(xx2, 0.2950*xx2, color=JGT, lw=1.6, ls='--', label='kalibrasi eksternal (air suling)')
ax.axhline(0, color=TUA, lw=0.8); ax.axvline(0, color=TUA, lw=0.8)
ax.plot(-b2/m2, 0, 'o', color=TUA, ms=7); ax.annotate('−0,891 mg/L', (-b2/m2, 0), xytext=(-0.95, 0.12), fontsize=9, color=TUA, arrowprops=dict(arrowstyle='-', color=TUA, lw=0.7))
ax.plot([0, 0.218/0.2950], [0.218, 0.218], color=JGT, lw=0.8, ls=':'); ax.plot(0.218/0.2950, 0.218, 's', color=JGT, ms=5)
ax.annotate('dibaca 0,739 mg/L\n(terlalu rendah)', (0.739, 0.218), xytext=(0.95, 0.08), fontsize=8.5, color=JGT, arrowprops=dict(arrowstyle='-', color=JGT, lw=0.7))
ax.set_xlabel('Cu tambahan (biru) atau Cu dalam standar eksternal (jingga), mg/L',fontsize=9); ax.set_ylabel('absorbansi'); ax.set_xlim(-1.05, 1.8); ax.set_ylim(-0.03, 0.66)
ax.legend(frameon=True, facecolor='white', edgecolor='none', framealpha=1, loc='upper left', fontsize=8.5); sumbu(ax); simpan(f, 'adisi')

# 7. Standar internal
f, axs = plt.subplots(1, 2, figsize=(8.6, 2.9), sharey=True); tt = np.linspace(0, 6, 600)
def puncak(t0, h, w=0.08): return h*np.exp(-(tt-t0)**2/(2*w**2))
for a, fv, jud in ((axs[0], 1.0, 'suntikan 1,0 µL'), (axs[1], 0.8, 'suntikan 0,8 µL')):
    sig = fv*(puncak(1.0, 0.5) + puncak(2.2, 1.0) + puncak(3.4, 0.45) + puncak(4.6, 0.25))
    a.plot(tt, sig, color=TUA, lw=1.3)
    a.fill_between(tt, fv*puncak(2.2, 1.0), color=BIRU, alpha=0.5, lw=0); a.fill_between(tt, fv*puncak(3.4, 0.45), color=JG, alpha=0.7, lw=0)
    a.text(2.2, fv*1.0+0.05, 'X', ha='center', fontsize=10, color=BIRU); a.text(3.4, fv*0.45+0.05, 'S', ha='center', fontsize=10, color=JGT)
    a.set_title(jud, fontsize=9.5, color=TUA); a.text(5.9, 0.95, f'luas X : luas S\n= {k(1.0/0.45, 2)}', ha='right', va='top', fontsize=9, color=TUA)
    a.set_xlabel('waktu retensi (menit)'); a.set_yticks([]); a.spines['left'].set_visible(False); sumbu(a, y=False)
axs[0].set_ylim(0, 1.25); simpan(f, 'standar-internal')

# 8. Batas deteksi. Pakai distribusi acuan, ambang sama.
f, axes=plt.subplots(2,1,figsize=(7.4,4.9),sharex=True)
f.subplots_adjust(hspace=.45, bottom=.17)
cut=stats.norm.ppf(.95)
z=np.sort(np.r_[np.linspace(-3.3,6.4,1000),cut])
for ax,mu,ttl in zip(axes,[2*cut,3],['A   Model dengan dua risiko 5 %','B   Pendekatan praktis 3σ']):
    y0=stats.norm.pdf(z); y1=stats.norm.pdf(z,mu)
    ax.plot(z,y0,color=TUA,lw=1.7)
    ax.plot(z,y1,color=BIRU,lw=1.9,ls='--')
    ax.fill_between(z,0,y0,where=z>=cut,color=JG,alpha=.95,lw=0)
    ax.fill_between(z,0,y1,where=z<=cut,color=MUDA,alpha=.95,lw=0)
    ax.axvline(cut,color=TUA,ls=':',lw=1)
    ax.text(cut,.425,'ambang',ha='center',color=TUA,fontsize=9,bbox=dict(fc='white',ec='none',pad=1))
    ax.text(-.04,.422,'blangko',ha='center',color=TUA,fontsize=9)
    ax.text(mu,.422,'sampel +'+k(mu,2)+'σ',ha='center',color=BIRU,fontsize=9)
    ax.set_title(ttl,loc='left',fontsize=11,color=TUA,fontweight='bold',pad=4)
    for sign,err,xx,tx,co in [('negatif',stats.norm.cdf(cut-mu),1.35,-2.30,BIRU),('positif',stats.norm.sf(cut),1.98,5.22,JGT)]:
        ax.annotate(sign+' palsu\n'+k(100*err,1)+' %',(xx,.022),xytext=(tx,.205),ha='center',fontsize=9.5,color=co,arrowprops=dict(arrowstyle='-',color=co,lw=1,connectionstyle='angle,angleA=-90,angleB=180,rad=4'))
    ax.set(xlim=(-3.3,6.4),ylim=(0,.5),yticks=[])
    ax.spines['left'].set_visible(False)
    ax.set_xticks([-2,0,cut,3,5]);ax.set_xticklabels(['−2','0','1,645','3','5'])
axes[1].set_xlabel('Jarak sinyal dari rerata blangko dalam satuan σ',labelpad=5)
simpan(f,'batas-deteksi')

# 9. Rentang
f, ax = plt.subplots(figsize=(6.4, 3.4)); c = np.linspace(0, 10, 300); resp = 1.6*np.tanh(c/6.0)*6.0/1.6*0.27
lin = c*0.27
ax.plot(c, resp, color=BIRU, lw=2); ax.plot(c, lin, color=TUA, lw=0.8, ls='--')
iBL = np.argmin(np.abs((lin-resp)/np.maximum(lin, 1e-9)-0.05)); cBL = c[iBL]
for v, t_ in ((0.25, 'BD'), (0.8, 'BK'), (cBL, 'BL')): ax.axvline(v, color=JGT, lw=0.9, ls=':'); ax.text(v, 2.35, t_, ha='center', fontsize=9, color=JGT, bbox=dict(fc='white', ec='none', pad=1))
ax.annotate('', (cBL, 2.15), (0.8, 2.15), arrowprops=dict(arrowstyle='<->', color=TUA)); ax.text((cBL+0.8)/2, 2.0, 'rentang linear', ha='center', fontsize=9, color=TUA, va='top')
ax.annotate('', (9.8, 1.65), (0.25, 1.65), arrowprops=dict(arrowstyle='<->', color=HIJ)); ax.text(8.9, 1.70, 'rentang dinamis', ha='center', fontsize=9, color=HIJ, va='bottom')
ax.set_xlabel('konsentrasi'); ax.set_ylabel('sinyal'); ax.set_xticks([]); ax.set_yticks([]); ax.set_ylim(0, 2.5); ax.set_xlim(0, 10); simpan(f, 'rentang')
print('BL', cBL)

# 10. Kartu kendali
d = [10.05, 9.92, 10.11, 9.98, 10.20, 9.87, 10.03, 9.95, 10.14, 10.06, 10.09, 10.12, 10.08, 10.17, 10.10, 10.21, 10.13, 10.33, 10.15, 10.48]
f, ax = plt.subplots(figsize=(7.4, 3.4)); h = np.arange(1, 21)
for v, ls, c_, lab in ((10, '-', TUA, 'μ'), (10.3, '--', JG, '+2σ'), (9.7, '--', JG, '−2σ'), (10.45, '-', JGT, '+3σ'), (9.55, '-', JGT, '−3σ')):
    ax.hlines(v, 0.3, 20.6, color=c_, ls=ls, lw=1.1); ax.text(20.8, v, lab, va='center', fontsize=8.5, color=c_)
ax.plot(h, d, '-', color=MUDA, lw=1); ax.plot(h, d, 'o', color=BIRU, ms=5)
ax.plot(17, d[16], 'o', ms=14, mfc='none', mec=JGT, mew=1.5); ax.plot(20, d[19], 's', color=JGT, ms=7)
ax.text(13, 10.53, '9 titik berturut-turut di atas μ (hari ke-9–17)', ha='center', fontsize=8.5, color=TUA)
ax.axvspan(8.6, 17.4, color='#fdf1e4', zorder=-1)
ax.set_xlabel('hari'); ax.set_ylabel('hasil sampel kontrol (mg/L)'); ax.set_xticks([1, 5, 10, 15, 20]); ax.set_xlim(0.3, 22.2); ax.set_ylim(9.45, 10.6); sumbu(ax); simpan(f, 'kartu-kendali')

# 11. Skor z
zz = np.array([0.4, -0.8, 1.1, -0.3, 0.9, -1.6, 0.2, 1.7, -0.6, 0.1, -1.0, 0.6, 1.4, -0.2, 0.8, -0.5, 0.3])
zz = np.concatenate([[2.62, -1.29, -3.90], zz]); lab = np.arange(1, 21); order = np.argsort(zz)
f, ax = plt.subplots(figsize=(7.4, 3.4))
ax.axhspan(-2, 2, color='#dff2ea', zorder=-2); ax.axhspan(2, 3, color='#fbf0c9', zorder=-2); ax.axhspan(-3, -2, color='#fbf0c9', zorder=-2)
cols = [JGT if abs(v) >= 3 else (JG if abs(v) > 2 else BIRU) for v in zz[order]]
ax.bar(np.arange(20), zz[order], color=cols, width=0.7)
for i, o in enumerate(order):
    if lab[o] == 2:
        ax.annotate('Lab 2  (−1,29)',(i,zz[o]),xytext=(5,-2.6),ha='center',fontsize=8,color=TUA,arrowprops=dict(arrowstyle='-',color=TUA,lw=.8))
    elif lab[o] <= 3: ax.text(i, zz[o] + (0.25 if zz[o] > 0 else -0.45), f'Lab {lab[o]}  ({k(zz[o])})', ha='center', fontsize=8, color=TUA)
ax.axhline(0, color=TUA, lw=0.8); ax.set_xticks([]); ax.set_ylabel('skor z'); ax.set_xlim(-2.7,21.7); ax.set_ylim(-4.6, 3.6); ax.set_xlabel('laboratorium (diurutkan menurut skor z)'); sumbu(ax, x=False); simpan(f, 'skor-z')
