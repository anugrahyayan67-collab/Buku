"""Gambar Bab 11. python3 alat/gambar/bab11.py  (angka dari alat/hitung_bab11.py; CoolProp untuk kurva acuan fugasitas)"""
import os, sys
import numpy as np, matplotlib
matplotlib.use('Agg'); import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter
from matplotlib.patches import Rectangle, Polygon
A = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(A, '..'))
from hitung_bab11 import *; A = os.path.dirname(os.path.abspath(__file__))
D = os.path.normpath(os.path.join(A, '..', '..', 'bab11', 'fig')); os.makedirs(D, exist_ok=True)
TUA, MRH, JG, EM, AB = '#3d1418', '#b4442b', '#f4a261', '#e9b949', '#8a7a76'
plt.rcParams.update({'font.family': 'Liberation Sans', 'font.size': 10, 'axes.spines.top': False, 'axes.spines.right': False, 'axes.edgecolor': TUA, 'text.color': TUA, 'axes.labelcolor': TUA, 'xtick.color': TUA, 'ytick.color': TUA, 'mathtext.fontset': 'custom', 'mathtext.rm': 'Liberation Sans', 'mathtext.it': 'Liberation Sans:italic'})
kom = FuncFormatter(lambda x, p: f'{x:g}'.replace('.', ',').replace('-', '−'))
def koma(*axs):
    for a in axs: a.xaxis.set_major_formatter(kom); a.yaxis.set_major_formatter(kom)
def simpan(f, n): f.savefig(f'{D}/{n}.png', dpi=220, bbox_inches='tight'); plt.close(f)
pnh = lambda **k: dict(arrowstyle='->', color=TUA, lw=1, **k)

# dua bejana: 1 mol air ke dua campuran
f, axs = plt.subplots(1, 2, figsize=(6.8, 3.0))
for ax, x, dv, nm in zip(axs, (.05, .90), (18.1, 14.8), ('Bejana 1', 'Bejana 2')):
    ax.set(xlim=(0, 10), ylim=(0, 9.4)); ax.axis('off')
    k = 1.9 * dv / 18.1
    ax.add_patch(Rectangle((1, .5), 5, 4.2, fc=JG, alpha=.35, ec='none')); ax.add_patch(Rectangle((3, 4.7), 1, 1.0, fc=JG, alpha=.35, ec='none')); ax.add_patch(Rectangle((3, 5.7), 1, k, fc=MRH, ec='none', hatch='//', alpha=.75))
    ax.plot([3, 3, 1, 1, 6, 6, 4, 4], [8.6, 4.7, 4.7, .5, .5, 4.7, 4.7, 8.6], color=TUA, lw=2)
    ax.plot([2.6, 4.4], [5.7, 5.7], color=TUA, lw=1, ls='--'); ax.text(3.5, 2.5, f'10,0 L\n{100 * (1 - x):.0f}% molekul air\n{100 * x:.0f}% molekul etanol', ha='center', va='center', fontsize=9.3)
    ax.annotate('', (4.75, 5.7 + k), (4.75, 5.7), arrowprops=dict(arrowstyle='<->', color=TUA)); ax.text(5.05, 5.7 + k / 2, f'+{dv:.1f} mL'.replace('.', ','), va='center', fontweight='bold')
    ax.text(3.5, 9.0, nm, ha='center', fontweight='bold')
simpan(f, 'dua-bejana')

