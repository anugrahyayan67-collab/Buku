#!/usr/bin/env python3
# Mencetak Bengkel Ilmuwan Jilid 1 sebagai satu buku utuh (gaya seri: sampul, pembuka bab bergambar,
# halaman bagian, daftar isi bertaut, kepala halaman). Turunan kimia-anorganik/edisi/cetak.py.
# Pakai: python3 bengkel-ilmuwan/edisi/cetak.py [--lewati-bab] [--cetak]
import re, os, sys, glob, json, subprocess, html
from pypdf import PdfReader, PdfWriter
E = os.path.dirname(os.path.abspath(__file__)); R = os.path.dirname(E); K = f'{E}/_kerja'
os.makedirs(K, exist_ok=True)
LEWATI = '--lewati-bab' in sys.argv
CETAK = '--cetak' in sys.argv   # versi cetak: halaman kosong agar bab mulai di halaman kanan
NAMA = 'Bengkel Ilmuwan · Jilid 1'
BAB = sorted(int(d[-2:]) for d in glob.glob(f'{R}/bab[0-9][0-9]'))
JUDUL = {n: re.match(r'# Bab \d+ (.*)', open(sorted(glob.glob(f'{R}/bab{n:02d}/[a-z]-*.md'))[0]).readline()).group(1).strip() for n in BAB}
JUDUL_P = re.match(r'# Pembuka (.*)', open(f'{R}/pembuka/a-isi.md').readline()).group(1).strip()
# bagian: dari bagian.md  "# Bagian I · Nama {bab=1-3}" + paragraf pengantar
BAG = {}; BAGTEKS = []
for m in re.finditer(r'^# Bagian (\w+) · (.*?) \{bab=(\d+)-(\d+)\}\n+(.*?)(?=\n# |\Z)', open(f'{R}/bagian.md').read(), re.S | re.M):
    rom, nama, a, b, teks = m.group(1), m.group(2).strip(), int(m.group(3)), int(m.group(4)), m.group(5).strip()
    for n in range(a, b + 1): BAG[n] = (rom, nama)
    if any(a <= n <= b for n in BAB): BAGTEKS.append((rom, nama, a, b, teks))

def koma(s):
    s = re.sub(r'<mn>(\d+)</mn><mo>,</mo><mn>(\d+)</mn>', r'<mn>\1,\2</mn>', s)
    return re.sub(r'<mn>(\d+)</mn><mo>,</mo><msup><mn>(\d+)</mn>', r'<msup><mn>\1,\2</mn>', s)
def md2html(md, out, css):
    src = out[:-5] + '.md'; open(src, 'w').write(md)
    cmd = ['pandoc', src, '-s', '--mathml', '--metadata', 'pagetitle=Bengkel Ilmuwan', '-o', out] + sum([['-c', c] for c in css], [])
    subprocess.run(cmd, check=True, cwd=os.path.dirname(out), stderr=subprocess.DEVNULL)
    s = koma(open(out).read())
    s = s.replace('<h1\n', '<h1 ').replace('<h2\n', '<h2 ').replace('<h3\n', '<h3 ')
    s = re.sub(r'(<h[1-3][^>]*>)(.*?)(</h[1-3]>)', lambda m: m.group(1) + m.group(2).replace('\n', ' ') + m.group(3), s, flags=re.S); open(out, 'w').write(s)
    subprocess.run(['python3', f'{R}/gaya.py', out], check=True)
    s = open(out).read()
    s = re.sub(r'<h2 id="([^"]*)">(\d+\.\d+ )', r'<h2 id="\1" class="sub">\2', s)
    s = re.sub(r'(<h2 id="[^"]*" class="sub">)\s*(\d+\.\d+) ', r'\1<span class="nsub">\2</span>', s)
    s = re.sub(r'<strong>(Contoh \d+\.\d+) · ', r'<strong><span class="cno">\1</span>', s)
    s = re.sub(r'(<math.*?</math>|<[^>]+>)|([→↔⇄])', lambda m: m.group(1) or f'<span class="ar">{m.group(2)}</span>', s, flags=re.S)
    s = s.replace('<strong class="lk">Cek.</strong>', '<strong class="lk periksa">Cek.</strong>')
    open(out, 'w').write(s)

