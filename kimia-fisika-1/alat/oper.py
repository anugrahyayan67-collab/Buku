#!/usr/bin/env python3
"""Periksa, baca, bandingkan, atau kemas salinan lengkap. Tidak menggabungkan otomatis."""
import argparse, hashlib, json, re, subprocess, sys, tempfile, zipfile
from pathlib import Path, PurePosixPath

ROOT = Path(__file__).resolve().parents[1]
DASAR = 'DASAR.json'
def digest(b):
    return hashlib.sha256(b).hexdigest()

def filelist():
    result = {}
    for p in sorted(ROOT.rglob('*')):
        rel = p.relative_to(ROOT)
        if set(rel.parts) & {'.git','.venv','__pycache__','.pytest_cache','.ipynb_checkpoints','.DS_Store','__MACOSX'}:
            continue
        if p.is_symlink():
            raise ValueError(f'Periksa tautan simbolis {rel}.')
        if not p.is_file() or p.suffix.lower() in {'.pyc','.pyo','.zip','.tmp','.bak'} or p.name.startswith(('~$', '._')):
            continue
        if p.name in {'.env','.netrc','id_rsa','id_ed25519'} or p.suffix in {'.pem','.key'}:
            raise ValueError(f'Berkas pribadi di folder kerja perlu dipisahkan sebelum dikemas. Lihat {rel}.')
        result[rel.as_posix()] = digest(p.read_bytes())
    return result

def cek_salinan(dat):
    base = json.loads(dat.decode('utf-8'))
    if base.get('versi') != 'KF1-Astra-06' or 'berkas' not in base or '00-MULAI.txt' not in base['berkas']:
        raise ValueError('DASAR.json tidak sesuai dengan Astra 06.')
    return base['berkas']

def baca_arsip(p,dat):
    hashes = {}
    with zipfile.ZipFile(p) as z:
        for zi in z.infolist():
            if zi.is_dir():
                continue
            name=zi.filename
            if '..' in PurePosixPath(name).parts or name.startswith('/') or name in hashes or '\\' in name:
                raise ValueError(f'Nama ganda atau jalur tak sesuai di ZIP, {name}')
            hashes[name]=digest(z.read(zi))
        if DASAR not in hashes or '00-MULAI.txt' not in hashes:
            raise ValueError('DASAR.json dan 00-MULAI.txt harus berada di tingkat teratas ZIP.')
        if cek_salinan(z.read(DASAR)) != cek_salinan(dat):
            raise ValueError('Dasar versi berbeda. Cari salinan induk bersama. Tidak ada yang ditimpa.')
    return hashes

def baca_bab(n):
    folder = ROOT/f'bab{n:02d}'
    ps = sorted(folder.glob('[a-y]-*.md'))
    if not ps:
        raise ValueError(f'Bab {n} belum berisi naskah baru. Lihat kartu dan bahan.')
    ps += list(folder.glob('z-akhir.md'))
    return '\n\n'.join(p.read_text(encoding='utf-8').strip() for p in ps)+'\n'

def cek_bab():
    errors=[]
    for material in sorted((ROOT/'bahan').glob('bab*/isi.md')):
        for pic in re.findall(r'!\[.*?\]\((fig/[^)]+)\)',material.read_text(encoding='utf-8')):
            if not (material.parent/pic).is_file():
                errors.append(f'{material.parent.name} merujuk gambar bahan yang hilang, {pic}.')
    for d in sorted(ROOT.glob('bab[0-9][0-9]')):
        if not d.is_dir():
            continue
        n=int(d.name[3:])
        if not list(d.glob('[a-y]-*.md')):
            errors.append(f'{d.name} belum mempunyai isi. Simpan hanya folder yang sedang dikerjakan.')
            continue
        for ref in re.findall(r'!\[[^\]]*\]\((fig/[^)]+)\)',baca_bab(n)):
            if not (d/ref).is_file():
                errors.append(f'{d.name}/{ref} dirujuk tetapi tidak ada.')
        paths = [d/x for x in ('_soal.txt','_akhir.md','z-akhir.md')]
        if all(p.is_file() for p in paths):
            with tempfile.TemporaryDirectory() as tmp:
                # Jalankan pembangkit hanya pada salinan kerja sementara.
                t=Path(tmp)
                (t/'alat').mkdir()
                (t/d.name).mkdir()
                prog=t/'alat/soal.py'
                prog.write_bytes((ROOT/'alat/soal.py').read_bytes())
                for p in paths[:2]:
                    (t/d.name/p.name).write_bytes(p.read_bytes())
                run=subprocess.run([sys.executable,'-B',str(prog),d.name],cwd=t,capture_output=True)
                if run.returncode:
                    errors.append(f'Pembuatan akhir {d.name} gagal. Periksa kedua sumbernya.')
                elif (t/d.name/paths[2].name).read_text(encoding='utf-8') != paths[2].read_text(encoding='utf-8'):
                    errors.append(f'Akhir {d.name} tertinggal. Jalankan python3 -B alat/soal.py {d.name}.')
        elif any(p.exists() for p in paths):
            print('PROSES akhir bab', d.name, 'belum lengkap.')
    return errors

