#!/usr/bin/env python3
# Ilustrasi pembuka bab Kimia Analitik 1 (gaya terang, sesuai isi bab).
# python3 edisi/pembuka2.py -> _kerja/pembuka/bNN.png, bNN.txt
import os, numpy as np, matplotlib
matplotlib.use('Agg'); import matplotlib.pyplot as plt
from matplotlib.patches import Circle, Rectangle, FancyBboxPatch, Polygon, Ellipse, FancyArrowPatch
E = os.path.dirname(os.path.abspath(__file__)); K = f'{E}/_kerja/pembuka'; os.makedirs(K, exist_ok=True)
TUA, UT, MU, EM, AB, PINK = '#0b3a44', '#13808f', '#9ad6de', '#e9b949', '#8a9a90', '#e86fa8'
F = dict(family='Liberation Sans', color=TUA)
W, H = 8.27, 5.0
def kanvas():
    f = plt.figure(figsize=(W, H), dpi=220); ax = f.add_axes([0, 0, 1, 1]); ax.axis('off'); ax.set_xlim(0, W); ax.set_ylim(0, H); ax.set_aspect('equal'); return f, ax
def simpan(n, f, cap):
    f.savefig(f'{K}/b{n:02d}.png', transparent=True); plt.close(f); open(f'{K}/b{n:02d}.txt', 'w').write(cap)
def kotak(ax, x, y, w, h, fc, ec=TUA, lw=1.4, r=0.08, z=2, alpha=1):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle=f'round,pad=0,rounding_size={r}', fc=fc, ec=ec, lw=lw, zorder=z, alpha=alpha))

