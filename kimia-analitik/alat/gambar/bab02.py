#!/usr/bin/env python3
# Gambar Bab 2 Kimia Analitik 1: galat, rambatan, sebaran normal, selang kepercayaan, uji. -> bab02/fig/*.png
import os, numpy as np, matplotlib
matplotlib.use('Agg'); import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter
from scipy import stats
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'bab02', 'fig'); os.makedirs(D, exist_ok=True)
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
a.plot(x, x + 8, color=JGT, lw=1.6, ls='--', label='galat tetap (+8)')
a.plot(x, 0.88*x, color=BIRU, lw=1.6, ls='-.', label='galat sebanding (−12 %)')
a.set_xlabel('analit sebenarnya (mg)'); a.set_ylabel('analit ditemukan (mg)'); a.legend(frameon=False, fontsize=8.5)
a.set_xlim(0, 100); a.set_ylim(0, 110); sumbu(a)
m = np.linspace(20, 600, 200)
b.plot(m, -0.40/m*100, color=JGT, lw=1.8)
for mm in (50, 200, 500):
    b.plot(mm, -0.40/mm*100, 'o', color=JGT); b.annotate(k(-0.40/mm*100) + ' %', (mm, -0.40/mm*100), xytext=(8, -12), textcoords='offset points', fontsize=8.5, color=TUA)
b.axhline(0, color=TUA, lw=0.8)
b.set_xlabel('massa endapan seharusnya (mg)'); b.set_ylabel('galat relatif (%)'); b.set_ylim(-2.1, 0.15); sumbu(b)
b.set_title('kehilangan tetap 0,40 mg', fontsize=9.5, color=TUA)
f.tight_layout(); simpan(f, 'galat-tetap')

# 2. Bias dan sebaran
f, ax = plt.subplots(figsize=(7.6, 3.2))
xx = np.linspace(-6, 7, 600)
ya = stats.norm.pdf(xx, 0, 1.4); yb = stats.norm.pdf(xx, 3.2, 0.5)
ax.fill_between(xx, ya, color=MUDA, alpha=0.5); ax.plot(xx, ya, color=BIRU, lw=1.6)
ax.fill_between(xx, yb, color=JG, alpha=0.35); ax.plot(xx, yb, color=JGT, lw=1.6)
ax.axvline(0, color=TUA, lw=1.2, ls='--'); ax.text(-0.15, 0.62, 'μ\n(nilai\nsebenarnya)', ha='right', fontsize=9, color=TUA)
ax.text(-2.6, 0.2, 'metode A\ntidak bias,\nkurang presisi', ha='center', fontsize=9, color=BIRU)
ax.text(5.0, 0.6, 'metode B\npresisi, bias', ha='center', fontsize=9, color=JGT)
ax.annotate('', xy=(3.2, 0.83), xytext=(0, 0.83), arrowprops=dict(arrowstyle='<->', color=JGT, lw=1.3))
ax.text(1.6, 0.85, 'bias', ha='center', va='bottom', fontsize=9, color=JGT)
ax.annotate('', xy=(3.2-0.5, 0.48), xytext=(3.2+0.5, 0.48), arrowprops=dict(arrowstyle='<->', color=TUA, lw=1))
ax.text(3.2, 0.5, '2σ', ha='center', va='bottom', fontsize=8.5)
ax.set_ylim(0, 0.95); ax.set_yticks([]); ax.spines['left'].set_visible(False); ax.set_xticks([]); ax.set_xlabel('hasil pengukuran')
simpan(f, 'bias-sebaran')

# 3. Variasi ukuran sampel (data Contoh 2.kD)
ms = np.array([0.2, 0.4, 0.6, 0.8, 1.0]); fd = np.array([22.31, 43.10, 64.27, 85.38, 106.11])
r = stats.linregress(ms, fd)
f, ax = plt.subplots(figsize=(6.4, 3.8))
g = np.linspace(0, 1.05, 50)
ax.plot(g, r.intercept + r.slope*g, color=JGT, lw=1.6, label=f'garis terbaik: {k(r.slope,1)}·m + {k(r.intercept)} mg')
ax.plot(g, r.slope*g, color=TUA, lw=1.2, ls='--', label='tanpa galat tetap (melalui nol)')
ax.plot(ms, fd, 'o', color=BIRU, ms=6, zorder=5)
ax.set_xlabel('massa sampel (g)'); ax.set_ylabel('analit ditemukan (mg)'); ax.set_xlim(0, 1.08); ax.set_ylim(0, 115); sumbu(ax)
ax.legend(frameon=False, fontsize=8.5, loc='upper left')
ins = ax.inset_axes([0.6, 0.08, 0.36, 0.36])
ins.plot(g, r.intercept + r.slope*g, color=JGT, lw=1.4); ins.plot(g, r.slope*g, color=TUA, lw=1, ls='--')
ins.set_xlim(0, 0.04); ins.set_ylim(0, 5); ins.axhline(r.intercept, color=JGT, lw=0.6, ls=':')
ins.text(0.002, r.intercept + 0.4, f'+{k(r.intercept)} mg', fontsize=8, color=JGT)
ins.tick_params(labelsize=7); ins.xaxis.set_major_formatter(koma); ins.yaxis.set_major_formatter(koma); ins.set_title('dekat nol', fontsize=8)
simpan(f, 'ukuran-sampel')

