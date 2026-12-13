#!/usr/bin/env python3
"""Angka Bab 15 Distilasi."""
import math
from scipy.optimize import brentq
R=8.314
ANT=dict(air=(8.07131,1730.63,233.426),etanol=(8.20417,1642.89,230.300),benzena=(6.90565,1211.033,220.790),toluena=(6.95464,1344.8,219.482))
def p(s,T): A,B,C=ANT[s]; return 10**(A-B/(C+T))  # mmHg, degC
def Tb(s,P=760): A,B,C=ANT[s]; return B/(A-math.log10(P))-C
print('== 15.1 Antoine titik didih normal')
for s in ANT: print(s,round(Tb(s),2))
print('air p 25,60,95',p('air',25),p('air',60),p('air',95))
# Clausius-Clapeyron air dengan dHvap 40.7 kJ/mol: titik didih di 600 mmHg (dataran tinggi) dan 0.5 atm
dH=40.7e3
def CC(T1,P1,P2,dH): return 1/(1/T1 - R/dH*math.log(P2/P1))
for P2 in (600,380,523):
    print('air CC',P2,'mmHg Tb',CC(373.15,760,P2,dH)-273.15,'Antoine',Tb('air',P2))
print('== 15.2 Raoult benzena-toluena 760')
def bubble(x):
    return brentq(lambda T: x*p('benzena',T)+(1-x)*p('toluena',T)-760,70,120)
for x in (0,0.2,0.4,0.5,0.6,0.8,1):
    T=bubble(x); y=x*p('benzena',T)/760; print('x',x,'T',round(T,2),'y',round(y,4),'alpha',round(p('benzena',T)/p('toluena',T),3))
T=bubble(0.5); pb,pt=p('benzena',T),p('toluena',T); print('x0.5 pB',pb,'pT',pt)
# 25 C uap di atas campuran 0.5
pb25,pt25=p('benzena',25),p('toluena',25); print('25C pB* pT*',pb25,pt25,'Ptot x0.5',0.5*pb25+0.5*pt25,'y',0.5*pb25/(0.5*pb25+0.5*pt25))
print('== 15.3 alpha')
a=2.5
for x in (0.1,0.5,0.9): print('y dari alpha',x,a*x/(1+(a-1)*x))
print('alpha etanol/air ideal 90C',p('etanol',90)/p('air',90))
print('== 15.4 Rayleigh x0=0.5 alpha 2.5')
def rayleigh(x0,a,frac_left):
    # ln(L/L0)= 1/(a-1) [ ln(x/x0) + a ln((1-x0)/(1-x)) ]
    f=lambda x: (1/(a-1))*(math.log(x/x0)+a*math.log((1-x0)/(1-x)))-math.log(frac_left)
    x=brentq(f,1e-9,x0-1e-12); xD=(x0-frac_left*x)/(1-frac_left); return x,xD
for fl in (0.9,0.5,0.2):
    x,xD=rayleigh(0.5,2.5,fl); print('sisa',fl,'x residu',x,'x distilat rata',xD)
print('== 15.5/15.6 Fenske Underwood')
def fenske(xD,xB,a): return math.log((xD/(1-xD))*((1-xB)/xB))/math.log(a)
for xD,xB,a in ((0.95,0.05,2.5),(0.99,0.01,2.5),(0.99,0.01,1.2),(0.999,0.001,2.5),(0.95,0.05,1.05)):
    print(xD,xB,a,'Nmin',fenske(xD,xB,a))
def rmin(xD,xF,a): return (1/(a-1))*(xD/xF - a*(1-xD)/(1-xF))
print('Rmin 0.95/0.5/2.5',rmin(0.95,0.5,2.5),'0.99',rmin(0.99,0.5,2.5))
print('HETP 60 cm 6 pelat',60/6, ' kolom 30 cm HETP 1.5',30/1.5)
print('== 15.7 azeotrop etanol-air 95.6 % massa')
w=0.956; nE=w/46.07; nW=(1-w)/18.015; print('x etanol',nE/(nE+nW))
# etanol 40 % volume? skip
print('== 15.8 vakum Trouton')
def trouton_T(Tb_C,P):
    Tb=Tb_C+273.15; dHv=88*Tb; return 1/(1/Tb - R/dHv*math.log(P/760))-273.15
for TbC in (250,300,180):
    for P in (10,1,100): print('Tb',TbC,'P',P,'mmHg ->',round(trouton_T(TbC,P),1))
