#!/usr/bin/env python3
# Gambar Bab 1 Kimia Analitik 1: proses analisis, skala, ciri kinerja, neraca dan alat gelas. -> bab01/fig/*.png
import os, numpy as np, matplotlib
matplotlib.use('Agg'); import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Rectangle, Circle, Polygon, FancyArrowPatch
from matplotlib.ticker import FuncFormatter
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'bab01', 'fig'); os.makedirs(D, exist_ok=True)
plt.rcParams.update({'font.family': 'Liberation Sans', 'font.size': 10, 'axes.edgecolor': '#0e2748', 'axes.labelcolor': '#0e2748',
                     'xtick.color': '#0e2748', 'ytick.color': '#0e2748', 'axes.spines.top': False, 'axes.spines.right': False,
                     'mathtext.fontset': 'custom', 'mathtext.rm': 'Liberation Sans', 'mathtext.it': 'Liberation Sans:italic', 'mathtext.default': 'regular'})
TUA, BIRU, MUDA, JG, JGT, HIJ = '#0e2748', '#1b75bc', '#7fc0f0', '#f0a060', '#b5541c', '#1a8a6a'
koma = FuncFormatter(lambda v, p: (f'{v:g}').replace('.', ','))
def simpan(f, nama): f.savefig(f'{D}/{nama}.png', dpi=220, bbox_inches='tight'); plt.close(f); print('ok', nama)
def kotak(ax, x, y, w, h, teks, fc='#eaf4fb', ec=BIRU, fs=9, tc=TUA, bold=False):
    ax.add_patch(FancyBboxPatch((x - w/2, y - h/2), w, h, boxstyle='round,pad=0.02,rounding_size=0.12', fc=fc, ec=ec, lw=1.3))
    ax.text(x, y, teks, ha='center', va='center', fontsize=fs, color=tc, fontweight='bold' if bold else 'normal')
def panah(ax, a, b, c=TUA, rad=0, ls='-'):
    ax.add_patch(FancyArrowPatch(a, b, arrowstyle='-|>', mutation_scale=12, color=c, lw=1.2, connectionstyle=f'arc3,rad={rad}', ls=ls))

# 1. Proses analisis: sembilan tahap dalam dua baris
tahap = ['1 Merumuskan\nmasalah', '2 Memilih\nmetode', '3 Mengambil\nsampel', '4 Menyiapkan\nsampel', '5 Menghilangkan\ngangguan',
         '6 Kalibrasi dan\npengukuran', '7 Menghitung\nhasil', '8 Menilai\nhasil', '9 Melaporkan\ndan memutuskan']
rawan = {2, 3, 4}
f, ax = plt.subplots(figsize=(8.6, 3.6)); ax.set_xlim(0, 10); ax.set_ylim(0, 4.2); ax.axis('off')
pos = [(1.0 + 2.0*i, 3.1) for i in range(5)] + [(9.0 - 2.0*i, 1.2) for i in range(4)]
for i, (t, (x, y)) in enumerate(zip(tahap, pos)):
    kotak(ax, x, y, 1.7, 0.95, t, fc='#fde9d9' if i in rawan else '#eaf4fb', ec=JGT if i in rawan else BIRU)
for i in range(8):
    (x1, y1), (x2, y2) = pos[i], pos[i+1]
    if i == 4: panah(ax, (x1, y1 - 0.5), (x2, y2 + 0.5))
    elif y1 > 2: panah(ax, (x1 + 0.86, y1), (x2 - 0.86, y2))
    else: panah(ax, (x1 - 0.86, y1), (x2 + 0.86, y2))
x9, y9 = pos[8]
ax.add_patch(FancyArrowPatch((x9 - 0.88, y9), (pos[0][0], pos[0][1] - 0.5), arrowstyle='-|>', mutation_scale=12,
             color=JGT, lw=1.2, ls='--', connectionstyle='arc3,rad=-0.35'))