# Bab 1: dari sampel sampai angka — neraca analitik, buret dan erlenmeyer, angka hasil
f, ax = kanvas()
# meja
ax.plot([0.3, 7.97], [0.62, 0.62], color=AB, lw=1.5)
# neraca analitik
kotak(ax, 0.55, 0.62, 2.5, 0.55, '#e6f4f6')                          # badan
kotak(ax, 0.75, 0.74, 0.95, 0.3, TUA, r=0.04, z=3)                  # layar
ax.text(1.22, 0.89, '0,5105 g', ha='center', va='center', fontsize=10, color='#7fffd4', family='Liberation Mono', zorder=4)
for i in range(3): ax.add_patch(Circle((2.15 + 0.28 * i, 0.89), 0.08, fc=MU, ec=TUA, lw=0.8, zorder=3))
kotak(ax, 0.7, 1.17, 2.2, 1.75, '#f3fbfc', ec=UT, lw=1.2, r=0.05, alpha=0.9)   # pelindung angin kaca
ax.plot([1.8, 1.8], [1.17, 2.92], color=UT, lw=0.8, alpha=0.6)
ax.add_patch(Ellipse((1.8, 1.33), 1.0, 0.12, fc=AB, ec=TUA, lw=1, zorder=4))   # piringan
kotak(ax, 1.55, 1.38, 0.5, 0.55, '#fdfdfd', ec=TUA, lw=1.1, r=0.04, z=5)      # botol timbang
ax.add_patch(Rectangle((1.58, 1.4), 0.44, 0.22, fc='#f6e6b8', ec='none', zorder=6))
ax.add_patch(Rectangle((1.5, 1.93), 0.6, 0.1, fc=TUA, ec='none', zorder=6))
ax.text(1.8, 3.15, 'menimbang', ha='center', fontsize=11, **F)
# panah 1
ax.add_patch(FancyArrowPatch((3.25, 1.9), (4.05, 1.9), arrowstyle='-|>', mutation_scale=18, color=EM, lw=2.5))
# statif + buret
ax.plot([4.55, 4.55], [0.62, 4.15], color=AB, lw=3); ax.plot([4.25, 4.85], [0.62, 0.62], color=AB, lw=5)
ax.plot([4.55, 5.25], [3.25, 3.25], color=AB, lw=2.5)
bx = 5.3
ax.add_patch(Rectangle((bx - 0.09, 1.95), 0.18, 2.2, fc='#f3fbfc', ec=TUA, lw=1.1, zorder=3))
ax.add_patch(Rectangle((bx - 0.07, 1.95), 0.14, 1.35, fc=MU, ec='none', zorder=4))
for i in range(12): ax.plot([bx - 0.09, bx - 0.02], [4.05 - i * 0.18] * 2, color=TUA, lw=0.6, zorder=5)
ax.add_patch(Rectangle((bx - 0.2, 1.82), 0.4, 0.1, fc=EM, ec=TUA, lw=0.8, zorder=5))
ax.add_patch(Polygon([[bx - 0.04, 1.82], [bx + 0.04, 1.82], [bx, 1.62]], fc='#f3fbfc', ec=TUA, lw=0.8, zorder=5))
ax.add_patch(Ellipse((bx, 1.47), 0.07, 0.1, fc=MU, ec=UT, lw=0.6, zorder=5))   # tetes
# erlenmeyer berwarna merah muda (titik akhir fenolftalein)
ax.add_patch(Polygon([[bx - 0.12, 1.38], [bx + 0.12, 1.38], [bx + 0.12, 1.15], [bx + 0.55, 0.64], [bx - 0.55, 0.64], [bx - 0.12, 1.15]], fc='#f3fbfc', ec=TUA, lw=1.2, zorder=3))
ax.add_patch(Polygon([[bx - 0.3, 0.94], [bx + 0.3, 0.94], [bx + 0.53, 0.66], [bx - 0.53, 0.66]], fc=PINK, ec='none', alpha=0.75, zorder=4))
for k, a in [(1.0, .25), (0.6, .35)]: ax.add_patch(Ellipse((bx, 0.8), 1.3 * k, 0.4 * k, fc=PINK, ec='none', alpha=a * 0.4, zorder=2))
ax.text(4.95, 4.35, 'menitrasi', ha='center', fontsize=11, **F)
# panah 2
ax.add_patch(FancyArrowPatch((6.0, 1.9), (6.6, 1.9), arrowstyle='-|>', mutation_scale=18, color=EM, lw=2.5))
# kartu hasil
kotak(ax, 6.65, 1.25, 1.45, 1.35, '#fffaf0', ec=EM, lw=1.6, r=0.1)
ax.text(7.375, 2.2, 'kadar Fe', ha='center', fontsize=9.5, **F)
ax.text(7.375, 1.78, '35,24 %', ha='center', fontsize=15, fontweight='bold', family='Liberation Sans', color=UT)
ax.text(7.375, 1.45, '± 0,05 %', ha='center', fontsize=10, **F)
ax.text(7.375, 3.0, 'angka yang\ndapat dipercaya', ha='center', fontsize=10.5, **F)
ax.text(W / 2, 4.65, 'dari sampel sampai angka', ha='center', fontsize=14, fontweight='bold', family='Liberation Sans', color=TUA)
simpan(1, f, 'Dari penimbangan kita tahu massa sampel. Volume titran yang diperlukan hingga titik akhir membantu kita menghitung massa besi di dalamnya. Perbandingan kedua massa itu memberi kadar besi.')
print('ok1')

# Bab 2: dari ulangan sampai keputusan — titik-titik ulangan, kurva normal, selang kepercayaan
f, ax = kanvas()
ax.text(W / 2, 4.65, 'dari ulangan sampai keputusan', ha='center', fontsize=14, fontweight='bold', family='Liberation Sans', color=TUA)
# kiri: lima tabung/hasil ulangan sebagai titik pada garis bilangan
x0, x1, y0 = 0.45, 2.85, 1.2
ax.plot([x0, x1], [y0, y0], color=TUA, lw=1.3)
for i, v in enumerate(np.linspace(35.0, 35.2, 5)):
    xx = x0 + (v - 34.95) / 0.3 * (x1 - x0)
    ax.plot([xx, xx], [y0 - 0.06, y0 + 0.06], color=TUA, lw=0.9)
    ax.text(xx, y0 - 0.25, f'{v:.2f}'.replace('.', ','), ha='center', fontsize=7.5, **F)
