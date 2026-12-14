"""Gambar 17.5 elektrodialisis (gaya buku). Menggantikan bagian elektrodialisis di audit/akun-B/gambar17.py."""
from pathlib import Path
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Ellipse, FancyBboxPatch
root = Path(__file__).resolve().parents[2] / 'bab17' / 'fig'
TUA, BIRU, MUDA, JG, JGT, HIJ = '#0e2748', '#1b75bc', '#7fc0f0', '#f0a060', '#b5541c', '#1a8a6a'
plt.rcParams.update({'font.family': 'Liberation Sans', 'font.size': 11, 'text.color': TUA})
f, a = plt.subplots(figsize=(9.6, 4.9)); a.axis('off'); a.set(xlim=(-1.25, 4.25), ylim=(-1.35, 3.75)); a.set_aspect('auto')
y0, y1 = 0, 2.9
# bilik
isi = {(-1, 0): '#e8f2fa', (0, 1): '#cfe5f6', (1, 2): '#f4fafe', (2, 3): '#cfe5f6', (3, 4): '#e8f2fa'}
for (xa, xb), c in isi.items():
    a.add_patch(Rectangle((xa, y0), xb - xa, y1 - y0, fc=c, ec='none', zorder=0))
a.add_patch(Rectangle((-1, y0), 5, y1 - y0, fc='none', ec=TUA, lw=1.6, zorder=6))
# elektrode
for x, t, s in [(-.78, 'Anode (+)', '+'), (3.78, 'Katode (−)', '−')]:
    a.add_patch(Rectangle((x - .07, .25), .14, 2.4, fc='#8a96a3', ec=TUA, lw=1, zorder=5))
    a.text(x, 3.05, t, ha='center', va='bottom', fontsize=10.5, weight='bold')
    a.text(x, 1.45, s, ha='center', va='center', color='white', fontsize=13, weight='bold', zorder=7)
a.plot([-.78, -.78, 3.78, 3.78], [3.32, 3.6, 3.6, 3.32], color=TUA, lw=1.3)
a.add_patch(FancyBboxPatch((1.2, 3.48), .6, .24, boxstyle='round,pad=0.02', fc='#fff4e8', ec=TUA, lw=1, zorder=5))
a.text(1.5, 3.6, 'sumber DC', ha='center', va='center', fontsize=9.5, zorder=6)
# membran
for i in range(4):
    k = i % 2 == 0
    c = TUA if k else HIJ
    a.add_patch(Rectangle((i - .045, y0), .09, y1 - y0, fc=c, ec='none', zorder=4))
    for yy in (.45, 1.15, 1.85, 2.55):
        a.text(i, yy, '−' if k else '+', color='white', ha='center', va='center', fontsize=10, weight='bold', zorder=5)
    a.text(i, -.2, 'K' if k else 'A', color=c, ha='center', va='top', fontsize=12, weight='bold')
def ion(x, y, q):
    c = BIRU if q > 0 else JGT
    a.add_patch(Ellipse((x, y), .2, .2 * 1.82, fc=c, ec='white', lw=1, zorder=8))
    a.text(x, y, '+' if q > 0 else '−', color='white', ha='center', va='center', fontsize=10, weight='bold', zorder=9)
def panah(x0, x1, y, q, ls='-'):
    c = BIRU if q > 0 else JGT
    a.annotate('', (x1, y), (x0, y), arrowprops=dict(arrowstyle='-|>', lw=2, color=c, mutation_scale=14, ls=ls), zorder=7)
# bilik tengah: ion keluar menembus membran yang sesuai
ion(1.3, 1.95, +1); panah(1.42, 2.3, 1.95, +1)
ion(1.7, 1.0, -1); panah(1.58, .7, 1.0, -1)
# ion dari bilik luar ikut masuk ke bilik pekat
ion(-.38, 1.95, +1); panah(-.26, .3, 1.95, +1)
ion(3.38, 1.0, -1); panah(3.26, 2.7, 1.0, -1)
# di bilik pekat, ion tertahan oleh membran berikutnya
def tahan(x, y, q, xb):
    ion(x, y, q); c = BIRU if q > 0 else JGT
    a.annotate('', (xb, y), (x + (.12 if xb > x else -.12), y), arrowprops=dict(arrowstyle='-[', lw=1.6, color=c, mutation_scale=7), zorder=7)
tahan(2.55, 2.35, +1, 2.9); tahan(.45, .55, -1, .1)
a.text(2.55, 2.0, 'tertahan', color=BIRU, fontsize=8.5, ha='center', va='top')
a.text(.45, .9, 'tertahan', color=JGT, fontsize=8.5, ha='center', va='bottom')
for xc, t in [(.5, 'pekat'), (1.5, 'diluat'), (2.5, 'pekat')]:
    a.text(xc, 2.7, t, ha='center', fontsize=10.5, weight='bold')
# aliran keluar
for xc, t, c in [(.5, 'air lebih asin', JGT), (1.5, 'air tawar', BIRU), (2.5, 'air lebih asin', JGT)]:
    a.annotate('', (xc, -.78), (xc, -.32), arrowprops=dict(arrowstyle='-|>', lw=1.6, color=c, mutation_scale=12))
    a.text(xc, -.86, t, ha='center', va='top', color=c, fontsize=9.5)
a.text(-1, -1.3, 'K  membran penukar kation (muatan tetap −)', color=TUA, fontsize=9.5, va='bottom')
a.text(4, -1.3, 'A  membran penukar anion (muatan tetap +)', color=HIJ, fontsize=9.5, va='bottom', ha='right')
f.tight_layout(pad=.2); f.savefig(root / 'elektrodialisis.png', dpi=220); plt.close(f)
