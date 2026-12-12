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
