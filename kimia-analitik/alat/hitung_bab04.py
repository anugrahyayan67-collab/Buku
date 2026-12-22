#!/usr/bin/env python3
# Angka Bab 4 (kesetimbangan). Semua pada 25 °C kecuali disebut.
import numpy as np
from scipy.optimize import brentq
p=print; R=8.314462618; T=298.15; L=np.log10
Kw=1.00e-14
# 4.1
p('4.1 Al2(SO4)3 0,020:', 2*0.020, 3*0.020)
# 4.2 AgCl dari ΔG°f (kJ/mol, NBS/CODATA): Ag+ 77.11, Cl- -131.23, AgCl -109.79
dG=(77.11-131.23)-(-109.79); K=np.exp(-dG*1e3/(R*T)); p('4.2 dG',dG,'Ksp',K)
dH=(105.58-167.16)-(-127.01); p(' dH',dH)
for t in (50,80,100):
    TT=273.15+t; KT=K*np.exp(-dH*1e3/R*(1/TT-1/T)); p('  Ksp',t,KT,'s',np.sqrt(KT), np.sqrt(KT)/np.sqrt(K))
# ΔG = ΔG°+RT lnQ : Q=1e-12
for Q in (1e-12,1e-10,1e-8): p(' dG at Q',Q,(dG*1e3+R*T*np.log(Q))/1e3)
# 4.3
Ksp_AgCl=1.8e-10; b2=10**(3.31+3.91); K=Ksp_AgCl*b2; p('4.3 K AgCl+NH3',K,'b2',b2)
p(' HOAc+NH3', 1.75e-5/5.70e-10, L(1.75e-5/5.70e-10))
# 4.4
p('4.4 AgCl s',np.sqrt(1.8e-10),'Ag2CrO4 s',(1.2e-12/4)**(1/3),'mg/L AgCl',np.sqrt(1.8e-10)*143.32e3,'Ag2CrO4',(1.2e-12/4)**(1/3)*331.73e3)
p(' AgCl in 0.010 NaCl',1.8e-10/0.010,'ratio',np.sqrt(1.8e-10)/(1.8e-10/0.010))
p(' Ag2CrO4 in 0,010 K2CrO4',0.5*np.sqrt(1.2e-12/0.010),' in 0,010 AgNO3',1.2e-12/0.010**2)
p(' CaF2 s',(3.9e-11/4)**(1/3))
# kehilangan pada pencucian AgCl: 200 mL air -> massa
p(' cuci 200 mL air AgCl mg',np.sqrt(1.8e-10)*0.200*143.32e3)
# 4.5
p('4.5 BaSO4 campur Q',(5e-4)**2,'>',1.1e-10)
p(' mulai AgI [Ag]',8.3e-17/0.010,'AgCl',1.8e-10/0.010,'[I-] saat AgCl mulai',8.3e-17/1.8e-8,'frac',8.3e-17/1.8e-8/0.010)
p(' Br/Cl: [Br-] saat AgCl mulai',5.0e-13/1.8e-8,'frac',5.0e-13/1.8e-8/0.010)
# Mg(OH)2 pH mulai mengendap 0,010 M Mg
oh=np.sqrt(7.1e-12/0.010); p(' Mg(OH)2 OH',oh,'pH',14+L(oh))
oh=(2e-39/0.010)**(1/3); p(' Fe(OH)3 OH',oh,'pH',14+L(oh))
oh=(2e-39/1e-6)**(1/3); p(' Fe(OH)3 sisa 1e-6 pH',14+L(oh))
# 4.6
pKw={0:14.938,5:14.727,10:14.528,15:14.340,20:14.163,25:13.995,30:13.836,35:13.685,37:13.62,40:13.542,45:13.405,50:13.275,100:12.265}
p('4.6 pH netral', {t:round(v/2,2) for t,v in pKw.items()})
p(' 37C, data soal', pKw[37]/2)
# 4.7
for c in (1e-1,1e-4,1e-6,1e-7,1e-8,1e-10):
    h=(c+np.sqrt(c*c+4*Kw))/2; p('4.7 HCl',c,'pH',-L(h),'approx',-L(c))