def pembuka(key, out):
    """Halaman pembuka bab: panel gambar, BAB + nomor, judul, keterangan, kotak Isi bab."""
    s = open(out).read(); P = f'{K}/pembuka'
    n = None if key == 'pembuka' else int(key[3:])
    img = 'b00' if n is None else f'b{n:02d}'
    cap = open(f'{P}/{img}.txt').read().strip()
    d = f'{R}/pembuka' if n is None else f'{R}/bab{n:02d}'
    if n is None: subs = [('', t) for f_ in sorted(glob.glob(f'{d}/[a-y]-*.md')) for t in re.findall(r'^## (.*)$', open(f_).read(), re.M)]
    else: subs = [m for f_ in sorted(glob.glob(f'{d}/[a-y]-*.md')) for m in re.findall(r'^## (\d+\.\d+) (.*)$', open(f_).read(), re.M)]
    garis = ''.join(f'<li><b>{k}</b>{html.escape(re.sub(r"[$*]", "", t))}</li>' if k else f'<li class="tn">{html.escape(re.sub(r"[$*]", "", t))}</li>' for k, t in subs)
    if n is not None: garis += '<li class="tn"><b></b>Ringkasan, latihan, dan pembahasan</li>'
    outline = f'<div class="outline"><div class="oh">Isi {"bab" if n else "pembuka"}</div><ul>{garis}</ul></div>'
    bag = f'Bagian {BAG[n][0]} · {BAG[n][1]}' if n else 'Sebelum Bagian I'
    kb, nb, kls = ('BAB', str(n), 'pembuka') if n else ('PEMBUKA', '', 'pembuka tanpa-no')
    def ganti(m):
        return (f'<section class="{kls}"><img class="orb" src="file://{P}/{img}.png"><div class="bag">{bag}</div><div class="kb">{kb}</div>'
                f'<div class="nb">{nb}</div><h1{m.group(1)}>{m.group(2)}</h1><div class="cap">{cap}</div>{outline}</section>')
    if n: s = re.sub(r'<h1( id="[^"]*") class="bab"><span class="pita">.*?</span></span><span class="judul">(.*?)</span></h1>', ganti, s, count=1, flags=re.S)
    else: s = re.sub(r'<h1( id="[^"]*") class="pita1">Pembuka (.*?)</h1>', ganti, s, count=1, flags=re.S)
    # Latihan: dua kolom, nomor menggantung
    m1 = re.search(r'<h1 id="[^"]*" class="pita1">Latihan</h1>', s); m2 = re.search(r'<h1 id="[^"]*" class="pita1">Pembahasan Latihan</h1>', s)
    if m1 and m2:
        blok = s[m1.end():m2.start()]
        blok = re.sub(r'<p>(<strong>\d+\.\d+</strong>)\s*', r'<p class="si">\1', blok)
        mi = re.match(r'\s*<p>.*?</p>', blok, re.S)   # kalimat pengantar selebar halaman
        if mi: blok = '<blockquote>' + mi.group(0) + '</blockquote>' + blok[mi.end():]
        s = s[:m1.end()] + '<div class="soal2">' + blok + '</div>' + s[m2.start():]
    # Pembahasan: nomor menggantung
    m2 = re.search(r'<h1 id="[^"]*" class="pita1">Pembahasan Latihan</h1>', s)
    if m2: s = s[:m2.end()] + re.sub(r'<p>(<strong>\d+\.\d+</strong>)\s*', r'<p class="pb">\1 ', s[m2.end():])
    balik = f'https://hal/d/{key}'
    s = re.sub(r'(<h2 id="[^"]*" class="sub">)(.*?)</h2>', lambda m: f'{m.group(1)}<a class="tl" href="{balik}">{m.group(2)}</a></h2>', s, flags=re.S)
    s = re.sub(r'(<h1 id="[^"]*" class="pita1">)(.*?)</h1>', lambda m: f'{m.group(1)}<a class="tl" href="{balik}">{m.group(2)}</a></h1>', s, flags=re.S)
    s = re.sub(r'(<section class="pembuka[^"]*">.*?<h1[^>]*>)(.*?)</h1>', lambda m: f'{m.group(1)}<a class="tl" href="{balik}">{m.group(2)}</a></h1>', s, count=1, flags=re.S)
    open(out, 'w').write(s)

