#!/usr/bin/env python3
# Sampul depan & belakang Kimia Analitik 1 Edisi 1 + gambar: kurva titrasi bercahaya.
import os, re, glob, numpy as np, matplotlib
matplotlib.use('Agg'); import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap
E = os.path.dirname(os.path.abspath(__file__)); R = os.path.dirname(E); K = f'{E}/_kerja'; os.makedirs(K, exist_ok=True)
JUDUL = [re.match(r'# Bab (\d+) (.*)', open(sorted(glob.glob(f'{d}/[a-z]-*.md'))[0]).readline()).groups() for d in sorted(glob.glob(f'{R}/bab[0-9][0-9]'))]
CM = LinearSegmentedColormap.from_list('g', [(0, (0.08, 0.05, 0.2, 0)), (0.35, (0.36, 0.25, 0.75, 0.5)), (0.7, (0.36, 0.88, 0.9, 0.85)), (1, (1, 1, 1, 1))])
def latar(nama, cx, cy, sk, redup=1.0, w=8.27, h=11.69):
    X, Y = np.meshgrid(np.linspace(0, w, int(w * 130)), np.linspace(h, 0, int(h * 130)))
    u, v = (X - cx) / sk, (Y - cy) / sk; psi = 0
    for k in range(3):
        a = 2 * np.pi * k / 3 + 0.2; psi = psi + np.exp(1j * 4.0 * (u * np.cos(a) + v * np.sin(a)))
    I = abs(psi) ** 2 / 9; env = np.exp(-(u ** 2 + v ** 2) / 9.0)
    d = (I ** 1.6) * env
    f = plt.figure(figsize=(w, h), dpi=200); ax = f.add_axes([0, 0, 1, 1]); ax.axis('off')
    ax.imshow(CM(np.clip(d / d.max(), 0, 1) ** 0.6) * [1, 1, 1, redup], extent=[0, w, 0, h], interpolation='bicubic')
    t = np.linspace(0, 2 * np.pi, 7) + np.pi / 6
    for rr, al in [(2.2, .35), (3.4, .18)]:
        for k2, a2 in [(6, .05), (2.5, .2), (1, 1)]: ax.plot(cx + rr * np.cos(t), cy + rr * np.sin(t), color='#e9b949', lw=0.8 * k2, alpha=al * a2 * redup)
    ax.set_xlim(0, w); ax.set_ylim(0, h); f.savefig(f'{K}/{nama}', transparent=True); plt.close(f)
# Ilustrasi panel: kurva titrasi bercahaya (pH lawan volume) dengan tetes titran yang jatuh,
# riak di permukaan, dan butir cahaya di latar.
f = plt.figure(figsize=(6.7, 6.2), dpi=220); ax = f.add_axes([0, 0, 1, 1]); ax.axis('off')
ax.set_xlim(-4.8, 4.8); ax.set_ylim(-4.45, 4.45); ax.set_aspect('equal')
# kisi halus seperti kertas grafik
for v in np.arange(-4, 4.01, 0.8):
    ax.plot([v, v], [-3.6, 2.6], color='#9ad6de', lw=0.5, alpha=0.12); ax.plot([-4.0, 4.0], [v * 0.775 - 0.5, v * 0.775 - 0.5], color='#9ad6de', lw=0.5, alpha=0.12)
# kurva titrasi asam kuat 0,1 M oleh basa kuat 0,1 M (dihitung), dipetakan ke panel
Vb = np.linspace(0, 50, 1200); Ca, Va, Cb = 0.1, 25.0, 0.1
d = (Cb * Vb - Ca * Va) / (Va + Vb); H = (-d + np.sqrt(d ** 2 + 4e-14)) / 2; pH = -np.log10(H)
X = -4.0 + Vb / 50 * 8.0; Y = -3.6 + pH / 14 * 6.2
for k2, a2 in [(9, .05), (5, .10), (2.6, .25), (1.3, 1)]:
    ax.plot(X, Y, color='#e9b949' if k2 < 2 else '#f6d77a', lw=k2, alpha=a2, solid_capstyle='round', zorder=3)
xe = -4.0 + 25 / 50 * 8.0; ye = -3.6 + 7 / 14 * 6.2
for r, a2 in [(0.9, .06), (0.55, .12), (0.3, .25)]: ax.add_patch(plt.Circle((xe, ye), r, color='#fbe7a1', alpha=a2, lw=0, zorder=2))
ax.add_patch(plt.Circle((xe, ye), 0.11, color='white', zorder=4))
# tetes titran jatuh di atas titik ekuivalen, dengan riak
for k, (yy, rr) in enumerate([(3.55, .16), (3.05, .12)]):
    ax.add_patch(matplotlib.patches.Ellipse((xe, yy), rr * 1.5, rr * 2.1, color='#9ad6de', alpha=.9 - .3 * k, zorder=4))
    for k2, a2 in [(3, .06), (2, .12)]: ax.add_patch(matplotlib.patches.Ellipse((xe, yy), rr * 1.5 * k2, rr * 2.1 * k2, color='#9ad6de', alpha=a2, lw=0, zorder=3))
for r, a2 in [(0.5, .5), (1.0, .3), (1.6, .15)]:
    ax.add_patch(matplotlib.patches.Ellipse((xe, 2.6), 2 * r, 0.5 * r, fill=False, ec='#9ad6de', lw=1.2, alpha=a2, zorder=3))
rng = np.random.default_rng(7)
for _ in range(60):
    x, y = rng.uniform(-4.6, 4.6), rng.uniform(-4.3, 4.3); r = rng.uniform(4, 14)
    if abs(x) < 4.1 and -3.8 < y < 3.9: continue
    for k, a2 in [(8, .03), (3, .1), (1, .5)]: ax.scatter(x, y, s=r * k, color='#d9f3f5', alpha=a2, lw=0)
