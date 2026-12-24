"""Periksa ZIP hasil satu akun. Pakai: python3 terima.py <akun> <hasil.zip> [--terapkan]"""
import difflib, json, os, re, sys, zipfile
import hashlib
D = os.path.dirname(os.path.abspath(__file__)); R = os.path.normpath(f'{D}/..'); sidik = lambda b: hashlib.sha256(b).hexdigest()
AKUN = {1: range(1, 7), 2: range(7, 10), 3: range(13, 19)}; LAMP = {1: 'x', 2: 'c', 3: 'a'}; a = int(sys.argv[1]); dasar = json.load(open(f'{R}/DASAR.json')); lampau = [json.load(open(f'{R}/riwayat/{f}')) for f in sorted(os.listdir(f'{R}/riwayat')) if f.startswith('DASAR')]; kenal = lambda p, h: any(d.get(p) == h for d in [dasar, *lampau])
bab = '|'.join(f'{n:02d}' for n in AKUN[a]); L = LAMP[a]
BOLEH = re.compile(rf'^(bab({bab})/(_?[a-z0-9-]+\.(md|txt)|fig/[A-Za-z0-9-]+\.png)|alat/gambar/(bab({bab})|lampiran-{L})\.py|alat/hitung_(bab|soal)({bab})\.py|kerja/bab({bab})\.csv|laporan/bab\d\d-telaah\.md|(sumber|laporan)/(bab({bab})|lampiran-{L})\.md|lampiran/({L}-[a-z-]+\.md|fig/{L}-[a-z0-9-]+\.png))$')
tolak, ubah, laporan = [], [], ''
with zipfile.ZipFile(sys.argv[2]) as z:
    isi = [n for n in z.namelist() if not n.endswith('/')]
    puncak = {n.split('/')[0] for n in isi}                       # ZIP dengan satu folder pembungkus
    buang = len(puncak.pop()) + 1 if len(puncak) == 1 and all('/' in n for n in isi) and not re.match(r'(bab\d|alat|lampiran|bahan|kartu|00-MULAI|ATURAN)', isi[0]) else 0
    for n in isi:
        p, b = n[buang:], z.read(n)
        if p.startswith('laporan/') and dasar.get(p) != sidik(b): laporan += b.decode('utf-8', 'replace')
        if p in ('DASAR.json', 'LANJUT.md') or kenal(p, sidik(b)) or '__pycache__' in p: continue
        if not BOLEH.match(p): tolak.append((p, 'di luar wilayah')); continue
        t = f'{R}/{p}'; lama = open(t, 'rb').read() if os.path.exists(t) else None
        if lama is not None and sidik(lama) == sidik(b): continue
        if lama is not None and not kenal(p, sidik(lama)): tolak.append((p, 'naskah sudah berubah sejak paket dibuat; gabungkan dengan tangan')); continue
        ubah.append((p, lama, b))
hilang = [p for p in dasar if BOLEH.match(p) and p not in {n[buang:] for n in isi}]
if hilang: print('HILANG dari ZIP (tidak dihapus di sini):', hilang)
print('=== LAPORAN ===\n' + (laporan or 'TIDAK ADA LAPORAN'))
print('\n=== PERUBAHAN ===')
for p, l, b in ubah:
    if p.endswith('.png'): print(f'{p}: gambar', 'baru' if l is None else 'diganti', '-> lihat dengan mata'); continue
    x, y = (l or b'').decode().split('\n'), b.decode().split('\n')
    d = [q for q in difflib.unified_diff(x, y, lineterm='', n=0) if q[:1] in '+-' and q[:3] not in ('+++', '---')]
    print(f'{p}: kata {len(" ".join(x).split())} -> {len(" ".join(y).split())}; baris +{sum(q[0] == "+" for q in d)} -{sum(q[0] == "-" for q in d)}' + ('  <- BACA SEBELUM DIJALANKAN' if p.endswith('.py') else ''))
for p, s in tolak: print('DITOLAK', p, '-', s)
if '--terapkan' in sys.argv:
    for p, _, b in ubah:
        os.makedirs(os.path.dirname(f'{R}/{p}'), exist_ok=True); open(f'{R}/{p}', 'wb').write(b)
    print(len(ubah), 'berkas diterapkan. Jalankan gerbang.py, soal.py, dan periksa.py, hitung ulang angkanya, lalu isi PETA-MIGRASI.csv.')
