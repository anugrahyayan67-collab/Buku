"""Pembanding Bab 5, konsentrasi mol/L, suhu 25 C kecuali dinyatakan lain."""
from pathlib import Path
from scipy.optimize import brentq,minimize_scalar
import numpy as np,csv
root=Path(__file__).resolve().parents[2]
K=1e-14
C=[6.351,10.329];P=[2.148,7.199,12.35];O=[1.250,4.266];Cit=[3.128,4.761,6.396];Ac=[4.756];Am=[9.244]
def alpha(p,pk):
 w=10.**np.cumsum([0]+[p-t for t in pk])
 return w/w.sum()
def charge(p,k):
 a=alpha(p,k);return a@np.arange(len(a))
def ph(k,f,n=0):
 return brentq(lambda p:10**-p+n-10**(p-14)-f*charge(p,k),0,14)
def buf(p,k,f):
 a=alpha(p,k);j=np.arange(len(a)-1,-1,-1)
 return [j@a,np.log(10)*f*(((j-j@a)**2)@a)]
def sol(sp,pk,r=1):
 def mass(p):return (sp/(r**r*alpha(p,pk)[2]))**(1/(1+r))
 def res(p):return mass(p)*(2-charge(p,pk))+10**-p-10**(p-14)
 p=brentq(res,5,14)
 return [p,mass(p),*alpha(p,pk)]
def w(l,logs):return 10.**np.cumsum([0]+[np.log10(l)+t for t in logs])
def ag(F,p=None,sp=1.8e-10):
 a=1 if p is None else alpha(p,Am)[1]
 def spec(l):
  b=w(l,[3.31,3.91]);s=np.sqrt(sp*b.sum());return s,b/b.sum()
 def bal(l):
  s,b=spec(l);return l/a+s*(b[1]+2*b[2])-F
 l=brentq(bal,1e-20,F)
 s,b=spec(l);return [s,s*143.32,l,b[0]]
def amph(k,f):
 u,v=10.**-np.array(k[:2]);return -np.log10((u*(v*f+K)/(f+u))**.5)
def hh(f):
 a=10**-2.865;h=2*a*f/(a+f+np.sqrt((a+f)**2+4*a*f));return -np.log10(h)
def ca(p):return np.sqrt(1.7e-9/alpha(p,O)[2])
def ox(p):return alpha(p,O)[2]
def openC(m):
 h=10**-m;b=.034*4.2e-4*10**-C[0]/h;return b,b*10**-C[1]/h