# 4. Anggaran ketidakpastian
def ang(mk, V):
    um = np.hypot(1e-4, 1e-4); uV = np.sqrt(3)*0.02
    return np.array([um/mk, uV/V, 0.0005])*100
f, axs = plt.subplots(1, 2, figsize=(8.4, 3.2), sharey=True)
nama = ['massa KHP', 'volume NaOH', 'kemurnian KHP']
for ax, (mk, V, judul) in zip(axs, [(0.5105, 24.85, '0,51 g KHP; 24,85 mL'), (0.1021, 4.97, '0,10 g KHP; 4,97 mL')]):
    u = ang(mk, V); tot = np.sqrt((u**2).sum()); sh = u**2/tot**2*100
    ax.barh(nama, sh, color=[BIRU, JGT, HIJ])
    for i, (s_, uu) in enumerate(zip(sh, u)): ax.text(s_ + 2, i, f'{k(s_,0) if s_ >= 1 else k(s_,1)} %  (u = {k(uu,3)} %)', va='center', fontsize=8.5)
    ax.set_xlim(0, 140); ax.set_xlabel('sumbangan pada variansi (%)'); ax.set_title(f'{judul}\nketidakpastian total {k(tot,2)} %', fontsize=9.5, color=TUA)
    ax.invert_yaxis(); ax.set_xticks([0, 25, 50, 75, 100])
f.tight_layout(); simpan(f, 'anggaran')

# 5. Histogram menuju kurva normal
rng = np.random.default_rng(7); mu, sg = 48.15, 0.40
f, axs = plt.subplots(1, 3, figsize=(9, 2.9), sharex=True)
xx = np.linspace(46.5, 49.8, 300)
for ax, n in zip(axs, (10, 100, 1000)):
    d = rng.normal(mu, sg, n); bins = np.arange(46.55, 49.8, 0.2)
    ax.hist(d, bins=bins, density=True, color=MUDA, ec='white')
    ax.plot(xx, stats.norm.pdf(xx, mu, sg), color=JGT, lw=1.5)
    ax.set_title(f'N = {n}', fontsize=10, color=TUA); ax.set_yticks([]); ax.spines['left'].set_visible(False)
    ax.set_xlabel('vitamin C (mg/100 mL)'); ax.xaxis.set_major_formatter(koma); ax.set_ylim(0, 1.6)
f.tight_layout(); simpan(f, 'histogram')

# 6. Luas di bawah kurva normal
f, ax = plt.subplots(figsize=(7.4, 3.3))
z = np.linspace(-4, 4, 600); y = stats.norm.pdf(z)
for lim, c, a_ in [(3, '#d7ecf9', 1), (2, MUDA, 1), (1, BIRU, 0.75)]:
    s_ = np.abs(z) <= lim; ax.fill_between(z[s_], y[s_], color=c, alpha=a_)
ax.plot(z, y, color=TUA, lw=1.5)
for lim, p, yy in [(1, '68,3 %', 0.43), (2, '95,4 %', 0.47), (3, '99,7 %', 0.51)]:
    ax.annotate('', xy=(-lim, yy), xytext=(lim, yy), arrowprops=dict(arrowstyle='<->', color=TUA, lw=0.9))
    ax.text(0, yy + 0.006, p, ha='center', va='bottom', fontsize=8.5, color=TUA, bbox=dict(fc='white', ec='none', pad=0.5))
ax.set_xticks(range(-3, 4)); ax.set_xticklabels(['−3σ', '−2σ', '−σ', 'μ', '+σ', '+2σ', '+3σ'])
ax.set_yticks([]); ax.spines['left'].set_visible(False); ax.set_ylim(0, 0.56); ax.set_xlabel('z = (x − μ)/σ')
simpan(f, 'luas-normal')