# volume terhadap mol etanol pada 10 mol air
f, (a, b) = plt.subplots(1, 2, figsize=(7.4, 3.2), gridspec_kw=dict(width_ratios=[1.25, 1], wspace=.34)); n = np.linspace(.05, 7, 200); V0 = Vtot(2, 10); s = vE(1 / 6)
a.plot(n, [Vtot(k, 10) for k in n], color=TUA, lw=2.4); a.plot([0, 6], [V0 - 2 * s, V0 + 4 * s], color=MRH, lw=1.6, ls='--'); a.plot(2, V0, 'o', color=MRH, ms=7)
a.plot([2, 5, 5], [V0, V0, V0 + 3 * s], color=AB, lw=1, ls=':'); a.text(3.5, V0 - 26, '3 mol', ha='center', fontsize=9); a.text(5.15, V0 + 65, '165,8 cm³', fontsize=9)
a.annotate('garis singgung', (1.0, V0 - s), (.25, 345), fontsize=9, color=MRH, arrowprops=pnh()); a.set(xlabel='$n$(etanol) dengan 10,0 mol air (mol)', ylabel='volume campuran (cm³)', xlim=(0, 7), ylim=(160, 600))
d = np.array([4, 2, 1, .5, .1, .01]); b.plot(d, [(Vtot(2 + k, 10) - V0) / k for k in d], 'o', color=TUA, ms=6); dd = np.linspace(.001, 4, 100); b.plot(dd, [(Vtot(2 + k, 10) - V0) / k for k in dd], color=TUA, lw=1, ls=':'); b.axhline(s, color=MRH, lw=1.2, ls='--'); b.text(4.05, s + .04, '55,26', color=MRH, ha='right', fontsize=9.5)
b.set(xlabel='etanol yang ditambahkan, Δ$n$ (mol)', ylabel='Δ$V$/Δ$n$ (cm³ mol$^{-1}$)', xlim=(0, 4.2), ylim=(55.1, 56.9)); koma(a, b); simpan(f, 'tambahan')

# metode titik potong
x = np.linspace(.0, 1, 400); xx = np.clip(x, .004, .985); y = np.where((x <= .004), x / .004 * vx(.004), np.where(x >= .985, (1 - x) / .015 * vx(.985), vx(xx)))
f, ax = plt.subplots(figsize=(6.2, 3.6)); ax.axhline(0, color=AB, lw=.8); ax.plot(X, VX, 'o', color=EM, ms=3.2, mec=TUA, mew=.3, label='dari tabel massa jenis'); ax.plot(x, y, color=TUA, lw=1.8, label='kurva yang dihaluskan')
L, Rr = vW(.3) - VW0, vE(.3) - VE0; ax.plot([0, 1], [L, Rr], color=MRH, lw=1.6, ls='--', label='garis singgung di $x$ = 0,30'); ax.plot(.3, vx(.3), 'o', color=MRH, ms=7, zorder=5); ax.plot([0, 1], [L, Rr], 's', color=MRH, ms=7, clip_on=False, zorder=5)
ax.text(.03, L - .22, '−0,76', color=MRH, fontweight='bold'); ax.text(.965, Rr - .13, '−1,68', color=MRH, fontweight='bold', ha='right'); ax.text(.03, -1.06, 'selisih\nuntuk air', fontsize=8.8, va='top'); ax.text(.86, -1.62, 'selisih\nuntuk etanol', fontsize=8.8, ha='right', va='top')
ax.set(xlabel='fraksi mol etanol, $x$', ylabel='$\\Delta_\\mathrm{mix}V_\\mathrm{m}$ (cm³ mol$^{-1}$)', xlim=(0, 1), ylim=(-1.95, .1)); ax.legend(frameon=False, fontsize=8.6, loc='upper center', bbox_to_anchor=(.62, .98)); koma(ax); simpan(f, 'titik-potong')

# volume molar parsial
x = np.linspace(.012, .985, 400); f, (a, b) = plt.subplots(2, 1, figsize=(6.0, 4.6), sharex=True, gridspec_kw=dict(hspace=.12))
a.plot(x, vE(x), color=MRH, lw=2.4); a.axhline(VE0, color=AB, lw=1, ls=':'); a.text(.3, VE0 + .12, 'etanol murni 58,68', fontsize=8.8); b.plot(x, vW(x), color=TUA, lw=2.4, ls='--'); b.axhline(VW0, color=AB, lw=1, ls=':'); b.text(.98, VW0 + .08, 'air murni 18,07', fontsize=8.8, ha='right')
for q in (a, b): q.axvline(.062, color=JG, lw=1.4)
a.text(.12, 52.95, 'terendah', fontsize=9); b.text(.075, 18.35, 'tertinggi', fontsize=9); a.set(ylabel='$V$(etanol)\n(cm³ mol$^{-1}$)', ylim=(52.6, 59.4)); b.set(ylabel='$V$(air)\n(cm³ mol$^{-1}$)', xlabel='fraksi mol etanol', ylim=(13.6, 18.8), xlim=(0, 1)); koma(a, b); simpan(f, 'parsial')