def rain(m):return 10**-m-10**(m-14)-np.dot(openC(m),[1,2])
def test():
 d={}
 kb=10**(-14+C[1]);s=(8.1e-12/4)**(1/3)
 d[1]=10**(-14+3.17)/(2*(3.9e-11/4)**(1/3))
 d[2]=[s,kb/s];d[3]=[(5e-9)**.5,kb/(5e-9)**.5]
 d[6]=[2*.02+.02,.04+2*.01]
 cat=60.1/40.078*2+9.7/24.305*2+2/39.098;an=244/61.017+35.5/35.45+96/96.06
 d[8]=[cat,an,an-cat,(an-cat)*22.990,100*(cat+46/22.99-an)/(cat+46/22.99+an)]
 d[10]=14+np.log10((1+np.sqrt(5))*5e-8)
 fe=(7.9e-16/4)**(1/3);d[11]=[fe,14+np.log10(2*fe),K/(2*fe)]
 d[12]=[-.5*np.log10(6.2e-15+i) for i in [0,K]]+[ph([-np.log10(6.2e-10)],1e-5)]
 d[13]=[*sol(8.1e-12,C,2),sol(8.1e-12,C,2)[1]/s]
 d[14]=(3.9e-11/(4*alpha(2.5,[3.17])[1]**2))**(1/3)
 d[15]=7.1e-12/1e-10
 d[16]=[ca(2),ca(2)*.2*128.10*1000,ca(2)/ca(7)]
 d[17]=brentq(lambda p:ox(p)*.04001*1e-5-1.7e-9,0,6)
 d[18]=[(1+10**(1.99-p))**.5 for p in (1,2)]+[ca(p)/ca(7) for p in (1,2)]
 d[19]=brentq(lambda pk:alpha(7,[pk])[1]/alpha(3,[pk])[1]-100,1,10)
 d[20]=ag(.5);si=ag(1,sp=8.3e-17)[0];d[21]=[si,ag(1)[0]/si]
 d[22]=1.8e-10/7.4e-6
 oh=10**-4.76;d[23]=[4.8e-20/oh**2*w(l,[4.04,3.43,2.8,1.48]).sum() for l in (.5,.05)]+[2e-39/oh**3]
 d[25]=[ag(2)[0],ag(1)[0],ag(2)[0]/ag(1)[0]]
 d[26]=[ag(1,p)[:3] for p in (9,10.5)]
 d[27]=3.745+np.log10(1.5);d[28]=.025*10**.298*144.1;d[29]=4.756+np.log10(1.5)
 d[30]=[hh(f) for f in (.1,.01)];d[31]=.02*10**(9.244-9.5)*53.49
 d[32]=10**(6.865-7.199);d[33]=buf(5,Ac,.1)[1]+np.log(10)*(1e-5+1e-9)
 d[35]=[.05*121.14,50/(1+10**(-.27))]
 d[36]=[45/11,np.log(10)*.2*.05*1000/4]
 r=10**(7.4-7.199);d[37]=[.05*r/(1+r)*174.18,.05/(1+r)*136.09]
 d[39]=[buf(p,Ac,.05)[1]+buf(p,[9.24],.05)[1]+np.log(10)*(10**-p+10**(p-14)) for p in (4.76,7,9.24)]
 for i,k,f,n in [(40,O,.02,0),(41,[1.86,7.17],.05,0),(42,Cit,.05,0),(43,O,.1,.2),(44,P,.02,.06),(46,O,.1,.1),(47,[2.95,5.408],.05,.05),(48,[1.86,7.17],.1,.1),(62,[2.34,9.69],.05,.05)]:
  p=ph(k,f,n);d[i]=[p,*alpha(p,k)]
  if i in [46,47,48,62]:d[i]+=[amph(k,f),np.mean(k)]
 d[42]+=[ph(Cit[:1],.05)]
 p=brentq(rain,0,14);d[45]=[p,*openC(p)]
 d[50]=[[amph(P,f),ph(P,f,f)] for f in (.001,.0001)]
 d[51]=[alpha(p,C) for p in (6,8,10)];d[52]=alpha(5,Cit)
 for i,k,j in [(53,O,1),(54,P,2)]:
  p=minimize_scalar(lambda p:-alpha(p,k)[j],bounds=(0,14),method='bounded').x;d[i]=[p,alpha(p,k)[j]]
 d[56]=[buf(p,O,.05) for p in (1.25,2.76,4.27)]
 d[57]=[ph([3.17],.01,t) for t in (0,.01)]
 d[58]=np.log10(.01*alpha(9,Ac)[0]);d[60]=[ph(Am,.1,t) for t in (0,.1)]
 p=np.mean(P[:2]);d[61]=[p,np.log10(.01*alpha(p,P)[0]),ph(P,.01,.01)]
 d[63]=alpha(2,[2.35,9.78]);d[64]=(6+9.17)/2
 d[66]=[8.07-.028*12,7.4+.028*12]
 d[68]=[14/2**13,14/2**14]
 d[69]=brentq(lambda p:10**-p+.01*alpha(p,Am)[0]-10**(p-14)-.02*alpha(p,Ac)[1],0,14)
 d[70]=ph(C,.010,.015)
 return d