# 7. Sebaran hasil tunggal dan rerata
f, ax = plt.subplots(figsize=(7.2, 3.3))
xx = np.linspace(46.8, 49.5, 400)
for n, c, ls in [(1, BIRU, '-'), (4, HIJ, '--'), (16, JGT, '-')]:
    ax.plot(xx, stats.norm.pdf(xx, mu, sg/np.sqrt(n)), color=c, lw=1.7, ls=ls, label=('hasil tunggal: lebar σ = ' if n == 1 else f'rerata {n} hasil: lebar σ/√{n} = ') + k(sg/np.sqrt(n),2))
ax.axvline(mu, color=TUA, lw=0.8, ls=':'); ax.set_yticks([]); ax.spines['left'].set_visible(False)
ax.set_xlabel('vitamin C (mg/100 mL)'); ax.xaxis.set_major_formatter(koma); ax.legend(frameon=False, fontsize=8.5, loc='upper right')
simpan(f, 'rerata')

# 8. Sebaran t
f, ax = plt.subplots(figsize=(7.4, 3.3)); tt = np.linspace(-6, 6, 600)
for nu, c, ls in [(2, JGT, '-'), (5, HIJ, '--'), (None, TUA, '-')]:
    y = stats.norm.pdf(tt) if nu is None else stats.t.pdf(tt, nu); kr = 1.96 if nu is None else stats.t.ppf(0.975, nu)
    lab = 'normal (ν = ∞)' if nu is None else f'ν = {nu}'
    ax.plot(tt, y, color=c, lw=1.6, ls=ls, label=f'{lab}: batas 95 % ±{k(kr,2)}')
    ax.plot([kr, kr], [0, (stats.norm.pdf(kr) if nu is None else stats.t.pdf(kr, nu))], color=c, lw=1.2, ls=ls)
ax.set_yticks([]); ax.spines['left'].set_visible(False); ax.set_xlabel('t (atau z)'); ax.legend(frameon=False, fontsize=8.5); ax.set_xlim(-6, 6)
simpan(f, 'sebaran-t')

# 9. Lima puluh selang kepercayaan
rng = np.random.default_rng(11); tk = stats.t.ppf(0.975, 5)
f, ax = plt.subplots(figsize=(7.4, 4.6)); meleset = 0
for i in range(50):
    d = rng.normal(mu, sg, 6); m_, s_ = d.mean(), d.std(ddof=1); h = tk*s_/np.sqrt(6)
    ok = abs(m_ - mu) <= h; meleset += not ok; c = BIRU if ok else JGT
    ax.plot([m_ - h, m_ + h], [i, i], color=c, lw=1.6 if not ok else 1.1); ax.plot(m_, i, 'o', color=c, ms=2.6)
ax.axvline(mu, color=TUA, lw=1.2); ax.text(mu, 51, 'μ = 48,15', ha='center', fontsize=9)
ax.set_ylim(-1, 53); ax.set_yticks([]); ax.spines['left'].set_visible(False); ax.set_xlabel('vitamin C (mg/100 mL)'); ax.xaxis.set_major_formatter(koma)
ax.set_title(f'{50 - meleset} dari 50 selang memuat μ', fontsize=10, color=TUA)
print('meleset', meleset); simpan(f, 'selang')

# 10. Uji t dua sisi (Contoh 2.kP)
f, ax = plt.subplots(figsize=(7.4, 3.2)); tt = np.linspace(-8, 8, 800); y = stats.t.pdf(tt, 4); kr = stats.t.ppf(0.975, 4)
ax.plot(tt, y, color=TUA, lw=1.5)
for s_ in (tt <= -kr, tt >= kr): ax.fill_between(tt[s_], y[s_], color=JG, alpha=0.8)
ax.text(-kr - 0.3, 0.06, 'tolak H₀\n2,5 %', ha='right', fontsize=8.5, color=JGT); ax.text(kr + 0.3, 0.06, 'tolak H₀\n2,5 %', ha='left', fontsize=8.5, color=JGT)
m_ = np.abs(tt) < kr; ax.fill_between(tt[m_], y[m_], color=MUDA, alpha=0.3, lw=0)
ax.text(0, 0.07, 'H₀ tidak\nditolak\n95 %', ha='center', fontsize=8.5, color=TUA)
ax.annotate('t hitung = 7,2', xy=(7.25, 0.002), xytext=(5.4, 0.2), fontsize=9, color=JGT, arrowprops=dict(arrowstyle='-|>', color=JGT))
ax.set_xticks([-kr, 0, kr]); ax.set_xticklabels(['−2,776', '0', '2,776']); ax.set_yticks([]); ax.spines['left'].set_visible(False)
ax.set_xlabel('t (ν = 4)'); ax.set_ylim(0, 0.42)
simpan(f, 'uji-t')