print('dHvap trouton 250C',88*523.15)
print('== 15.9 distilasi uap')
# senyawa Tb 250 C via trouton: cari T dengan p_air+p_o=760
def p_o(T,TbC=250):
    Tb=TbC+273.15; dHv=88*Tb; return 760*math.exp(-dHv/R*(1/(T+273.15)-1/Tb))
T=brentq(lambda T: p('air',T)+p_o(T)-760,80,100.5); po=p_o(T); pw=p('air',T)
print('T campur',T,'p_o',po,'p_w',pw,'massa o per g air M=150',po*150/(pw*18.015))
# bromobenzena Tb 156 M 157
T2=brentq(lambda T: p('air',T)+p_o(T,156)-760,60,100.5); po2=p_o(T2,156); pw2=p('air',T2)
print('bromobenzena T',T2,'po',po2,'pw',pw2,'massa rasio',po2*157.01/(pw2*18.015))
print('== 15.10 Kjeldahl')
V,Vb,C,m=14.85,0.15,0.1000,0.5000
N=(V-Vb)*C*14.007/1000; print('N g',N,'%N',N/m*100,'protein x6.38',N/m*100*6.38)
mel=6*14.007/(3*12.011+6*1.008+6*14.007); print('%N melamin',mel*100)
print('1 g melamin per kg susu -> protein semu %',mel*1*6.38/1000*100)
# susu diencerkan 30%: protein asli 3.2% -> 3.2/1.3
p_dil=3.2/1.3; need=(3.2-p_dil)/100*1000/(mel*6.38); print('protein setelah encer',p_dil,'melamin g/kg perlu',need)
# glisina %N
gly=14.007/(2*12.011+5*1.008+2*15.999+14.007); print('%N glisina',gly*100, 'faktor 6.25 -> N 16%')

print('\n######## Pendalaman (remake)')
# 15.1 dH dari dua titik tekanan uap benzena (Antoine) 50 dan 80 C
T1,T2=50,80; p1,p2=p('benzena',T1),p('benzena',T2)
dHb=R*math.log(p2/p1)/(1/(T1+273.15)-1/(T2+273.15)); print('benzena p50',p1,'p80',p2,'dH',dHb,'dS=dH/Tb',dHb/(Tb('benzena')+273.15))
# air
T1,T2=60,95; p1,p2=p('air',T1),p('air',T2)
dHw=R*math.log(p2/p1)/(1/(T1+273.15)-1/(T2+273.15)); print('air p60',p1,'p95',p2,'dH',dHw,'dS',dHw/373.15)
p1e,p2e=p('etanol',50),p('etanol',78.3); dHe=R*math.log(p2e/p1e)/(1/323.15-1/(78.3+273.15)); print('etanol dH',dHe,'dS',dHe/(Tb('etanol')+273.15))
# 15.2 titik embun y=0.50 benzena
dew=brentq(lambda T: 0.5*760/p('benzena',T)+0.5*760/p('toluena',T)-1,80,111)
xdew=0.5*760/p('benzena',dew); print('titik embun y0.5',dew,'cair pertama x',xdew)
# flash/aturan tuas z=0.5 pada 95 C
Tf=95; pb,pt=p('benzena',Tf),p('toluena',Tf); x=(760-pt)/(pb-pt); y=x*pb/760; V=(0.5-x)/(y-x)
print('95C x',x,'y',y,'fraksi uap',V)
Tf=98; pb,pt=p('benzena',Tf),p('toluena',Tf); x=(760-pt)/(pb-pt); y=x*pb/760; V=(0.5-x)/(y-x)
print('98C x',x,'y',y,'fraksi uap',V)
# 15.4 tabel Rayleigh perolehan vs kemurnian
for d in (0.1,0.2,0.3,0.5,0.7,0.8,0.9):
    xr,xD=rayleigh(0.5,2.5,1-d); rec=d*xD/0.5; print('tertampung',d,'xD',round(xD,3),'perolehan B',round(rec,3),'residu',round(xr,3))
# fraksi jantung: tampung 0-0.2 (buang), 0.2-0.5 (jantung)
xr1,xD1=rayleigh(0.5,2.5,0.8); xr2,xD2=rayleigh(0.5,2.5,0.5)
heart=(0.5*xD2-0.2*xD1)/0.3; print('potongan 0.2-0.5 xD',heart, 'potongan pertama',xD1)
# 15.5 McCabe-Thiele seksi atas R=3, xD=0.95 alpha 2.5: berapa tahap sampai x<=0.5
def steps(R,xD,a,xstop):
    n=0; y=xD; xs=[]
    while True:
        x=y/(a-(a-1)*y); n+=1; xs.append(x)
        if x<=xstop or n>100: return n,xs
        y=R/(R+1)*x+xD/(R+1)
