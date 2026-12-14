#!/usr/bin/env python3
# Ilustrasi pembuka Bab 5–18 Kimia Analitik 1 (gaya sama dengan pembuka2.py: adegan alat dan sampel).
# python3 edisi/pembuka3.py -> _kerja/pembuka/bNN.png, bNN.txt
import os, numpy as np, matplotlib
matplotlib.use('Agg'); import matplotlib.pyplot as plt
from matplotlib.patches import Circle, Rectangle, FancyBboxPatch, Polygon, Ellipse, FancyArrowPatch, Wedge
E = os.path.dirname(os.path.abspath(__file__)); K = f'{E}/_kerja/pembuka'; os.makedirs(K, exist_ok=True)
TUA, UT, MU, EM, AB, PINK = '#0b3a44', '#13808f', '#9ad6de', '#e9b949', '#8a9a90', '#e86fa8'
KACA, KREM, JG, MERAH, UNGU = '#f3fbfc', '#fffaf0', '#e08a3c', '#c0392b', '#7b3f9e'
F = dict(family='Liberation Sans', color=TUA)
import re
from matplotlib.axes import Axes
_SUP = str.maketrans('⁰¹²³⁴⁵⁶⁷⁸⁹⁺⁻', '0123456789+-')
def _mt(t):   # superskrip & panah setimbang -> mathtext (glif tak ada di Liberation Sans)
    t = re.sub('[⁰¹²³⁴⁵⁶⁷⁸⁹⁺⁻]+', lambda m: '$^{' + m.group(0).translate(_SUP) + '}$', t)
    return t.replace('⇌', r'$\rightleftharpoons$')
_text = Axes.text
Axes.text = lambda self, x, y, s, *a, **k: _text(self, x, y, _mt(str(s)), *a, **k)
W, H = 8.27, 5.0

def kanvas(judul):
    f = plt.figure(figsize=(W, H), dpi=220); ax = f.add_axes([0, 0, 1, 1]); ax.axis('off')
    ax.set_xlim(0, W); ax.set_ylim(0, H); ax.set_aspect('equal')
    ax.text(W / 2, 4.65, judul, ha='center', fontsize=14, fontweight='bold', family='Liberation Sans', color=TUA)
    ax.plot([0.3, 7.97], [0.62, 0.62], color=AB, lw=1.5)          # meja
    return f, ax
def simpan(n, f, cap):
    f.savefig(f'{K}/b{n:02d}.png', transparent=True); plt.close(f); open(f'{K}/b{n:02d}.txt', 'w').write(cap); print('ok', n)
def kotak(ax, x, y, w, h, fc, ec=TUA, lw=1.4, r=0.08, z=2, alpha=1):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle=f'round,pad=0,rounding_size={r}', fc=fc, ec=ec, lw=lw, zorder=z, alpha=alpha))
def panah(ax, a, b, c=EM, lw=2.5, ms=18, ls='-'):
    ax.add_patch(FancyArrowPatch(a, b, arrowstyle='-|>', mutation_scale=ms, color=c, lw=lw, ls=ls, zorder=6))
def label(ax, x, y, t, fs=11, **kw): ax.text(x, y, t, ha='center', fontsize=fs, **{**F, **kw})
def gelas(ax, x, w=1.1, h=1.3, isi=0.6, warna=MU, y=0.64, a=0.8):
    ax.add_patch(Rectangle((x - w / 2 + 0.03, y + 0.03), w - 0.06, h * isi, fc=warna, ec='none', alpha=a, zorder=2))
    ax.plot([x - w / 2, x - w / 2, x + w / 2, x + w / 2], [y + h, y, y, y + h], color=TUA, lw=1.4, zorder=3)
    ax.plot([x - w / 2 - 0.06, x - w / 2], [y + h + 0.04, y + h], color=TUA, lw=1.4, zorder=3)
def erlen(ax, x, warna=MU, a=0.75, y=0.64, s=1.0):
    ax.add_patch(Polygon([[x - .12 * s, y + .74 * s], [x + .12 * s, y + .74 * s], [x + .12 * s, y + .51 * s], [x + .55 * s, y], [x - .55 * s, y], [x - .12 * s, y + .51 * s]], fc=KACA, ec=TUA, lw=1.2, zorder=3))
    ax.add_patch(Polygon([[x - .3 * s, y + .3 * s], [x + .3 * s, y + .3 * s], [x + .53 * s, y + .02], [x - .53 * s, y + .02]], fc=warna, ec='none', alpha=a, zorder=4))
