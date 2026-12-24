from pathlib import Path
from collections import Counter
import re
b=Path(__file__).resolve().parents[1]/'bab03'
s='\n\n'.join(p.read_text() for p in sorted(b.glob('[a-h]-*.md')))
z=(b/'z-akhir.md').read_text()
def seq(label,pat,n,data=s):
 a=list(map(int,re.findall(pat,data,re.M)))
 assert a==list(range(1,n+1)),(label,a)
 print(label,1,'–',n)
seq('Subbab',r'^## 3\.(\d+) ',8)
seq('Contoh',r'^\*\*Contoh 3\.(\d+)',24)
seq('Gambar',r'^!\[Gambar 3\.(\d+)',13)
seq('Persamaan',r'\\text\{\(3\.(\d+)\)\}',18)
seq('Kuis',r'^\*\*Kuis cepat 3\.(\d+)',8)
seq('Pertanyaan',r'^(\d+)\. ',16,z.split('# Pertanyaan')[1].split('# Soal')[0])
seq('Pedoman konsep',r'^\*\*(\d+)\.\*\* ',16,z.split('## Menilai alasan')[1].split('# Pembahasan')[0])
bank=z.split('# Soal')[1].split('# Jawaban')[0]
seq('Soal',r'^\*\*(\d+)\.\*\* ',80,bank)
keys=sorted(map(int,re.findall(r'\| (\d+) \|',z.rsplit('# Jawaban',1)[1].split('## Menilai alasan')[0])))
assert keys==list(range(1,81)),keys
print('Kunci 1 – 80')
mark=re.findall(r'^\*\*(\d+)\.\*\* \[P\]',bank,re.M)
assert mark==re.findall(r'^\*\*Soal (\d+)\.',z,re.M) and len(mark)==16
print('Pembahasan',*mark)
pars=Counter(p.strip() for p in s.split('\n\n') if len(p.strip())>115)
assert max(pars.values())==1
print('Tidak ada salinan persis paragraf panjang yang dipisah baris kosong dalam materi.')
