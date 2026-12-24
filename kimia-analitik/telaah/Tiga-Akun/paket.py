"""Buat ZIP kecil untuk tiap akun dari naskah terbaru. Pakai: python3 paket.py <folder keluaran>"""
import json, os, sys, zipfile
from wilayah import AKUN, R, berkas, sidik
D = os.path.dirname(os.path.abspath(__file__)); K = sys.argv[1]; os.makedirs(K, exist_ok=True)
for a, (bab, lamp) in AKUN.items():
    kartu = open(f'{D}/KARTU.md').read().split('\n## '); pilih = [kartu[0]]
    for k in kartu[1:]:
        j = k.split('\n')[0]
        if (j.startswith('Bab ') and int(j.split()[1]) in bab) or (j.startswith('Lampiran') and lamp): pilih.append('## ' + k)
    nama = f'{K}/Akun-{a}-Bab-{bab[0]:02d}-{bab[-1]:02d}.zip'; dasar = {}
    with zipfile.ZipFile(nama, 'w', zipfile.ZIP_DEFLATED) as z:
        z.writestr('BACA-DULU.md', open(f'{D}/BACA-DULU.md').read().replace('Akun-X', f'Akun-{a}'))
        z.writestr('KARTU.md', '\n'.join(pilih))
        for p in berkas(a) + ['alat/soal.py', 'alat/periksa.py'] + [f'lampiran/{f}' for f in sorted(os.listdir(f'{R}/lampiran')) if f.endswith('.md')]:
            b = open(f'{R}/{p}', 'rb').read(); z.writestr(p, b); dasar[p] = sidik(b)
        z.writestr('DASAR.json', json.dumps(dasar, indent=0))
    json.dump(dasar, open(f'{D}/dasar-akun-{a}.json', 'w'), indent=0)
    print(nama, len(dasar), 'berkas', os.path.getsize(nama) // 1024, 'KB')
