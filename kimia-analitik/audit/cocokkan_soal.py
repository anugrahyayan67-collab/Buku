"""Cocokkan per nomor dengan naskah sesudah penggantian ID rujukan."""
from pathlib import Path
import csv,re
root=Path(__file__).resolve().parents[1]
hasil=[]
def norm(s):return re.sub(r'^(@\S+ |\[P\] )+','',s.strip())
for n in range(1,19):
 name=f'bab{n:02}'
 folder='putaran2' if n<9 else 'akun-B'
 berkas=root/'audit'/folder/f'Bab-{n:02}.csv'
 with berkas.open(encoding='utf-8-sig') as f:rows=list(csv.reader(f))[1:]
 soal=[l.split('|||') for l in (root/name/'_soal.txt').read_text().splitlines() if '|||' in l]
 ids={s.split()[0][1:]:i for i,(s,a) in enumerate(soal,1) if s.startswith('@')}
 def resolve(s):return re.sub(r'\{\{(\w+)\}\}',lambda m:str(ids[m.group(1)]),norm(s))
 j=1 if n<9 else 5
 assert len(rows)==len(soal)
 for i,(l,(q,a)) in enumerate(zip(rows,soal),1):
  assert l[0]==(f'{n}.{i}' if n<9 else str(i)),l[0]
  assert resolve(l[j])==resolve(q),(n,i,resolve(l[j]),resolve(q))
  assert resolve(l[j+1])==resolve(a),(n,i)
  hasil.append([n,i,resolve(q),resolve(a),str(berkas.relative_to(root))])
assert len(hasil)==1202
with (root/'audit/Indeks-1202.csv').open('w',encoding='utf-8-sig',newline='') as f:
 w=csv.writer(f);w.writerow(['Bab','Nomor','Soal','Kunci','Catatan pemeriksaan']);w.writerows(hasil)
print(len(hasil),'pasangan soal dan kunci cocok dengan audit.')
