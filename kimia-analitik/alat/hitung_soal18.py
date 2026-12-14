"""Periksa bank soal Bab 18 tanpa menulis ulang naskah hasil penyuntingan."""
from pathlib import Path
from runpy import run_path
import csv
root=Path(__file__).resolve().parents[1]
audit=root/'audit/akun-B'
qs=[l.split('|||') for l in (root/'bab18/_soal.txt').read_text().splitlines() if '|||' in l]
assert all(len(x)==2 and all(t.strip() for t in x) for x in qs)
with (audit/'Bab-18.csv').open(encoding='utf-8-sig') as f:
 rows=list(csv.reader(f))[1:]
assert len(rows)==len(qs)
for n,((q,a),r) in enumerate(zip(qs,rows),1):
 assert r[-1].strip()==a.strip(), ('Kunci berbeda dari audit',n)
run_path(str(audit/'hitung18.py'),run_name='__main__')
