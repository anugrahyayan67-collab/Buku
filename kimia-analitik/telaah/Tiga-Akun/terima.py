"""Periksa ZIP hasil satu akun. Pakai: python3 terima.py <akun> <hasil.zip> [--terapkan]"""
import difflib, json, os, re, sys, zipfile
from wilayah import AKUN, R, sidik
D = os.path.dirname(os.path.abspath(__file__)); a = int(sys.argv[1]); dasar = json.load(open(f'{D}/dasar-akun-{a}.json'))
bab = '|'.join(f'{n:02d}' for n in AKUN[a][0])
BOLEH = re.compile(rf'^(bab({bab})/(_?[a-z0-9-]+\.(md|txt)|fig/[A-Za-z0-9-]+\.png)|alat/(hitung_(bab|soal)|gambar/bab)({bab})\.py)$')
ABAI = {'BACA-DULU.md', 'KARTU.md', 'DASAR.json', 'LAPORAN.md', 'alat/soal.py', 'alat/periksa.py'}
tolak, ubah, laporan = [], [], ''
with zipfile.ZipFile(sys.argv[2]) as z:
    isi = [n for n in z.namelist() if not n.endswith('/')]
    puncak = {n.split('/')[0] for n in isi}                       # ZIP dengan satu folder pembungkus
    buang = len(puncak.pop()) + 1 if len(puncak) == 1 and all('/' in n for n in isi) and not re.match(r'(bab\d|alat|lampiran)', isi[0]) else 0
    for n in isi:
        p, b = n[buang:], z.read(n)
        if p == 'LAPORAN.md': laporan = b.decode('utf-8', 'replace')
        if p in ABAI or dasar.get(p) == sidik(b) or '__pycache__' in p: continue
        if not BOLEH.match(p): tolak.append((p, 'di luar wilayah')); continue
        t = f'{R}/{p}'; lama = open(t, 'rb').read() if os.path.exists(t) else None
        if lama is not None and sidik(lama) == sidik(b): continue
        if lama is not None and sidik(lama) != dasar.get(p): tolak.append((p, 'naskah sudah berubah sejak paket dibuat; gabungkan dengan tangan')); continue
        ubah.append((p, lama, b))
print('=== LAPORAN ===\n' + (laporan or 'TIDAK ADA LAPORAN.md'))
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
    print(len(ubah), 'berkas diterapkan. Jalankan soal.py dan kedua audit, lalu baca git diff.')