ax.text(0.05, 0.95, 'tidak menjawab\nmasalah atau gagal\nuji mutu: kembali', fontsize=8, color=JGT, ha='left', va='center')
ax.text(5.0, 0.15, 'kotak jingga: tahap yang paling sering menjadi sumber galat terbesar', ha='center', fontsize=8.5, color=JGT)
simpan(f, 'proses')

# 2. Dua skala: massa sampel dan kadar analit (logaritmik)
f, (a1, a2) = plt.subplots(2, 1, figsize=(7.6, 3.3))
def skala(ax, batas, nama, warna, xlab, ticks, labels):
    ax.set_xscale('log'); ax.set_xlim(batas[0], batas[-1]); ax.set_ylim(0, 1); ax.set_yticks([])
    for s in ('left', 'top', 'right'): ax.spines[s].set_visible(False)
    for (a, b), n, w in zip(zip(batas[:-1], batas[1:]), nama, warna):
        ax.add_patch(Rectangle((a, 0.15), b - a, 0.7, fc=w, ec='white', lw=2))
        ax.text(np.sqrt(a*b), 0.5, n, ha='center', va='center', fontsize=9.5, color='white' if w in (TUA, BIRU, HIJ) else TUA, fontweight='bold')
    ax.set_xticks(ticks); ax.set_xticklabels(labels); ax.minorticks_off(); ax.set_xlabel(xlab, fontsize=9)
skala(a1, [1e-6, 1e-4, 1e-2, 1e-1, 1e1], ['ultramikro', 'mikro', 'semimikro', 'makro'], [MUDA, BIRU, HIJ, TUA],
      'massa sampel (g)', [1e-6, 1e-5, 1e-4, 1e-3, 1e-2, 1e-1, 1, 1e1], [r'$10^{-6}$', r'$10^{-5}$', r'$10^{-4}$', r'$10^{-3}$', '0,01', '0,1', '1', '10'])
skala(a2, [1e-11, 1e-9, 1e-4, 1e-2, 1], ['ultrarenik', 'renik', 'minor', 'utama'], [MUDA, BIRU, HIJ, TUA],
      'fraksi massa analit', [1e-11, 1e-9, 1e-6, 1e-4, 1e-2, 1], [r'$10^{-11}$', '1 ppb\n'+r'($10^{-9}$)', '1 ppm\n'+r'($10^{-6}$)', '100 ppm\n(0,01 %)', '1 %', '100 %'])
f.tight_layout(h_pad=1.6); simpan(f, 'skala')

# 3. Akurasi dan presisi: empat papan sasaran
P = {0: [(0.05, 0.08), (-0.08, 0.02), (0.02, -0.07), (0.1, -0.02), (-0.04, -0.1), (-0.06, 0.1)],
     1: [(0.5, 0.42), (0.62, 0.36), (0.55, 0.52), (0.66, 0.47), (0.48, 0.33), (0.58, 0.44)],
     2: [(-0.62, 0.35), (0.55, 0.5), (0.2, -0.68), (-0.4, -0.5), (0.7, -0.15), (-0.3, 0.55)],
     3: [(0.15, -0.3), (0.85, -0.1), (0.4, -0.85), (0.9, -0.6), (0.2, -0.65), (0.75, 0.15)]}
kasus = ['akurat dan presisi', 'presisi, tidak akurat', 'tidak presisi,\nrata-rata akurat', 'tidak akurat,\ntidak presisi']
f, axs = plt.subplots(1, 4, figsize=(8.6, 2.6))
for i, (ax, judul) in enumerate(zip(axs, kasus)):
    for r, c in zip([1.2, 0.9, 0.6, 0.3], ['#eaf4fb', MUDA, '#eaf4fb', MUDA]):
        ax.add_patch(Circle((0, 0), r, fc=c, ec=BIRU, lw=0.8))
    ax.plot(0, 0, '+', color=TUA, ms=9, mew=1.5)
    p = np.array(P[i]); ax.plot(p[:, 0], p[:, 1], 'o', ms=5.5, color=JGT, mec='white', mew=0.6)
    ax.set_xlim(-1.3, 1.3); ax.set_ylim(-1.3, 1.3); ax.set_aspect('equal'); ax.axis('off')
    ax.set_title(judul, fontsize=8.8, color=TUA)
