"""Hitung ulang data contoh tambahan 07 secara terpisah. Tanpa paket eksternal."""
import math
from pathlib import Path
import re
p=Path(__file__).resolve().parents[1]
tests=[]
def ck(key,a,b,t=.0000001):
    assert abs(a-b)<t,(key,a,b)
    tests.append(key)
ck('1.2 rasio',(8.4/28)/(3.2/32),3)
ck('1.2 massa',(8.7/28)/(2.9/32),3.43,.005)
ck('1.3 massa jenis',(.8*90+1.2*10)/100,.84)
ck('1.4 kapasitas kalor',40+2*(40-20)/40,41)
ck('1.5 tekanan',.99-.24-.8,-.05)
ck('1.7 koreksi',3.15/1.05,3)
ck('2.1 saluran',3*2.1/1.6,3.9375)
ck('2.2 penahan',300*1.2,360)
ck('2.2 tekanan',390/360,1.083,.0005)
ck('2.3 gabungan',2.4*(.4+.6/2),1.68)
ck('2.4 lintasan',2*450/300/2,1.5)
for m,b in zip([.26,.28,.30],[25.9,27.9,29.9]):ck('2.5 massa',m*.08314*300/.25,b,.05)
ck('2.6 campuran',(1*2+1*1)/2,1.5)
ck('2.6 sekat',(1.5*2+.5*1)/2,1.75)
ck('2.7 fraksi',(250-12)/250,.952)
ck('2.7 tekanan',755-23.76,731.24)
ck('4.1 rasio',1/.8,1.25)
r=2**(1/6)
ck('4.3 potensial',4*(r**-12-r**-6),-1)
ck('4.3 gaya',24*(2*r**-13-r**-7),0)
for v,b in zip([1,.3,.2],[24.82,83.33,129.17]):ck('4.4 tekanan',25/(v-.05)-1.5/v**2,b,.005)
ck('4.5 dua fase',(2-1.22)/(2-.05),.4)
ck('4.6 galat',.001/.01,.1)
for c,z in zip([.1,.2,.3],[.9902,.9808,.9718]):ck('4.7 virial',1-.1*c+.02*c*c,z)
R,Tc,pc,w,V,T=.08314,304.1,73.8,.22394,.5,300
k=.37464+1.54226*w-.26992*w*w
alpha=(1+k*(1-math.sqrt(T/Tc)))**2
a,b=.45724*(R*Tc)**2/pc,.07780*R*Tc/pc
rep,atr=R*T/(V-b),a*alpha/(V*V+2*V*b-b*b)
for name,u,v,t in [('a',a,3.9604,5e-5),('b',b,.02665,5e-6),('k',k,.7065,5e-5),('alpha',alpha,1.00958,5e-6),('rep',rep,52.693,.0005),('atr',atr,14.490,.0005),('p',rep-atr,38.203,.0005),('galat',100*((rep-atr)/38.738-1),-1.38,.005)]:ck('4.8 '+name,u,v,t)
R=8.314
ck('10.2 jenuh',3.17/(R*298.15)*18.015,.023,.00005)
ck('10.2 gas',.04/18.015*R*298.15/2,2.76,.01)
ck('10.3 leleh',9000/300*.2/(40*1e5)*1e6,1.5)
ck('10.4 ln',5000*R/1000,41.6,.05)
ck('10.4 log',5/math.log(10),2.17,.005)
ck('10.5 uap',1-.023*40,.080)
ck('10.8 puncak',4*30/2,2*60/2)
ck('11.1 molalitas',10/50/.09,2.22,.005)
ck('11.1 konsentrasi',10/50/(.1/1.05),2.1)
ck('11.2 batas',2*.01/.001,20)
def vol(A,B):return A*40+B*60-8*A*B/(A+B)
ck('11.3 singgung',vol(3,1.01),174.5551,.00005)
ck('11.4 beda tengah',(-5.911+5.223)/.2,-3.44)
ck('11.5 Euler',vol(3,2),3*38.72+2*57.12)
ck('11.6 GD',3*(-4)+12,0)
ck('11.6 laporan 1',.32*.23-.68*.11,-.0012)
ck('11.6 laporan 2',.32*.23-.68*.23,-.0828)
ck('11.7 fugasitas',20*math.exp(-.1),18.1,.05)
ck('11.8 tahap',-6*2/3+6/2,-1)
ck('11.9 membran',-1000*R*298*math.log(10)/96485,-59.2,.1)
for mv,v in [(-40,1.85),(-80,-2.01)]:ck('11.9 energi',(R*298*math.log(10)+96.485*mv)/1000,v,.01)
print('Lulus',len(tests),'pemeriksaan numerik.')
for n in [1,2,4,10,11]:
    d=p/f'bab{n:02}'
    s='\n'.join(m.read_text() for m in sorted(d.glob('[a-y]-*.md')))
    figs=re.findall(r'^!\[Gambar (\d+\.\d+)\b',s,re.M)
    assert figs==[f'{n}.{i+1}' for i in range(len(figs))]
    for x in re.findall(r'Gambar ('+str(n)+r'\.\d+)',s+'\n'+(d/'z-akhir.md').read_text()):
        assert x in figs,x
    assert not s.count('$')%2,n
    assert len(re.findall(r'^::: \{',s,re.M))==len(re.findall(r'^:::$',s,re.M)),n
    print(f'Bab {n} • urutan {len(figs)} gambar, acuan internal, tanda matematika dan pasangan kotak diperiksa.')
