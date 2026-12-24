"""Angka dari masukan Bab 5. Jalankan python3 alat/hitung_bab05.py."""
from math import log,exp,sinh
from pathlib import Path
import re
R=8.314;T=300;u=R*T;J=100
def cek(label,x,y,tol):
 print(f'{label:32} {x:13.7f}   sasaran {y}, toleransi {tol}')
 assert abs(x-y)<=tol+1e-9,label
def sh(t,A,B,C,D,E):
 t=t/1000
 return A+B*t+C*t*t+D*t**3+E/t**2-R
def getar(v,t=298.15):
 x=1.4388*v/t
 return R*(x/(2*sinh(x/2)))**2
def langkah(N,T):
 return sum(R*T/(N+k) for k in range(1,N+1))
def isi():
 cek('5.1 satu mol J',1.5*u,3740,5)
 cek('5.1 dua mol J',3*u,7480,5)
 assert 470-420==-30+80==50
 g=9.80;m=5;A=.001;h=.08;p=1e5+m*g/A
 cek('5.3 seluruh J',p*A*h,11.92,.001)
 cek('5.3 beban %',3*g/(p*A)*100,19.7,.05)
 cek('5.3 variasi J',(2*A*1e5+m*g)*h/2,9.96,.001)
 cek('5.4 gerak J',120*.05+.80,6.8,.01)
 assert 15-40==-25 and 60-60==0
 cek('5.6 seng J',-5/65.38*R*298.15,-190,.5)
 for v,q in [(10,2.4942),(15,1.6628),(20,1.2471)]:cek(f'p pada {v} L',u/J/v,q,.00005)
 for k,n in [(1,1247.1),(2,1454.95),(4,1582.63),(10,1668.05),(12,1677.97),(100,1722.63)]:cek(f'5.8–10 kerja keluar {k}',langkah(k,T),n,.005)
 cek('5.8 selisih J',langkah(2,T)-langkah(1,T),207.85,.001)
 cek('5.9 pegas J',-(1+1.6)/2*3*100,-390,.01)
 cek('5.10 reversibel J',u*log(2),1728.85,.005)
 for n,r in zip([1,2,4,10,100],[27.87,15.84,8.46,3.52,.36]):cek(f'5.10 galat N={n} %',100*(1-langkah(n,T)/(u*log(2))),r,.005)
 cek('5.11 ketel s',250*4.184*75/800,98.1,.05)
 cek('5.11 persen',250*4.184*75/960,81.7,.05)
 for n,r in [(100,-9.09),(10,-.99)]:cek(f'5.12 galat {n} K',100*(20/(20+.02*n)-1),r,.005)
 cek('5.13 kalibrasi J/K',7200/2.85,2526.3,.05)
 cek('5.13 campuran kJ',-2*12*300/2.85*1.62/1000,-4.09,.005)
 cek('5.14 kincir K',20*10*g*2/4184,.937,.0005)
 cek('5.14 selisih J',3920-.80*4184,573,.5)
 cek('5.15 bak K',(langkah(2,T)-langkah(1,T))/20000,.0104,.00005)
 cek('5.16 suhu K',208/(20.8+R),7.14,.005)
 for p,q in [(2,6500),(1,5500),(1.5,6000)]:cek('5.17 kalor J',1.5*(4000-1000)+p*1000,q,.01)
 assert 2**2*3-1==3+8==2+9
 cek('5.19 bebas J',0*10,0,0)
 cek('5.20 reversibel kJ',2*u*log(10)/1000,11.49,.005)
 cek('5.20 langsung kJ',2*u*9/1000,44.9,.005)
 for k,w in [(10,19.95),(25,12.47),(500**.5,12.33)]:cek('5.21 kerja kJ',2*u*(50/k+k/10-2)/1000,w,.005)
 cek('5.21 batas kJ',2*u*log(5)/1000,8.03,.005)
 cek('5.22 pompa K',T*2**.4,396,.5);cek('5.22 tekanan',2**1.4,2.64,.005)
 for b,y in [(.4,953),(.34,802)]:cek('5.23 kompresi K',300*18**b,y,.5)
 cek('5.23 perubahan %',100*(1-18**(-.06)),15.9,.05)
 for t,v,w in [(300*.1**.4,9.93,-2.25),(300*1.6/2.5,15.96,-1.35)]:
  cek('5.24 volume L',t*R/100,v,.005);cek('5.24 kerja kJ',1.5*R*(t-300)/1000,w,.005)
 cek('udara lereng K',298*.8**(2/7),280,.5)
 for f,z in [(3,12.47),(5,20.79),(6,24.94)]:cek('5.25 kapasitas',f*R/2,z,.005)
 K=298.15
 cl=sh(K,33.05060,12.22940,-12.06510,4.38533,-.159494)
 n=sh(K,28.98641,1.853978,-9.647459,16.63537,.000117)
 co=sh(K,24.99735,55.18696,-33.69137,7.948387,-.136638)
 for name,cv,z in [('Cl2',cl,25.63),('N2',n,20.81),('CO2',co,28.82),('CH4',35.69-R,27.38)]:
  cek('Tabel 5.1 '+name,cv,z,.005)
  print('Cp, selisih, 20 J / Cv',cv+R,cv-R*(3 if name=='CH4' else 2.5),20/cv)
 for v,z,ref in [(560,4.677,cl),(2359,.012,n)]:
  cek('5.26 vibrasi',getar(v),z,.0005)
  print('Galat tanpa dan dengan getaran, %',100*(2.5*R/ref-1),100*((2.5*R+getar(v))/ref-1))
 cek('5.27 batas klasik',6.5*R,54.04,.005)
 for x in [6,3]:print('kuis 9',x,x*x*exp(x)/(exp(x)-1)**2)
 d=Path(__file__).resolve().parents[1]/'bab05'
 s='\n'.join(p.read_text() for p in sorted(d.glob('[a-y]-*.md')))
 for pat,n in [(r'^\*\*Contoh 5\.(\d+)',27),(r'^!\[Gambar 5\.(\d+)',15),(r'^## 5\.(\d+)',9),(r'^\*\*Kuis cepat 5\.(\d+)',9),(r'\\text\{\(5\.(\d+)\)\}',18)]:
  assert list(map(int,re.findall(pat,s,re.M)))==list(range(1,n+1)),pat
 print('Nomor 9 subbab, 9 kuis, 27 contoh, 15 gambar, 18 persamaan berurutan.')
if __name__=='__main__':isi()