if __name__=='__main__':
 d=test()
 for i,j in d.items():print(i,*(f'{v:.7g}' for v in np.ravel(j)))
 notes={}
 for ids,note in [
 ((1,2,3),'Uji protonasi lewat Kb/F sesudah menaksir kelarutan dari stoikiometri.'),
 ((4,10,11,12),'Uji kontribusi air lewat Kw dan tanda perubahan pH.'),
 ((5,6,7,9),'Cek jumlah atom dan muatan semua spesies, termasuk ion pendamping.'),
 ((8,),'Urutan angka: jumlah kation tanpa Na, anion, selisih dalam meq/L, Na mg/L dan galat persen.'),
 ((13,),'Neraca karbon dan muatan tertutup. pH, s, tiga fraksi dan rasio s.'),
 ((14,15,16,17,18,19),'Ksp memakai ion bebas. Perhatikan koefisien ion, pangkat, dan protonasi pada pH tetap.'),
 ((20,21,22,25),'Neraca amonia termasuk kompleks satu dan dua ligan. Protonasi diabaikan.'),
 ((23,),'Batas formal total Cu untuk dua kadar NH3 bebas lalu batas Fe bebas, pH 9,24.'),
 ((24,),'Kelarutan bersyarat dalam basa berlebih dan pembentukan aluminat.'),
 ((26,),'Tiap pH memberi s dalam mol/L, massa g/L dan NH3 bebas. Neraca ligan termasuk NH4+.'),
 ((27,28,29,31,35,37),'Hitung perbandingan mol setelah netralisasi dan periksa volume akhir serta massa garam.'),
 ((30,),'Akar positif persamaan kuadrat untuk pasangan berkadar formal sama.'),
 ((32,38),'Bedakan aktivitas dan kadar formal. Periksa suhu dan kondisi pembacaan.'),
 ((33,36,39),'Turunan lokal pH, air dihitung sekali. Soal 36 membandingkan perubahan berhingga dan pendekatan lokal.'),
 ((34,65),'Kedekatan pKa, interaksi ion dan kompatibilitas sistem.'),
 ((40,41,42,43,44,46,47,48,62),'Neraca muatan semua tahap. pH lalu fraksi menurut urutan pelepasan proton. Untuk amfiprotik diikuti pendekatan dan rata-rata.'),
 ((45,),'CO2 tetap menurut Henry, pH lalu bikarbonat dan karbonat.'),
 ((49,),'Bandingkan penerimaan dan pelepasan proton oleh kedua anion.'),
 ((50,),'Tiap kadar memberi hasil (5.8) lalu neraca lengkap.'),
 ((51,52,53,54,55,63),'Normalkan bobot spesies, jumlah fraksi satu. Ekstrem ditentukan dengan optimasi bila diminta.'),
 ((56,),'Rata-rata dan ragam jumlah proton tanpa kontribusi air.'),
 ((57,58,59,60,61),'Bentuk kurva log, perpotongan, atau akar neraca muatan sebagai pembanding.'),
 ((64,),'Pilih dua pKa yang mengapit muatan nol.'),
 ((66,),'Koreksi suhu untuk pKa dan pH sasaran pada rasio tetap.'),
 ((67,69,70),'Neraca muatan seluruh ion pada volume akhir.'),
 ((68,),'Lebar selang sesudah 13 dan 14 pembagian. Galat maksimum titik tengah setengah lebar.'),
 ((71,),'Periksa tanda eksponen koefisien aktivitas dan konvergensi.')]:
  for i in ids:notes[i]=note
 rows=[s.split('|||') for s in (root/'bab05/_soal.txt').read_text().splitlines() if '|||' in s]
 assert len(rows)==len(notes)==71 and len(d)==58
 with Path(__file__).with_name('Bab-05.csv').open('w',encoding='utf-8-sig',newline='') as f:
  out=csv.writer(f)
  out.writerow(['Soal','Pertanyaan','Kunci setelah telaah','Nilai pembanding sebelum pembulatan atau besaran bantu','Dasar pemeriksaan'])
  for i,(q,a) in enumerate(rows,1):
   out.writerow([f'5.{i}',q.split('[P]')[-1].strip(),a.strip(),', '.join(f'{x:.8g}' for x in np.ravel(d[i])) if i in d else '—',notes[i]])
