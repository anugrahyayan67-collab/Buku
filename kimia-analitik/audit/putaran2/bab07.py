"""Hitungan pembanding Bab 7. Massa molar dalam g/mol dari Lampiran A."""
from pathlib import Path
from math import sqrt,log10 as log
import csv
from scipy.optimize import brentq
base=Path(__file__).resolve().parent
AgCl=143.318; B=233.383; sulfate=96.056; F=159.687; P=222.551; D=288.917
ca=100.086;mg=84.313;co=44.009;water=18.015;ox=146.111
def a(p):return 1/(1+10**(4.266-p)+10**(5.516-2*p))
def left(p,c=.003,t=.015):
 e=t-c;return 2*1.7e-9/a(p)/(sqrt(e*e+4*1.7e-9/a(p))+e)
def mixture(w,y,r,s):return (y-s*w)/(r-s)
def combustion(w,x,y):
 c=x*12.011/co;h=y*2.016/water;o=w-c-h
 return [100*v/w for v in (c,h,o)]+[c/12.011/(o/15.999),h/1.008/(o/15.999)]
def calc():
 d={}
 d[1]=[100*.8125*35.45/AgCl/.45];d[2]=[100*.2846*m/B/.5012 for m in (32.06,80.057)]
 for i,k,v,m,c in [(3,1.8e-10,250,AgCl,.005),(4,1.7e-9,200,ox,.01)]:
  d[i]=[sqrt(k)*v*m,k/c*v*m]
 x=.2*AgCl/74.548;d[6]=[x,.02/x]
 u=1/(1+.05*10**1.99);d[7]=[u,sqrt(1.1e-10/u)*400*B,1.1e-10*400*B/u/.05]
 d[8]=[.02/2e-5-1];d[9]=[.05/sqrt(1.8e-10)-1];d[10]=[5*3]
 s=2e-39/(1e-9)**3;d[11]=[s,.01/s-1]
 d[13]=[v for p in (2,7) for v in (a(p),1.7e-7/a(p),.005*a(p)/1.7e-7-1)]
 d[14]=[6/5.56/5e-6/1e4];d[17]=[i**-6 for i in (1,2,3)]
 d[19]=[100*(1-(1-2/n)**3) for n in (72,36)]
 d[20]=[49.5/x for x in (.691,.093)];d[21]=[.05*.4/2*60.056];d[22]=[10**3,10**3/10**2]
 d[25]=[brentq(lambda p:.004*.02*a(p)-1.7e-9,-2,6)]
 u=10+3*50/26.982;d[26]=[u,u/2*.060056]
 d[27]=[left(p) for p in (3,4,5)]+[brentq(lambda p:left(p)-3e-6,1,6)]
 f=(F-3*B)/(111.69+3*sulfate)
 d[29]=[3*F/399.858,9*B/399.858,3*f/4];d[30]=[2*B/174.252,(2-2*B/174.252)/5]
 d[31]=[150/600];d[34]=[150*.04**i for i in (1,2,3)]
 d[35]=[.4*f,.3,.4*f+.3];d[36]=[8/26**3];d[37]=[-4/log(1/31)]
 d[38]=[100*P/(2*245.404)];d[39]=[(20-14.23)/20*249.677/water]
 d[41]=[4*co/56.077];x=3.614*ox/co;d[42]=[x,x*56.077/ox+(30-x)*40.304/148.353]
 d[43]=[2*71.844/F,94.195/(2*358.332),40.304/312.611,130.76/304.701]
 d[44]=[.4012/.75*100*r/F for r in (111.69,2*231.531/3)]
 d[45]=[.1985/1.25*100*r/P for r in (141.943,61.948)]
 d[46]=[.452/.5*100*d[43][1]];d[47]=[.3*40.078/ox/.36]
 x=mixture(.6,1.2455,AgCl/58.44,187.772/102.894);d[48]=[x,x/.006]
 r=56.077/ca;s=40.304/mg;x=mixture(.4,.214,r,s);d[49]=[x,250*x,1/(r-s),.05/(r-s)]
 d[50]=[.1854*58.693/D/.8*100];d[51]=[30/58.693*2*116.12/10]
 d[52]=[v for m in (312.611,P/2) for v in (12*m/24.305,20/(12*m/24.305))]
 x=.18/d[43][1];y=x+.00050*337.273;d[56]=[x,y,30*y/x]
 d[57]=[100*(17.5025-17.0832)/(17.5025-12.4501)]
 d[58]=[.1801/water/((1.2215-.1801)/208.227)]
 d[59]=[39.8*84.006/co];d[60]=combustion(5,13.867,3.930)
 d[62]=[(.512-.0158)/.015,.0158/.015]
 x=mixture(.5,.2363,co/ca,co/mg);d[63]=[.2363*ca/co*200,x,x*200,100-x*200]
 d[65]=[150*sulfate/B/400*1000];d[67]=[100-sum([12,.6,1.4,10.5]),sqrt(4*.2**2)]
 d[68]=[50*1000*.5/5];d[69]=[v for c in [300,10] for v in (.2*c*B/sulfate,25/(.2*c*B/sulfate))]
 return d
if __name__=='__main__':
 d=calc()
 for i,v in d.items():print(i,*['%.7g'%x for x in v])
 print(len(d))
 notes={}
 for lo,hi,n in [(1,7,'Perbandingan mol, kelarutan dan batas kehilangan.'),(8,13,'RSS sesaat dari konsentrasi dan kelarutan bersyarat.'),(14,20,'Luas per massa, lapisan terluar, muatan dan rasio koagulasi.'),(21,27,'Ekuivalen basa, fraksi oksalat dan neraca zat terlarut.'),(28,35,'Selisih residu dan bentuk timbang yang digantikan.'),(36,42,'Pengenceran berulang, massa tetap dan perubahan fase.'),(43,49,'Kesetaraan atom, massa total dan selisih faktor.'),(50,56,'Stoikiometri ligan, selektivitas dan interferensi.'),(57,63,'Neraca massa, gas, perbandingan mol dan ekuivalen.'),(64,69,'Skala pengukuran, batas galat dan ketidakpastian.')]:
  for i in range(lo,hi+1):notes[i]=n
 rows=[l.split('|||') for l in (base.parents[1]/'bab07/_soal.txt').read_text().splitlines() if '|||' in l]
 assert len(rows)==len(notes)==69 and len(d)==52
 with (base/'Bab-07.csv').open('w',encoding='utf-8-sig',newline='') as f:
  out=csv.writer(f);out.writerow(['Soal','Pertanyaan','Kunci setelah telaah','Nilai pembanding atau besaran bantu','Dasar pemeriksaan'])
  for i,(q,a) in enumerate(rows,1):
   out.writerow([f'7.{i}',q.split('[P]')[-1].strip(),a.strip(),', '.join('%.8g'%v for v in d[i]) if i in d else '—',notes[i]])
