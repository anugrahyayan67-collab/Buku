#!/usr/bin/env python3
"""Angka Bab 16 Ekstraksi."""
import math
L=math.log10
print('== 16.1 KD I2 CCl4/air 85; 50 mL air I2 1e-3 M dengan 10 mL CCl4')
KD=85; f=1/(1+KD*10/50); print('tertinggal',f,'terekstrak',1-f)
print('== 16.3 D=3 Vaq 50 total org 50')
D=3
for n in (1,2,5,10):
    q=(50/(50+D*50/n))**n; print(n,'terambil',1-q)
print('batas',1-math.exp(-D))
print('== 16.4 asam benzoat KD 100 pKa 4.20')
Ka=10**-4.20; KD=100
for pH in (2,3,4.2,5,6,7,8):
    h=10**-pH; Dv=KD*h/(h+Ka); print(pH,'D',Dv,'% satu kali 1:1',Dv/(1+Dv)*100)
print('basa amina pKa BH+ 9.5, KD 50')
Kb_a=10**-9.5; KD2=50
for pH in (7,8,9.5,11,12):
    h=10**-pH; Dv=KD2*Kb_a/(h+Kb_a); print(pH,'D',Dv,'%',Dv/(1+Dv)*100)
print('pemisahan asam (benzoat) dari basa di pH 2: basa D',KD2*Kb_a/(1e-2+Kb_a),'asam D',KD*1e-2/(1e-2+Ka))
print('pH lambung 1.5 aspirin pKa 3.5: fraksi tak terion',1/(1+10**(1.5-3.5)),'plasma 7.4',1/(1+10**(7.4-3.5)))
print('== 16.5 kelat n=2 HL 0.10 M')
for name,lk in (('Cu',1.8),('Ni',-2.2)):
    ph12=-lk/2-L(0.1); print(name,'pH1/2',ph12,'pH 99%',ph12+1,'pH 1%',ph12-1)
for pH in (1.0,1.1,1.5):
    h=10**-pH
    for name,lk in (('Cu',1.8),('Ni',-2.2)):
        Dv=10**lk*0.1**2/h**2; print(pH,name,'D',Dv,'%',Dv/(1+Dv)*100)
print('== 16.7 Craig')
from math import comb
def T(n,r,p): return comb(n,r)*p**r*(1-p)**(n-r)
for n in (20,100):
    for Dv in (1,2):
        p=Dv/(1+Dv); print('n',n,'D',Dv,'puncak',n*p,'sigma',math.sqrt(n*p*(1-p)))
for n in (20,100):
    p1,p2=0.5,2/3; d=n*(p2-p1); s=(math.sqrt(n*p1*(1-p1))+math.sqrt(n*p2*(1-p2)))/2
    print('n',n,'jarak',d,'sigma rata',s,'resolusi d/4s',d/(4*s))
print('fraksi di tabung 10 n=20 p0.5',T(20,10,0.5))
print('== 16.8 Soxhlet')
m=5.0000; fat=102.8123-102.3456; print(fat,fat/m*100)
print('== 16.9 SPE')
print('faktor 500 mL->1 mL R .95',0.95*500/1)
print('== 16.10 SPME')
K=1000; Vf=0.612e-3; Vs=10
fr=K*Vf/(K*Vf+Vs); print('fraksi',fr, 'K 1e5',1e5*Vf/(1e5*Vf+Vs))
print('CO2 kritis 31.0 C 73.8 bar')

print('\n######## Pendalaman (remake)')
R=8.314; T=298.15
print('dG pindah I2',-R*T*math.log(85)/1000)
for lp in (0.88,): print('butanol logP',lp,'pentanol perkiraan +0.5',lp+0.5,'KD x',10**0.5)
# mengukur KD
Vaq,c0,Vo,caq=25.0,0.0200,10.0,0.00350
norg=Vaq*(c0-caq); corg=norg/Vo; print('KD terukur',corg/caq,'corg',corg)
# menentukan KD & pKa dari D-pH
KDu,pKau=120,4.80
for pH in (1.0,6.0):
    h=10**-pH; print('pH',pH,'D',KDu*h/(h+10**-pKau))
