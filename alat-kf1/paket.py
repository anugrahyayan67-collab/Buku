"""Satu ZIP Induk yang sama untuk semua akun. Pakai: python3 alat/paket.py <folder keluaran> <versi>"""
import hashlib, json, os, sys, zipfile
R = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')); K, V = sys.argv[1], sys.argv[2]; os.makedirs(K, exist_ok=True)
F = {}
for r, ds, fs in os.walk(R):
    ds[:] = [d for d in ds if d != '__pycache__']
    for f in fs:
        p = os.path.relpath(f'{r}/{f}', R)
        if p not in ('DASAR.json', 'alat/siapkan.py', 'alat/paket.py', 'alat/terima.py', 'alat/inventaris.py', 'alat/pratinjau.py') and not p.startswith('riwayat/'): F[p] = f'{r}/{f}'
for f in ('PANDUAN-SEPTIAN.md', 'PANDUAN-BUKU.md', 'PROMPT-BUKU.md'): F[f'standar/{f}'] = f'{R}/../{f}'
for f in ('a-tetapan.md', 'b-data.md'): F[f'lampiran-lama/{f}'] = f'{R}/../termodinamika-kimia/lampiran/{f}'
G = f'{R}/../termodinamika-kimia/alat/gambar'
for f in os.listdir(G):
    if f.endswith('.py'): F[f'lama/gambar/{f}'] = f'{G}/{f}'
dasar = {p: hashlib.sha256(open(t, 'rb').read()).hexdigest() for p, t in sorted(F.items())}
json.dump(dasar, open(f'{R}/DASAR.json', 'w'), indent=0)
nama = f'{K}/Kimia-Fisika-1-Induk-{V}.zip'
with zipfile.ZipFile(nama, 'w', zipfile.ZIP_DEFLATED) as z:
    for p, t in sorted(F.items()): z.write(t, p)
    z.write(f'{R}/DASAR.json', 'DASAR.json')
print(nama, len(F), 'berkas', os.path.getsize(nama) // 1024, 'KB')