simpan(f, 'akurasi')

# 4. Kalibrasi: sinyal blangko, batas deteksi, batas kuantitasi, rentang linear (contoh 1.5: s_bl 0,0012, m 0,155)
m, sbl, Sbl = 0.155, 0.0012, 0.010
c = np.linspace(0, 1.0, 400); u = np.clip(c - 0.62, 0, None); S = Sbl + m*(c - u**2/(2*0.8))
f, (a1, a2) = plt.subplots(1, 2, figsize=(8.4, 3.2), gridspec_kw={'width_ratios': [1.25, 1]})
a1.plot(c, S, color=BIRU, lw=2); a1.plot(c, Sbl + m*c, color=BIRU, lw=1, ls=':')
a1.axvspan(10*sbl/m, 0.62, color=MUDA, alpha=.35); a1.text(0.34, 0.03, 'rentang linear', ha='center', fontsize=9, color=TUA)
a1.annotate('mulai melengkung', xy=(0.85, Sbl + m*(0.85 - 0.23**2/1.6)), xytext=(0.55, 0.15), fontsize=8.5, color=TUA,
            arrowprops=dict(arrowstyle='->', color=TUA))
a1.text(0.06, 0.12, 'kemiringan m\n= kepekaan', fontsize=8.5, color=BIRU)
a1.set_xlabel('konsentrasi (ppm)'); a1.set_ylabel('sinyal S'); a1.set_xlim(0, 1); a1.set_ylim(0, 0.17)
a1.xaxis.set_major_formatter(koma); a1.yaxis.set_major_formatter(koma)
# perbesaran dekat nol
cz = np.linspace(0, 0.1, 200); a2.plot(cz, Sbl + m*cz, color=BIRU, lw=2)
for k, lab, col in [(0, 'S$_{bl}$', TUA), (3, 'S$_{bl}$ + 3s$_{bl}$', JGT), (10, 'S$_{bl}$ + 10s$_{bl}$', HIJ)]:
    a2.axhline(Sbl + k*sbl, color=col, lw=1, ls='--')
    a2.text(0.101, Sbl + k*sbl, ' ' + lab, va='center', fontsize=8, color=col)
    if k: a2.plot([k*sbl/m]*2, [0, Sbl + k*sbl], color=col, lw=1, ls=':')
a2.axhspan(Sbl - 3*sbl, Sbl + 3*sbl, color='#fde9d9', alpha=.6)
a2.set_xticks([0, 3*sbl/m, 10*sbl/m, 0.1]); a2.set_xticklabels(['0', 'BD\n0,023', 'BK\n0,077', '0,1'])
a2.set_xlim(0, 0.1); a2.set_ylim(0, 0.03); a2.yaxis.set_major_formatter(koma); a2.set_xlabel('konsentrasi (ppm)')
a2.set_title('perbesaran dekat nol', fontsize=9, color=TUA)
f.tight_layout(w_pad=2.5); simpan(f, 'kalibrasi')

