"""Audit Bab 6. Satuan mol/L kecuali dinyatakan lain. Jalankan dari folder mana pun."""
from pathlib import Path
from math import log10 as log,sqrt
from scipy.optimize import brentq
import csv,re
base=Path(__file__).resolve().parent
d={}
X=9.55e-8*1.3e-14*.1
def S(h):return X/h**2
def alpha(p):return 1/(1+10**(6.51-p))
def chrom(p,b=.01,s=.01,t=.01):
 a=alpha(p)
 def balance(x):return x/a+max(0,b-2.1e-10/x)+max(0,s-2.2e-5/x)-t
 x=brentq(balance,1e-18,t,xtol=1e-19)
 return [x,min(b,2.1e-10/x),x*s/2.2e-5]
def silver(f,c=0,k=8.3e-17):
 # c = konsentrasi Ag total dari AgCl yang telah larut. i = halida dari garam jenuh.
 def spec(l):
  u=10**3.31*l;v=10**7.22*l*l;D=1+u+v
  i=2*k*D/(sqrt(c*c+4*k*D)+c)
  return i,l+(c+i)*(u+2*v)/D-f,(c+i)/D
 l=brentq(lambda l:spec(l)[1],0,f)
 i,_,ag=spec(l)
 return l,i,i*234.77,ag*c
def mg():
 kb=10**-4.756
 def f(x):
  ppt=.01-7.1e-12/x**2
  n=2*ppt+x
  return n*x/(.5-n)-kb
 oh=brentq(f,sqrt(7.1e-10),.003)
 return oh,14+log(oh),7.1e-12/oh**2
def calc():
 pb=1.7e-5;ag=1.8e-10;km=7.1e-12;kb=10**-4.756
 d[2]=[ag/.05];x=sqrt(1.5e-5/.1);d[3]=[x,100*(1-x/.02)]
 d[5]=[sqrt(pb/.01),pb/.1**2,1.6e-8/.1,3e-34/10**(-4.76*3)]
 d[6]=[1.118e-5*12*2500**2];d[7]=[sqrt(1500/9/1.118e-5)]
 d[8]=[(.08/.58)**3];d[9]=[log(.001)/log(.05/.55)];d[10]=[.05*6/1.05]
 r=brentq(lambda s:s*(.1+2*s)**2-pb,0,.1)
 d[12]=[.005*(.05/1.05)**2,(pb/4)**(1/3)*278.1,r,r*278.1]
 d[13]=[v for p in [1.5,3,5] for v in (X*10**(2*p),log(X)+2*p)]
 d[14]=[.5*log(8e-27/.001/X)]
 d[15]=[6.3e-36/S(.1),.01*S(.1)/2.5e-22,.01*S(.01)/2.5e-22]
 d[16]=[.5*log(k/c/X) for k,c in [(3.2e-19,.0001),(6.3e-18,.01)]]
 d[18]=[.01*S(.3)/k for k in [1.6e-24,2.5e-22]]
 d[19]=[sqrt(X*c/k) for c,k in [(.01,2.5e-22),(1e-5,8e-27),(.01,1.6e-24)]]
 d[24]=[ag/.05,ag/.10];d[25]=[100*pb/.1**2/.02,sqrt(pb/.02)]
 m=(.05-.0017)*278.1;d[29]=[96.6,m,m/30,8e-28/S(.3)]
 d[30]=[S(.2),100*8e-27/S(.2)/.01]
 d[36]=[.01*S(.05)/k for k in [2.5e-22,4e-21,3.2e-19]]
 d[37]=[km/10**(2*p-28) for p in [9,9.5]]
 d[38]=[14+log(sqrt(km/.05)),kb/sqrt(km/.05)]
 d[43]=[.5*kb/sqrt(km/.01),14+log(kb*.5),km/(kb*.5)**2,3e-34/(kb*.5)**3]
 d[44]=[1/(1+10**.329+10**(6.351+10.329-20))]
 x,b,q=chrom(4);d[45]=[x,b,.01*x];d[46]=[2.4e-5/3.2e-7]
 d[49]=[brentq(lambda p:chrom(p,.001,.05)[1]-1e-6,3,6),brentq(lambda p:chrom(p,.001,.05)[2]-1,3,6),*chrom(4.7,.001,.05)]
 d[50]=[6/.005];d[51]=[1239.841984/l*k for l in (589,766.5) for k in (1,96.48533)]
 d[55]=[24.5/500000*1e6]
 d[59]=[5/(silver(1,0,ag)[1]*143.32)]
 d[64]=[v for f in (1,6) for v in silver(f,2/143.32)]
 d[65]=[1.6e-8/.01,sqrt(pb/.01),3e-13/.01]
 d[66]=[(pb/4)**(1/3)*278.1]
 d[70]=[.5/.03,-log(.5/.03*1e-6)];d[71]=[1,.001/63.546];d[72]=[.5/.9/.1]
 return d