def buret(ax, x, ytop=4.15, ybot=1.95, warna=MU, statif=True):
    if statif:
        ax.plot([x - .75, x - .75], [0.62, ytop], color=AB, lw=3); ax.plot([x - 1.05, x - .45], [0.62, 0.62], color=AB, lw=5)
        ax.plot([x - .75, x - .05], [ytop - .9, ytop - .9], color=AB, lw=2.5)
    ax.add_patch(Rectangle((x - .09, ybot), .18, ytop - ybot, fc=KACA, ec=TUA, lw=1.1, zorder=3))
    ax.add_patch(Rectangle((x - .07, ybot), .14, (ytop - ybot) * .6, fc=warna, ec='none', zorder=4))
    for i in range(int((ytop - ybot) / .18)): ax.plot([x - .09, x - .02], [ytop - .1 - i * .18] * 2, color=TUA, lw=.6, zorder=5)
    ax.add_patch(Rectangle((x - .2, ybot - .13), .4, .1, fc=EM, ec=TUA, lw=.8, zorder=5))
    ax.add_patch(Polygon([[x - .04, ybot - .13], [x + .04, ybot - .13], [x, ybot - .33]], fc=KACA, ec=TUA, lw=.8, zorder=5))
def ion(ax, x, y, t, fc=MU, r=0.17, fs=7.5, tc=TUA):
    ax.add_patch(Circle((x, y), r, fc=fc, ec=TUA, lw=.8, zorder=7)); ax.text(x, y, t, ha='center', va='center', fontsize=fs, color=tc, family='Liberation Sans', zorder=8)
def kartu(ax, x, y, w, h, atas, besar, bawah='', c=UT):
    kotak(ax, x, y, w, h, KREM, ec=EM, lw=1.6, r=0.1)
    label(ax, x + w / 2, y + h - .35, atas, 9.5); ax.text(x + w / 2, y + h / 2 - .12, besar, ha='center', fontsize=14, fontweight='bold', family='Liberation Sans', color=c)
    if bawah: label(ax, x + w / 2, y + .2, bawah, 9)

# Bab 5: satu gelas, banyak kesetimbangan
f, ax = kanvas('banyak kesetimbangan, satu jawaban')
gelas(ax, 1.6, w=2.0, h=2.6, isi=.75, warna='#dff1f4')
for i in range(9): ax.add_patch(Circle((0.85 + i * .17, 0.75 + .04 * (i % 2)), .07, fc='#f4f1ea', ec=AB, lw=.8, zorder=5))
label(ax, 1.6, 0.86, 'CaCO₃(s)', 8)
sp = [(1.0, 2.0, 'Ca²⁺', EM), (1.6, 2.4, 'CO₃²⁻', MU), (2.2, 2.0, 'HCO₃⁻', MU), (1.25, 1.45, 'H₂CO₃', '#bfe3ea'), (2.05, 1.4, 'H⁺', PINK), (1.6, 1.85, 'OH⁻', '#c9e7c9')]
for x, y, t, c in sp: ion(ax, x, y, t, fc=c, r=.24, fs=8)
for (a, b) in [((1.6, 2.4), (2.2, 2.0)), ((2.2, 2.0), (1.25, 1.45)), ((1.0, 2.0), (1.6, 2.4)), ((2.05, 1.4), (1.6, 1.85))]:
    ax.add_patch(FancyArrowPatch(a, b, arrowstyle='<|-|>', mutation_scale=8, color=UT, lw=.9, zorder=6, shrinkA=14, shrinkB=14))
label(ax, 1.6, 3.55, 'satu larutan, enam spesies')
panah(ax, (2.85, 2.0), (3.6, 2.0))
kotak(ax, 3.7, 2.55, 2.0, 0.95, '#e6f4f6', ec=UT); label(ax, 4.7, 3.15, 'neraca massa', 10); label(ax, 4.7, 2.75, 'C(Ca) = C(karbonat)', 9.5, color=UT)
kotak(ax, 3.7, 1.3, 2.0, 0.95, '#e6f4f6', ec=UT); label(ax, 4.7, 1.9, 'neraca muatan', 10); label(ax, 4.7, 1.5, 'Σ muatan + = Σ muatan −', 9.5, color=UT)
panah(ax, (5.85, 2.3), (6.5, 2.3)); kartu(ax, 6.55, 1.6, 1.5, 1.4, 'kelarutan', 's = ?', 'diselesaikan')
simpan(5, f, 'Sebutir kalsium karbonat dalam air melibatkan beberapa kesetimbangan sekaligus. Neraca massa dan neraca muatan mengikat semua spesies itu menjadi satu sistem persamaan yang dapat diselesaikan.')