# G total terhadap n_B pada 3 mol A
g = lambda na, nb: RT / 1000 * (na * np.log(na / (na + nb)) + nb * np.log(nb / (na + nb))); f, ax = plt.subplots(figsize=(6.2, 3.5)); n = np.linspace(.002, 3, 300); mB = RT / 1000 * np.log(.25)
ax.plot(n, g(3, n), color=TUA, lw=2.4); ax.plot([0, 2.1], [g(3, 1) - mB, g(3, 1) + 1.1 * mB], color=MRH, lw=1.6, ls='--'); ax.plot(1, g(3, 1), 'o', color=MRH, ms=7)
ax.annotate('kemiringan garis singgung\n−3,44 kJ per mol B', (1.75, g(3, 1) + .75 * mB), (.15, -9.3), fontsize=9.3, color=MRH, arrowprops=pnh()); ax.annotate('$G$ = −5,58 kJ untuk 4 mol,\nrata-rata −1,39 kJ mol$^{-1}$', (1.03, g(3, 1)), (1.45, -3.1), fontsize=9.3, arrowprops=pnh())
ax.set(xlabel='$n_\\mathrm{B}$ dengan 3 mol A (mol)', ylabel='$G$ terhadap A dan B murni (kJ)', xlim=(0, 3), ylim=(-11, 0)); koma(ax); simpan(f, 'gibbs-total')

# tiga lintasan membangun campuran
f, ax = plt.subplots(figsize=(5.4, 3.7)); ax.plot([0, 6], [0, 3], color=MRH, lw=2.4); ax.plot([0, 6, 6], [0, 0, 3], color=TUA, lw=2, ls='--'); ax.plot([0, 6], [0, 3], ls='none')
for t in (1 / 6, 1 / 3, .5, 2 / 3, 5 / 6): ax.plot(6 * t, 3 * t, 'o', color=MRH, ms=5)
ax.plot(6, 3, 's', color=TUA, ms=8); ax.text(6.15, 3, 'campuran\nakhir', va='center'); ax.text(2.7, 1.72, 'komposisi tetap,\nukuran bertambah', color=MRH, ha='right', fontsize=9.5); ax.text(3, .15, 'A dahulu', ha='center', fontsize=9.5); ax.text(5.85, 1.4, 'lalu B,\nkomposisi\nterus berubah', ha='right', va='center', fontsize=9.5)
ax.set(xlabel='$n_\\mathrm{A}$ (mol)', ylabel='$n_\\mathrm{B}$ (mol)', xlim=(0, 7.4), ylim=(0, 3.5)); koma(ax); simpan(f, 'lintasan')

# membran selektif
f, ax = plt.subplots(figsize=(6.4, 2.7)); ax.set(xlim=(0, 12), ylim=(0, 5.4)); ax.axis('off'); rng = np.random.default_rng(4)
ax.add_patch(Rectangle((.5, .7), 11, 3.7, fc='none', ec=TUA, lw=2)); ax.plot([6, 6], [.7, 4.4], color=TUA, lw=3, ls=(0, (1.5, 1)))
pl = [(1.0 + 1.2 * i + .25 * rng.random(), 1.15 + .95 * j + .25 * rng.random()) for i in range(4) for j in range(4)]; rng.shuffle(pl); pr = [(6.7 + 1.2 * i + .3 * rng.random(), 1.4 + 1.5 * j + .4 * rng.random()) for i in range(4) for j in range(2)]
ax.plot(*zip(*pl[:8]), 'o', color=MRH, ms=11); ax.plot(*zip(*pl[8:]), '^', color=EM, mec=TUA, ms=11); ax.plot(*zip(*pr), 'o', color=MRH, ms=11)
ax.annotate('', (7.0, 2.5), (5.0, 2.5), arrowprops=dict(arrowstyle='<->', color=TUA, lw=1.6)); ax.text(3.2, 4.75, 'campuran J + K, tekanan $p$', ha='center'); ax.text(9, 4.75, 'J murni, tekanan $p_\\mathrm{J}$', ha='center'); ax.text(6, .15, 'membran hanya dapat dilewati J (lingkaran)', ha='center', fontsize=9.5); simpan(f, 'membran')