if __name__=='__main__':
 calc()
 for i,vals in d.items():print(i,*['%.6g'%v for v in vals])
 print(len(d),mg(),chrom(4.7),chrom(7))
 notes={}
 for ids,n in [
 ((1,20,21,22,23),'Urutan pemisahan, kation yang tersisa dan kondisi selektivitas.'),
 ((2,3,5,24,25,65),'Ksp berdasarkan kadar bebas dan pangkat stoikiometri pada volume tetap.'),
 ((4,54,73),'Bandingkan hasil dengan latar, kontrol dan kemungkinan gangguan.'),
 ((6,7),'RCF tanpa dimensi, r dalam cm dan putaran per menit.'),
 ((8,9),'Pengenceran berulang untuk pengotor terlarut, cairan tertahan tetap.'),
 ((10,11),'Bedakan volume dan kadar formal, serta pengaruh pemanasan pada skala kecil.'),
 ((12,),'Cu sisa mmol, massa per mL air, s dalam HCl dan massa per mL HCl. Tambahkan 2s pada klorida awal.'),
 ((13,14,15,16,17,18,19,30,36),'Gunakan konvensi pasangan tetapan (6.3). Bedakan kondisi jenuh, lewat jenuh dan sisa sesudah mengendap.'),
 ((26,31,32,34,39,40,56,60),'Periksa jumlah atom, muatan dan perubahan bilangan oksidasi jika ada.'),
 ((27,28,35,41,63),'Pengaruh kompleksasi, keasaman, asal pereaksi atau bentuk padatan terhadap penafsiran.'),
 ((29,),'Persen Pb mengendap, massa mg, volume mL dan sisa Pb bebas di golongan II.'),
 ((33,42,57,67,69),'Ikuti fraksi endapan dan cairan, bedakan dugaan dan penegasan khusus.'),
 ((37,38,43),'Batas kejenuhan hidroksida. NH3 dan NH4+ adalah konsentrasi bebas.'),
 ((44,46,48),'Fraksi karbonat atau perbandingan tetapan garam dengan stoikiometri sama.'),
 ((45,),'Neraca Cr setelah pengendapan. Urutan CrO4 bebas, Ba bebas, Q Sr.'),
 ((49,),'Dua batas pH lalu CrO4 bebas, Ba bebas dan Q/K Sr pada pH 4,7.'),
 ((47,52,53),'Kekhasan warna atau endapan dan gangguan dari komponen lain.'),
 ((50,68),'Lacak ion yang dibawa pereaksi dan komponen yang hilang saat pelarutan.'),
 ((51,),'Energi hc/lambda per foton dalam eV lalu kJ per mol foton.'),
 ((55,),'PPM volume dalam model homogen, bukan taksiran paparan setempat.'),
 ((58,),'Pembentukan bertahap dan pengaruh terhadap lewat jenuh lokal.'),
 ((59,),'Kapasitas satu garam dengan neraca ligan pada kondisi contoh.'),
 ((61,62),'Sifat redoks dan keterbatasan kesimpulan dari warna.'),
 ((64,),'Pada tiap kadar NH3: L, iodida M, mg AgI, Q AgCl. Perak berasal dari dua garam.'),
 ((66,),'Kelarutan ideal PbCl2 dalam mg/mL pada suhu model.'),
 ((70,71,72),'Batas massa dibagi volume dan perolehan kembali, pD memakai g/mL bila relevan.')]:
  for i in ids: notes[i]=n
 rows=[l.split('|||') for l in (base.parents[1]/'bab06/_soal.txt').read_text().splitlines() if '|||' in l]
 assert len(rows)==len(notes)==73 and len(d)==37
 with (base/'Bab-06.csv').open('w',encoding='utf-8-sig',newline='') as f:
  out=csv.writer(f);out.writerow(['Soal','Pertanyaan','Kunci setelah telaah','Nilai pembanding atau besaran bantu','Dasar pemeriksaan'])
  for i,(q,a) in enumerate(rows,1):
   out.writerow([f'6.{i}',q.split('[P]')[-1].strip(),a.strip(),', '.join('%.8g'%v for v in d[i]) if i in d else '—',notes[i]])
