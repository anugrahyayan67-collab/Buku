"""Perhitungan tambahan dengan nomor cetak di Astra 11."""
from pathlib import Path
import numpy as np, re, math
from CoolProp.CoolProp import PropsSI as P
from hitung_bab04 import R,gas,roots,press,area,z,red,zero
from scipy.optimize import brentq
from collections import Counter
b=Path(__file__).resolve().parents[1]/'bab04'
s='\n\n'.join(p.read_text() for p in sorted(b.glob('[a-i]-*.md')))
end=(b/'z-akhir.md').read_text()
for pattern,count,data in [(r'^## 4\.(\d+) ',9,s),(r'^\*\*Contoh 4\.(\d+)',27,s),(r'^!\[Gambar 4\.(\d+)',14,s),(r'\\text\{\(4\.(\d+)\)\}',12,s),(r'^\*\*Kuis cepat 4\.(\d+)',9,s),(r'^(\d+)\. ',22,end.split('# Pertanyaan')[1].split('# Soal')[0]),(r'^\*\*(\d+)\.\*\* ',90,end.split('# Soal')[1].split('# Jawaban')[0]),(r'^\*\*(\d+)\.\*\* ',22,end.split('## Menilai alasan')[1].split('# Pembahasan')[0])]:
 a=list(map(int,re.findall(pattern,data,re.M)))
 assert a==list(range(1,count+1)),(pattern,a)
 print('OK',pattern,count)
assert sorted(map(int,re.findall(r'\| (\d+) \|',end.rsplit('# Jawaban',1)[1].split('## Menilai alasan')[0])))==list(range(1,91))
ps=re.findall(r'^\*\*(\d+)\.\*\* \[P\]',end,re.M)
assert ps==re.findall(r'^\*\*Soal (\d+)\.',end,re.M) and len(ps)==20
print('90 kunci. Pembahasan',ps)
assert max(Counter(p.strip() for p in s.split('\n\n') if len(p.strip())>110).values())==1
assert len(set(l.split('|||')[0].strip() for l in (b/'_soal.txt').read_text().splitlines() if '|||' in l))==90
for p in b.glob('[a-i]-*.md'):
 t=p.read_text();assert t.count('::: {')==len(re.findall(r'^:::$',t,re.M)),p
 assert t.count('::: {.contoh}')==3
def ck(name,v,r,tol=1e-6):
 print(name,v,'pembanding',r)
 assert np.allclose(v,r,rtol=0,atol=tol),name
def cp(t,p,gas='CO2'):return 1000/P('Dmolar','T',t,'P',p*1e5,gas)
for tag,n in [('N2',1.0269744),('CO2',.6610085)]:ck(tag,cp(350,100,tag)/.29099,n,1e-6)
ck(1,[(v-291)/20 for v in [298.8,192.3]],[.39,-4.935])
ck(2,.5*40/R/300,.802,.0005)
ck(3,100*(z(350,450)-1)/(cp(350,450)*450/R/350),.15,.005)
ck(4,np.array([9.6,10.5])-10,[-.4,.5])
ck(5,z(350,450),1.00118,.000005)
x=np.array([1,-1,1,-1]);ck(6,[(x*x).mean(),(x*[1,1,-1,-1]).mean()],[1,0])
ck(7,2**(1/6)*.3405,.382,.0005)
ck(8,24*1.380649e-23*119.8/.3405e-9*1e10,1.17,.005)
ck(9,1+4*(2**-12-2**-6),.93848,.000005)
ck(10,[press(300,.5,g) for g in ['He','N2','CH4','CO2']],[52.24,48.59,45.42,39.98],.005)
a,b0=gas['CO2'];v=a*b0/(a-R*350*b0)
ck(11,[R*350/v,a/v**2],[449.33,867.91],.005)
ck(12,.802/roots(298.15,200,'CH4')[0],7.89,.005)
ck(13,[np.sign(2.3-2),.05<1.22<2,np.sign(.048-.05)],[1,1,-1])
ck(14,[brentq(lambda p:area(280,p),52,53),P('P','T',280,'Q',1,'CO2')/1e5],[52.83,41.607],.005)
ck(15,[(2-1.22)/(2-.05),.02/1.22*100],[.4,1.64],.005)
ck(16,[8*a/27/R/b0,a/27/b0**2,3000*b0],[304.015,74.044,128.01],.01)
ck(17,red(250/190.6,2),.664,.0005)
ck(18,(1/red(2,2)-1)*100,7.7,.05)
for temp in [280,290,300,303,304]:
 print('Jenuh',temp,[1000/P('Dmolar','T',temp,'Q',q,'CO2') for q in [0,1]])
for fluid,num in [('N2',-10.33),('Ar',-21.24),('O2',-21.78),('CO2',-150.49),('He',11.95)]:
 ck(fluid+' B(273 K)',P('Bvirial','T',273,'P',1e4,fluid)*1e6,num,.005)
ck(19,-10.33*(1-327.2/298.15)/(1-327.2/273),-5.07,.005)
ck(20,P('Bvirial','T',273.15,'P',1e4,'CO2')*1e6,-150.30,.005)
ck(21,[gas[g][0]/R/gas[g][1] for g in ['N2','He']],[426,17.5],.26)
tc,pc,w,V=304.1,73.8,.22394,.5
print('Suhu 0,7 Tc dan suhu tripel',tc*.7,P('Ttriple','CO2'),P('acentric','CO2'))
for T,ac,rk,pr in [(300,38.738,38.956,38.203),(350,49.254,48.839,48.561),(400,59.318,58.520,58.729)]:
 c=R*tc/pc
 rb=.08664*c
 pb=.0778*c
 k=.37464+1.54226*w-.26992*w*w
 alpha=(1+k*(1-(T/tc)**.5))**2
 ct=P('P','T',T,'Dmolar',2000,'CO2')/1e5
 rt=R*T/(V-rb)-.42748*R*tc*c*(tc/T)**.5/V/(V+rb)
 pt=R*T/(V-pb)-.45724*R*tc*c*alpha/(V*V+2*V*pb-pb*pb)
 ck(('22–24',T),[ct,rt,pt],[ac,rk,pr],.00051)
 print('Galat tabel (%)',100*(np.array([rk,pr])/ac-1))
ck(25,44.01/roots(313.15,100)[0],486.65,.005)
ck(26,[P('D','P',p*1e5,'T',313.15,'CO2') for p in [80,90,100,110,120]],[277.9,485.5,628.6,683.5,717.8],.05)
ck(27,1.4-2*.45,.5)
ck('2,6,8,46',[(1/1.1-1)*100,.995,.802*R*300/.5,(116.1/89-1)*100],[-9.09,.995,40,30.4],.05)
zAr=1-.02124*50/R/273
ck('59,60,64,65,66',[zAr,1+.01195*100/R/273,100*(1/zAr-1),.01195*10000/R/273,1-.15049*10/R/273],[.95321,1.05265,4.909,5.265,.934],.0005)
ck('82,83,84,85',[(5/4.8-1)*100,(4.8/5-1)*100,.20*1e5*12e-4,2**(1/6),1.1**2,1.1**3],[4.167,-4,24,1.122,1.21,1.331],.001)
u=(.7/2.5-.08)/.8*2.5
ck('86,87,88,89,90',[u,(2.5-u)*.08,.3117/.0253,-.1/25,(.02-.1**2)/625,59.318-58.520,49.254-48.561,3*.5-1.2],[.625,.15,12.32,-.004,.000016,.798,.693,.3],.005)
print('Seluruh uji terprogram selesai.')