p(' Ba(OH)2 0,0050 pH',14+L(0.010))
# 4.8
def wa(F,Ka): x=(-Ka+np.sqrt(Ka*Ka+4*Ka*F))/2; return x
for F in (0.100,0.010,1e-3,1e-4):
    x=wa(F,1.75e-5); xa=np.sqrt(1.75e-5*F); p('4.8 HOAc',F,'x',x,'pH',-L(x),'alpha',x/F,'approx',xa,'err %',(xa/x-1)*100)
x=wa(0.010,6.8e-4); p(' HF 0,010 x',x,'pH',-L(x),'approx',np.sqrt(6.8e-6),'alpha',x/0.010)
Kb=Kw/5.70e-10; x=wa(0.10,Kb); p(' NH3 0,10 Kb',Kb,'OH',x,'pH',14+L(x)-(L(Kw)+14))
p('   pH proper', -L(Kw/x))
# fenol 0,010 (lemah sekali; perlu Kw?)
x=np.sqrt(1.00e-10*0.010+Kw); p(' fenol 0,010 H',x,'pH',-L(x),'tanpa Kw',-L(np.sqrt(1e-12)))
# 4.9
Kb=Kw/1.75e-5; oh=np.sqrt(Kb*0.10); p('4.9 NaOAc 0,10 Kb',Kb,'OH',oh,'pH',-L(Kw/oh))
h=np.sqrt(5.70e-10*0.10); p(' NH4Cl 0,10 H',h,'pH',-L(h))
p(' NH4OAc pH', (4.756+9.244)/2)
Ka=10**-2.19; x=wa(0.010,Ka); p(' Fe3+ 0,010 Ka',Ka,'H',x,'pH',-L(x))
Ka=10**-5.00; x=wa(0.010,Ka); p(' Al3+ 0,010 H',x,'pH',-L(x))
# NaCN 0,050 bahaya HCN
Kb=Kw/6.2e-10; oh=wa(0.050,Kb); p(' NaCN 0,050 Kb',Kb,'OH',oh,'pH',-L(Kw/oh),'frac HCN',oh/0.050)
# 4.10 Cu-NH3
lk=[4.04,3.43,2.80,1.48]; lb=np.cumsum(lk); p('4.10 log beta Cu',lb)
def alf(N,lb):
    t=np.concatenate([[1],10**lb*N**np.arange(1,len(lb)+1)]); return t/t.sum()
