"""Gerbang kelengkapan. python3 alat/gerbang.py N materi  (sesudah Langkah 1)
                        python3 alat/gerbang.py N         (bab selesai)
Lolos berarti lengkap bentuknya. Kebenaran dan mutu penjelasan tetap harus dibaca."""
import csv, glob, os, re, sys
R = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
n = int(sys.argv[1]); materi = 'materi' in sys.argv; B = f'{R}/bab{n:02d}'; K = []; C = []
baca = lambda p: open(p, encoding='utf-8-sig').read() if os.path.exists(p) else ''
def wajib(ok, t): K.append(t) if not ok else None
isi = '\n\n'.join(baca(f) for f in sorted(glob.glob(f'{B}/[a-y]-*.md'))); lama = baca(f'{R}/bahan/bab{n:02d}/isi.md')
akhir, soal = baca(f'{B}/_akhir.md'), baca(f'{B}/_soal.txt'); kartu = baca(f'{R}/kartu/bab{n:02d}.md')
kotak = lambda k: re.findall(rf'::: \{{\.{k}\}}\n(.*?)\n:::', isi, re.S); hit = lambda s: len(re.sub(r'\$\$.*?\$\$', '', s, flags=re.S).split())
sub = re.findall(rf'^- ({n}\.\d+) ', kartu, re.M); potong = {m[1]: p for p in re.split(r'^(?=## )', isi, flags=re.M) if (m := re.match(r'## (\d+\.\d+) ', p))}
for s in sub:
    p = potong.get(s, ''); wajib(p, f'subbab {s} belum ada')
    if p:
        wajib('{.contoh}' in p, f'subbab {s} tanpa contoh'); wajib(f'**Kuis cepat {s}' in p, f'subbab {s} tanpa kuis cepat')
        if hit(p) < 350: C.append(f'subbab {s} hanya {hit(p)} kata; pastikan penalarannya tidak terpotong')
wajib(list(potong) == sub, 'urutan atau jumlah subbab tidak sama dengan kartu')
tp = [x for x in kotak('kuis') if 'Pertanyaan pembuka' in x]; wajib(tp and len(re.findall(r'^\d+\. ', tp[0], re.M)) >= 5, 'Pertanyaan pembuka kurang dari 5')
tj = kotak('tujuan'); wajib(tj and len(re.findall(r'^\d+\. ', tj[0], re.M)) >= 7, 'Tujuan belajar kurang dari 7 butir bernomor')
wajib(any('Prasyarat' in x for x in kotak('mat')), 'tanpa Prasyarat')
jb = [x for x in kotak('strategi') if 'Jalur baca' in x]; wajib(jb and 'Cek setelah contoh' in jb[0], 'Jalur baca belum ada atau tanpa "Cek setelah contoh."')
for k, m in (('otak', 2), ('ilmuwan', 1), ('awas', 2), ('terapan', 1), ('inti', 1)): wajib(len(kotak(k)) >= m, f'kotak .{k} baru {len(kotak(k))}, perlu {m}')
wajib(all('Pelajaran untuk kita' in x for x in kotak('ilmuwan')), 'Jejak ilmuwan tanpa "Pelajaran untuk kita"')
ct = kotak('contoh')
for x in ct:
    for l in ('Penyelesaian.', 'Memahami hasil.'): wajib(l in x, f'contoh tanpa {l} {x[:50]}')
np = [x[:45] for x in ct if 'Perkiraan.' not in x and x.count('=') > 2]
if np: C.append(f'contoh hitungan tanpa Perkiraan: {np}')
wajib('## Menuju bab berikutnya' in isi, 'tanpa "Menuju bab berikutnya"')
g = re.findall(r'!\[Gambar [^\]]*\]\((fig/[^)]+)\)', isi); wajib(len(g) >= lama.count('![Gambar'), f'gambar {len(g)}, bahan lama {lama.count("![Gambar")}')
for x in g: wajib(os.path.exists(f'{B}/{x}'), f'berkas {x} tidak ada')
wajib(not g or os.path.exists(f'{R}/alat/gambar/bab{n:02d}.py'), 'skrip gambar tidak ada')
wajib(os.path.exists(f'{R}/alat/hitung_bab{n:02d}.py'), f'alat/hitung_bab{n:02d}.py tidak ada')
wajib(baca(f'{R}/sumber/bab{n:02d}.md').strip(), f'sumber/bab{n:02d}.md kosong'); wajib(baca(f'{R}/laporan/bab{n:02d}.md').strip(), f'laporan/bab{n:02d}.md kosong')
if hit(isi) < hit(lama): C.append(f'materi {hit(isi)} kata, bahan lama {hit(lama)}; jelaskan di laporan bila memang lebih pendek')
for pola, t in ((r'\\(cancel|tag)\b', 'LaTeX terlarang'), (r'\b[Ff]asa\b', '"fasa"'), (r'\bialah\b', '"ialah"'), (r'[Ee]disi [Kk]edua', '"edisi kedua"'), (r'Fisika Umum|Kimia Kuantum', 'rujukan buku lain'), (r'\bAnda\b', '"Anda"')):
    m = re.findall(pola, isi + akhir + soal); wajib(not m, f'{t} masih ada {len(m)} kali')