data = sorted([35.08, 35.12, 35.03, 35.15, 35.09])
for i, v in enumerate(data):
    xx = x0 + (v - 34.95) / 0.3 * (x1 - x0)
    # tabung reaksi kecil di atas titik
    yb = 1.85 + 0.5 * (i % 2)
    kotak(ax, xx - 0.09, yb, 0.18, 0.8, '#f3fbfc', ec=TUA, lw=1, r=0.06, z=3 + i)
    ax.add_patch(Rectangle((xx - 0.07, yb + 0.03), 0.14, 0.38, fc=PINK, ec='none', alpha=0.9, zorder=3 + i))
    ax.add_patch(FancyArrowPatch((xx, yb - 0.05), (xx, y0 + 0.12), arrowstyle='-|>', mutation_scale=9, color=UT, lw=1, ls=(0, (2, 2))))
    ax.add_patch(Circle((xx, y0), 0.075, fc=UT, ec=TUA, lw=0.8, zorder=5))
ax.text((x0 + x1) / 2, 3.35, 'lima ulangan', ha='center', fontsize=11, **F)
ax.text((x0 + x1) / 2, 0.55, 'kadar Fe (%)', ha='center', fontsize=9, **F)
# panah 1
ax.add_patch(FancyArrowPatch((3.05, 2.0), (3.65, 2.0), arrowstyle='-|>', mutation_scale=18, color=EM, lw=2.5))
# tengah: kurva normal dengan histogram dan selang
cx, base, sc = 4.85, 1.0, 1.0
xs = np.linspace(-3, 3, 200)
ys = np.exp(-xs ** 2 / 2)
ax.fill_between(cx + xs * 0.42 * sc, base, base + ys * 2.2, color=MU, alpha=0.35, lw=0)
ax.plot(cx + xs * 0.42 * sc, base + ys * 2.2, color=UT, lw=2)
for b, h in zip(np.arange(-2.5, 3, 1.0), [0.12, 0.6, 1.0, 0.62, 0.15, 0.03]):
    ax.add_patch(Rectangle((cx + (b - 0.5) * 0.42, base), 0.42, h * 2.05, fc='none', ec=TUA, lw=0.8, alpha=0.6))
ax.plot([cx - 1.4, cx + 1.4], [base, base], color=TUA, lw=1.3)
ax.plot([cx, cx], [base, base + 2.35], color=EM, lw=1.6, ls='--')
ax.text(cx, base + 2.5, 'μ', ha='center', fontsize=13, fontstyle='italic', **F)
ax.add_patch(FancyArrowPatch((cx - 0.82, base - 0.25), (cx + 0.82, base - 0.25), arrowstyle='<|-|>', mutation_scale=10, color=TUA, lw=1.2))
ax.text(cx, base - 0.52, '95 % hasil: μ ± 2σ', ha='center', fontsize=8.5, **F)
ax.text(cx, 3.95, 'sebaran', ha='center', fontsize=11, **F)
# panah 2
ax.add_patch(FancyArrowPatch((6.05, 2.0), (6.6, 2.0), arrowstyle='-|>', mutation_scale=18, color=EM, lw=2.5))
# kanan: kartu keputusan
kotak(ax, 6.65, 1.15, 1.45, 1.6, '#fffaf0', ec=EM, lw=1.6, r=0.1)
ax.text(7.375, 2.45, 'rerata', ha='center', fontsize=9.5, **F)
ax.text(7.375, 2.05, '35,09 %', ha='center', fontsize=15, fontweight='bold', family='Liberation Sans', color=UT)
ax.text(7.375, 1.72, '± 0,06 %', ha='center', fontsize=10, **F)
ax.text(7.375, 1.35, 'acuan 35,24 %', ha='center', fontsize=8, **F)
ax.text(7.375, 3.25, 'ada bias\nnyata?', ha='center', fontsize=10.5, **F)
simpan(2, f, 'Rerata lima hasil pengukuran kadar besi lebih rendah daripada nilai acuan. Untuk menilai apakah selisih itu dapat dijelaskan oleh variasi acak, kita perlu melihat seberapa jauh hasil ulangan tersebar.')
print('ok2')

