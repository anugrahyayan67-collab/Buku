"""Pemeriksaan nomor dan kelengkapan bab 2. Jalankan dari akar proyek."""
from pathlib import Path
from PIL import Image
import re
d=Path('bab02')
s='\n\n'.join(x.read_text() for x in sorted(d.glob('[a-g]-*.md')))
z=(d/'z-akhir.md').read_text()
q=(d/'_soal.txt').read_text().split('## Subbab ')[1:]
ss=re.split(r'^## 2\.\d ',s,flags=re.M)[1:]
assert len(ss)==len(q)==7
for kind,pat,n in [('Contoh',r'^\*\*Contoh ',19),('Gambar',r'^!\[Gambar ',11),('Kuis cepat',r'^\*\*Kuis cepat ',7)]:
 labels=list(map(int,re.findall(pat+r'2\.(\d+)\b',s,re.M)))
 assert labels==list(range(1,n+1)),(kind,labels)
 assert all(int(j) in labels for j in re.findall(kind+r' 2\.(\d+)\b',s+z))
for i,(sect,grp) in enumerate(zip(ss,q),1):
 C=sect.count('::: {.contoh}');G=sect.count('![Gambar');Q=grp.count('|||');P=grp.count('[P]')
 assert C>=2 and G>=1 and Q==10 and P==2
 assert sect.index('::: {.contoh}')<sect.index('**Kuis cepat')
 print('2.'+str(i),sect.splitlines()[0],C,'contoh',G,'gambar',Q,'soal',P,'dibahas')
for fn in re.findall(r'!\[.*?\]\((fig/.+?)\)',s):
 with Image.open(d/fn) as im:im.verify()
assert s.count('::: {')==s.count('\n:::\n')
assert '{{' not in z and '%%' not in z
qs=z.split('\n# Soal\n')[1].split('\n# Jawaban\n')[0]
ids=[int(x) for x in re.findall(r'^\*\*(\d+)\.\*\* \[P\]',qs,re.M)]
assert len(ids)==14 and ids==[int(x) for x in re.findall(r'^\*\*Soal (\d+)\.\*\*',z,re.M)]
assert [int(x) for x in re.findall(r'^\*\*(\d+)\.\*\*',qs,re.M)]==list(range(1,71))
assert [int(x) for x in re.findall(r'^(\d+)\. ',z.split('# Pertanyaan')[1].split('# Soal')[0],re.M)]==list(range(1,15))
assert [int(x) for x in re.findall(r'^\*\*(\d+)\.\*\*',z.split('## Menilai alasan')[1].split('# Pembahasan')[0],re.M)]==list(range(1,15))
print('Urutan dan kelengkapan teruji. Periksa konteks rujukan secara manual.')