f.savefig(f'{K}/sampul-latar.png', transparent=True); plt.close(f)
daftar = ''.join(f'<li><b>{n}</b>{t}</li>' for n, t in JUDUL)
open(f'{K}/sampul.html', 'w').write(f'''<!doctype html><html><head><meta charset="utf-8"><style>
@page{{size:A4;margin:0}} body{{margin:0;font-family:Inter,sans-serif}}
.pg{{width:210mm;height:297mm;position:relative;overflow:hidden;break-after:page;color:#0b3a44;background:#f7fcfc}}
.bar{{position:absolute;left:0;top:0;bottom:0;width:9mm;background:#0b3a44}}
.ed{{position:absolute;top:24mm;left:22mm;font-size:9pt;letter-spacing:3px;font-weight:800;color:#b9801a}}
.pen{{position:absolute;top:24mm;right:18mm;font-size:9pt;font-weight:800;letter-spacing:6px;color:#0b3a44}}
.jd{{position:absolute;top:36mm;left:20mm;font-size:54pt;font-weight:900;line-height:.88;letter-spacing:-1px;color:#0b3a44}}
.jd span{{color:#13808f}}
.sb{{position:absolute;top:77mm;left:22mm;width:130mm;font-size:13pt;line-height:1.45;color:#3d6b73;border-top:.6mm solid #e9b949;padding-top:4mm}}
.panel{{position:absolute;left:22mm;right:18mm;top:98mm;bottom:22mm;background:radial-gradient(ellipse at 50% 55%,#17606c 0%,#0e4550 55%,#072a31 100%)}}
.panel img{{position:absolute;left:4%;top:5%;width:92%;height:90%;object-fit:contain}}
.ln{{position:absolute;bottom:22mm;left:22mm;width:40mm;height:.7mm;background:#e9b949}}
.pers{{position:absolute;right:6mm;bottom:4mm;font-family:Caladea,serif;font-style:italic;font-size:13pt;color:rgba(210,240,244,.85)}}
.blk .isi{{position:absolute;top:24mm;left:22mm;right:20mm}}
.blk h2{{font-size:18pt;font-weight:900;margin:0 0 6mm 0;text-transform:uppercase;letter-spacing:1.5px;line-height:1.2;color:#0b3a44}} .blk h2 span{{color:#13808f}}
.blk p{{font-size:10.5pt;line-height:1.6;color:#1f3438;margin:0 0 3.5mm 0;font-family:Caladea,serif}}
.blk ul{{list-style:none;padding:0;margin:8mm 0 0 0;columns:2;column-gap:10mm;font-size:9.2pt;border-top:.5mm solid #0b3a44;padding-top:5mm;color:#1f3438}}
.blk li{{margin:0 0 2.2mm 0;padding-left:8mm;text-indent:-8mm;break-inside:avoid}} .blk li b{{display:inline-block;width:8mm;text-indent:0;color:#b9801a}}
.tp{{position:absolute;left:22mm;right:20mm;bottom:22mm;background:#eef8f9;padding:5mm 6mm;font-family:Caladea,serif;font-size:10pt;line-height:1.55;color:#1f3438}}
.tp b{{font-family:Inter,sans-serif;font-size:8.5pt;letter-spacing:2px;color:#13808f;display:block;margin-bottom:1.5mm}}
</style></head><body>
<div class="pg"><div class="bar"></div><div class="ed">EDISI PERTAMA (CETAK COBA)</div><div class="pen">SEPTIAN ANUGRAH DWI PUTRA</div>
<div class="jd">KIMIA<br><span>ANALITIK 1</span></div>
<div class="sb">Dasar Analisis dan Pemisahan · dari sampel sampai angka yang dapat dipercaya</div>
<div class="panel"><img src="sampul-latar.png"></div></div>
<div class="pg blk"><div class="bar"></div><div class="isi"><h2>Berapa banyak, <span>dan seberapa yakin?</span></h2>
<p>Buku ini membahas dasar kimia analitik dan pemisahan: bagaimana sebuah pertanyaan tentang bahan diubah menjadi angka yang dapat dipercaya, dari pengambilan sampel, kesetimbangan dalam larutan, analisis kualitatif, gravimetri dan titrasi, sampai ekstraksi dan kromatografi.</p>
<p>Setiap prosedur diturunkan dari kesetimbangan, stoikiometri, dan statistika, bukan dihafal. Setiap contoh dibuka dengan perkiraan kasar dan ditutup dengan uji akal sehat; kotak <i>Otak-atik</i> mengubah satu syarat dan menanyakan akibatnya, dan kotak <i>Jejak ilmuwan</i> menceritakan cara para analis besar memecahkan masalah nyata.</p>
<p>Setiap bab ditutup dengan ringkasan, pertanyaan konsep, soal beserta jawabannya, pembahasan soal terpilih, dan bacaan lanjut. Buku ini berjalan beriringan dengan <i>Termodinamika Kimia</i> dan <i>Kimia Anorganik 1</i>.</p>
<ul>{daftar}</ul></div>
<div class="tp"><b>TENTANG PENYUSUN</b><b style="color:#0b3a44;letter-spacing:.5px;font-size:11pt">Septian Anugrah Dwi Putra</b>Mahasiswa S1 Kimia, Universitas Negeri Surabaya. Penyusun <i>Fisika Umum</i>, <i>Kimia Kuantum</i>, <i>Termodinamika Kimia</i>, <i>Kimia Organik 1</i>, dan <i>Kimia Anorganik 1</i>; buku ini disusun untuk mata kuliah Dasar-dasar Kimia Analisis dan Dasar-dasar Pemisahan Kimia.</div></div>
</body></html>''')
