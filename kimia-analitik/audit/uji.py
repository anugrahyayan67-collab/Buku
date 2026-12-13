"""Pemeriksaan mandiri sampel naskah. Tidak mengimpor pembuat soal."""
import math as m, re, pathlib
from pathlib import Path
root=Path(__file__).resolve().parents[1]
def u(n,what,val,expect,tol):
    assert abs(val-expect)<=tol,(n,what,val,expect)
    print(n,what,f"{val:.9g}",'≈',expect)
u(1,'Ca sebelum pembulatan, mg/L',2.50*40.078,100.195,.00001)
u(2,'batas bawah irisan',max(5.21-.08,5.34-.06),5.28,.0001)
u(2,'batas atas irisan',min(5.21+.08,5.34+.06),5.29,.0001)
u(3,'RSD sampling, %',m.sqrt(8.2**2-1.5**2),8.1,.05)
u(4,'CaCl2, M',2.22/(40.078+35.45*2)/.500,.0400,.00005)
u(5,'Ag2CO3, M sebelum hidrolisis',(8.1e-12/4)**(1/3),.000127,5e-7)
u(6,'Ag bebas, M',1.8e-10/.050,3.6e-9,1e-12)
u(7,'Cl, %',.8125*35.45/(107.8682+35.45)/.4500*100,44.66,.006)
u(8,'cuka, % b/v',.02035*.1012*60.052*4/.1,4.95,.005)
u(8,'rasio',.1/.001,100,1e-10)
def ph(c,v):
    a=c*(50-v)/(50+v)
    return 7-m.asinh(a/2e-7)/m.log(10)
for c in [.1,.001,.0001]:
    print(c, [round(ph(c,v),3) for v in [49.9,50,50.1]],ph(c,50.1)-ph(c,49.9))
u(9,'fraksi biru',1/(1+10**(7.1-6.6)),.240,.0005)
u(10,'AgNO3, M',4.2468/(107.8682+14.007+3*15.999)/.25,.10000,.000006)
u(11,'beda energi, kJ/mol',-8.314462618*.29815*m.log(10)*(18.3-8.37),-56.7,.05)
u(12,'etanol, g/100 mL',(25*.02-27.5*.1/6)*1.5*46.07/10,.288,.0005)
u(13,'E pada 10 mL, V',.68+.05916*m.log10(10/15),.670,.0005)
u(14,'bias Ni, %',1.5*20,30,1e-6)
for H in [.23,.15,.024,.00098,.009,.01,.001]:
    print('H',H,m.exp(-88*H),100*(1-m.exp(-88*H)))
u(15,'suhu etanol, °C',1/(1/351.45-8.314462618/38600*m.log(400/760))-273.15,62,.05)
u(16,'KD',25*(.0500-.0032)/10/.0032,36.6,.05)
u(17,'kapasitas, meq/g',75.4*.1200/2,4.524,.0005)
u(18,'waktu di fase diam, %',(8-2)/8*100,75,1e-6)
u(18,'laju optimum, mm/s',m.sqrt(4/3),1.15,.005)
for n in range(1,19):
    d=root/f'bab{n:02d}'
    s='\n'.join(f.read_text() for f in sorted(d.glob('[a-y]-*.md')))
    a=(d/'_soal.txt').read_text()
    v=re.findall(r'^## (\d+\.\d+) ',s,re.M)
    e=re.findall(r'::: \{\.contoh\}(.*?)\n:::',s,re.S)
    im=re.findall(r'!\[Gambar .*?\]\((.*?)\)',s)
    assert all((d/p).is_file() for p in im)
    z=(d/'z-akhir.md').read_text()
    assert len(re.findall(r'^\*\*\d+\.\*\*',z,re.M))==a.count('|||')
    print(f'Bab {n}',len(v),len(e),sum('Perkiraan.' in b for b in e),a.count('|||'),len(im),s.count('GAMBAR NANTI'),s.count('{.otak}'),s.count('{.ilmuwan}'),s.count('{.kuis}'),sum('[P]' in row and '|||' in row for row in a.splitlines()))
for mu in (10,11.7):print(mu-1.96*.5,mu+1.96*.5)
print('selisih',1.7-1.96*m.hypot(.5,.5),1.7+1.96*m.hypot(.5,.5))
print('EBT',25*.0007,25*.024)
