"""Daftar butir naskah lama per bab -> kerja/babNN.csv. Berkas yang sudah ada tidak ditimpa."""
import csv, os, re
R = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
pendek = lambda t: re.sub(r'\s+', ' ', t).strip()[:140]
for n in range(1, 19):
    d, k = f'{R}/bahan/bab{n:02d}', f'{R}/kerja/bab{n:02d}.csv'
    isi, akhir, soal = (open(f'{d}/{f}').read() for f in ('isi.md', 'akhir.md', 'soal.txt')); B = []
    if '<!-- PEMBUKA' in isi: B.append(('Pembuka', 'P', 'paragraf pembuka, pertanyaan pembuka, dan tujuan belajar bab lama'))
    for p in re.split(r'^(?=## )', isi, flags=re.M)[1:]:
        h = re.match(r'## (\d+\.\d+) (.*)', p)
        if not h: B.append(('Penutup', 'Z', pendek(p))); continue
        b = h[1]; B.append(('Subbab', b, h[2].strip()))
        B += [('Subjudul', b, x) for x in re.findall(r'^### (.*)', p, re.M)]
        lepas = re.sub(r'^\*\*(Contoh|Kuis|Gambar).*', '', re.sub(r'\*\*(Penyelesaian|Memahami hasil|Rencana|Perkiraan|Gambaran fisis)\.\*\*', '', p), flags=re.M)
        B += [('Gagasan', b, x) for x in dict.fromkeys(pendek(x) for x in re.findall(r'\*\*([^*\n]{3,90})\*\*', lepas)) if not x.startswith(('Contoh', 'Kuis'))]
        B += [('Persamaan', e, 'di subbab ' + b) for e in re.findall(r'\\text\{\((\d+\.\d+)\)\}', p)]
        B += [('Contoh', e, pendek(t)) for e, t in re.findall(r'\*\*Contoh (\d+\.\d+) · (.*?)\*\*', p)]
        B += [('Kuis cepat', e, pendek(t)) for e, t in re.findall(r'\*\*Kuis cepat (\d+\.\d+)\*\*\s*(.*)', p)]
        B += [('Gambar', e, pendek(t)) for e, t in re.findall(r'!\[Gambar (\d+\.\d+) (.*)', p)]
        B += [('Kotak ' + j, b, pendek(t)) for j, t in re.findall(r'::: \{\.(awas|terapan|dalam|inti|strategi)\}\n(.*)', p)]
        B += [('Tabel', b, pendek(t)) for t in re.findall(r'(?:^|\n\n)(\|.*\|)\n\|[-:| ]+\|', p)]
    tanya, bahas = akhir.split('# Pertanyaan (lama)')[1].split('# Pembahasan (lama)')
    B += [('Pertanyaan', a, pendek(t)) for a, t in re.findall(r'^(\d+)\. (.*)', tanya, re.M)]
    i = 0
    for x in soal.split('\n'):
        if '|||' in x: i += 1; B.append(('Soal', f'S{i}', pendek(x.split('|||')[0])))
    B += [('Pembahasan', x, '') for x in re.findall(r'\*\*Soal \{\{(\w+)', bahas)]
    if not os.path.exists(k):
        with open(k, 'w', newline='', encoding='utf-8-sig') as f:
            w = csv.writer(f, delimiter=';'); w.writerow(['jenis', 'nomor lama', 'isi lama', 'status', 'lokasi baru', 'catatan'])
            w.writerows([*b, 'BELUM', '', ''] for b in B)
    print(n, len(B))
