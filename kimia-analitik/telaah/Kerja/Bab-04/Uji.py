"""Jalankan dengan Python, NumPy, SciPy dan Matplotlib. Baca proyek, buat ulang CSV pendukung di sini."""
from pathlib import Path
from tempfile import TemporaryDirectory
import csv, re, runpy, shutil
import numpy as np
from math import log10
from scipy.optimize import brentq
here=Path(__file__).resolve().parent
book=here.parents[1]/'Buku/kimia-analitik'
with TemporaryDirectory() as d:
    temp=Path(d)
    for p in ['alat/gambar/bab04.py','edisi/pembuka2.py']:
        (temp/p).parent.mkdir(parents=True,exist_ok=True)
        shutil.copy(book/p,temp/p)
        import subprocess,sys
        if p.startswith("alat"): z=runpy.run_path(str(temp/p))
        else: subprocess.run([sys.executable,str(temp/p)],check=True)
    files=sorted((book/'bab04/fig').glob('*.png'))+list((book/'edisi/_kerja/pembuka').glob('b04.*'))
    assert len(files)==12
    for p in files:
        assert p.read_bytes()==(temp/p.relative_to(book)).read_bytes(),p.name
print('10 gambar isi, pembuka, teks pembuka identik setelah regenerasi lokal.')
def grid(i,fields,*cols):
    with (here/f'Gambar-4.{i}.csv').open('w',newline='',encoding='utf-8-sig') as f:
        w=csv.writer(f,delimiter=';')
        w.writerow(fields.split())
        w.writerows(zip(*cols,strict=True))
def test(y,x):
    np.testing.assert_allclose(y,x,rtol=1e-9,atol=1e-13)
q=z['lq']
test(z['dG'],8.31446e-3*298.15*np.log(10**q/np.exp(-55.67/(8.31446e-3*298.15))))
grid(1,'logQ deltaG_kJ_per_mol',q,z['dG'])
# Gambar 4.2 memeriksa hasil kali ion untuk ketiga kurva di dalam skrip pembuat.
a=z['pAg']
u=[100*np.minimum(1,k*10**a/.01) for k in (8.3e-17,5e-13,1.8e-10)]
test([x[np.argmin(abs(a-z['ambang']))] for x in u],[100*8.3e-17/1.8e-10,100*5e-13/1.8e-10,100])
grid(3,'pAg I_persen Br_persen Cl_persen',a,*u)
grid(4,'suhu_C pKw pH_netral',z['T'],z['pk'],z['pk']/2)
test(10**(-z['pk']/2),np.sqrt(10**(-z['pk'])))
h=z['h']
test(h-1e-14/h,z['c'])
grid(5,'log_c_per_M pH_tanpa_air pH_dengan_air',z['lc'],-z['lc'],-np.log10(h))
F=z['F']
x=(-1.75e-5+np.sqrt(1.75e-5**2+4*1.75e-5*F))/2
test(z['vs'],100*(np.sqrt(F*1.75e-5)/x-1))
test(x*x/(F-x),1.75e-5)
grid(6,'F_M alfa_persen galat_akar_persen',F,100*x/F,100*(np.sqrt(F*1.75e-5)/x-1))
A=z['A']
test(A.sum(axis=0),1)
for n,p in enumerate([4.04,3.43,2.80,1.48]):
    test(A[n+1]/A[n],10**(p-z['pL']))
grid(7,'pNH3 alfa0 alfa1 alfa2 alfa3 alfa4',z['pL'],*A)
grid(8,'pasangan batas',['HOAc/OAc','H3PO4/H2PO4','H2PO4/HPO4','HPO4/PO4','Cu0/1','Cu1/2','Cu2/3','Cu3/4'],[4.76,2.15,7.2,12.35,4.04,3.43,2.80,1.48])
f=brentq(lambda t:t*t-10**2.44*(1-t)**2,0,1)
test(4.76+log10(f/(1-f)),7.2+log10((1-f)/f))
print('4.19 fraksi, pH',f,4.76+log10(f/(1-f)))
print('Ag monoligan pada batas',1/(1+2*10**.30))
def strength(*ions):
    assert abs(sum(c*k for c,k in ions))<1e-12
    return sum(c*k*k for c,k in ions)/2
test([strength((.1,1),(.1,-1)),strength((.02,1),(.01,-2)),strength((.1,2),(.2,-1)),strength((.01,1),(.01,-1),(.04,1),(.02,-2))],[.10,.030,.30,.07])
test([strength((.03,1),(.01,-3)),strength((.05,1),(.01,2),(.07,-1))],[.06,.08])
print('4.20 dan kuis 4.12 memenuhi neraca muatan dan nilai kekuatan ion.')
def gamma(k,r,I):
    return 10**(-.51*k*k/(1/np.sqrt(I)+r/305))
for I in (.01,.05,.1):
    for k,r in [(1,450),(2,600),(3,900)]:
        test(z['g'](k,r,I),gamma(k,r,I))
    for k,r,t in [(1,250,300),(2,500,400)]:
        print('4.10 I, |z|, rasio',I,k,(gamma(k,r,I)*gamma(k,t,I))**(-.5))
for k,c in [(10**-9.99,1e-4),(6.2e-10,1e-4)]:
    h=brentq(lambda h:h-1e-14/h-c*k/(h+k),1e-12,1,xtol=1e-23)
    print('Ka, pH, 100[H+]/F, 100[A-]/F',k,-log10(h),100*h/c,100*k/(h+k))
text='\n'.join(p.read_text() for p in sorted((book/'bab04').glob('[a-z]-*.md')))
assert [int(i) for i in re.findall(r'^([0-9]+)\. ',text.split('# Pertanyaan\n')[1].split('# Soal\n')[0],re.M)]==list(range(1,27))
assert re.findall(r'^\*\*Soal (\d+)\.',text,re.M)=='9 20 21 25 36 40 52 67'.split()
assert text.count('::: {.')==len(re.findall('^:::$',text,re.M))
assert not re.search(r'\{\{|\?\?|<<<<<<<|>>>>>>>',text)
print('26 pertanyaan, 8 pembahasan, jumlah pembuka dan penutup kotak sesuai.')
