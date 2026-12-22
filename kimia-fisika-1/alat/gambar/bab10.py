"""Gambar Bab 10. python3 alat/gambar/bab10.py  (angka dari alat/hitung_bab10.py dan data uap jenuh NIST)"""
import os, sys
import numpy as np, matplotlib
matplotlib.use('Agg'); import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter
A = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(A, '..'))
from hitung_bab10 import R, Tt, pt, Hf, Hv0, Hs, cc, leleh_pa, sublim_pa
D = os.path.normpath(os.path.join(A, '..', '..', 'bab10', 'fig')); os.makedirs(D, exist_ok=True)
TUA, MRH, JG, EM, AB = '#3d1418', '#b4442b', '#f4a261', '#e9b949', '#8a7a76'
GAS = '#c97a1c'                                   # jingga tua: garis gas dan teksnya tetap terbaca
plt.rcParams.update({'font.family': 'Liberation Sans', 'font.size': 10, 'axes.spines.top': False, 'axes.spines.right': False, 'axes.edgecolor': TUA, 'text.color': TUA, 'axes.labelcolor': TUA, 'xtick.color': TUA, 'ytick.color': TUA, 'mathtext.fontset': 'custom', 'mathtext.rm': 'Liberation Sans', 'mathtext.it': 'Liberation Sans:italic'})
kom = FuncFormatter(lambda x, p: f'{x:g}'.replace('.', ',').replace('-', '−'))
def koma(*axs):
    for a in axs: a.xaxis.set_major_formatter(kom); a.yaxis.set_major_formatter(kom)
def logf(x, p): return f'{x:.6f}'.rstrip('0').rstrip('.').replace('.', ',')
def simpan(f, n): f.savefig(f'{D}/{n}.png', dpi=220, bbox_inches='tight'); plt.close(f)

# 1 dua lintasan pemanasan CO2
f, ax = plt.subplots(figsize=(6.6, 2.5))
for y, bag, tr, nm in ((1, ((-100, -56.5, 'padat', TUA, 'w'), (-56.5, -40.1, 'cair', MRH, 'w'), (-40.1, -20, 'gas', JG, TUA)), ((-56.5, 'meleleh'), (-40.1, 'mendidih')), '10 bar'), (0, ((-100, -78.5, 'padat', TUA, 'w'), (-78.5, -20, 'gas', JG, TUA)), ((-78.5, 'menyublim'),), '1 atm')):
    for a, b, t, c, w in bag: ax.barh(y, b - a, left=a, height=.34, color=c, ec='w', lw=1.5); ax.text((a + b) / 2, y, t, ha='center', va='center', color=w, fontsize=10.5)
    for x, t in tr: ax.text(x, y + .23, f'{t}\n{x} °C'.replace('.', ',').replace('-', '−'), ha='center', va='bottom', fontsize=8.8)
    ax.text(-101.5, y, nm, ha='right', va='center', fontsize=11, fontweight='bold')
ax.set_xlim(-100, -20); ax.set_ylim(-.35, 1.75); ax.set_yticks([]); ax.spines['left'].set_visible(False); ax.set_xlabel('suhu (°C)'); ax.xaxis.set_major_formatter(kom); simpan(f, 'dua-tekanan')

# 2 mu es dan air terhadap T pada 1 atm (S dianggap tetap)
Ses, Sl = 41.3, 41.3 + 22.0
f, ax = plt.subplots(figsize=(6.2, 3.3)); t = np.linspace(-12, 12, 100); es, ai = -Ses * t, -Sl * t
ax.plot(t, es, color=TUA, lw=2.4, label='es'); ax.plot(t, ai, color=MRH, lw=2.4, ls='--', label='air cair')
ax.axvline(0, color=AB, lw=.9, ls=':'); ax.plot(0, 0, 'o', color=TUA, ms=6)
ax.annotate('', (-10, Sl * 10), (-10, Ses * 10), arrowprops=dict(arrowstyle='<->', color=TUA)); ax.text(-8.8, 645, '220 J mol$^{-1}$', fontsize=9)
ax.text(-6.5, -60, 'es stabil', ha='center'); ax.text(6.5, 60, 'air cair stabil', ha='center'); ax.text(.5, -560, 'kedua fase\nsetimbang', fontsize=9)
ax.set_xlabel('suhu (°C)'); ax.set_ylabel('$G_\\mathrm{m}$ terhadap nilai pada 0 °C (J mol$^{-1}$)', fontsize=9.3); ax.legend(frameon=False, loc='upper right'); koma(ax); simpan(f, 'gibbs-es-air')

