#!/usr/bin/env python3
# Sampul depan & belakang Bengkel Ilmuwan Jilid 1. Gambar panel: bandul berstrobo yang jejaknya menjadi gelombang,
# gelombang melewati celah ganda dan membentuk pola terang-gelap (dari satu ayunan sampai cahaya).
import os, re, sys, numpy as np, matplotlib
matplotlib.use('Agg'); import matplotlib.pyplot as plt
E = os.path.dirname(os.path.abspath(__file__)); R = os.path.dirname(E); K = f'{E}/_kerja'; os.makedirs(K, exist_ok=True)
nbab = sys.argv[1] if len(sys.argv) > 1 else '?'
# daftar bab rencana dari RENCANA.md
RENC = []
for l in open(f'{R}/RENCANA.md'):
    m = re.match(r'\| (I|II|III) \| (\d+) (.*?) \|', l)
    if m: RENC.append((m.group(2), m.group(3).strip()))
def glow(ax, x, y, c, lw, z=2, a0=1.0):
    for k, a in [(8, .04), (4, .09), (2, .25), (1, 1)]:
        ax.plot(x, y, color=c, lw=lw * k, alpha=a * a0, solid_capstyle='round', zorder=z)
f = plt.figure(figsize=(6.7, 6.6), dpi=220); ax = f.add_axes([0, 0, 1, 1]); ax.axis('off'); ax.set_xlim(0, 6.7); ax.set_ylim(0, 6.6)
# bandul berstrobo di kiri atas
px, py, L, th0 = 1.35, 6.15, 2.0, np.deg2rad(30)
glow(ax, [px - .45, px + .45], [py, py], '#cfe6ea', 1.2)
for i, t in enumerate(np.linspace(0, .5, 7)):
    th = -th0 * np.cos(2 * np.pi * t); bx, by = px + L * np.sin(th), py - L * np.cos(th)
    a = 1 if i in (0, 6) else .3
    ax.plot([px, bx], [py, by], color='#cfe6ea', lw=.7, alpha=.5 * a, zorder=3)
    for k, aa in [(5, .06), (2.6, .15), (1, 1)]:
        ax.add_patch(plt.Circle((bx, by), .11 * k, color='#f0b44c', alpha=aa * a, lw=0, zorder=4))
# jejak x-t bandul turun menjadi gelombang ke kanan
t = np.linspace(0, 1, 600)
xg = 0.45 + 3.6 * t; yg = 3.0 + .5 * np.sin(2 * np.pi * 3.2 * t)
glow(ax, xg, yg, '#8fd3df', 1.0)
# penghalang celah ganda
cx = 4.15
for y0, y1 in [(0.6, 2.7), (2.9, 3.1), (3.3, 5.4)]: glow(ax, [cx, cx], [y0, y1], '#ffffff', .9, 5, .9)
# muka gelombang melingkar dari dua celah
for r in np.arange(.25, 2.2, .3):
    for cy in (2.8, 3.2):
        a = np.linspace(-1.15, 1.15, 120)
        ax.plot(cx + r * np.cos(a), cy + r * np.sin(a), color='#8fd3df', lw=.8, alpha=.5 * (1 - r / 2.4), zorder=3)
# layar dengan pola interferensi berwarna
y = np.linspace(.6, 5.4, 500); I = np.cos(np.pi * (y - 3.0) / .42) ** 2 * np.exp(-((y - 3.0) / 1.5) ** 2)
for yy, ii in zip(y, I):
    ax.plot([6.15, 6.5], [yy, yy], color='#f0b44c', alpha=float(ii) * .95, lw=1.4, zorder=4)
    ax.plot([5.95, 6.15], [yy, yy], color='#f0b44c', alpha=float(ii) * .25, lw=1.4, zorder=4)
rng = np.random.default_rng(3)
for _ in range(40):
    xx, yy = rng.uniform(.1, 6.6), rng.uniform(.1, 6.5); s = rng.uniform(3, 10)
    if 0.3 < yy < 5.6 and 0.3 < xx < 6.5 and rng.random() < .7: continue
    for k, a2 in [(8, .03), (3, .1), (1, .5)]: ax.scatter(xx, yy, s=s * k, color='#e3f1f3', alpha=a2, lw=0)