# Bab 3: dari lahan sampai kartu kendali — petak berlapis, kurva kalibrasi, kartu kendali
f, ax = kanvas()
ax.text(W / 2, 4.65, 'dari lahan sampai kartu kendali', ha='center', fontsize=14, fontweight='bold', family='Liberation Sans', color=TUA)
# kiri: petak lahan dua lapis dengan titik sampling acak
kotak(ax, 0.4, 1.0, 2.45, 2.6, '#eef7ef', ec=TUA, lw=1.3, r=0.05)
kotak(ax, 0.4, 2.95, 2.45, 0.65, '#f6e6b8', ec=TUA, lw=1.3, r=0.05, z=3)
ax.plot([0.4, 2.85], [3.75, 3.75], color=AB, lw=4)
ax.text(1.62, 3.88, 'jalan', ha='center', fontsize=8.5, **F)
rng = np.random.default_rng(3)
for x, y in zip(rng.uniform(0.6, 2.65, 4), rng.uniform(3.05, 3.5, 4)): ax.add_patch(Circle((x, y), 0.07, fc=EM, ec=TUA, lw=0.8, zorder=5))
for x, y in zip(rng.uniform(0.6, 2.65, 5), rng.uniform(1.15, 2.8, 5)): ax.add_patch(Circle((x, y), 0.07, fc=UT, ec=TUA, lw=0.8, zorder=5))
ax.text(2.75, 3.25, 'A', ha='right', fontsize=9, fontweight='bold', family='Liberation Sans', color=TUA, zorder=6)
ax.text(2.75, 1.1, 'B', ha='right', fontsize=9, fontweight='bold', family='Liberation Sans', color=TUA, zorder=6)
ax.text(1.62, 0.6, 'sampling berlapis', ha='center', fontsize=11, **F)
ax.add_patch(FancyArrowPatch((3.0, 2.2), (3.45, 2.2), arrowstyle='-|>', mutation_scale=18, color=EM, lw=2.5))
# tengah: kurva kalibrasi
x0, y0, w, h = 3.75, 1.1, 1.9, 2.4
ax.plot([x0, x0 + w], [y0, y0], color=TUA, lw=1.3); ax.plot([x0, x0], [y0, y0 + h], color=TUA, lw=1.3)
xs = np.linspace(0.1, 0.9, 5); ys = 0.05 + 0.95 * xs + np.array([0.02, -0.015, 0.01, -0.02, 0.012])
ax.plot([x0, x0 + w], [y0 + 0.05 * h, y0 + (0.05 + 0.95) * h], color=UT, lw=2)
for a, b in zip(xs, ys): ax.add_patch(Circle((x0 + a * w, y0 + b * h), 0.065, fc='white', ec=TUA, lw=1.1, zorder=5))
ys0 = 0.44; xsa = (ys0 - 0.05) / 0.95
ax.plot([x0, x0 + xsa * w], [y0 + ys0 * h] * 2, color=EM, lw=1.4, ls='--'); ax.plot([x0 + xsa * w] * 2, [y0, y0 + ys0 * h], color=EM, lw=1.4, ls='--')
ax.add_patch(Circle((x0 + xsa * w, y0 + ys0 * h), 0.08, fc=EM, ec=TUA, lw=1, zorder=6))
ax.text(x0 + w / 2, 0.75, 'konsentrasi', ha='center', fontsize=8.5, **F)
ax.text(x0 - 0.12, y0 + h / 2, 'sinyal', ha='right', va='center', rotation=90, fontsize=8.5, **F)
ax.text(x0 + w / 2, 3.85, 'kalibrasi', ha='center', fontsize=11, **F)
ax.add_patch(FancyArrowPatch((5.85, 2.2), (6.25, 2.2), arrowstyle='-|>', mutation_scale=18, color=EM, lw=2.5))
# kanan: kartu kendali
x0, w = 6.35, 1.65; yc = 2.3
for d, c, ls in [(0, TUA, '-'), (0.45, EM, '--'), (-0.45, EM, '--'), (0.7, PINK, '-'), (-0.7, PINK, '-')]:
    ax.plot([x0, x0 + w], [yc + d] * 2, color=c, lw=1.1 if d else 1.4, ls=ls)