def render(jobs):
    p = f'{K}/jobs.json'; json.dump(jobs, open(p, 'w'))
    subprocess.run(['node', f'{E}/render.cjs', p], check=True, cwd=R)
HEAD = lambda pre: ''.join(f'<link rel="stylesheet" href="{pre}{c}">' for c in ['buku.css', 'buku2.css', 'buku3.css']) + f'<link rel="stylesheet" href="{pre}edisi/bi.css">'
CSS_BAB = ['../buku.css', '../buku2.css', '../buku3.css', '../pembuka.css', '../edisi/bi.css']; CSS_E = ['../../buku.css', '../../buku2.css', '../../buku3.css', '../bi.css']

# ---------- 1. pembuka, bab, bagian, depan
subprocess.run(['python3', f'{E}/pembuka2.py'], check=True)
UNIT = ['pembuka'] + [f'bab{n:02d}' for n in BAB]
jobs = []
for key in UNIT:
    d = f'{R}/{key}'
    md = '\n\n'.join(open(f).read() for f in sorted(glob.glob(f'{d}/[a-z]-*.md')))
    md2html(md, f'{d}/_e2.html', CSS_BAB); pembuka(key, f'{d}/_e2.html'); jobs.append({'html': f'{d}/_e2.html', 'pdf': f'{K}/{key}.pdf'})
bagian_html = ''.join(
    f'<section class="bagian"><img src="file://{K}/pembuka/bag{rom}.png"><div class="kb">BAGIAN</div><div class="nb">{rom}</div><h1>{html.escape(nama)}</h1>'
    f'<div class="tx">{html.escape(teks)}</div><div class="bb">Bab {a}–{b}</div></section>' for rom, nama, a, b, teks in BAGTEKS)
open(f'{K}/bagian.html', 'w').write(f'<!doctype html><html><head><meta charset="utf-8">{HEAD("../../")}<style>@page{{margin:0}}</style></head><body style="margin:0">{bagian_html}</body></html>')
jobs.append({'html': f'{K}/bagian.html', 'pdf': f'{K}/bagian.pdf', 'margin': ['0', '0', '0', '0']})
md2html(open(f'{E}/depan.md').read(), f'{K}/depan.html', CSS_E); jobs.append({'html': f'{K}/depan.html', 'pdf': f'{K}/depan.pdf'})
if not LEWATI: render(jobs)

# ---------- 2. teks per halaman, letak judul
def norm(s): return re.sub(r'\s+', '', re.sub(r'-\n', '', s)).lower().replace('’', "'").replace('‘', "'")
def plain(t): return re.sub(r'\$[^$]*\$|\*', '', t).strip()
TEKS = {}; NHAL = {}
for key in UNIT:
    r_ = PdfReader(f'{K}/{key}.pdf'); NHAL[key] = len(r_.pages); TEKS[key] = [norm(p.extract_text() or '') for p in r_.pages]
def cari(key, s, mulai=0):
    s = norm(s)[:40]
    for i in range(mulai, NHAL[key]):
        if s in TEKS[key][i]: return i
    return None