# mu terhadap ln x
f, ax = plt.subplots(figsize=(6.0, 3.2)); x = np.linspace(.001, 1, 500)
for T, c, l in ((298.15, TUA, '-'), (400, MRH, '--')): ax.plot(x, R * T * np.log(x) / 1000, color=c, lw=2.2, ls=l, label=f'{T:g} K'.replace('.', ','))
ax.axhline(0, color=AB, lw=.8); ax.plot(.01, RT * np.log(.01) / 1000, 'o', color=TUA); ax.annotate('$x$ = 0,01: −11,4', (.012, -11.4), (.14, -10.8), fontsize=9.3, arrowprops=pnh()); ax.set(xlabel='fraksi mol $x_\\mathrm{J}$', ylabel='$\\mu_\\mathrm{J}-\\mu_\\mathrm{J}^*$ (kJ mol$^{-1}$)', xlim=(0, 1), ylim=(-13, .8)); ax.legend(frameon=False, loc='lower right'); koma(ax); simpan(f, 'mu-komposisi')

# koefisien fugasitas: acuan dan van der Waals
import CoolProp.CoolProp as C
def ln_phi(fl, ps, T=T0):
    s = C.AbstractState('HEOS', fl); q = np.linspace(.01, ps[-1], 3000); z = []
    for k in q: s.update(C.PT_INPUTS, k * 1e5, T); z.append((s.compressibility_factor() - 1) / k)
    z = np.array(z); I = np.concatenate([[0], np.cumsum((z[1:] + z[:-1]) / 2 * np.diff(q))]) + z[0] * q[0]; return np.interp(ps, q, I)
vdw = {'H2': (.2476, .02661), 'N2': (1.370, .0387), 'CH4': (2.283, .04278), 'CO2': (3.640, .04267)}
def phiv(g, p, T=T0):
    a, b = vdw[g]; r = .08314; Ap, Bp = a * p / (r * T) ** 2, b * p / (r * T); Z = max(t.real for t in np.roots([1, -(1 + Bp), Ap, -Ap * Bp]) if abs(t.imag) < 1e-9); return np.exp(Z - 1 - np.log(Z - Bp) - Ap / Z)
p = np.linspace(1, 600, 200); f, ax = plt.subplots(figsize=(6.4, 3.8)); ax.axhline(1, color=AB, lw=.9, ls=':')
for g, t, c in (('H2', 'H$_2$', JG), ('N2', 'N$_2$', TUA), ('CH4', 'CH$_4$', MRH)):
    y = np.exp(ln_phi({'H2': 'Hydrogen', 'N2': 'Nitrogen', 'CH4': 'Methane'}[g], p)); ax.plot(p, y, color=c, lw=2.5); ax.plot(p, [phiv(g, k) for k in p], color=c, lw=1.3, ls='--'); ax.text(608, y[-1], t, va='center', fontsize=11)
ax.plot([], [], color=TUA, lw=2.5, label='persamaan acuan'); ax.plot([], [], color=TUA, lw=1.3, ls='--', label='van der Waals'); ax.legend(frameon=False, loc='upper left'); ax.set(xlabel='$p$ (bar)', ylabel='koefisien fugasitas φ', xlim=(0, 660), ylim=(.62, 1.7)); koma(ax); simpan(f, 'phi')

# mu CO2 nyata dan ideal
p = np.linspace(.5, 60, 300); lp = ln_phi('CO2', p, 300); f, ax = plt.subplots(figsize=(6.0, 3.4)); r3 = R * 300 / 1000
ax.plot(p, r3 * np.log(p), color=AB, lw=2, ls='--', label='gas ideal'); ax.plot(p, r3 * (np.log(p) + lp), color=MRH, lw=2.4, label='CO$_2$, persamaan acuan'); l45 = np.interp(45, p, lp); f45 = 45 * np.exp(l45); m45 = r3 * np.log(f45)
ax.plot([45, f45], [m45, m45], color=TUA, lw=1.2, ls=':'); ax.plot(45, m45, 'o', color=MRH, ms=6); ax.plot(f45, m45, 's', color=AB, ms=6); ax.plot([f45, f45], [0, m45], color=TUA, lw=.8, ls=':'); ax.plot([45, 45], [0, m45], color=TUA, lw=.8, ls=':'); ax.text(45.6, .4, '$p$ = 45', fontsize=9.3); ax.text(f45 - .6, .4, f'$f$ = {f45:.1f}'.replace('.', ','), fontsize=9.3, ha='right')
ax.set(xlabel='$p$ (bar)', ylabel='$\\mu-\\mu^\\circ$ (kJ mol$^{-1}$)', xlim=(0, 60), ylim=(-1.5, 13)); ax.legend(frameon=False, loc='upper left', ncol=2); koma(ax); simpan(f, 'mu-fugasitas'); print('CO2 45 bar', f45, l45, r3 * l45)