# 3 pasangan mu-T dan p-T untuk CO2, sumbu suhu sama
Tk, pk, hs, hv = 216.59, 5.18, 26067., 16620.; hf = hs - hv
f, axs = plt.subplots(3, 1, figsize=(6.0, 7.2), sharex=True, gridspec_kw=dict(height_ratios=[1, 1, 1.35], hspace=.12)); T = np.linspace(180, 250, 300)
mus = lambda T: -hf * (1 - T / Tk) / 1e3; mug = lambda T, p: (hv * (1 - T / Tk) + R * T * np.log(p / pk)) / 1e3
P1, P2 = 1.01325, 10.
Tsub = 1 / (1 / Tk - R / hs * np.log(P1 / pk)); Tb = 1 / (1 / Tk - R / hv * np.log(P2 / pk))
for ax, p, nm, xs in ((axs[0], P2, '10 bar', (Tk, Tb)), (axs[1], P1, '1 atm', (Tsub,))):
    s, l, g = mus(T), 0 * T, mug(T, p); ax.plot(T, s, color=TUA, lw=1.8); ax.plot(T, l, color=MRH, lw=1.8, ls='--'); ax.plot(T, g, color=GAS, lw=1.8, ls='-.')
    ax.plot(T, np.minimum(np.minimum(s, l), g), color=EM, lw=7, alpha=.55, zorder=0, solid_capstyle='butt')
    ax.set_ylim(-1.7, 1.7); ax.set_ylabel('μ − μ(cair)\n(kJ mol$^{-1}$)'); ax.text(.72, .88, nm, transform=ax.transAxes, ha='center', fontweight='bold')
    for x in xs: ax.axvline(x, color=AB, lw=.9, ls=':'); ax.plot(x, min(0, mus(x)) if len(xs) == 1 else 0, 'o', color=TUA, ms=5)
axs[0].text(191, -.8, 'padat'); axs[0].text(243, .12, 'cair', color=MRH); axs[0].text(219.5, 1.15, 'gas', color=GAS); axs[1].text(181.5, -1.05, 'padat'); axs[1].text(243, .12, 'cair', color=MRH); axs[1].text(203, -1.0, 'gas', color=GAS)
ax = axs[2]; a = T[T <= Tk]; b = T[T >= Tk]; ax.plot(a, pk * np.exp(-hs / R * (1 / a - 1 / Tk)), color=TUA, lw=2.2); ax.plot(b, pk * np.exp(-hv / R * (1 / b - 1 / Tk)), color=TUA, lw=2.2); ax.plot([Tk, Tk + .4], [pk, 60], color=TUA, lw=2.2)
ax.set_yscale('log'); ax.set_ylim(.3, 60); ax.yaxis.set_major_formatter(FuncFormatter(logf)); ax.set_ylabel('tekanan (bar)'); ax.set_xlabel('suhu (K)')
for p, nm, xs in ((P2, '10 bar', (Tk, Tb)), (P1, '1 atm', (Tsub,))):
    ax.axhline(p, color=MRH, lw=1.1, ls='--'); ax.text(180.6, p * 1.07, nm, fontsize=9, color=MRH)
    for x in xs: ax.plot([x, x], [p, 60], color=AB, lw=.9, ls=':'); ax.plot(x, p, 'o', color=TUA, ms=5)
ax.plot(Tk, pk, 's', color=MRH, ms=5.5, zorder=5); ax.text(219, 3.9, 'titik tripel', fontsize=9, color=MRH); ax.text(196, 20, 'PADAT', fontweight='bold'); ax.text(224, 28, 'CAIR', fontweight='bold'); ax.text(236, 2.4, 'GAS', fontweight='bold'); ax.set_xlim(180, 250); koma(axs[0], axs[1]); f.align_ylabels(axs); simpan(f, 'pasangan')

