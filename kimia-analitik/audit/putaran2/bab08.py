"""Hitungan mandiri Bab 8. Volume mL, jumlah mmol, massa mg kecuali dinyatakan lain."""
from math import sqrt,log10,hypot
from pathlib import Path
import csv
def ph(d):
 h=(abs(d)+hypot(d,2e-7))/2
 return -log10(h) if d>=0 else 14+log10(h)
def v(p,c=.1,w=50):
 d=10**(-p)-10**(p-14)
 return w*(c-d)/(c+d)
def back(a,b):return hypot(.0001*a,.0001*b,.003,.0028)
def calc():
 d={}
 d[1]=[20.35*.1012*60.052*4/100]
 d[2]=[8.42*.02005*35.45/.1]
 d[3]=[31.24*.1/50];d[4]=[22.15*.0201*5*55.845/2.5]
 d[6]=[t*.1*105.988/1.9 for t in (30,45)]
 u=hypot(.02,.02);d[7]=[23.87-.35,u,100*u/23.52];d[8]=[.028/.001];d[9]=[6/18.58]
 d[10]=[v(p,.05) for p in [4,10]];d[11]=[v(5)]
 x=v(9,.01,25);d[12]=[x,4*(x-25),4*(x+.03-25),4*.028]
 for i,p in [(13,3.745),(14,9.99)]:
  k=10**(14-p);d[i]=[k,2/(1+sqrt(1+4*k*.05))]
 d[15]=[sqrt(t)/.05 for t in [5e-13,3.2e-7]]
 d[16]=[.999/1e-9];k=.999/5e-8;d[18]=[k,k*1e-14,14-log10(k)]
 c=.02*.04/120.04;t=1/(5000*c);d[19]=[c,t,99*t/60,t/10,99*t/600]
 d[20]=[35*.08*204.22/1000];d[21]=[812.4/204.22/38.59];d[22]=[503.2/105.988/46.30]
 d[23]=[601.2/121.136/48.24,14/601.2,14/251.6];d[24]=[27.85*.0987/25]
 d[27]=[100*hypot(.14/212,.028/40)]
 d[28]=[.05*58.44];d[29]=[.02*2.5*126.064];d[30]=[.02*5,.01667*6,.1*2]
 d[31]=[.1*35.45/10];d[32]=[.1*36.458/.37/1.19];d[33]=[.1*39.997/.5/1.52];d[34]=[.1/5,200/55.845/.1,.02*3]
 d[35]=[(25-18.4*.2)*58.319/2];n=(5-2.135)*14.007/5;d[36]=[n,n*6.25]
 d[37]=[38.42*.01985*2.5*40.078/3];d[38]=[22.46*.01*40.078/.05];d[39]=[(49.92-41.1)*.5*88.106/4]
 d[41]=[100*hypot(.05,.028)/s for s in [5,20]];d[42]=[z for a in (25,50) for z in (a-20,back(a,a-20),back(a,a-20)*50)]
 for i,c,vs in [(43,.05,(25,55)),(44,.1,(49.95,50.05)),(45,.01,(49.9,50.1))]:
  d[i]=[ph(c*(50-x)/(50+x)) for x in vs]
 d[46]=[(i+76.31)*.005 for i in (349.65,50.08)];d[47]=[116/100]
 d[49]=[.002,9.9e-7*1.999/.001,(10**-6-10**-8)*2.001/.001]
 d[50]=[(73.5-349.65)/1000,(73.5+40.9)/1000,0,(50.08+40.9)/1000,(50.08+198)/1000]
 p=[3.4,3.7,7,10.3,10.6];d[51]=[(b-a)/.1 for a,b in zip(p,p[1:])]
 d[52]=[v(p) for p in (3.8,5.4,8,9.6,10.1,12)]
 d[53]=[10**-4.2]
 g=[(50+x)*10**-p for x,p in zip([10,20,30],[1.301,1.544,1.903])]
 m=(g[2]-g[0])/20;ve=20-sum(g)/3/m;d[56]=g+[m,ve,.1*ve/50]
 b=510.6/204.22/25.402;d[57]=[b];d[58]=[b*1.0026];d[59]=[.14/250,.028*4]
 d[60]=[2.1e-4*5*100];d[62]=[100*x/18.46 for x in (.03,.003,.0002)]
 return d
if __name__=='__main__':
 base=Path(__file__).resolve().parent
 d=calc()
 rows=[l.split('|||') for l in (base.parents[1]/'bab08/_soal.txt').read_text().splitlines() if '|||' in l]
 assert len(rows)==62
 notes={5:'Bedakan pengukuran titran dan penimbangan produk.',17:'Periksa stoikiometri, laju, kesetimbangan dan sinyal.',25:'Bandingkan massa per ekuivalen dan air kristal.',26:'Bandingkan kapasitas karbonat pada dua pH akhir.',40:'Selektivitas dan pengukuran langsung atau selisih.',48:'Kontribusi ion H+, Na+, asetat dan OH−.',54:'Warna matriks, elektrode dan resolusi.',55:'Selisih hingga memperbesar derau.',61:'Periksa respons elektrode dan model deteksi.'}
 assert set(notes)|set(d)==set(range(1,63))
 with (base/'Bab-08.csv').open('w',encoding='utf-8-sig',newline='') as f:
  w=csv.writer(f);w.writerow(['Soal','Pertanyaan','Kunci revisi','Pembanding atau besaran bantu','Dasar pemeriksaan'])
  for i,(q,a) in enumerate(rows,1):
   vals=' / '.join('%.8g'%v for v in d.get(i,[]))
   method=next(label for end,label in [(6,'Stoikiometri dan faktor alikuot'),(12,'Volume, bias dan ketidakpastian'),(19,'Model reaksi dan kesetimbangan'),(27,'Pembakuan dan propagasi'),(34,'Ekuivalen per mol dan titer'),(42,'Neraca mol dan ketidakpastian'),(50,'Neraca muatan atau konduktivitas'),(56,'Kemiringan, pH dan volume'),(62,'Massa larutan dan ketidakpastian')] if i<=end)
   w.writerow([f'8.{i}',q.split('[P]')[-1].strip(),a.strip(),vals or '—',notes.get(i,method)])
   print(i,vals)
 print(len(d))