vals = [0.1, -0.2, 0.25, -0.05, 0.15, -0.3, 0.05, 0.3, -0.1, 0.2]
px = np.linspace(x0 + 0.1, x0 + w - 0.1, len(vals))
ax.plot(px, yc + np.array(vals), color=UT, lw=1.3)
for a, b in zip(px, vals): ax.add_patch(Circle((a, yc + b), 0.045, fc=UT, ec=TUA, lw=0.6, zorder=5))
ax.text(x0 + w / 2, 3.85, 'jaminan mutu', ha='center', fontsize=11, **F)
ax.text(x0 + w / 2, 1.2, 'terkendali', ha='center', fontsize=9.5, color=UT, family='Liberation Sans')
simpan(3, f, 'Sampel dari kedua bagian lahan perlu mewakili lahan yang kita teliti. Kurva kalibrasi menghubungkan sinyal dengan konsentrasi, sedangkan kartu kendali membantu kita memantau kestabilan pengukuran.')
print('ok3')

# Bab 4: kesetimbangan dalam gelas — endapan dan ion, Q lawan K, skala pH
f, ax = kanvas()
ax.text(W / 2, 4.65, 'kesetimbangan dalam satu gelas', ha='center', fontsize=14, fontweight='bold', family='Liberation Sans', color=TUA)
ax.plot([0.3, 7.97], [0.62, 0.62], color=AB, lw=1.5)
# kiri: gelas kimia dengan endapan dan ion
gx, gw, gh = 0.7, 2.1, 2.9
ax.add_patch(Rectangle((gx, 0.62), gw, gh, fc='#f3fbfc', ec=TUA, lw=1.4, zorder=2))
ax.add_patch(Rectangle((gx + 0.03, 0.64), gw - 0.06, 2.3, fc=MU, ec='none', alpha=0.45, zorder=3))
ax.plot([gx + 0.03, gx + gw - 0.03], [2.94, 2.94], color=UT, lw=1)
ax.add_patch(Ellipse((gx + gw / 2, 0.78), 1.6, 0.28, fc='white', ec=TUA, lw=1, zorder=4))
for i in range(9): ax.add_patch(Circle((gx + 0.45 + 0.15 * i, 0.82 + 0.05 * (i % 2)), 0.06, fc='#e8e8e8', ec=TUA, lw=0.5, zorder=5))
for x,y in [(1.04,2.58),(1.87,2.64),(2.46,2.21),(1.41,2.13),(1.03,1.66),(2.16,1.79),(2.51,1.29)]:
    ax.add_patch(Circle((x, y), 0.11, fc=EM, ec=TUA, lw=0.8, zorder=5)); ax.text(x, y, '+', ha='center', va='center', fontsize=8, color=TUA, zorder=6)
for x,y in [(1.44,2.66),(2.36,2.67),(1.98,2.22),(1.03,2.11),(1.67,1.79),(1.06,1.27),(2.56,1.74)]:
    ax.add_patch(Circle((x, y), 0.11, fc=UT, ec=TUA, lw=0.8, zorder=5)); ax.text(x, y, '−', ha='center', va='center', fontsize=8, color='white', zorder=6)
