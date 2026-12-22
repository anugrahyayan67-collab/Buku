"""Sekali jalan: pecah naskah lama (termodinamika-kimia/) menurut susunan baru 18 bab.
Keluaran: bahan/babNN/ (isi.md, akhir.md, soal.txt, fig/), kartu/babNN.md, PETA-MIGRASI.csv."""
import csv, glob, os, re, shutil
R = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')); L = f'{R}/../termodinamika-kimia'
s = lambda b, a, z: [(b, k) for k in range(a, z + 1)]
PETA = {1: s(1,1,3), 2: s(1,4,6), 3: s(1,7,10), 4: s(2,1,8) + [(2,10)], 5: s(3,1,9), 6: s(4,1,11) + [(2,9)], 7: s(5,1,8), 8: s(6,1,8), 9: s(7,1,9),
        10: s(8,1,9), 11: s(9,1,7), 12: s(10,1,6), 13: s(10,7,8), 14: s(11,1,9), 15: s(12,1,9), 16: s(13,1,9), 17: s(14,1,9), 18: s(15,1,9)}
assert len({x for v in PETA.values() for x in v}) == sum(map(len, PETA.values())) == 134
KHUSUS = {
 3: 'Pembuka parfum lama dipertahankan sebagai teka-teki, tetapi hapus anggapan bahwa semua molekul pewangi berkelajuan serupa dengan nitrogen dan bahwa aroma tidak pernah mencapai seberang ruangan tanpa angin. Bedakan jarak tempuh, perpindahan acak, dan pengangkutan oleh arus udara. Waktu tercium juga bergantung pada ambang deteksi.',
 4: 'Dari subbab 2.9 lama, sisakan hanya pengamatan bahwa gas mendingin setelah melewati katup. Penjelasannya di Bab 6. Jangan memakai entalpi di bab ini.',
 6: 'Pecahkan teka-teki katup dari Bab 4 dengan neraca energi aliran. Baru sesudah itu perkenalkan koefisien Joule–Thomson.',
 5: 'Bandingkan dua konvensi kerja dengan satu peristiwa. Bila gas melakukan kerja 40 J dan menyerap kalor 15 J, maka w = −40 J dan ΔU = −25 J.',
 9: 'Tunjukkan kembali arti koefisien Joule–Thomson lewat hubungan sifat termodinamika. Contoh pembacaan kurva Gibbs ada di RANCANGAN halaman 12–13.',
 10: 'Pernyataan lama "setiap zat akhirnya menguap" melampaui isi grafik. Sebutkan tekanan, fase yang dibandingkan, kestabilan zat, dan batas gambar.',
 13: 'Contoh 10.16 lama membandingkan NaCl 0,0010 mol/kg dengan CaCl₂ 0,010 mol/kg, jadi dua variabel berubah sekaligus. Tambahkan pembanding terkendali: molalitas sama, lalu kekuatan ion sama. Nilai "terukur" harus bersumber, dengan suhu dan skalanya. Bahan lama hanya dua subbab, jadi subbab yang belum punya bahan perlu diisi.',
 16: 'Kenalkan volt sebagai joule per coulomb lewat pemindahan muatan. Latih penyetaraan satu reaksi redoks sebelum menghitung elektron.',
 17: 'Jangan meminta pembaca mengenal model kuantum lebih dahulu. Mulai dari dua molekul berlabel dengan dua tingkat energi, hitung keempat susunannya. Jelaskan bentuk tingkat energi tanpa menyelesaikan persamaan Schrödinger.',
 1: 'Bab 1 menetapkan pola untuk semua bab. Contoh naskah pembuka ada di RANCANGAN halaman 11.'}
