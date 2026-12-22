"""ZIP kecil untuk tiap akun. Pakai: python3 alat/paket.py <folder keluaran>"""
import json, os, sys, zipfile, hashlib
R = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')); K = sys.argv[1]; os.makedirs(K, exist_ok=True)
AKUN = {1: range(1, 7), 2: range(7, 13), 3: range(13, 19)}
def telusur(d): return [os.path.relpath(f'{r}/{f}', R) for r, _, fs in os.walk(f'{R}/{d}') for f in sorted(fs) if '__pycache__' not in r]
for a, bab in AKUN.items():
    nama = f'{K}/KF1-Akun-{a}-Bab-{bab[0]:02d}-{bab[-1]:02d}.zip'; dasar = {}
    with zipfile.ZipFile(nama, 'w', zipfile.ZIP_DEFLATED) as z:
        z.writestr('BACA-DULU.md', open(f'{R}/BACA-DULU.md').read().replace('Akun-X', f'Akun-{a}'))
        for p in ['KESEPAKATAN.md', 'CONTOH-GAYA.md', 'alat/soal.py', 'alat/periksa.py']: z.write(f'{R}/{p}', p)
        for n in bab:
            z.write(f'{R}/kartu/bab{n:02d}.md', f'kartu/bab{n:02d}.md')
            for p in telusur(f'bahan/bab{n:02d}'): z.write(f'{R}/{p}', p)
            for p in telusur(f'bab{n:02d}') + ([f'alat/gambar/bab{n:02d}.py'] if os.path.exists(f'{R}/alat/gambar/bab{n:02d}.py') else []):
                z.write(f'{R}/{p}', p); dasar[p] = hashlib.sha256(open(f'{R}/{p}', 'rb').read()).hexdigest()
        if 1 not in bab:
            for p in telusur('bab01'): z.write(f'{R}/{p}', f'contoh-jadi/{p}')
        for f in ('a-tetapan.md', 'b-data.md'): z.write(f'{R}/../termodinamika-kimia/lampiran/{f}', f'lampiran-lama/{f}')
        for p in telusur('lampiran'): z.write(f'{R}/{p}', p); dasar[p] = hashlib.sha256(open(f'{R}/{p}', 'rb').read()).hexdigest()
    json.dump(dasar, open(f'{R}/alat/dasar-akun-{a}.json', 'w'), indent=0)
    print(nama, os.path.getsize(nama) // 1024, 'KB')