ax.add_patch(FancyArrowPatch((gx + gw / 2 - 0.25, 1.0), (gx + gw / 2 - 0.25, 1.45), arrowstyle='-|>', mutation_scale=10, color=TUA, lw=1, zorder=7))
ax.add_patch(FancyArrowPatch((gx + gw / 2 + 0.25, 1.45), (gx + gw / 2 + 0.25, 1.0), arrowstyle='-|>', mutation_scale=10, color=TUA, lw=1, zorder=7))
ax.text(gx + gw / 2, 3.85, 'larut dan mengendap', ha='center', fontsize=11, **F)
# tengah: jungkat-jungkit Q dan K
cx = 4.3
ax.add_patch(Polygon([[cx - 0.25, 0.62], [cx + 0.25, 0.62], [cx, 1.1]], fc=AB, ec=TUA, lw=1, zorder=3))
th = np.deg2rad(12); L = 0.95
xa, ya = cx - L * np.cos(th), 1.1 - L * np.sin(th); xb, yb = cx + L * np.cos(th), 1.1 + L * np.sin(th)
ax.plot([xa, xb], [ya, yb], color=TUA, lw=3, zorder=4)
kotak(ax, xa - 0.3, ya + 0.02, 0.6, 0.5, '#fffaf0', ec=EM, lw=1.4, r=0.06, z=5)
ax.text(xa, ya + 0.27, 'Q', ha='center', va='center', fontsize=15, fontstyle='italic', family='Liberation Sans', color=TUA, zorder=6)
kotak(ax, xb - 0.3, yb + 0.02, 0.6, 0.5, '#e6f4f6', ec=UT, lw=1.4, r=0.06, z=5)
ax.text(xb, yb + 0.27, 'K', ha='center', va='center', fontsize=15, fontstyle='italic', family='Liberation Sans', color=TUA, zorder=6)
ax.text(cx, 3.1, 'Q > K', ha='center', fontsize=13, fontstyle='italic', family='Liberation Sans', color=TUA)
ax.text(cx, 2.7, 'larutan lewat jenuh\npengendapan diunggulkan', ha='center', va='top', fontsize=9, **F)
ax.text(cx, 3.85, 'reaksi pelarutan', ha='center', fontsize=11, **F)
# kanan: skala pH
x0, x1, yy = 5.95, 7.95, 1.9
cm = matplotlib.colormaps['RdYlBu'] if hasattr(matplotlib, 'colormaps') else plt.get_cmap('RdYlBu')
for i in range(14):
    ax.add_patch(Rectangle((x0 + i * (x1 - x0) / 14, yy), (x1 - x0) / 14, 0.45, fc=cm(i / 13), ec='white', lw=0.6, zorder=3))
for v in (0, 7, 14):
    xx = x0 + v * (x1 - x0) / 14; ax.plot([xx, xx], [yy - 0.08, yy], color=TUA, lw=1); ax.text(xx, yy - 0.3, str(v), ha='center', fontsize=9, **F)
ax.text(x0 - 0.08, yy + 0.2, 'asam', ha='right', fontsize=9, **F); ax.text(x1 - 0.05, yy + 0.7, 'basa', ha='right', fontsize=9, **F)
xm = x0 + 2.88 * (x1 - x0) / 14
ax.add_patch(FancyArrowPatch((xm, yy + 1.2), (xm, yy + 0.5), arrowstyle='-|>', mutation_scale=12, color=TUA, lw=1.3))
ax.text(xm, yy + 1.28, 'cuka encer', ha='center', fontsize=8.5, **F)
ax.text((x0 + x1) / 2, 3.85, 'pH pada 25 °C', ha='center', fontsize=11, **F)
ax.text((x0 + x1) / 2, 1.05, 'pH = −log a(H$^{+}$)', ha='center', fontsize=10, **F)
simpan(4, f, 'Ion dapat berpindah antara kristal dan larutan dalam kedua arah. Jika Q pelarutan melebihi K, pertumbuhan kristal diunggulkan. Skala pH menunjukkan bagaimana kita menyatakan aktivitas H⁺.')
print('ok4')