# Bab 6: rak tabung berwarna
f, ax = kanvas('warna dan endapan sebagai petunjuk')
ax.add_patch(Rectangle((0.5, 0.62), 4.6, 0.25, fc='#d9cdb8', ec=TUA, lw=1.2, zorder=2)); ax.add_patch(Rectangle((0.5, 1.75), 4.6, 0.18, fc='#d9cdb8', ec=TUA, lw=1.2, zorder=6))
tab = [('AgCl', '#ffffff', 'I'), ('CdS', '#f2c81a', 'II'), ('CuS', '#2b2b2b', 'II'), ('Fe(OH)₃', '#a0522d', 'III'), ('NiS', '#3a3a3a', 'III'), ('BaCO₃', '#f7f7f2', 'IV')]
for i, (n, c, g) in enumerate(tab):
    x = 0.85 + i * 0.75
    kotak(ax, x - .17, 0.8, .34, 2.4, KACA, ec=TUA, lw=1.1, r=.15, z=4)
    ax.add_patch(Rectangle((x - .14, 1.3), .28, .9, fc=MU, ec='none', alpha=.5, zorder=5))
    ax.add_patch(Ellipse((x, 1.0), .26, .35, fc=c, ec=AB, lw=.7, zorder=5)); ax.add_patch(Rectangle((x - .13, 0.95), .26, .3, fc=c, ec='none', zorder=5))
    label(ax, x, 3.35, n, 8.5); label(ax, x, 3.65, g, 9, color=UT, fontweight='bold')
label(ax, 2.8, 4.05, 'golongan')
panah(ax, (5.35, 2.0), (6.0, 2.0))
kotak(ax, 6.1, 1.05, 1.9, 2.5, KREM, ec=EM, lw=1.6, r=.1)
for i, t in enumerate(['endapan terbentuk?', 'warna apa?', 'larut kembali?', 'uji penegasan']):
    ax.add_patch(Circle((6.35, 3.15 - i * .55), .07, fc=UT, ec='none', zorder=5)); ax.text(6.52, 3.1 - i * .55, t, fontsize=9.5, **F)
simpan(6, f, 'Analisis kualitatif membaca petunjuk kimia: ion dipisahkan per golongan dengan pereaksi pengendap, lalu endapan putih, kuning, hitam, atau cokelat diuji lagi sampai identitas ion dapat ditegaskan.')

