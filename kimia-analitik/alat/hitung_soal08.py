"""Gunakan sumber yang sama dengan audit per nomor Bab 8, tanpa menulis berkas."""
from pathlib import Path
from runpy import run_path
model=run_path(str(Path(__file__).resolve().parents[1]/'audit/putaran2/bab08.py'))
for i,vals in model['calc']().items():
 print('8.'+str(i),*vals)