# entalpi pencampuran, model
f, ax = plt.subplots(figsize=(6.0, 3.4)); w = -6.; x = np.linspace(0, 1, 200); x0 = .25; ax.axhline(0, color=AB, lw=.8); ax.plot(x, w * x * (1 - x), color=TUA, lw=2.4); L, Rr = w * x0 ** 2, w * (1 - x0) ** 2; ax.plot([0, 1], [L, Rr], color=MRH, lw=1.6, ls='--'); ax.plot(x0, w * x0 * (1 - x0), 'o', color=MRH, ms=7); ax.plot([0, 1], [L, Rr], 's', color=MRH, ms=7, clip_on=False)
ax.text(.03, -.8, '$H_\\mathrm{A}-H_\\mathrm{A}^*$\n= −0,375', color=MRH, fontsize=9.3, va='top'); ax.text(.95, -3.55, '$H_\\mathrm{B}-H_\\mathrm{B}^*$ = −3,375', color=MRH, fontsize=9.3, ha='right', va='center'); ax.set(xlabel='$x_\\mathrm{B}$', ylabel='$\\Delta_\\mathrm{mix}H_\\mathrm{m}$ (kJ mol$^{-1}$)', xlim=(0, 1), ylim=(-3.7, .2)); koma(ax); simpan(f, 'entalpi-model')

# asam sulfat
r = np.array([0, .5, 1, 1.5, 2, 3, 4, 5, 10]); H = -np.array([0, -15.73, -28.07, -36.90, -41.92, -48.99, -54.06, -58.03, -67.03]); f, ax = plt.subplots(figsize=(6.0, 3.4)); ax.plot(r, H, 'o-', color=TUA, lw=1.6, ms=6)
ax.annotate('setengah mol air pertama:\n31,5 kJ per mol air', (.25, 7.9), (1.6, 11), fontsize=9.3, color=MRH, arrowprops=pnh()); ax.annotate('dari 5 ke 10 mol air:\n1,8 kJ per mol air', (7.5, 62.5), (6.2, 38), fontsize=9.3, color=MRH, arrowprops=pnh()); ax.set(xlabel='air yang ditambahkan ke 1 mol H$_2$SO$_4$ (mol)', ylabel='kalor yang dilepaskan (kJ)', xlim=(0, 10.4), ylim=(0, 75)); koma(ax); simpan(f, 'asam-sulfat')

# ultrasentrifus
f, ax = plt.subplots(figsize=(6.0, 3.3)); rr = np.linspace(.068, .072, 100); om = 2 * np.pi * 8000 / 60
for nm, M, v, c, l in (('imunoglobulin G, 150 kg mol$^{-1}$', 150, .739, MRH, '-'), ('albumin serum, 66,4 kg mol$^{-1}$', 66.4, .733, TUA, '--'), ('mioglobin, 17,8 kg mol$^{-1}$', 17.8, .741, JG, '-.')): ax.semilogy(rr * 100, np.exp(M * (1 - v * .998) * om ** 2 * (rr ** 2 - .068 ** 2) / 2 / R / 293.15), color=c, lw=2.3, ls=l, label=nm)
ax.set(xlabel='jarak dari sumbu putar, $r$ (cm)', ylabel='$c(r)/c$(6,8 cm), skala log', xlim=(6.8, 7.2)); ax.legend(frameon=False, fontsize=9); ax.xaxis.set_major_formatter(kom); ax.yaxis.set_major_formatter(FuncFormatter(lambda v, p: f'{v:g}')); simpan(f, 'sentrifus')