SUB = {}; AKHIR = {}
for key in UNIT:
    subs = []; last = 1
    pola = r'^## (.*)$' if key == 'pembuka' else r'^## (\d+\.\d+) (.*)$'
    for f in sorted(glob.glob(f'{R}/{key}/[a-y]-*.md')):
        for m in re.finditer(pola, open(f).read(), re.M):
            k, t = ('', m.group(1)) if key == 'pembuka' else (m.group(1), m.group(2))
            i = cari(key, k + plain(t), last)
            if i is None: print('?? tidak ketemu', key, m.group(0)); i = last
            subs.append((k, plain(t), i)); last = i
    SUB[key] = subs
    if key != 'pembuka':
        n = int(key[3:]); rk = cari(key, f'Ringkasan Bab {n}', last); jw = cari(key, 'Pembahasan Latihan', rk or last)
        AKHIR[key] = (rk if rk is not None else last, jw if jw is not None else last)

# ---------- 3. penomoran arab (pembuka, [halaman bagian], bab ...)
hal = 1; MULAI = {}; URUT = []
def tambah(key, n, src=None, idx0=0):
    global hal
    if CETAK and hal % 2 == 0: URUT.append((None, 0, 'kosong')); hal += 1
    MULAI[key] = hal
    for i in range(n):
        URUT.append((src or key, idx0 + i, 'awal' if i == 0 else 'isi')); hal += 1
tambah('pembuka', NHAL['pembuka'])
for n in BAB:
    bi = next((j for j, b in enumerate(BAGTEKS) if b[2] == n), None)
    if bi is not None: tambah(f'bag{BAGTEKS[bi][0]}', 1, 'bagian', bi)
    tambah(f'bab{n:02d}', NHAL[f'bab{n:02d}'])
def hal_u(key, i): return MULAI[key] + i

# ---------- 4. bagian depan: judul, keterangan, isi ringkas, daftar isi
def tuju(p): return f'https://hal/{"a" if str(p).isdigit() else "r"}/{p}'
def r(t, p, cls='r'): return f'<a class="tl" href="{tuju(p)}"><div class="{cls}"><span class="t">{t}</span><span class="d"></span><span class="p">{p}</span></div></a>'
ring = ['<div class="ringkas3">', f'<div class="bab">{r(f"<span class=no>·</span>Pembuka: {JUDUL_P}", MULAI["pembuka"])}</div>']
isi = [f'<div class="bab">{r(f"<span class=no>·</span>Pembuka: {JUDUL_P}", MULAI["pembuka"])}</div>']
for k, t, i in SUB['pembuka']: isi.append(r(html.escape(t), hal_u('pembuka', i), 'r sub'))
for n in BAB:
    key = f'bab{n:02d}'
    if n == BAB[0] or BAG[n] != BAG[n - 1]:
        ring.append(f'<div class="bagianbuku">Bagian {BAG[n][0]} · {BAG[n][1]}</div>')
        isi.append(f'<div class="bagianbuku">Bagian {BAG[n][0]} · {BAG[n][1]}</div>')
    ring.append(f'<div class="bab">{r(f"<span class=no>{n}</span>{JUDUL[n]}", MULAI[key])}</div>')
    isi.append(f'<div class="bab">{r(f"<span class=no>{n}</span>{JUDUL[n]}", MULAI[key])}</div>')
    for k, t, i in SUB[key]: isi.append(r(f'<b>{k}</b>{html.escape(t)}', hal_u(key, i), 'r sub'))
    isi.append(r('Ringkasan dan latihan', hal_u(key, AKHIR[key][0]), 'r akhir'))
    isi.append(r('Pembahasan latihan', hal_u(key, AKHIR[key][1]), 'r akhir'))