T = open(f'{R}/RANCANGAN-Rev04.txt').read()
A, B = T.split('Contoh naskah pembuka dan subbab')[0], T.split('Urutan belajar / Bab 1–4')[1]
rap = lambda x: re.sub(r'\s+', ' ', re.sub(r'(RANCANGAN EDISI KEDUA|SERI KIMIA /|KIMIA FISIKA 1 /|Urutan belajar)[^\n]*', '', x)).strip()
baris = []
for n in PETA:
    m = re.search(rf'^{n} ([A-Z][^\n›]+)\n(.*?)(?=^{n+1} [A-Z][^\n›]+\n|^Bab 1 / Membaca|\Z)', A, re.S | re.M); judul, blok = m.group(1), m.group(2)
    q = re.search(rf'^ {n:02d} [^\n]+\n(.*?)(?=^ {n+1:02d} |\Z)', B, re.S | re.M).group(1)
    ajar, _, gbr = blok.partition('Gambar dan latihan'); i = ajar.index('›'); i = ajar.rfind('\n', 0, i) + 1
    buka, topik = rap(ajar[:i]), [x.strip() for x in re.split(r'\s›\s', rap(ajar[i:]))]
    gbr = re.split(r'\n(?=[A-Z][a-z]+ (?:dan|ke) |RANCANGAN|SERI)', gbr)[0]
    qq = q.split('\n'); j = max(k for k, x in enumerate(qq) if '·' in x) + 1
    while j < len(qq) and len(qq[j].split()) < 8 and not re.match(r'^ [A-Z].* ', qq[j] + ' '): j += 1
    rev = rap('\n'.join(qq[j:]))
    for x in topik[-2:]:                       # sisa baris daftar topik
        x = rap(x)
        if rev.lower().startswith(x.lower()): rev = rev[len(x):].strip()
    d = f'{R}/bahan/bab{n:02d}'; shutil.rmtree(d, ignore_errors=True); os.makedirs(f'{d}/fig')
    isi, soal, tanya, bahas, ring = [], [], [], [], []
    for b in sorted({x[0] for x in PETA[n]}):
        D = f'{L}/bab{b:02d}'; nk = {k for bb, k in PETA[n] if bb == b}
        t = ''.join(open(f).read() + '\n' for f in sorted(glob.glob(f'{D}/[a-c]-*.md')))
        pot = re.split(r'^(?=## )', t, flags=re.M)
        if (b, 1) in PETA[n]: isi.append(f'<!-- PEMBUKA Bab {b} Edisi 1 -->\n' + pot[0])
        for p in pot[1:]:
            h = re.match(r'## (\d+)\.(\d+) (.*)', p)
            if h and int(h[2]) in nk: isi.append(p); baris.append([f'{b}.{h[2]}', h[3].strip(), n, judul, 'BELUM', '']); ambil = h
            elif not h and (b, max(k for bb, k in sum(PETA.values(), []) if bb == b)) in PETA[n]: isi.append(p)
        ids = {}
        for p in re.split(r'^(?=## )', open(f'{D}/_soal.txt').read(), flags=re.M):
            h = re.match(r'## Subbab \d+\.(\d+)', p)
            if h and int(h[1]) in nk: soal.append(p); ids.update(dict.fromkeys(re.findall(r'^@(\w+) ', p, re.M), 1))
        ak = open(f'{D}/_akhir.md').read()
        for p in re.split(r'^(?=#{1,2} )', ak.split('# Pertanyaan')[1].split('\n# Soal')[0], flags=re.M):
            h = re.match(r'## Subbab \d+\.(\d+)', p)
            if h and int(h[1]) in nk: tanya.append(p)
        ps = ak.split('# Pembahasan soal terpilih')[-1].split('\n# Bacaan')[0]
        for p in re.split(r'^(?=\*\*Soal \{\{)', ps, flags=re.M)[1:]:
            if re.match(r'\*\*Soal \{\{(\w+)', p)[1] in ids: bahas.append(p)
        ring.append(f'<!-- Ringkasan dan jawaban kuis Bab {b} Edisi 1 (pilih yang sesuai) -->\n' + ak.split('# Pertanyaan')[0] + '\n<!-- Bacaan -->\n' + ak.split('# Bacaan')[-1])
        for g in set(re.findall(r'fig/([\w-]+\.png)', ''.join(isi))):
            if os.path.exists(f'{D}/fig/{g}'): shutil.copy(f'{D}/fig/{g}', f'{d}/fig/b{b:02d}-{g}')
    open(f'{d}/isi.md', 'w').write('\n'.join(isi)); open(f'{d}/soal.txt', 'w').write('\n'.join(soal))
    open(f'{d}/akhir.md', 'w').write('\n'.join(ring) + '\n# Pertanyaan (lama)\n' + ''.join(tanya) + '\n# Pembahasan (lama)\n' + ''.join(bahas))
    ns = '\n'.join(soal).count('|||'); nc = '\n'.join(isi).count('{.contoh}'); nw = len('\n'.join(isi).split())
    K = [f'# Bab {n} {judul}', '', f'Bahan lama: subbab {", ".join(f"{b}.{k}" for b, k in PETA[n])} dari naskah lama ({nw} kata, {nc} contoh, {ns} soal) di `bahan/bab{n:02d}/`.', '',
         '## Pembuka', buka, '', '## Subbab (nomor tetap, judul boleh dilengkapi)'] + [f'- {n}.{i} {x[0].upper() + x[1:]}' for i, x in enumerate(topik, 1)]
    K += ['', '## Cara mengajar (Rev04, yang didahulukan bila berbeda)', rev, '', '## Gambar dan latihan', rap(gbr)]
    if n in KHUSUS: K += ['', '## Perbaikan khusus', KHUSUS[n]]
    open(f'{R}/kartu/bab{n:02d}.md', 'w').write('\n'.join(K) + '\n'); print(n, judul, len(topik), 'subbab', nw, nc, ns, len(bahas), len(os.listdir(f'{d}/fig')))
with open(f'{R}/PETA-MIGRASI.csv', 'w', newline='') as f: w = csv.writer(f); w.writerow(['subbab lama', 'judul lama', 'bab baru', 'judul bab baru', 'status', 'lokasi akhir']); w.writerows(baris)
print(len(baris), 'entri')