for N in (1e-4,1e-3,1e-2,0.1,1.0): p('  [NH3]',N,alf(N,lb))
cu=alf(0.1,lb)[0]*1e-3
p('4.17 Cu bebas, pH jenuh',cu,14+L(np.sqrt(4.8e-20/cu)))
fe=wa(0.010,6.46e-3)
p('4.16 Qsp Fe(OH)3 dan Qsp/Ksp',(.010-fe)*(Kw/fe)**3,(.010-fe)*(Kw/fe)**3/2e-39)
# AgCl dalam NH3 1,0 M (analitis)
K=1.8e-10*10**7.22; s=np.sqrt(K)/(1+2*np.sqrt(K)); p(' AgCl dlm NH3 1,0 M s',s,'xbanding air',s/np.sqrt(1.8e-10),'sqrtK',np.sqrt(K))
K2=8.3e-17*10**7.22; s2=np.sqrt(K2)/(1+2*np.sqrt(K2)); p(' AgI dlm NH3 1,0 M s',s2,'mg/L',s2*234.77e3)
K3=5.0e-13*10**7.22; s3=np.sqrt(K3)/(1+2*np.sqrt(K3)); p(' AgBr dlm 1 M NH3 s',s3)
# 4.11 tangga
u=10**((7.20-4.76)/2)
p('4.19 nilai diagram K, fraksi, pH dua cara',u*u,u/(1+u),4.76+L(u),7.20-L(u))
v=10**(3.31-3.61)
p('4.11 Ag, rasio dan fraksi monoligan',v,v/(2+v))
p('4.12 aktivitas Ca, pergeseran tangga',.010*.80*.50,L(.8))
# 4.12
p('4.12 mu Na2SO4 0,010',0.5*(0.020*1+0.010*4),'MgCl2 0,10',0.5*(0.1*4+0.2),'campuran 0,010 KNO3+0,020 Na2SO4',0.5*(0.01+0.01+0.04+0.02*4))
p(' Al2(SO4)3 0,020', 0.5*(0.040*9+0.060*4))
# 4.13
def g(z,a,mu,A=0.51): return 10**(-A*z*z*np.sqrt(mu)/(1+a*np.sqrt(mu)/305))
def gl(z,mu): return 10**(-0.51*z*z*np.sqrt(mu))
def gd(z,mu): return 10**(-0.51*z*z*(np.sqrt(mu)/(1+np.sqrt(mu))-0.3*mu))
for mu in (0.001,0.01,0.05,0.1):
    p('4.13 mu',mu,'Na+ (450)',round(g(1,450,mu),3),'Ca2+(600)',round(g(2,600,mu),3),'Al3+(900)',round(g(3,900,mu),3),'SO4(400)',round(g(2,400,mu),3),'lim z1',round(gl(1,mu),3),'davies z1',round(gd(1,mu),3),'lim z2',round(gl(2,mu),3),'dav z2',round(gd(2,mu),3))
# BaSO4 dalam KNO3
for mu in (0.001,0.010,0.050,0.10):
    gb,gs=g(2,500,mu),g(2,400,mu); s=np.sqrt(1.1e-10/(gb*gs)); p(' BaSO4 KNO3 mu',mu,'gBa',round(gb,3),'gSO4',round(gs,3),'s',s,'ratio',s/np.sqrt(1.1e-10))
# pH 0,10 M HCl; mu 0,10, gH 900
gH=g(1,900,0.10); p(' gH 0,10',gH,'pH',-L(gH*0.10))
gH=g(1,900,0.010); p(' gH 0,010',gH,'pH',-L(gH*0.010))
# HOAc Ka efektif dalam 0,10 M NaCl: Kc = Ka/(gH gOAc)
gH=g(1,900,0.10); gO=g(1,450,0.10); Kc=1.75e-5/(gH*gO); p(' HOAc Kc 0,10 M',Kc,'pKc',-L(Kc))
# CaF2? Kelarutan AgCl di 0,10 M KNO3
gA=g(1,250,0.10); gC=g(1,300,0.10); p(' AgCl 0,10 KNO3 s',np.sqrt(1.8e-10/(gA*gC)), 'ratio', 1/np.sqrt(gA*gC))
# Rasio pembuka dari kadar total dan dua faktor gabungan ilustratif.
rasio=3e-3*.25e-3/1.7e-9
p('Pembuka, penutup',rasio,rasio*.01,rasio*.001)
# HCN 1e-4
h=np.sqrt(6.2e-10*1e-4+Kw); p('HCN 1e-4 H',h,'pH',-L(h),'tanpa Kw',-L(np.sqrt(6.2e-14)))
p('4.6 PbI2 dari kadar 0,58 g/L, Ksp',4*(.58/461.0)**3)
# Cek balik dengan Ksp Lampiran B
s=(7.9e-9/4)**(1/3); p('PbI2 s',s,'g/L',s*461.0)
# Dari 25 ke 50 °C, kelarutan AgCl naik sekitar 2,8 kali dalam model ideal.

# Contoh 4.21, periksa iterasi bila BaSO4 sendiri menyumbang 4s
for latar in (0.0,0.050):
    s=0.0
    for langkah in range(8):
        mu=latar+4*s
        s=np.sqrt(1.1e-10/(g(2,500,mu)*g(2,400,mu)))
        if langkah in (0,1,7): p('4.21 latar, iterasi, mu, s',latar,langkah,mu,s)
