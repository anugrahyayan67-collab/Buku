import hashlib, os
AKUN = {1: (range(5, 10), ['b-ksp.md', 'c-ka.md']), 2: (range(10, 14), ['d-kompleks.md', 'e-potensial.md']), 3: (range(14, 19), [])}
R = os.path.realpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
sidik = lambda b: hashlib.sha256(b).hexdigest()
def berkas(a):
    """Berkas yang boleh diubah akun a, relatif terhadap kimia-analitik/."""
    o = []
    for n in AKUN[a][0]:
        d = f'bab{n:02d}'
        for r, _, fs in os.walk(f'{R}/{d}'):
            for f in sorted(fs):
                p = os.path.relpath(f'{r}/{f}', R)
                if '__pycache__' in p or os.path.basename(p) in ('_e2.md', '_e2.html'): continue
                o.append(p)
        for p in (f'alat/hitung_bab{n:02d}.py', f'alat/hitung_soal{n:02d}.py', f'alat/gambar/bab{n:02d}.py'):
            if os.path.exists(f'{R}/{p}'): o.append(p)
    return o