# 11. Galat jenis I dan II
f, ax = plt.subplots(figsize=(7.4, 3.2)); xx = np.linspace(-4, 7, 700); d0 = stats.norm.pdf(xx, 0, 1); d1 = stats.norm.pdf(xx, 3, 1); kr = 1.96
ax.plot(xx, d0, color=TUA, lw=1.5); ax.plot(xx, d1, color=BIRU, lw=1.5, ls='--')
ax.fill_between(xx[xx >= kr], d0[xx >= kr], color=JG, alpha=0.85); ax.fill_between(xx[xx <= -kr], d0[xx <= -kr], color=JG, alpha=0.85)
ax.fill_between(xx[xx <= kr], d1[xx <= kr], color=MUDA, alpha=0.6)
ax.axvline(kr, color=TUA, lw=1, ls=':')
ax.text(0, 0.42, 'H₀ benar\n(tidak bias)', ha='center', fontsize=9, color=TUA); ax.text(3, 0.42, 'ada bias', ha='center', fontsize=9, color=BIRU)
ax.annotate('α (jenis I)', xy=(2.3, 0.015), xytext=(4.3, 0.2), fontsize=9, color=JGT, arrowprops=dict(arrowstyle='-|>', color=JGT))
ax.annotate('β (jenis II)', xy=(1.5, 0.08), xytext=(-2.6, 0.25), fontsize=9, color=BIRU, arrowprops=dict(arrowstyle='-|>', color=BIRU))
ax.text(kr, -0.04, 'nilai kritis', ha='center', fontsize=8.5, color=TUA)
ax.set_ylim(-0.05, 0.5); ax.set_yticks([]); ax.set_xticks([]); ax.spines['left'].set_visible(False); ax.set_xlabel('rerata hasil')
simpan(f, 'galat-jenis')

# 12. Data Rayleigh
A = [2.3103, 2.3100, 2.3102]; C = [2.3001, 2.2990, 2.2987, 2.2985, 2.2987]
f, ax = plt.subplots(figsize=(6.4, 3.6))
ax.plot([0.95, 1.0, 1.05], A, 'o', color=JGT, ms=7, alpha=0.85); ax.plot([1.9, 1.95, 2.0, 2.05, 2.1], C, 's', color=BIRU, ms=7, alpha=0.75)
for xpos, d, c in [(1, A, JGT), (2, C, BIRU)]: ax.plot([xpos-0.18, xpos+0.18], [np.mean(d)]*2, color=c, lw=2)
ax.annotate('', xy=(1.5, np.mean(A)), xytext=(1.5, np.mean(C)), arrowprops=dict(arrowstyle='<->', color=TUA))
ax.text(1.53, (np.mean(A) + np.mean(C))/2, 'selisih\n≈ 11 mg', va='center', fontsize=9)
ax.set_xticks([1, 2]); ax.set_xticklabels(['nitrogen dari udara', 'nitrogen kimia']); ax.set_xlim(0.5, 2.5)
ax.set_ylabel('massa gas dalam bola (g)'); ax.yaxis.set_major_formatter(FuncFormatter(lambda v, p: f'{v:.4f}'.replace('.', ',')))
simpan(f, 'rayleigh')

# 13. Pencilan (uji Q)
q = sorted([20.15, 20.22, 20.18, 20.61, 20.19, 20.24])
f, ax = plt.subplots(figsize=(7.4, 2.2))
ax.axhline(0, color=TUA, lw=1); ax.plot(q[:-1], [0]*5, 'o', color=BIRU, ms=8); ax.plot(q[-1], 0, 'o', color=JGT, ms=9)
ax.annotate('', xy=(q[-2], 0.35), xytext=(q[-1], 0.35), arrowprops=dict(arrowstyle='<->', color=JGT)); ax.text((q[-2]+q[-1])/2, 0.42, 'celah 0,37', ha='center', fontsize=9, color=JGT)
ax.annotate('', xy=(q[0], -0.4), xytext=(q[-1], -0.4), arrowprops=dict(arrowstyle='<->', color=TUA)); ax.text((q[0]+q[-1])/2, -0.62, 'rentang 0,46', ha='center', fontsize=9)
ax.text(q[-1], 0.15, '20,61?', ha='center', fontsize=9, color=JGT)
ax.set_ylim(-0.8, 0.65); ax.set_yticks([]); ax.spines['left'].set_visible(False); ax.set_xlabel('klorida (%)'); ax.xaxis.set_major_formatter(koma)
ax.text(20.70, 0.12, 'Q = 0,37/0,46 = 0,80', va='bottom', fontsize=9.5, color=TUA); ax.set_xlim(20.1, 20.95)
simpan(f, 'pencilan')
