#!/usr/bin/env python3
"""Angka Bab 14 Dasar-dasar Pemisahan."""
import math
L=math.log10
print('== 14.1/14.2 galat gangguan')
k=0.002; ratio=500  # respons gangguan relatif, CI/CA
print('galat tanpa pemisahan %',k*ratio*100)
for RA,RI in ((0.99,1e-3),(0.98,1e-4),(0.995,0.05)):
    S=RI/RA; E=(RA-1)+S*k*ratio
    print(RA,RI,'S',S,'E%',E*100)
print('S needed for <0.1% interference:',0.001/(k*ratio))
print('spike recovery', (7.12-2.35)/5.00*100)
print('== 14.4 RCF dan Stokes')
for r,rpm in ((10,3000),(8,12000),(5,1500)):
    print(r,rpm,1.118e-5*r*rpm**2)
g=9.81; eta=0.89e-3
for d,rho in ((1e-6,4500),(10e-6,4500),(0.1e-6,4500),(1e-6,2650)):
    a=d/2; v=2*a*a*(rho-997)*g/(9*eta); print('d',d,'rho',rho,'v m/s',v,'t 5cm h',0.05/v/3600)
v=2*(0.5e-6)**2*(4500-997)*g/(9*eta); print('1 um in 1000 g: t 5cm s',0.05/(v*1000))
print('== 14.5 hidroksida')
Ksp=dict(FeOH3=2e-39,AlOH3=3e-34,MgOH2=7.1e-12,ZnOH2=3.0e-16,CuOH2=4.8e-20,MnOH2=1.6e-13,CrOH3=6.3e-31,FeOH2=7.9e-16)
def pH_start(K,c,n): return 14+L((K/c)**(1/n))
for name,K,n in (('Fe3',Ksp['FeOH3'],3),('Al',Ksp['AlOH3'],3),('Cr',Ksp['CrOH3'],3),('Cu',Ksp['CuOH2'],2),('Zn',Ksp['ZnOH2'],2),('Fe2',Ksp['FeOH2'],2),('Mn',Ksp['MnOH2'],2),('Mg',Ksp['MgOH2'],2)):
    print(name,'mulai 0,010',round(pH_start(K,0.01,n),2),'tuntas 1e-6',round(pH_start(K,1e-6,n),2))
# NH3/NH4+ buffer pH: 0.10 M NH3 + 1.0 M NH4Cl: pKa 9.24
print('bufer NH3 0.1/NH4 1.0 pH',9.24+L(0.1/1.0),'NH3 1/NH4 0.1',9.24+1)
print('== 14.6 sulfida, Ka1Ka2=1.24e-21, H2S 0.10')
KK=1.24e-21
def S2(h): return KK*0.10/h**2
Ks=dict(CuS=6.3e-36,PbS=8.0e-28,CdS=8.0e-27,ZnS=2.5e-22,FeS=6.3e-18,NiS=3.2e-19,MnS=2.5e-13,CoS=4.0e-21)
for m,K in Ks.items():
    # pH at which 0.010 M starts, and at which 1e-6 remains
    hs=math.sqrt(KK*0.1*0.01/K); hc=math.sqrt(KK*0.1*1e-6/K)
    print(m,'mulai pH',round(-L(hs),2),'tuntas pH',round(-L(hc),2))
for pH in (0,0.5,1,2):
    h=10**-pH; print('pH',pH,'[S2-]',S2(h),'Cu left',Ks['CuS']/S2(h),'Zn Q/Ksp 0.01',0.01*S2(h)/Ks['ZnS'],'Cd left',Ks['CdS']/S2(h))
print('== 14.7 silika HF')
w0=20.4562-19.9874; w1=19.9986-19.9874
print('SiO2 tak murni',w0,'sisa',w1,'SiO2',w0-w1,'% dari 1.0000 g',(w0-w1)/1.0*100)
print('== 14.8 pemekatan')
R=0.95; Vs=1000; Vf=10.0; F=R*Vs/Vf; print('faktor',F,'LOD metode ug/L',5/F)
print('== 14.9 distribusi')
def q(D,r=1): return 1/(1+D*r)
for n in (1,2,3,5):
    qa=q(10)**n; qb=q(0.1)**n; print(n,'A terambil',1-qa,'B terambil',1-qb)
# kemurnian
for n in (1,3):
    qa=q(10)**n; qb=q(0.1)**n; print('kemurnian A di fase 2 (A:B=1:1)',(1-qa)/((1-qa)+(1-qb)))
print('Martin-Synge 1 extraction with D10 vs 5 x V/5',1-q(10,1), 1-q(10,0.2)**5)

# ===== Pendalaman (remake) =====
import math
print('--- pencucian endapan: endapan basah menahan 1,0 mL larutan induk; pengotor 0,10 M')
Vr=1.0
for (n,v) in [(1,30),(3,10),(6,5)]:
    q=Vr/(Vr+v); print(n,v,'sisa fraksi',q**n,'mmol tersisa',0.10*Vr*q**n)
print('--- dua tahap: R dan S berlipat')
RA=[0.98,0.97]; RI=[0.02,0.05]
print('RA',RA[0]*RA[1],'RI',RI[0]*RI[1],'S',RI[0]*RI[1]/(RA[0]*RA[1]))
print('--- pengendapan ulang: 3 % Mg terjerap tiap kali (anggap sebanding)')
f=0.03; print('sekali',f,'dua kali',f*f)
print('--- Curie: faktor pengayaan per tahap alpha; jumlah tahap untuk mengayakan 1e3, 1e6')
for a in [1.1,1.5,2.0]:
    print(a, math.log(1e3)/math.log(a), math.log(1e6)/math.log(a))
print('--- kadar abu tepung: krus 25,4312; krus+sampel 30,4318; krus+abu 25,4583')
m=30.4318-25.4312; abu=25.4583-25.4312; print('sampel',m,'abu',abu,'%',abu/m*100)
print('--- LOD metode dari blanko: s_blanko larutan ukur 0,30 ug/L, rata 0,80; F=95')
sb=0.30; F=95; print('LOD larutan ukur 3s',3*sb,'LOD metode',3*sb/F, 'blanko setara sampel',0.80/F)
print('LOD alat 5/95',5/95)
