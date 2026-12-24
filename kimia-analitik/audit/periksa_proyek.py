"""Jalankan dari mana saja. Tidak mengubah berkas sumber."""
from pathlib import Path
import re,sys,subprocess,tempfile,shutil,os
from PIL import Image
root=Path(__file__).resolve().parents[1]
tot=[0]*7
print('Bab  Subbab  Contoh  Soal  Bahas  Gambar  Otak  Ilmuwan')
for n in range(1,19):
 d=root/f'bab{n:02d}'; body='\n'.join(f.read_text() for f in sorted(d.glob('[a-y]-*.md')))
 z=(d/'z-akhir.md').read_text()
 a=(d/'_soal.txt').read_text()
 assert not any(k in body+z for k in ['GAMBAR NANTI','??','%%SOAL%%','%%JAWABAN%%','{{'])
 sb=re.findall(r'^## (\d+\.\d+) ',body,re.M)
 assert sb==[f'{n}.{i}' for i in range(1,len(sb)+1)]
 assert re.findall(r'\*\*Kuis cepat (\d+\.\d+)',body)==sb
 answer=z.split('Jawaban kuis cepat')[1].split('# Pertanyaan')[0]
 for k in sb:assert '**'+k+'**' in answer,(d,k)
 for t in re.split(r'^## \d+\.\d+ ',body,flags=re.M)[1:]:
    assert '{.contoh}' in t and t.index('{.contoh}')<t.index('{.kuis}'),(d,t[:50])
 e=re.findall(r'::: \{\.contoh\}(.*?)\n:::',body,re.S)
 for i,b in enumerate(e,1):
    assert f'Contoh {n}.{i} ·' in b and b.index('Perkiraan.')<b.index('Penyelesaian.')<b.index('Memahami hasil.'),(n,i)
 figs=re.findall(r'!\[Gambar (\d+\.\d+) .*?\]\((.*?)\)',body)
 for i,(k,p) in enumerate(figs,1):
    assert k==f'{n}.{i}'
    with Image.open(d/p) as im:im.verify()
 for suffix in ['.png','.txt']:
    assert (root/'edisi/_kerja/pembuka'/('b%02d'%n+suffix)).stat().st_size>0
 assert 'Jalur baca ·' in body
 keys=re.findall(r'^\*\*(\d+)\.\*\* \[P\]',z,re.M)
 detail=re.findall(r'^\*\*Soal (\d+)',z,re.M)
 assert sorted(detail)==sorted(keys)
 q=[x for x in a.splitlines() if '|||' in x]
 assert all(x.split('|||')[1].strip() for x in q)
 assert [int(x) for x in re.findall(r'^\*\*(\d+)\.\*\*',z,re.M)]==list(range(1,len(q)+1))
 counts=[len(sb),len(e),len(q),len(keys),len(figs),body.count('{.otak}'),body.count('{.ilmuwan}')]
 print(n,*counts,sep='\t');tot=[i+j for i,j in zip(tot,counts)]
print('Total',*tot,sep='\t')
print('Struktur dan tautan gambar lolos. Kebenaran kimia memerlukan telaah terpisah.')
if '--ulang' in sys.argv:
 with tempfile.TemporaryDirectory() as td:
    dest=Path(td)/'k';shutil.copytree(root,dest)
    def run(*cmd):
        x=subprocess.run([sys.executable,*cmd],cwd=dest,capture_output=True,text=True,env=dict(os.environ,OPENBLAS_NUM_THREADS='1'))
        if x.returncode:raise RuntimeError(x.stderr)
    files=sorted((dest/'alat').glob('hitung*.py'))
    for f in files: run(str(f))
    print('Skrip hitung selesai',len(files))
    for d in sorted(dest.glob('bab??')):
        run('alat/nomor.py',d.name,str(int(d.name[-2:])))
        run('alat/soal.py',d.name)
    for d in sorted(dest.glob('bab??')):
        for p in [d/'_soal.txt',d/'z-akhir.md',*d.glob('[a-y]-*.md')]:
            assert p.read_bytes()==(root/d.name/p.name).read_bytes(),p
    print('Naskah dan hasil regenerasi seluruh akhir bab cocok.')