# 4 selisih mu air dan es terhadap tekanan pada -1 C
f, ax = plt.subplots(figsize=(6.2, 3.1)); p = np.linspace(0, 250, 200); d = 22.0 - 1.634e-6 * (p - 1) * 1e5; px = 1 + 22.0 / .1634
ax.plot(p, d, color=MRH, lw=2.4); ax.axhline(0, color=TUA, lw=.9); ax.fill_between(p, d, 0, where=d > 0, color=JG, alpha=.3, lw=0); ax.fill_between(p, d, 0, where=d < 0, color=EM, alpha=.35, lw=0, hatch='//', ec='w')
ax.plot(px, 0, 'o', color=TUA, ms=6); ax.text(px + 5, 1.6, f'sekitar {px:.0f} bar'); ax.text(12, 5, 'es stabil'); ax.text(196, -5.5, 'air stabil'); ax.text(100, 14, 'kemiringan $V_\\mathrm{m}$(air) − $V_\\mathrm{m}$(es) = −1,63 cm$^3$ mol$^{-1}$', fontsize=9)
ax.set_xlabel('tekanan (bar)'); ax.set_ylabel('μ(air) − μ(es)  (J mol$^{-1}$)'); koma(ax); simpan(f, 'es-air-tekanan')

# 5 plot Clausius-Clapeyron
t = np.array([20, 40, 60, 80, 100.]); P = np.array([2.339, 7.385, 19.95, 47.41, 101.4]); X = 1000 / (t + 273.15); m, b = np.polyfit(X, np.log(P), 1)
f, ax = plt.subplots(figsize=(5.4, 3.5)); x = np.linspace(2.62, 3.48, 20); ax.plot(x, m * x + b, color=MRH, lw=2); ax.plot(X, np.log(P), 'o', color=TUA, ms=6.5, zorder=5)
for a, u, v in zip(t, X, np.log(P)): ax.text(u + .025, v + .1, f'{a:.0f} °C', fontsize=9)
ax.text(2.68, 1.3, f'kemiringan {1000*m:.0f} K'.replace('-', '−'), color=MRH); ax.set_xlabel('1000/$T$ (K$^{-1}$)'); ax.set_ylabel('ln ($p$/kPa)'); koma(ax); simpan(f, 'clausius')

# 6 tekanan uap empat cairan
f, ax = plt.subplots(figsize=(6.2, 3.4)); T = np.linspace(273.15, 390, 200)
for nm, Tb_, H, c, ls in (('dietil eter', 307.8, 26.5, GAS, '-.'), ('aseton', 329.2, 29.1, MRH, ':'), ('etanol', 351.4, 38.6, MRH, '--'), ('air', 373.15, 40.7, TUA, '-')):
    ax.plot(T - 273.15, 101.325 * np.exp(-H * 1e3 / R * (1 / T - 1 / Tb_)), color=c, lw=2, ls=ls, label=nm); ax.plot(Tb_ - 273.15, 101.325, 'o', color=c, ms=5)
ax.axhline(101.325, color=AB, lw=.8); ax.text(1, 105, '1 atm', fontsize=9); ax.set_xlim(0, 115); ax.set_ylim(0, 200); ax.set_xlabel('suhu (°C)'); ax.set_ylabel('tekanan uap (kPa)'); ax.legend(frameon=False, fontsize=9, loc='upper left', bbox_to_anchor=(0, .98)); koma(ax); simpan(f, 'tekanan-uap')

# 7-8 diagram fase
def diagram(nama, garis, titik, teks, lim, atm, lain=()):
    f, ax = plt.subplots(figsize=(6.2, 4.3))
    for T, p in garis: ax.plot(T, p, color=TUA, lw=2.2)
    for x, y in titik: ax.plot(x, y, 'o', color=MRH, ms=6.5, zorder=5)
    for x, y in lain: ax.plot(x, y, 's', color=GAS, ms=6, zorder=5)
    ax.set_yscale('log'); ax.set_xlim(*lim[:2]); ax.set_ylim(*lim[2:]); ax.yaxis.set_major_formatter(FuncFormatter(logf)); ax.xaxis.set_major_formatter(kom); ax.axhline(1.01325, color=AB, lw=1, ls=':'); ax.text(atm, 1.2, '1 atm', fontsize=9, ha='right')
    for x, y, s, k in teks: ax.text(x, y, s, **{**dict(ha='center', va='center'), **k})
    ax.set_xlabel('suhu (K)'); ax.set_ylabel('tekanan (bar)'); simpan(f, nama)