# 5. Koreksi daya apung (%) terhadap kerapatan benda
d = np.linspace(0.6, 12, 500); k = 0.0012*(1/d - 1/8.0)*100
f, ax = plt.subplots(figsize=(6.4, 3.3))
ax.plot(d, k, color=BIRU, lw=2); ax.axhline(0, color=TUA, lw=0.8)
for y in (0.01, -0.01): ax.axhline(y, color=JG, lw=1, ls='--')
for n, dd, dx, dy in [('etanol', 0.789, 0.5, 0.0), ('air', 0.997, 0.45, 0.0), ('KHP', 1.64, 0.3, 0.012), ('NaCl', 2.16, 0.3, 0.012),
                       ('AgCl', 5.56, 0, 0.02), ('BaSO₄', 4.50, 0, 0.02)]:
    y = 0.0012*(1/dd - 1/8.0)*100; ax.plot(dd, y, 'o', color=JGT, ms=5)
    ax.text(dd + dx, y + dy, n, fontsize=8.5, color=TUA, va='bottom')
ax.text(8.2, 0.022, 'd = 8,0 g/mL\n(anak timbangan)', fontsize=8, color=TUA)
ax.set_xlabel('kerapatan benda (g/mL)'); ax.set_ylabel('koreksi (% massa terbaca)')
ax.xaxis.set_major_formatter(koma); ax.yaxis.set_major_formatter(koma); ax.set_xlim(0.5, 12); ax.set_ylim(-0.03, 0.2)
simpan(f, 'apung')

# 6. Alat gelas volumetrik: labu takar, pipet volumetrik, buret
f, ax = plt.subplots(figsize=(7.2, 4.2)); ax.set_xlim(0, 10); ax.set_ylim(0, 6.4); ax.set_aspect('equal'); ax.axis('off')
kaca = dict(fc='#f3f9fd', ec=TUA, lw=1.3); air = dict(fc=MUDA, ec='none', alpha=.8)
# labu takar
t = np.linspace(0, 2*np.pi, 200); bx, by, br = 1.8, 1.25, 1.05
ax.add_patch(Circle((bx, by), br, **kaca)); ax.add_patch(Rectangle((bx - 0.17, by + 0.98), 0.34, 3.0, **kaca))
ax.add_patch(Circle((bx, by), br - 0.04, **air)); ax.add_patch(Rectangle((bx - 0.14, by + 0.9), 0.28, 2.1, **air))
ax.plot([bx - 0.25, bx + 0.25], [by + 3.0, by + 3.0], color=JGT, lw=1.8)
ax.annotate('tanda batas', xy=(bx + 0.25, by + 3.0), xytext=(bx + 0.7, by + 3.4), fontsize=8.5, color=JGT, arrowprops=dict(arrowstyle='->', color=JGT))
ax.text(bx, -0.3, 'labu takar\n(TC, menampung)', ha='center', va='top', fontsize=9, color=TUA)
# pipet volumetrik
px = 4.9
ax.add_patch(Rectangle((px - 0.06, 3.9), 0.12, 2.3, **kaca)); ax.add_patch(Rectangle((px - 0.06, 0.6), 0.12, 1.6, **kaca))
from matplotlib.patches import Ellipse
ax.add_patch(Ellipse((px, 3.05), 0.62, 1.8, **kaca)); ax.add_patch(Ellipse((px, 3.05), 0.56, 1.72, **air))
ax.add_patch(Rectangle((px - 0.045, 3.9), 0.09, 1.3, **air)); ax.add_patch(Rectangle((px - 0.045, 0.6), 0.09, 1.6, **air))
ax.add_patch(Polygon([[px - 0.06, 0.6], [px + 0.06, 0.6], [px, 0.3]], **kaca))
ax.plot([px - 0.18, px + 0.18], [5.2, 5.2], color=JGT, lw=1.8)
ax.annotate('tanda batas', xy=(px + 0.18, 5.2), xytext=(px + 0.55, 5.6), fontsize=8.5, color=JGT, arrowprops=dict(arrowstyle='->', color=JGT))
ax.text(px, -0.3, 'pipet volumetrik\n(TD, mengeluarkan)', ha='center', va='top', fontsize=9, color=TUA)
# buret
ux = 8.0
ax.add_patch(Rectangle((ux - 0.14, 1.2), 0.28, 5.0, **kaca)); ax.add_patch(Rectangle((ux - 0.11, 1.2), 0.22, 4.1, **air))
for i in range(0, 51, 5):
    y = 6.0 - i*0.092; ax.plot([ux - 0.14, ux - 0.14 + (0.14 if i % 10 == 0 else 0.08)], [y, y], color=TUA, lw=0.8)
    if i % 10 == 0: ax.text(ux - 0.22, y, str(i), ha='right', va='center', fontsize=7, color=TUA)