def banding(base,left,right):
    konflik=0
    for k in sorted((set(base)|set(left)|set(right))-{DASAR}):
        a,b,c=base.get(k),left.get(k),right.get(k)
        if b==c==a:
            continue
        if a is not None and (b is None or c is None):
            print('HILANG',('lokal' if b is None else ''),('ZIP' if c is None else ''),k)
            konflik+=1
        elif b==c:
            print('SAMA DI KEDUANYA',k)
        elif a==b:
            print('HANYA ZIP',k)
        elif a==c:
            print('HANYA LOKAL',k)
        else:
            print('TINJAU KEDUANYA',k)
            konflik+=1
    print(f'Perlu keputusan pada {konflik} jalur. Isi kedua salinan tetap utuh.')
    return 1 if konflik else 0

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    opts=parser.add_mutually_exclusive_group()
    opts.add_argument('--baca',type=int,choices=range(1,19),metavar='N')
    opts.add_argument('--banding',type=Path,metavar='ZIP')
    opts.add_argument('--kemas',type=Path,metavar='ZIP_BARU')
    args=parser.parse_args()
    if args.baca:
        sys.stdout.write(baca_bab(args.baca))
        return 0
    dat=(ROOT/DASAR).read_bytes()
    base=cek_salinan(dat)
    local=filelist()
    if args.banding:
        return banding(base,local,baca_arsip(args.banding,dat))
    miss=sorted(set(base)-set(local))
    changes=sorted(k for k in local if k!=DASAR and local[k]!=base.get(k))
    for k in changes:
        print('UBAH' if k in base else 'BARU',k)
    print(f'{len(local)} berkas, {len(changes)} berubah atau baru, {len(miss)} hilang dari dasar.')
    problems=['HILANG '+x for x in miss]+cek_bab()
    if problems:
        for x in problems:
            print(x)
        print('Kembali ke salinan utuh dan perbaiki bagian yang disebut. Naskah kerja tidak dihapus.')
        return 2
    print('Berkas dasar tersedia. Rujukan gambar dan sinkronisasi akhir bab telah diperiksa.')
    if args.kemas:
        dst=args.kemas.resolve()
        if dst.suffix.lower()!='.zip' or ROOT in dst.parents or dst.exists():
            raise ValueError('Gunakan nama ZIP baru di luar folder proyek. Tidak boleh menimpa.')
        # Bentuk arsip baru dan pastikan tiap berkas utuh sesudah dikompres.
        with zipfile.ZipFile(dst,'x',compression=zipfile.ZIP_DEFLATED,compresslevel=7) as z:
            for k in sorted(local,key=lambda k:(k!='00-MULAI.txt',k.count('/'),k)):
                z.write(ROOT/k,k)
        if baca_arsip(dst,dat)!=local:
            raise ValueError('Isi ZIP berbeda dari folder kerja. Jangan teruskan salinan tersebut.')
        print(f'Salinan lengkap teruji ulang, {dst.name} ({dst.stat().st_size} byte).')
    return 0
if __name__=='__main__':
    try:
        sys.exit(main())
    except (ValueError,OSError,zipfile.BadZipFile) as exc:
        print(f'Periksa masukan. {exc}',file=sys.stderr)
        sys.exit(2)
