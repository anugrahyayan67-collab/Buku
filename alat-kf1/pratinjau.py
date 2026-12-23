"""PDF baca satu bab dengan gaya buku lama. Pakai (di repo): python3 alat-kf1/pratinjau.py N <keluaran.pdf>"""
import glob, json, os, re, subprocess, sys, tempfile
from pypdf import PdfReader, PdfWriter
from reportlab.pdfgen import canvas
import io
R = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '../kimia-fisika-1')); T = os.path.normpath(f'{R}/../termodinamika-kimia')
n, keluar = int(sys.argv[1]), os.path.abspath(sys.argv[2]); B = f'{R}/bab{n:02d}'
kode = open(f'{T}/edisi/cetak.py').read(); ns = {'re': re, 'subprocess': subprocess, 'os': os, 'R': T}
exec(kode[kode.index('def koma'):kode.index('def pembuka')], ns)             # koma() dan md2html() yang sama dengan cetakan buku
with tempfile.TemporaryDirectory() as K:
    os.symlink(f'{B}/fig', f'{K}/fig'); h = f'{K}/b.html'
    md = '\n\n'.join(open(f).read() for f in sorted(glob.glob(f'{B}/[a-z]-*.md')))
    ns['md2html'](re.sub(r'^\(([a-h])\) ', r'\\(\1) ', md, flags=re.M), h, [f'{T}/{c}' for c in ('buku.css', 'buku2.css', 'buku3.css', 'edisi/tk.css')])
    s = open(h).read(); a = re.search(r'<h1 id="[^"]*" class="pita1">Soal</h1>', s); z = re.search(r'<h1 id="[^"]*" class="pita1">Jawaban</h1>', s)
    if a and z:
        blok = re.sub(r'<p>(<strong>\d+\.</strong>)\s*', r'<p class="si">\1', s[a.end():z.start()]); q = re.search(r'<blockquote>.*?</blockquote>', blok, re.S)
        if q: blok = q.group(0) + blok[:q.start()] + blok[q.end():]
        s = s[:a.end()] + '<div class="soal2">' + blok + '</div>' + s[z.start():]
    kn = open(f'{R}/../kimia-analitik/edisi/kn.css').read(); i = kn.index('div.ilmuwan, div.otak'); kotak = kn[i:kn.index('/*', i)]   # gaya Jejak ilmuwan dan Otak-atik
    s = s.replace('</head>', '<style>' + kotak + 'math mo[stretchy="true"], math mo[fence="true"], math msqrt, math mroot { font-family: "STIX Math", "STIX Two Math", serif; }</style></head>')
    open(h, 'w').write(s); json.dump([{'html': h, 'pdf': f'{K}/b.pdf'}], open(f'{K}/j.json', 'w'))
    subprocess.run(['node', f'{T}/edisi/render.cjs', f'{K}/j.json'], check=True, stdout=subprocess.DEVNULL)
    r, w = PdfReader(f'{K}/b.pdf'), PdfWriter()
    for i, p in enumerate(r.pages, 1):
        b = io.BytesIO(); c = canvas.Canvas(b, pagesize=(float(p.mediabox.width), float(p.mediabox.height))); c.setFont('Helvetica', 8)
        c.drawCentredString(float(p.mediabox.width) / 2, 28, f'Kimia Fisika 1 · Bab {n} · naskah untuk dibaca · {i}'); c.save(); p.merge_page(PdfReader(b).pages[0]); w.add_page(p)
    w.write(keluar); print(keluar, len(r.pages), 'halaman')