ax.add_patch(Rectangle((ux - 0.05, 0.75), 0.10, 0.45, **kaca)); ax.add_patch(Rectangle((ux - 0.25, 0.9), 0.5, 0.14, fc=JG, ec=JGT, lw=1))
ax.add_patch(Polygon([[ux - 0.05, 0.75], [ux + 0.05, 0.75], [ux, 0.45]], **kaca))
ax.annotate('keran', xy=(ux + 0.25, 0.97), xytext=(ux + 0.7, 1.4), fontsize=8.5, color=JGT, arrowprops=dict(arrowstyle='->', color=JGT))
ax.text(ux, -0.3, 'buret\n(TD, volume berubah-ubah)', ha='center', va='top', fontsize=9, color=TUA)
simpan(f, 'gelas')

# 7. Meniskus dan paralaks
f, ax = plt.subplots(figsize=(6.0, 3.6)); ax.set_xlim(-3.2, 3.6); ax.set_ylim(-1.6, 1.9); ax.set_aspect('equal'); ax.axis('off')
w = 0.7
ax.add_patch(Rectangle((-w, -1.5), 2*w, 3.2, fc='#f3f9fd', ec=TUA, lw=1.3))
ax.add_patch(Rectangle((w + 0.02, -0.9), 0.35, 0.75, fc=TUA, ec='none'))  # kartu baca
xs = np.linspace(-w, w, 100); ys = 0.0 + 0.22*(xs/w)**4 + 0.0
ax.fill_between(xs, -1.5, ys, color=MUDA, alpha=.85); ax.plot(xs, ys, color=BIRU, lw=1.5)
for i, y in enumerate(np.arange(-1.2, 1.61, 0.2)):
    ax.plot([-w, -w + (0.3 if i % 5 == 0 else 0.15)], [y, y], color=TUA, lw=0.8)
    if i % 5 == 0: ax.text(-w - 0.08, y, {0: '26', 5: '25', 10: '24'}[i], ha='right', va='center', fontsize=8, color=TUA)
ax.text(-w - 0.08, 1.75, 'mL', ha='right', fontsize=8, color=TUA)
# mata dan garis pandang
for yy, lab, col in [(1.2, 'terlalu tinggi:\nterbaca terlalu kecil', JGT), (0.0, 'sejajar dasar meniskus:\nbenar', HIJ), (-1.2, 'terlalu rendah:\nterbaca terlalu besar', JGT)]:
    ex = 2.6; ax.add_patch(Ellipse((ex, yy), 0.42, 0.24, fc='white', ec=TUA, lw=1)); ax.add_patch(Circle((ex - 0.04, yy), 0.07, fc=TUA))
    ax.plot([ex - 0.25, -w], [yy, yy + (0 - yy)*(ex - 0.25 + w)/(ex - 0.25 + w)*0 + (0 - yy)*0], color=col, lw=0) 
    ax.plot([ex - 0.25, 0.0], [yy, 0.0], color=col, lw=1.1, ls='--' if yy else '-')
    ax.text(ex + 0.3, yy, lab, va='center', fontsize=8, color=col)
ax.annotate('dasar meniskus', xy=(0, 0), xytext=(-3.1, -0.9), fontsize=8.5, color=BIRU, arrowprops=dict(arrowstyle='->', color=BIRU))
ax.text(w + 0.2, -1.05, 'kartu baca', fontsize=7.5, color=TUA, ha='center', va='top')
simpan(f, 'meniskus')