f.savefig(f'{K}/sampul-latar.png', transparent=True); plt.close(f)
daftar = ''.join(f'<li><b>{n}</b>{t}</li>' for n, t in RENC)
open(f'{K}/sampul.html', 'w').write(f'''<!doctype html><html><head><meta charset="utf-8"><style>
@page{{size:A4;margin:0}} body{{margin:0;font-family:Inter,sans-serif}}
.pg{{width:210mm;height:297mm;position:relative;overflow:hidden;break-after:page;color:#0f3b44;background:#f8fcfc}}
.bar{{position:absolute;left:0;top:0;bottom:0;width:9mm;background:#0f3b44}}
.ed{{position:absolute;top:24mm;left:22mm;font-size:9pt;letter-spacing:6px;font-weight:800;color:#c77d1a}}
.pen{{position:absolute;top:24mm;right:18mm;font-size:9pt;font-weight:800;letter-spacing:6px;color:#0f3b44}}
.jd{{position:absolute;top:36mm;left:20mm;font-size:50pt;font-weight:900;line-height:.9;letter-spacing:-1px;color:#0f3b44}}
.jd span{{color:#1f7a8c}}
.sb{{position:absolute;top:77mm;left:22mm;width:150mm;font-size:13pt;line-height:1.45;color:#3c5a60;border-top:.6mm solid #f0b44c;padding-top:4mm}}
.sb b{{color:#0f3b44}}
.panel{{position:absolute;left:22mm;right:18mm;top:102mm;bottom:22mm;background:radial-gradient(ellipse at 50% 55%,#1f5a66 0%,#123f49 55%,#0b2a31 100%)}}
.panel img{{position:absolute;left:4%;top:4%;width:92%;height:92%;object-fit:contain}}
.blk .isi{{position:absolute;top:24mm;left:22mm;right:20mm}}
.blk h2{{font-size:18pt;font-weight:900;margin:0 0 6mm 0;text-transform:uppercase;letter-spacing:1.5px;line-height:1.2;color:#0f3b44}} .blk h2 span{{color:#1f7a8c}}
.blk p{{font-size:10.5pt;line-height:1.6;color:#1e2f33;margin:0 0 3.5mm 0;font-family:Caladea,serif}}
.blk ul{{list-style:none;padding:0;margin:8mm 0 0 0;columns:2;column-gap:10mm;font-size:9.2pt;border-top:.5mm solid #0f3b44;padding-top:5mm;color:#1e2f33}}
.blk li{{margin:0 0 2.2mm 0;padding-left:8mm;text-indent:-8mm;break-inside:avoid}} .blk li b{{display:inline-block;width:8mm;text-indent:0;color:#c77d1a}}
.tp{{position:absolute;left:22mm;right:20mm;bottom:22mm;background:#e6f2f4;padding:5mm 6mm;font-family:Caladea,serif;font-size:10pt;line-height:1.55;color:#1e2f33}}
.tp b{{font-family:Inter,sans-serif;font-size:8.5pt;letter-spacing:2px;color:#1f7a8c;display:block;margin-bottom:1.5mm}}
</style></head><body>
<div class="pg"><div class="bar"></div><div class="ed">JILID 1</div><div class="pen">SEPTIAN ANUGRAH DWI PUTRA</div>
<div class="jd">BENGKEL<br><span>ILMUWAN</span></div>
<div class="sb"><b>Dari Satu Ayunan sampai Cahaya</b><br>Osilasi, Gelombang, Bunyi, dan Optik Gelombang</div>
<div class="panel"><img src="sampul-latar.png"></div></div>
<div class="pg blk"><div class="bar"></div><div class="isi"><h2>Belajar fisika <span>seperti ilmuwan bekerja</span></h2>
<p>Bandul, pegas, tali, pipa, dan seberkas cahaya: buku ini memakai benda-benda sederhana untuk membangun fisika getaran dan gelombang dari awal. Setiap bab dimulai dari gambar dan pertanyaan, memisahkan pengamatan dari dugaan, lalu memilih pengukuran yang bisa membedakan dugaan yang benar dari yang keliru.</p>
<p>Rumus muncul setelah masalahnya jelas, lengkap dengan arti, asal-usul, satuan, dan batas berlakunya. Cuplikan naskah ilmuwan masa lalu dikutip dari karya yang benar-benar dibaca, dipisahkan dengan tegas dari adegan rekaan dan penjelasan modern.</p>
<p>Setiap bab ditutup dengan ringkasan dan latihan bertingkat: contoh terbimbing, variasi, dan masalah baru, beserta pembahasannya.</p>
<ul>{daftar}</ul></div>
<div class="tp"><b>TENTANG PENYUSUN</b><b style="color:#0f3b44;letter-spacing:.5px;font-size:11pt">Septian Anugrah Dwi Putra</b>Mahasiswa S1 Kimia, Universitas Negeri Surabaya. Penyusun <i>Fisika Umum</i>, <i>Kimia Kuantum</i>, dan <i>Kimia Anorganik 1</i>.</div></div>
</body></html>''')
print('sampul ok', len(RENC), 'bab rencana')