B_, K_ = dict(fontsize=13, fontweight='bold'), dict(fontsize=9, color=MRH, ha='left')
nT = np.array([25, 50, 75, 100, 125, 150, 175, 200, 225, 250, 275, 300, 325, 350]) + 273.15; nP = np.array([3.16993, 12.3519, 38.5954, 101.418, 232.238, 476.165, 892.602, 1554.93, 2549.72, 3976.17, 5946.39, 8587.90, 12051.0, 16529.4]) / 100
fT = np.linspace(Tt, 647.096, 300); fP = np.exp(np.interp(-1 / fT, -1 / np.r_[Tt, nT, 647.096], np.log(np.r_[pt / 1e5, nP, 220.64]))); T = np.linspace(200, Tt, 200); Tm = np.linspace(251.2, Tt, 300)
diagram('fase-air', ((fT, fP), (T, [sublim_pa(x) / 1e5 for x in T]), (Tm, [leleh_pa(x) / 1e5 for x in Tm])), ((Tt, pt / 1e5), (647.096, 220.64)),
        ((237, 40, 'PADAT', dict(fontsize=12, fontweight='bold')), (400, 40, 'CAIR', B_), (500, .002, 'GAS', B_), (692, 700, 'fluida\nsuperkritis', dict(fontsize=9)), (283, .0022, 'titik tripel\n273,16 K; 0,00612 bar', K_), (548, 420, 'titik kritis\n647 K; 221 bar', K_)), (200, 720, 1e-5, 2000), 715)
cT = np.array([216.592, 218, 223, 228, 233, 238, 243, 248, 253, 258, 263, 268, 273, 278, 283, 288, 293, 298, 303, 304.13]); cP = np.array([5.1795, 5.5042, 6.78193, 8.27025, 9.98959, 11.9609, 14.2058, 16.7464, 19.6053, 22.8063, 26.3738, 30.3336, 34.7132, 39.5425, 44.8546, 50.688, 57.0891, 64.1208, 71.8901, 73.77])
T = np.linspace(170, 216.59, 100); q = np.geomspace(5.18, 1000, 60)
diagram('fase-co2', ((cT, cP), (T, 5.18 * np.exp(-26067 / R * (1 / T - 1 / 216.59))), (216.59 + (q - 5.18) / 50, q)), ((216.59, 5.18), (304.13, 73.8)),
        ((197, 60, 'PADAT', B_), (258, 150, 'CAIR', B_), (285, 3, 'GAS', B_), (318, 400, 'fluida\nsuperkritis', dict(fontsize=9)), (220, 3.3, 'titik tripel\n216,6 K; 5,18 bar', K_), (281, 128, 'titik kritis\n304 K; 73,8 bar', K_), (197, .62, '194,7 K\nmenyublim', dict(fontsize=9, ha='left')), (297, 33, '298 K\n64 bar', dict(fontsize=9, ha='left'))), (170, 330, .1, 1000), 329, ((194.65, 1.01325), (298.15, 64.34)))

# 9 rapatan jenuh air
tt = np.array([25, 50, 75, 100, 125, 150, 175, 200, 225, 250, 275, 300, 325, 350, 360, 363, 366, 369, 372, 373.946]); rl = np.array([997.003, 987.996, 974.815, 958.349, 939.024, 917.008, 892.283, 864.658, 833.747, 798.894, 759.005, 712.136, 654.328, 574.707, 527.592, 509.449, 488.271, 462.183, 422.26, 322]); rv = np.array([.0230748, .0831468, .242193, .59817, 1.29866, 2.54808, 4.61721, 7.86099, 12.7545, 19.9668, 30.5196, 46.1678, 70.5062, 113.606, 143.898, 156.433, 171.949, 192.771, 226.839, 322])
f, ax = plt.subplots(figsize=(6.2, 3.4)); ax.plot(tt, rl, 'o-', color=TUA, lw=2, ms=4, label='cairan jenuh'); ax.plot(tt, rv, 's--', color=MRH, lw=2, ms=4, label='uap jenuh'); ax.plot(373.946, 322, '*', color=GAS, ms=14, zorder=5)
ax.annotate('titik kritis\n374 °C; 322 kg m$^{-3}$', xy=(371, 325), xytext=(215, 370), arrowprops=dict(arrowstyle='->', color=TUA), fontsize=9.5); ax.set_xlabel('suhu (°C)'); ax.set_ylabel('massa jenis (kg m$^{-3}$)'); ax.set_xlim(0, 400); ax.set_ylim(0, 1050); ax.legend(frameon=False, loc='center left'); koma(ax); simpan(f, 'massa-jenis-kritis')