MATERI = ('Pembuka', 'Penutup', 'Subbab', 'Subjudul', 'Gagasan', 'Persamaan', 'Contoh', 'Kuis cepat', 'Gambar', 'Tabel', 'Kotak'); SAH = {'DIPINDAH', 'DIPERBAIKI', 'DIGABUNG', 'DIKELUARKAN', 'BAB LAIN'}
kr = list(csv.reader(baca(f'{R}/kerja/bab{n:02d}.csv').splitlines(), delimiter=';'))[1:]; cek = [b for b in kr if not materi or b[0].startswith(MATERI)]
belum = [f'{b[0]} {b[1]}' for b in cek if b[3].strip().upper() not in SAH]; wajib(not belum, f'{len(belum)} dari {len(cek)} butir lama belum berstatus: {", ".join(belum[:8])} …')
kosong = [f'{b[0]} {b[1]}' for b in cek if b[3].strip().upper() in SAH and not (b[5] if b[3].strip().upper() in ('DIKELUARKAN', 'BAB LAIN') else b[4]).strip()]; wajib(not kosong, f'{len(kosong)} butir tanpa lokasi baru atau alasan: {", ".join(kosong[:8])}')
if not materi:
    wajib(os.path.exists(f'{R}/alat/hitung_soal{n:02d}.py'), f'alat/hitung_soal{n:02d}.py tidak ada')
    for j in ('# Ringkasan', '# Pertanyaan', '# Soal', '# Jawaban', '# Pembahasan soal terpilih', '# Bacaan lanjut'): wajib(re.search(rf'^{j}', akhir, re.M), f'_akhir.md tanpa "{j}"')
    ring = akhir.split('\n# Pertanyaan')[0]; tanya = akhir.split('\n# Pertanyaan')[-1].split('\n# Soal')[0]; so = {m[1]: p for p in re.split(r'^(?=## )', soal, flags=re.M) if (m := re.match(r'## Subbab (\d+\.\d+)', p))}
    for s in sub:
        wajib(re.search(rf'\*\*{re.escape(s)}\.?\*\*', ring), f'jawaban kuis {s} tidak ada di Ringkasan'); wajib(so.get(s, '').count('|||') >= 5, f'soal subbab {s} baru {so.get(s, "").count("|||")}, perlu 5'); wajib('[P]' in so.get(s, ''), f'subbab {s} tanpa soal [P]')
    wajib(len(re.findall(r'^\d+\. ', tanya, re.M)) >= 2 * len(sub), 'pertanyaan konsep kurang dari dua per subbab')
    ls = baca(f'{R}/bahan/bab{n:02d}/soal.txt').count('|||'); wajib(soal.count('|||') >= ls, f'soal {soal.count("|||")}, bahan lama {ls}')
    ids = set(re.findall(r'^@(\w+) \[P\]', soal, re.M)); bh = set(re.findall(r'\*\*Soal \{\{(\w+)', akhir)); wajib(ids == bh, f'soal [P] dan pembahasan tidak cocok: {sorted(ids ^ bh)}'); wajib(akhir.count('Cara berpikir') >= len(bh) > 0, 'ada pembahasan tanpa "Cara berpikir:"')
    wajib(os.path.exists(f'{B}/z-akhir.md'), 'jalankan alat/soal.py')
print(f'Bab {n}: {len(potong)}/{len(sub)} subbab, {hit(isi)} kata (lama {hit(lama)}), {len(ct)} contoh, {len(g)} gambar, {soal.count("|||")} soal')
for x in K: print('  KURANG ', x)
for x in C: print('  PERIKSA', x)
print('LOLOS' if not K else f'BELUM LOLOS: {len(K)} hal'); sys.exit(bool(K))