# Bab 7: endapan -> saring -> pijar -> timbang
f, ax = kanvas('dari endapan ke massa')
gelas(ax, 1.0, w=1.0, h=1.4, isi=.6, warna='#e8f3f5')
for i in range(14): ax.add_patch(Circle((0.62 + (i % 7) * .12, 0.73 + (i // 7) * .09), .05, fc='#ffffff', ec=AB, lw=.6, zorder=5))
label(ax, 1.0, 2.3, 'mengendapkan', 10)
panah(ax, (1.65, 1.5), (2.2, 1.5))
ax.add_patch(Polygon([[2.4, 2.9], [3.5, 2.9], [3.0, 1.85], [2.9, 1.85]], fc=KACA, ec=TUA, lw=1.2, zorder=3))
ax.add_patch(Polygon([[2.52, 2.82], [3.38, 2.82], [2.95, 1.95]], fc='#fbfbf5', ec=AB, lw=.8, zorder=4))
for i in range(5): ax.add_patch(Circle((2.85 + i * .05, 2.1 + .03 * (i % 2)), .04, fc='#ffffff', ec=AB, lw=.5, zorder=5))
ax.plot([2.92, 2.92, 2.98, 2.98], [1.85, 1.2, 1.2, 1.85], color=TUA, lw=1.1, zorder=3); gelas(ax, 2.95, w=.8, h=.6, isi=.4)
label(ax, 2.95, 3.15, 'menyaring', 10)
panah(ax, (3.7, 1.5), (4.25, 1.5))
kotak(ax, 4.35, 0.64, 1.5, 1.6, '#4a4a4a', ec=TUA, r=.06); kotak(ax, 4.55, 0.85, 1.1, 1.1, '#f08a3c', ec='none', r=.04, z=3, alpha=.9)
ax.add_patch(Polygon([[4.85, 1.05], [5.35, 1.05], [5.25, 1.5], [4.95, 1.5]], fc='#e8e1d3', ec=TUA, lw=1, zorder=4))
label(ax, 5.1, 2.45, 'memijarkan', 10); label(ax, 5.1, 2.12, '800 °C', 8.5, color=KREM)
panah(ax, (5.95, 1.5), (6.5, 1.5))
kotak(ax, 6.55, 0.64, 1.5, .45, '#e6f4f6'); kotak(ax, 6.65, .72, .7, .25, TUA, r=.03, z=3)
ax.text(7.0, .84, '0,3127 g', ha='center', va='center', fontsize=7.5, color='#7fffd4', family='Liberation Mono', zorder=4)
ax.add_patch(Polygon([[7.05, 1.1], [7.55, 1.1], [7.45, 1.45], [7.15, 1.45]], fc='#e8e1d3', ec=TUA, lw=1, zorder=4))
label(ax, 7.3, 2.45, 'menimbang', 10)
kartu(ax, 2.6, 3.4, 3.1, .95, 'massa analit = massa endapan × faktor gravimetri', '', '')
simpan(7, f, 'Gravimetri mengubah analit menjadi endapan murni yang rumusnya diketahui. Endapan disaring, dicuci, dipijarkan sampai massanya tetap, lalu ditimbang; faktor gravimetri mengubah massa endapan menjadi massa analit.')

# Bab 8: titrasi, sebelum dan sesudah titik akhir
f, ax = kanvas('mengukur dengan reaksi')
buret(ax, 1.6); erlen(ax, 1.6, warna='#e6f3f6', a=.9); label(ax, 1.6, 4.35, 'titran', 10)
ax.add_patch(Ellipse((1.6, 1.6), .07, .1, fc=MU, ec=UT, lw=.6, zorder=5))
panah(ax, (2.45, 1.2), (3.15, 1.2))
erlen(ax, 3.8, warna=PINK, a=.55); label(ax, 3.8, 0.3, 'titik akhir', 10)
kartu(ax, 4.85, 1.05, 3.1, 2.4, 'neraca mol pada titik ekuivalen', 'n(analit) = r · c · V', 'r: perbandingan stoikiometri')
ax.text(6.4, 1.55, 'galat titrasi = titik akhir − titik ekuivalen', ha='center', fontsize=8.5, **F)
simpan(8, f, 'Titrasi mengukur jumlah analit melalui volume larutan baku yang tepat bereaksi dengannya. Perubahan warna menandai titik akhir; selisihnya dari titik ekuivalen adalah galat titrasi.')

# Bab 9: indikator sepanjang skala pH
f, ax = kanvas('warna yang mengikuti pH')
x0, x1 = 0.7, 7.6
cm = matplotlib.colormaps['RdYlBu']
for i in range(14): ax.add_patch(Rectangle((x0 + i * (x1 - x0) / 14, 0.85), (x1 - x0) / 14, .3, fc=cm(i / 13), ec='none', zorder=3))
for p in (0, 7, 14): label(ax, x0 + p * (x1 - x0) / 14, 0.68 - .02, str(p), 8.5)
label(ax, (x0 + x1) / 2, 1.25, 'pH', 9)
ind = [(2.0, '#d94b4b', 'merah metil, pH 3'), (3.6, '#f2d23c', 'merah metil, pH 7'), (5.2, '#fbfbfb', 'fenolftalein, pH 7'), (6.8, PINK, 'fenolftalein, pH 10')]
for x, c, t in ind:
    erlen(ax, x, warna=c, a=.85, y=1.75, s=1.15); label(ax, x, 2.85 + .1, t, 8.5)
ax.text(W / 2, 3.65, 'HIn  ⇌  H⁺ + In⁻', ha='center', fontsize=13, color=UT, family='Liberation Sans')
label(ax, W / 2, 3.35, 'warna berubah sekitar pH = pKa(HIn) ± 1', 9.5)
simpan(9, f, 'Indikator asam–basa adalah asam lemah yang bentuk asam dan basanya berbeda warna. Memilih indikator berarti mencocokkan rentang perubahan warnanya dengan lompatan pH di sekitar titik ekuivalen.')

# Bab 10: argentometri Mohr
f, ax = kanvas('perak menangkap klorida')
buret(ax, 1.6, warna='#eeeeee'); label(ax, 1.6, 4.35, 'AgNO₃', 10)
erlen(ax, 1.6, warna='#f4f6f6', a=.95)
for i in range(10): ax.add_patch(Circle((1.25 + (i % 5) * .17, 0.75 + (i // 5) * .08), .05, fc='#ffffff', ec=AB, lw=.5, zorder=6))
label(ax, 1.6, 0.3, 'AgCl putih', 9)
panah(ax, (2.45, 1.2), (3.15, 1.2))
erlen(ax, 3.8, warna='#f3d9c6', a=.95)
for i in range(10): ax.add_patch(Circle((3.45 + (i % 5) * .17, 0.75 + (i // 5) * .08), .05, fc='#ffffff', ec=AB, lw=.5, zorder=6))
for i in range(4): ax.add_patch(Circle((3.55 + i * .2, 0.95), .05, fc='#b5541c', ec='none', zorder=6))
label(ax, 3.8, 0.3, 'Ag₂CrO₄ merah bata', 9)
kotak(ax, 4.85, 1.0, 3.1, 2.5, '#e6f4f6', ec=UT)
ax.text(6.4, 3.0, 'Ag⁺ + Cl⁻ → AgCl(s)', ha='center', fontsize=12, color=UT, family='Liberation Sans')
ax.text(6.4, 2.45, 'lalu, sedikit kelebihan Ag⁺:', ha='center', fontsize=9.5, **F)
ax.text(6.4, 1.95, '2Ag⁺ + CrO₄²⁻ → Ag₂CrO₄(s)', ha='center', fontsize=12, color='#b5541c', family='Liberation Sans')
ax.text(6.4, 1.35, 'endapan kedua menandai titik akhir', ha='center', fontsize=9, **F)
simpan(10, f, 'Pada metode Mohr, ion perak lebih dulu mengendapkan klorida sebagai AgCl putih. Setelah klorida habis, kelebihan kecil Ag⁺ membentuk perak kromat merah bata sebagai penanda titik akhir.')

# Bab 11: EDTA membungkus ion logam
f, ax = kanvas('satu ligan, enam pegangan')
cx, cy = 1.9, 2.3
ang = np.radians([90, 30, -30, -90, -150, 150]); at = ['O', 'O', 'N', 'O', 'O', 'N']
pts = [(cx + 1.0 * np.cos(a), cy + 1.0 * np.sin(a)) for a in ang]
for i in range(6):
    a, b = pts[i], pts[(i + 1) % 6]; ax.plot([a[0], b[0]], [a[1], b[1]], color=AB, lw=2, zorder=3)
    ax.plot([cx, a[0]], [cy, a[1]], color=UT, lw=1.6, ls=(0, (3, 2)), zorder=4)
    ion(ax, a[0], a[1], at[i], fc='#f7c4c4' if at[i] == 'O' else '#c9d8f5', r=.2, fs=9)
ion(ax, cx, cy, 'Ca²⁺', fc=EM, r=.38, fs=10)
label(ax, cx, 0.85, 'kompleks CaY²⁻ (1 : 1)', 10)
panah(ax, (3.3, 2.3), (4.0, 2.3))
erlen(ax, 4.8, warna='#a63a5a', a=.85, y=1.6, s=1.1); label(ax, 4.8, 2.7, 'EBT, sebelum', 9)
panah(ax, (5.55, 2.0), (6.05, 2.0), c=UT, lw=2, ms=14)
erlen(ax, 6.85, warna='#2f6fb5', a=.85, y=1.6, s=1.1); label(ax, 6.85, 2.7, 'sesudah titik akhir', 9)
label(ax, 5.8, 3.35, 'pH 10: merah anggur → biru', 10, color=UT)
simpan(11, f, 'EDTA memegang satu ion logam dengan enam atom donor sekaligus sehingga terbentuk kompleks 1 : 1 yang sangat stabil. Indikator logam seperti hitam eriokrom T berubah dari merah anggur menjadi biru ketika logam terakhir direbut EDTA.')

# Bab 12: sel galvani dengan voltmeter
f, ax = kanvas('potensial dari reaksi redoks')
gelas(ax, 1.7, w=1.6, h=1.6, isi=.65, warna='#d7e9f7'); gelas(ax, 6.5, w=1.6, h=1.6, isi=.65, warna='#9cc7ea')
ax.add_patch(Rectangle((1.55, 0.95), .3, 2.0, fc='#a9b4b8', ec=TUA, lw=1.1, zorder=5)); ax.add_patch(Rectangle((6.35, 0.95), .3, 2.0, fc='#c87533', ec=TUA, lw=1.1, zorder=5))
label(ax, 1.7, 0.75 + .02, 'Zn²⁺', 9); label(ax, 6.5, 0.77, 'Cu²⁺', 9)
ax.plot([2.25, 2.25, 5.95, 5.95], [1.35, 2.75, 2.75, 1.35], color='#ffffff', lw=9, solid_capstyle='round', zorder=4)
ax.plot([2.25, 2.25, 5.95, 5.95], [1.35, 2.75, 2.75, 1.35], color=MU, lw=6, solid_capstyle='round', zorder=5)
label(ax, 4.1, 2.95, 'jembatan garam', 9)
ax.plot([1.7, 1.7, 3.5], [2.95, 3.9, 3.9], color=TUA, lw=1.3); ax.plot([4.7, 6.5, 6.5], [3.9, 3.9, 2.95], color=TUA, lw=1.3)
kotak(ax, 3.5, 3.55, 1.2, .7, '#e6f4f6', z=5); ax.text(4.1, 3.85, '1,10 V', ha='center', va='center', fontsize=13, fontweight='bold', color=UT, family='Liberation Sans', zorder=6)
panah(ax, (2.3, 4.1), (3.3, 4.1), c=UT, lw=1.5, ms=12); label(ax, 2.6, 4.2, 'e⁻', 9, color=UT)
label(ax, 1.7, 0.3, 'anode: Zn → Zn²⁺ + 2e⁻', 9, color=UT); label(ax, 6.5, 0.3, 'katode: Cu²⁺ + 2e⁻ → Cu', 9, color=UT)
simpan(12, f, 'Sel Daniell memisahkan oksidasi seng dan reduksi tembaga ke dua wadah. Elektron mengalir lewat kawat, ion bergerak lewat jembatan garam, dan voltmeter membaca sekitar 1,10 V pada keadaan baku.')

# Bab 13: permanganometri
f, ax = kanvas('warna ungu yang menghilang')
buret(ax, 1.6, warna=UNGU); label(ax, 1.6, 4.35, 'KMnO₄', 10)
erlen(ax, 1.6, warna='#f3f1d8', a=.9); label(ax, 1.6, 0.3, 'Fe²⁺ dalam asam', 9)
ax.add_patch(Ellipse((1.6, 1.6), .07, .1, fc=UNGU, ec='none', zorder=5))
panah(ax, (2.45, 1.2), (3.15, 1.2))
erlen(ax, 3.8, warna='#f3c6dd', a=.9); label(ax, 3.8, 0.3, 'merah muda tetap', 9)
kotak(ax, 4.85, 1.0, 3.1, 2.5, '#e6f4f6', ec=UT)
ax.text(6.4, 2.95, 'MnO₄⁻ + 5Fe²⁺ + 8H⁺', ha='center', fontsize=11.5, color=UNGU, family='Liberation Sans')
ax.text(6.4, 2.5, '→ Mn²⁺ + 5Fe³⁺ + 4H₂O', ha='center', fontsize=11.5, color=UT, family='Liberation Sans')
ax.text(6.4, 1.85, 'titran menjadi indikatornya sendiri:', ha='center', fontsize=9, **F)
ax.text(6.4, 1.5, 'setetes berlebih memberi warna', ha='center', fontsize=9, **F)
simpan(13, f, 'Permanganat yang ungu tua menjadi Mn²⁺ yang hampir tak berwarna ketika mengoksidasi Fe²⁺. Setelah besi habis, setetes permanganat berlebih memberi warna merah muda yang menetap sebagai titik akhir.')

# Bab 14: memisahkan analit dari pengganggu
f, ax = kanvas('memisahkan sebelum mengukur')
gelas(ax, 1.3, w=1.4, h=1.7, isi=.75, warna='#e8f3f5')
xoffset = [0,.04,-.03,.01,.025,-.02]
for i in range(18):
    x, y = 0.8 + .2*(i%6) + xoffset[i//6], .91 + .36*(i//6) + xoffset[i%6]
    ax.add_patch(Circle((x, y), .07, fc=EM if i in (0,4,8,9,13,17) else '#b9c4c7', ec=TUA, lw=.5, zorder=5))
label(ax, 1.3, 2.6, 'sampel campuran', 10)
panah(ax, (2.15, 1.5), (2.9, 1.5))
ax.add_patch(Polygon([[3.2, 2.9], [4.2, 2.9], [3.78, 2.0], [3.62, 2.0]], fc=KACA, ec=TUA, lw=1.2, zorder=3))
ax.add_patch(Polygon([[3.25, 2.85], [4.15, 2.85], [3.95, 2.45], [3.45, 2.45]], fc='#e7d6a8', ec='none', zorder=4))
ax.add_patch(Polygon([[3.45, 2.45], [3.95, 2.45], [3.78, 2.05], [3.62, 2.05]], fc='#bfe3ea', ec='none', zorder=4))
ax.plot([3.65, 3.65], [2.0, 1.55], color=TUA, lw=1.1); ax.plot([3.75, 3.75], [2.0, 1.55], color=TUA, lw=1.1)
label(ax, 3.7, 3.15, 'membagi antarfase', 10)
panah(ax, (4.45, 2.1), (5.2, 2.9)); panah(ax, (4.45, 1.5), (5.2, 1.0), c=AB)
kotak(ax, 5.3, 2.5, 2.6, 1.0, KREM, ec=EM, lw=1.6)
for i in range(6): ax.add_patch(Circle((5.6 + i * .2, 3.0), .07, fc=EM, ec=TUA, lw=.5, zorder=5))
ax.text(7.05, 2.93, 'analit', fontsize=10, **F)
kotak(ax, 5.3, .75, 2.6, 1.0, '#eef1f1', ec=AB, lw=1.2)
for i in range(12): ax.add_patch(Circle((5.6 + (i%6) * .2, 1.12 + .26*(i//6)), .07, fc='#b9c4c7', ec=TUA, lw=.5, zorder=5))
ax.text(6.95, 1.18, 'pengganggu', fontsize=10, **F)
label(ax, 6.4, 3.75, 'R = jumlah terambil / jumlah awal', 9, color=UT)
simpan(14, f, 'Pada pemisahan ideal ini, keenam partikel analit dan kedua belas partikel pengganggu masing-masing terkumpul di tempat berbeda. Perolehan kembali analit 100 % dan tidak ada pengganggu yang ikut dalam fraksi analit.')

# Bab 15: alat distilasi
f, ax = kanvas('menguapkan, lalu mengembunkan')
kotak(ax, 0.75, 0.64, 1.3, .35, '#4a4a4a', r=.05); ax.add_patch(Rectangle((0.9, .99), 1.0, .06, fc='#f08a3c', ec='none', zorder=3))
ax.add_patch(Circle((1.4, 1.55), .5, fc=KACA, ec=TUA, lw=1.3, zorder=4)); ax.add_patch(Wedge((1.4, 1.55), .47, 200, 340, fc=MU, ec='none', zorder=5))
for i in range(4): ax.add_patch(Circle((1.25 + i * .1, 1.3 + .05 * (i % 2)), .03, fc='#ffffff', ec=UT, lw=.5, zorder=6))
ax.add_patch(Rectangle((1.3, 2.0), .2, 1.6, fc=KACA, ec=TUA, lw=1.2, zorder=4))
for i in range(7): ax.plot([1.32, 1.48], [2.15 + i * .2, 2.25 + i * .2], color=UT, lw=.8, zorder=5)
label(ax, 0.75, 2.8, 'kolom', 9)
ax.plot([1.4, 1.4], [3.6, 3.85], color=TUA, lw=1.2); label(ax, 1.4, 3.95, 'termometer', 8.5)
ax.add_patch(Polygon([[1.5, 3.4], [5.3, 2.0], [5.3, 1.75], [1.5, 3.15]], fc=KACA, ec=TUA, lw=1.2, zorder=3))
ax.add_patch(Polygon([[2.2, 3.35], [4.8, 2.4], [4.8, 1.75], [2.2, 2.7]], fc='#d7eef7', ec=UT, lw=1, zorder=2, alpha=.8))
label(ax, 3.5, 3.25, 'kondensor', 9.5); label(ax, 3.4, 2.05, 'air pendingin', 8.5, color=UT)
for i in range(3): ax.add_patch(Ellipse((5.45, 1.6 - i * .18), .06, .09, fc=MU, ec=UT, lw=.5, zorder=5))
erlen(ax, 5.45, warna=MU, a=.7, s=.9); label(ax, 5.45, 0.25 + .1, 'distilat', 9)
kartu(ax, 6.3, 2.0, 1.7, 1.7, 'uap lebih kaya', 'zat atsiri', 'y > x')
simpan(15, f, 'Distilasi memanfaatkan perbedaan tekanan uap: uap di atas cairan mendidih lebih kaya akan komponen yang mudah menguap. Kolom mengulang penguapan dan pengembunan berkali-kali sebelum uap diembunkan menjadi distilat.')

# Bab 16: corong pisah
f, ax = kanvas('dua pelarut, satu zat terlarut')
def corong(x, top, bot, k):
    ax.add_patch(Polygon([[x - .5, 3.6], [x + .5, 3.6], [x + .55, 2.6], [x + .12, 1.4], [x - .12, 1.4], [x - .55, 2.6]], fc=KACA, ec=TUA, lw=1.3, zorder=3))
    ax.add_patch(Polygon([[x - .5, 3.45], [x + .5, 3.45], [x + .53, 2.75], [x - .53, 2.75]], fc=top, ec='none', alpha=.85, zorder=4))
    ax.add_patch(Polygon([[x - .53, 2.75], [x + .53, 2.75], [x + .5, 2.5], [x + .12, 1.45], [x - .12, 1.45], [x - .5, 2.5]], fc=bot, ec='none', alpha=.85, zorder=4))
    ax.add_patch(Rectangle((x - .2, 3.6), .4, .15, fc=AB, ec=TUA, lw=1, zorder=5)); ax.plot([x, x], [1.4, 0.95], color=TUA, lw=1.4)
    ax.add_patch(Rectangle((x - .15, 1.05), .3, .1, fc=EM, ec=TUA, lw=.8, zorder=5))
    for i in range(k): ax.add_patch(Circle((x - .35 + (i % 4) * .23, 3.0 + (i // 4) * .18), .05, fc=JG, ec=TUA, lw=.4, zorder=6))
    for i in range(8 - k): ax.add_patch(Circle((x - .25 + (i % 3) * .2, 2.2 + (i // 3) * .15), .05, fc=JG, ec=TUA, lw=.4, zorder=6))
corong(1.6, '#fdf0d5', '#cfe9f2', 2); label(ax, 1.6, 0.7, 'sebelum dikocok', 9)
panah(ax, (2.4, 2.5), (3.1, 2.5))
corong(3.9, '#f7d9a6', '#d9eef4', 7); label(ax, 3.9, 0.7, 'setimbang', 9)
label(ax, 4.75, 3.1, 'organik', 8.5, color=JG); label(ax, 4.65, 2.2, 'air', 8.5, color=UT)
kartu(ax, 5.55, 1.4, 2.4, 2.0, 'perbandingan distribusi', 'D = C(org)/C(air)', 'beberapa kali kecil > sekali besar')
simpan(16, f, 'Dalam corong pisah, zat terlarut membagi diri di antara pelarut organik dan air sampai setimbang. Perbandingan distribusi D menentukan berapa yang terambil; ekstraksi berulang dengan volume kecil lebih efisien daripada sekali dengan volume besar.')

# Bab 17: kolom resin penukar ion
f, ax = kanvas('ion bertukar tempat')
ax.add_patch(Rectangle((1.3, 0.95), .7, 3.0, fc=KACA, ec=TUA, lw=1.3, zorder=3))
for i in range(60): ax.add_patch(Circle((1.4 + (i % 4) * .165, 1.1 + (i // 4) * .17), .075, fc='#e9c46a' if i > 22 else '#f4e3b2', ec=AB, lw=.5, zorder=4))
ax.plot([1.65, 1.65], [0.95, 0.75], color=TUA, lw=1.3); ax.plot([1.65, 1.65], [3.95, 4.2], color=TUA, lw=1.3)
label(ax, 1.65, 4.3, 'Na⁺, Ca²⁺ masuk', 9, color=UT); label(ax, 1.65, 0.35, 'H⁺ keluar', 9, color=PINK)
panah(ax, (2.3, 2.5), (3.0, 2.5))
ax.add_patch(Circle((4.4, 2.5), 1.2, fc='#fdf3d6', ec=TUA, lw=1.3, zorder=3))
for a in np.radians(np.arange(0, 360, 60)):
    x, y = 4.4 + .82 * np.cos(a), 2.5 + .82 * np.sin(a); ion(ax, x, y, 'SO₃⁻', fc='#ffffff', r=.22, fs=6.5)
ion(ax, 4.4, 2.5, 'Na⁺', fc=MU, r=.24, fs=8); ion(ax, 3.95, 2.95, 'H⁺', fc=PINK, r=.2, fs=8)
panah(ax, (4.0, 3.1), (3.3, 3.75), c=PINK, lw=1.6, ms=12); panah(ax, (3.2, 1.4), (4.1, 2.2), c=UT, lw=1.6, ms=12)
label(ax, 4.4, 0.95 + .05, 'satu butir resin', 9)
kotak(ax, 6.0, 1.3, 2.0, 2.4, '#e6f4f6', ec=UT)
ax.text(7.0, 3.1, 'R–SO₃⁻H⁺ + Na⁺', ha='center', fontsize=10.5, color=UT, family='Liberation Sans')
ax.text(7.0, 2.65, '⇌ R–SO₃⁻Na⁺ + H⁺', ha='center', fontsize=10.5, color=UT, family='Liberation Sans')
ax.text(7.0, 1.9, 'muatan tetap seimbang:', ha='center', fontsize=9, **F); ax.text(7.0, 1.6, 'satu ditukar satu', ha='center', fontsize=9, **F)
simpan(17, f, 'Butir resin penukar kation membawa gugus sulfonat yang bermuatan tetap. Ion logam dalam larutan masuk menggantikan ion hidrogen, sehingga yang keluar dari kolom adalah asam yang setara dengan garam yang masuk.')

# Bab 18: kolom Tswett dan kromatogram
f, ax = kanvas('pita warna yang berpisah')
ax.add_patch(Rectangle((1.4, 0.95), .55, 3.1, fc='#f6f4ee', ec=TUA, lw=1.3, zorder=3))
for y, c in [(3.5, '#5d7f2a'), (3.05, '#0f6b52'), (2.3, '#e3a72f'), (1.35, '#f2cf3c')]: ax.add_patch(Rectangle((1.43, y), .49, .2, fc=c, ec='none', zorder=4))
ax.plot([1.675, 1.675], [0.95, 0.75], color=TUA, lw=1.3); panah(ax, (1.0, 3.8), (1.0, 1.4), c=UT, lw=1.6, ms=12)
label(ax, 0.75, 2.5, 'eluen', 9, color=UT)
for y, t in [(3.6, 'klorofil b'), (3.15, 'klorofil a'), (2.4, 'xantofil'), (1.45, 'karoten')]: ax.text(2.05, y - .05, t, fontsize=8.5, **F)
panah(ax, (3.1, 2.5), (3.8, 2.5))
t = np.linspace(0, 10, 500); yv = sum(h * np.exp(-.5 * ((t - m) / s) ** 2) for h, m, s in [(1, 2.0, .25), (.6, 4.2, .35), (.85, 6.3, .4), (.5, 8.2, .5)])
xs, ys = 4.0 + t * .38, 0.9 + yv * 2.4
ax.plot([4.0, 7.9], [0.9, 0.9], color=TUA, lw=1.1); ax.plot([4.0, 4.0], [0.9, 3.6], color=TUA, lw=1.1)
ax.plot(xs, ys, color=UT, lw=2, zorder=5)
for h, m, c in [(1, 2.0, '#f2cf3c'), (.6, 4.2, '#e3a72f'), (.85, 6.3, '#0f6b52'), (.5, 8.2, '#5d7f2a')]: ax.add_patch(Circle((4.0 + m * .38, 0.9 + h * 2.4 + .15), .07, fc=c, ec='none', zorder=6))
label(ax, 5.95, 0.6, 'waktu', 9); ax.text(3.8, 2.3, 'sinyal', fontsize=9, rotation=90, va='center', **F)
label(ax, 5.95, 3.9, 'kromatogram', 10)
simpan(18, f, 'Tswett memisahkan pigmen daun dalam kolom kapur menjadi pita-pita berwarna. Kromatografi modern menempuh prinsip yang sama, tetapi zat yang keluar dari kolom dicatat oleh detektor sebagai puncak pada kromatogram.')