ring.append('</div>')
nbab = len(BAB); ncontoh = sum(len(re.findall(r'::: \{\.contoh\}', open(f).read())) for f in glob.glob(f'{R}/bab*/[a-y]-*.md'))
nlat = sum(len(re.findall(r'^\*\*\d+\.\d+\*\*', open(f'{R}/bab{n:02d}/z-akhir.md').read(), re.M)) // 2 for n in BAB)
open(f'{K}/judul.html', 'w').write(f'''<!doctype html><html><head><meta charset="utf-8">{HEAD("../../")}</head><body>
<div class="judul-hal halaman"><div class="atas"><div class="j">BENGKEL<br>ILMUWAN</div><div class="s">Jilid 1 · Dari Satu Ayunan sampai Cahaya<br><span style="font-weight:500;font-size:.8em">Osilasi, Gelombang, Bunyi, dan Optik Gelombang</span></div><div class="pen">Septian Anugrah Dwi Putra</div><div class="e">NASKAH SEMENTARA</div></div>
<div class="bawah"></div></div>
<div class="ket halaman"><p><b>Bengkel Ilmuwan, Jilid 1: Dari Satu Ayunan sampai Cahaya</b><br>Osilasi, Gelombang, Bunyi, dan Optik Gelombang<br>Naskah sementara, 2026<br>Penyusun: Septian Anugrah Dwi Putra</p>
<p>Isi naskah ini: Pembuka dan {nbab} bab ({ncontoh} contoh, {nlat} latihan). Bab berikutnya ditambahkan bertahap.</p>
<p>Naskah disusun oleh penyusun dengan bantuan Claude (Anthropic). Semua angka dalam contoh dan pembahasan dihitung ulang dengan komputer. Gambar dibuat dengan Matplotlib; huruf isi Caladea, huruf judul Inter.</p>
<p>Tanda desimal mengikuti kaidah bahasa Indonesia (koma). Satuan mengikuti Sistem Internasional.</p></div>
</body></html>''')
open(f'{K}/isi.html', 'w').write(f'''<!doctype html><html><head><meta charset="utf-8">{HEAD("../../")}</head><body>
<div class="toc halaman"><h1 style="page-break-before:avoid">Isi Ringkas</h1>{''.join(ring)}</div>
<div class="toc"><h1 style="page-break-before:avoid">Daftar Isi</h1>{r("Kata Pengantar", "@KP")}{r("Cara Memakai Buku Ini", "@CM")}{''.join(isi)}</div></body></html>''')
render([{'html': f'{K}/judul.html', 'pdf': f'{K}/judul.pdf'}, {'html': f'{K}/isi.html', 'pdf': f'{K}/isi.pdf'}])
def roman(x):
    out = ''
    for v, s in [(10, 'x'), (9, 'ix'), (5, 'v'), (4, 'iv'), (1, 'i')]:
        while x >= v: out += s; x -= v
    return out
isi_r = PdfReader(f'{K}/isi.pdf'); n_isi = len(isi_r.pages) - 1
dep_r = PdfReader(f'{K}/depan.pdf'); dteks = [norm(p.extract_text() or '') for p in dep_r.pages]
cm_i = next(i for i, t in enumerate(dteks) if 'caramemakaibukuini' in t)
DEP = [('judul', 0), ('judul', 1), ('isi', 0)]
if CETAK and len(DEP) % 2 == 1: DEP.append((None, 0))
DEP += [('isi', 1 + i) for i in range(n_isi)]
if CETAK and len(DEP) % 2 == 1: DEP.append((None, 0))
kp = len(DEP) + 1
DEP += [('depan', i) for i in range(len(dep_r.pages))]
s = open(f'{K}/isi.html').read().replace('@KP', roman(kp)).replace('@CM', roman(kp + cm_i)); open(f'{K}/isi.html', 'w').write(s)
render([{'html': f'{K}/isi.html', 'pdf': f'{K}/isi.pdf'}])
if CETAK and len(DEP) % 2 == 1: DEP.append((None, 0))

# ---------- 5. sampul, judul berjalan, rakit
subprocess.run(['python3', f'{E}/sampul.py', str(nbab)], check=True)
render([{'html': f'{K}/sampul.html', 'pdf': f'{K}/sampul.pdf', 'margin': ['0', '0', '0', '0']}])
SRC = {k: PdfReader(f'{K}/{k}.pdf') for k in ['judul', 'isi', 'depan', 'sampul', 'bagian'] + UNIT}
halaman = []
for i, (k, j) in enumerate(DEP):
    halaman.append((k, j, {} if k in (None, 'judul') else {'bawah': roman(i + 1)}))
for k, j, jenis in URUT:
    p = len(halaman) - len(DEP) + 1
    if jenis == 'kosong': halaman.append((None, 0, {})); continue
    if k == 'bagian' or jenis == 'awal': halaman.append((k, j, {})); continue
    kanan = f'Pembuka · {JUDUL_P}' if k == 'pembuka' else f'Bab {int(k[3:])} · {JUDUL[int(k[3:])]}'
    ov = {'kanan': kanan, 'no': str(p)} if p % 2 else {'kiri': NAMA, 'no': str(p)}
    halaman.append((k, j, ov))
from reportlab.pdfgen import canvas
from reportlab.lib.units import mm
from reportlab.lib.colors import HexColor
cv = canvas.Canvas(f'{K}/lapis.pdf', pagesize=(595.28, 841.89))
TUA, GARIS = HexColor('#0f3b44'), HexColor('#cfe6ea')
def badge(x, y, t, kanan):
    wd = max(cv.stringWidth(t, 'Helvetica-Bold', 8.5) + 4 * mm, 7 * mm)
    x0 = x - wd if kanan else x
    cv.setFillColor(TUA); cv.roundRect(x0, y - 1.5 * mm, wd, 5.0 * mm, 1.2 * mm, stroke=0, fill=1)
    cv.setFillColor(HexColor('#ffffff')); cv.setFont('Helvetica-Bold', 8.5); cv.drawCentredString(x0 + wd / 2, y, t)
    return wd
for k, j, ov in halaman:
    Y = 841.89 - 13 * mm; L, Rr = 18 * mm, 595.28 - 18 * mm
    if 'bawah' in ov:
        cv.setFillColor(TUA); cv.setFont('Helvetica-Bold', 8.5); cv.drawCentredString(595.28 / 2, 9 * mm, ov['bawah'])
    elif 'kanan' in ov or 'kiri' in ov:
        kanan = 'kanan' in ov; tx = (ov.get('kanan') or ov.get('kiri')).upper()
        wd = badge(Rr if kanan else L, Y, ov['no'], kanan)
        cv.setFillColor(TUA); cv.setFont('Helvetica-Bold', 7)
        if kanan: cv.drawRightString(Rr - wd - 3 * mm, Y + .2 * mm, tx)
        else: cv.drawString(L + wd + 3 * mm, Y + .2 * mm, tx)
        cv.setStrokeColor(GARIS); cv.setLineWidth(.5); cv.line(L, Y - 2.6 * mm, Rr, Y - 2.6 * mm)
    cv.showPage()
cv.save()
LAP = PdfReader(f'{K}/lapis.pdf')
w = PdfWriter(); W_, H_ = 595.28, 841.89
from pypdf.generic import NameObject, ArrayObject, DecodedStreamObject, DictionaryObject
LFONT = {}
def tumpuk(pg, lp):
    fd = lp['/Resources']['/Font'].get_object()
    for nm, ref in fd.items():
        if nm not in LFONT:
            o = ref.get_object(); d = DictionaryObject({NameObject(k): v for k, v in o.items()}); LFONT[nm] = w._add_object(d)
    data = lp.get_contents().get_data()
    for nm in LFONT: data = data.replace(nm.encode() + b' ', b'/Ov' + nm[1:].encode() + b' ')
    def st(b):
        x = DecodedStreamObject(); x.set_data(b); return w._add_object(x)
    c = pg['/Contents'].get_object()
    lama = list(c) if isinstance(c, ArrayObject) else [pg.raw_get('/Contents')]
    pg[NameObject('/Contents')] = ArrayObject([st(b'q\n')] + lama + [st(b'\nQ\n'), st(data)])
    res = pg['/Resources'].get_object()
    if '/Font' not in res: res[NameObject('/Font')] = DictionaryObject()
    f = res['/Font'].get_object()
    for nm, ref in LFONT.items(): f[NameObject('/Ov' + nm[1:])] = ref
w.add_page(SRC['sampul'].pages[0])
if CETAK: w.add_blank_page(W_, H_)
for idx, (k, j, ov) in enumerate(halaman):
    pg = w.add_blank_page(W_, H_) if k is None else w.add_page(SRC[k].pages[j])
    if ov: tumpuk(pg, LAP.pages[idx])
if CETAK and len(w.pages) % 2 == 0: w.add_blank_page(W_, H_)
w.add_page(SRC['sampul'].pages[1])
# tautan daftar isi -> halaman; judul subbab -> halaman daftar isi
S0 = 2 if CETAK else 1; OFF = S0 + len(DEP) - 1
ROM = {roman(i + 1): S0 + i for i in range(len(DEP))}
ISI_T = [norm(p.extract_text() or '') for p in PdfReader(f'{K}/isi.pdf').pages]
DI = {'pembuka': S0 + DEP.index(('isi', 1))}
for n in BAB:
    j = next((j for j in range(1, len(ISI_T)) if norm(f'{n}{JUDUL[n]}') in ISI_T[j]), 1)
    DI[f'bab{n:02d}'] = S0 + DEP.index(('isi', j))
nlink = 0
for pg in w.pages:
    for ref in (pg.get('/Annots') or []):
        a = ref.get_object(); A = a.get('/A')
        if not A or not str(A.get_object().get('/URI', '')).startswith('https://hal/'): continue
        _, jenis, v = str(A.get_object()['/URI']).rsplit('/', 2)
        idx = OFF + int(v) if jenis == 'a' else DI.get(v) if jenis == 'd' else ROM.get(v)
        if idx is None or idx >= len(w.pages): continue
        a[NameObject('/A')] = DictionaryObject({NameObject('/S'): NameObject('/GoTo'), NameObject('/D'): ArrayObject([w.pages[idx].indirect_reference, NameObject('/Fit')])})
        nlink += 1
print('tautan:', nlink)
# ---------- 6. penanda (bookmark)
w.add_outline_item('Sampul', 0)
w.add_outline_item('Daftar Isi', S0 + DEP.index(('isi', 1)))
w.add_outline_item('Kata Pengantar', S0 + kp - 1)
w.add_outline_item('Cara Memakai Buku Ini', S0 + kp - 1 + cm_i)
par = w.add_outline_item(f'Pembuka  {JUDUL_P}', OFF + MULAI['pembuka'])
for k, t, i in SUB['pembuka']: w.add_outline_item(t, OFF + hal_u('pembuka', i), parent=par)
for n in BAB:
    key = f'bab{n:02d}'
    if f'bag{BAG[n][0]}' in MULAI and BAGTEKS and any(b[2] == n for b in BAGTEKS):
        w.add_outline_item(f'Bagian {BAG[n][0]}  {BAG[n][1]}', OFF + MULAI[f'bag{BAG[n][0]}'])
    par = w.add_outline_item(f'Bab {n}  {JUDUL[n]}', OFF + MULAI[key])
    for k, t, i in SUB[key]: w.add_outline_item(f'{k} {t}', OFF + hal_u(key, i), parent=par)
    w.add_outline_item('Ringkasan dan latihan', OFF + hal_u(key, AKHIR[key][0]), parent=par)
    w.add_outline_item('Pembahasan latihan', OFF + hal_u(key, AKHIR[key][1]), parent=par)
w.add_metadata({'/Title': 'Bengkel Ilmuwan, Jilid 1: Dari Satu Ayunan sampai Cahaya', '/Author': 'Septian Anugrah Dwi Putra',
                '/Subject': 'Osilasi, gelombang, bunyi, dan optik gelombang untuk mahasiswa semester awal'})
w.page_mode = '/UseOutlines'
out = f'{R}/Bengkel-Ilmuwan-Jilid-1' + ('-cetak' if CETAK else '') + '.pdf'; w.write(out)
print('selesai:', out, len(w.pages), 'halaman; isi arab', hal - 1)