# 10 penggolongan transisi
f, axs = plt.subplots(3, 3, figsize=(7.4, 5.8)); T = np.linspace(.5, 2, 1200); a, b = T < 1, T >= 1; dT = T[1] - T[0]
axs[0, 0].plot(T, np.where(a, -.6 * T, -.6 - 1.2 * (T - 1)), color=TUA, lw=2)
for q in (a, b): axs[0, 1].plot(T[q], np.where(a, .6, 1.2)[q], color=MRH, lw=2); axs[0, 2].plot(T[q], np.where(a, .4, .55)[q], color=GAS, lw=2)
axs[0, 1].plot([1, 1], [.6, 1.2], color=MRH, lw=1, ls=':'); axs[0, 1].set_ylim(0, 1.7); axs[0, 1].text(1.06, .82, 'melompat', fontsize=8.5)
axs[0, 2].annotate('', (1, 1.75), (1, .4), arrowprops=dict(arrowstyle='->', color=GAS, lw=1.8)); axs[0, 2].text(1.07, 1.45, 'kalor laten', fontsize=8.5); axs[0, 2].set_ylim(0, 1.9)
c2 = np.where(a, .3 + .6 * T**2, .28); cl = np.where(a, .3 - .17 * np.log(np.abs(1 - T) + .004), .12 - .1 * np.log(np.abs(T - 1) + .004))
for i, c in ((1, c2), (2, cl)):
    S = np.cumsum(c / T) * dT; axs[i, 0].plot(T, -np.cumsum(S) * dT, color=TUA, lw=2); axs[i, 1].plot(T, S - S[0], color=MRH, lw=2)
    for q in (a, b): axs[i, 2].plot(T[q], c[q], color=GAS, lw=2)
axs[1, 2].text(1.07, .7, 'melompat', fontsize=8.5); axs[2, 2].text(1.16, 1.0, 'memuncak', fontsize=8.5); axs[1, 2].set_ylim(0, 1.2); axs[2, 2].set_ylim(0, 1.4)
for i, s in enumerate(('$G_\\mathrm{m}$', '$S_\\mathrm{m}$', '$C_{p,\\mathrm{m}}$')): axs[0, i].set_title(s, fontsize=11)
for i, s in enumerate(('orde pertama', 'orde kedua', 'λ')): axs[i, 0].set_ylabel(s, fontsize=10.5)
for ax in axs.flat: ax.set_xticks([1]); ax.set_xticklabels(['$T_\\mathrm{trs}$']); ax.set_yticks([]); ax.axvline(1, color=AB, lw=.8, ls=':', zorder=0)
f.tight_layout(); simpan(f, 'orde-transisi'); print(round(Tsub, 2), round(Tb, 2))

# 11 parameter keteraturan: s = tanh(s Tc/T), model medan rata-rata
x = np.linspace(.05, 1, 800)[:-1]; s = np.ones_like(x)
for _ in range(20000): s = np.tanh(s / x)
f, ax = plt.subplots(figsize=(5.6, 3.2)); ax.plot(np.r_[0, x, 1, 1.3], np.r_[1, s, 0, 0], color=TUA, lw=2.4, label='sinambung (model rata-rata)')
ax.plot([0, 1, 1, 1.3], [1, .93, 0, 0], color=MRH, lw=1.8, ls='--', label='orde pertama (sketsa)', zorder=0)
ax.set_xlabel('suhu dibagi suhu transisi'); ax.set_ylabel('parameter keteraturan $s$'); ax.set_ylim(-.03, 1.25); ax.set_xlim(0, 1.3); ax.legend(frameon=False, fontsize=9, loc='upper right'); koma(ax); simpan(f, 'keteraturan')