D6=KDu*1e-6/(1e-6+10**-4.8); Ka_est=1e-6*(120/round(D6,2)-1); print('Ka dari D6 dibulatkan',Ka_est,-L(Ka_est))
# ekstraksi balik: asam benzoat + naftalena dalam eter 50 mL; kocok dengan 50 mL NaOH pH 12? lalu asamkan & ekstrak lagi
KDb,Ka=100,10**-4.2
def Dac(pH): h=10**-pH; return KDb*h/(h+Ka)
DN=2000 # naftalena netral eter/air ilustratif
# langkah 1: sampel di eter, kocok dgn NaOH pH 12 volume sama: fraksi benzoat ke air = 1/(1+D)
fb=1/(1+Dac(12)); fn=1/(1+DN); print('pH12 D benzoat',Dac(12),'benzoat ke air',fb,'naftalena ke air',fn)
# dua kali
print('2x benzoat ke air',1-(1-fb)**2,'naftalena',1-(1-fn)**2)
# langkah 2: air diasamkan pH 2, ekstrak eter 1x volume sama
print('pH2 D',Dac(2),'ke eter',Dac(2)/(1+Dac(2)))
# pemisahan benzoat vs fenol dengan pH
for pH in (6,7,8,9):
    h=10**-pH; Db=100*h/(h+10**-4.2); Df=30*h/(h+10**-9.99); print('pH',pH,'Dbenz',Db,'Dfenol',Df,'% benz di org',Db/(1+Db)*100,'% fenol org',Df/(1+Df)*100,'beta',Df/Db)
# penopengan Ni dgn alpha 1e-3, Cu alpha 0.5
for name,lk,al in (('Cu',1.8,0.5),('Ni',-2.2,1e-3)):
    ph12=-(lk+L(al))/2-L(0.1); print(name,'pH1/2 dgn penopeng',ph12)
# ion pair
for Q in (1e-3,1e-2):
    print('Q',Q,'D ClO4 Kex1e4',1e4*Q,'D Cl Kex 1',1*Q)
# Craig potongan n=100
from math import comb
def T(n,r,p): return comb(n,r)*p**r*(1-p)**(n-r)
n=100
for cut in (58,):
    a1=sum(T(n,r,0.5) for r in range(0,cut+1)); a2=sum(T(n,r,2/3) for r in range(0,cut+1))
    print('potong 0..',cut,'zat1',a1,'zat2',a2,'kemurnian zat1 di potongan',a1/(a1+a2),'zat2 di sisanya',(1-a2)/((1-a1)+(1-a2)))
n=300
for cut in (174,):
    a1=sum(T(n,r,0.5) for r in range(0,cut+1)); a2=sum(T(n,r,2/3) for r in range(0,cut+1))
    print('n300 potong',cut,'zat1',a1,'zat2',a2,'kemurnian1',a1/(a1+a2))
# cari potongan optimum n=100 (sama kemurnian)
best=None
for c in range(50,70):
    a1=sum(T(100,r,0.5) for r in range(0,c+1)); a2=sum(T(100,r,2/3) for r in range(0,c+1))
    print(c,round(a1,4),round(a2,4))
print('-- Soxhlet siklus')
Vch,laju=60,4.0; tc=Vch/laju; nc=6*60/tc; print('waktu siklus menit',tc,'siklus 6 jam',nc)
for qc in (0.5,0.8,0.9): print('q per siklus',qc,'tersisa',qc**nc,'siklus utk 99.9%',math.log(1e-3)/math.log(qc))
print('-- SPE volume tembus')
V0,k=0.60,2000; VR=V0*(1+k); N=16
print('VR',VR,'VB 1-2/sqrtN',VR*(1-2/math.sqrt(N)))
for k2 in (200,50): print('k',k2,'VR',V0*(1+k2),'VB',V0*(1+k2)*(1-2/math.sqrt(N)))
print('-- CO2 densitas 40C 100/200 bar 0.629/0.840, Chrastil k=5', (0.840/0.629)**5, 'k=8',(0.840/0.629)**8)
print('-- validasi perolehan kembali')
sp=50.0; found=41.5; ms=10.0; print('rec',found/sp*100); res=12.3; print('terkoreksi',res/(found/sp))
print('-- penopengan jendela: Cu 99% pH>=',0.25+1,'Ni 1% pH<=',3.6-1)

# Contoh 16.22, respons bersih, basis penambahan sama
A,B,C=1000,800,640
print('Faktor matriks, pemulihan ekstraksi, faktor seluruh proses',B/A,C/B,C/A)
print('Dua ekstraksi, D = 4',1-25/(25+4*30),1-(25/(25+4*15))**2)