for Rr in (1.5,2,3,5,1000):
    n,xs=steps(Rr,0.95,2.5,0.5); print('R',Rr,'tahap',n,[round(v,3) for v in xs])
# 15.6 Gilliland (Eduljee)
def gill(R,Rm,Nm):
    X=(R-Rm)/(R+1); Y=0.75*(1-X**0.5668); return (Nm+Y)/(1-Y)
Nm=fenske(0.95,0.05,2.5); Rm=rmin(0.95,0.5,2.5)
for f_ in (1.1,1.3,1.5,2,3):
    print('R/Rmin',f_,'R',f_*Rm,'N',gill(f_*Rm,Rm,Nm))
# 15.7 penyaring molekul
rho=0.804; m=1000*rho; w=m*0.044; print('etanol 95.6 1 L massa',m,'air g',w,'sieve 20%',w/0.20)
# 15.8 penguap putar: tekanan agar pelarut mendidih 40 C
for s in ('etanol','air','benzena','toluena'): print(s,'p 40C',p(s,40))
# 15.9 Clevenger
mb=50.0; Vm=1.35; rh=0.95; kad=0.12
print('%v/b',Vm/mb*100,'%b/b',Vm*rh/mb*100,'kering v/b',Vm/(mb*(1-kad))*100)
# 15.10 fraksi NH3 vs pH
for pH in (7,9.25,10,11,12,13): print('pH',pH,'fraksi NH3',1/(1+10**(9.25-pH)))
# titrasi balik HCl berlebih
VHCl,cH,VN,cN,VbN=50.00,0.1000,35.30,0.1000,0.0
mmolN=VHCl*cH-VN*cN; print('mmol N',mmolN,'mg',mmolN*14.007, '%N m=0.7500',mmolN*14.007/750*100, 'prot 6.25',mmolN*14.007/750*100*6.25)
# blanko: titrasi balik blanko 49.85
VNb=49.85; mm=(VNb-VN)*cN; print('dgn blanko mmol',mm,'%N',mm*14.007/750*100,'prot',mm*14.007/750*100*6.25)
# NPN susu
Nt=0.530; npn=0.028; print('protein sejati',(Nt-npn)*6.38,'protein kasar',Nt*6.38,'NPN %',npn/Nt*100)
# susu encer + melamin 1.74 g/kg: N total ~0.530 ; N asli setelah encer 0.530/1.3, NPN asli 0.028/1.3, melamin N 0.1157 %
Nt2=0.530/1.3+1.74*0.666/1000*100; npn2=0.028/1.3+1.74*0.666/1000*100
print('Nt2',Nt2,'npn2',npn2,'NPN frac',npn2/Nt2*100,'prot sejati',(Nt2-npn2)*6.38,'kasar',Nt2*6.38)
print('-- NPN konsisten dgn Contoh melamin')
Nt=0.502; npn=0.026; mN=1.74*0.666/1000*100
print('asli kasar',Nt*6.38,'sejati',(Nt-npn)*6.38,'NPN%',npn/Nt*100)
Nt2=Nt/1.3+mN; npn2=npn/1.3+mN; print('mN',mN,'Nt2',Nt2,'npn2',npn2,'frac',npn2/Nt2*100,'kasar',Nt2*6.38,'sejati',(Nt2-npn2)*6.38)
print('H2SO4 20 mL 96% mol',20*1.84*0.96/98.08)

# Contoh dua fraksi. Neraca mol pada dua waktu, parameter Contoh 15.6.
from scipy.optimize import brentq
from math import log
def mol_benzena_tertampung(d):
    x=brentq(lambda t:(log(t/.5)+2.5*log(.5/(1-t)))/1.5-log(1-d/100),1e-12,.5)
    return 50-(100-d)*x
for d in [10,20,30,50,70,80,90]:
    b=mol_benzena_tertampung(d)
    print(d,b,b/d,b/50,(50-b)/(100-d))
print('komposisi fraksi kedua',(mol_benzena_tertampung(80)-mol_benzena_tertampung(50))/30)
