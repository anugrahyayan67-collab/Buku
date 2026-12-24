#!/usr/bin/env python3
# Jawaban soal Bab 4
import numpy as np
p=print; L=np.log10; Kw=1.0e-14; R=8.314; T=298.15
def wa(F,Ka): return (-Ka+np.sqrt(Ka*Ka+4*Ka*F))/2
def g(z,a,mu): return 10**(-0.51*z*z*np.sqrt(mu)/(1+a*np.sqrt(mu)/305))
def gd(z,mu): return 10**(-0.51*z*z*(np.sqrt(mu)/(1+np.sqrt(mu))-0.3*mu))
# 4.1
m=2.22/110.98; p('41 CaCl2',m/0.500,2*m/0.500)
# 4.2
dG=(-560.77-744.53)-(-1362.2); p('42 BaSO4 dG',dG,'K',np.exp(-dG*1e3/(R*T)))
p('42 dG-11.4 dan -5.7 K',np.exp(11400/(R*T)),np.exp(5700/(R*T)))
dH=R*np.log(2)/(1/298.15-1/308.15)/1000; p('42 dH K ganda 25->35',dH)
K=1.77e-10; dHag=65.43; T2=353.15; K80=K*np.exp(-dHag*1e3/R*(1/T2-1/T)); s80=np.sqrt(K80); s25=np.sqrt(K)
p('42 vanthoff 80C K',K80,'s',s80,'loss 200mL mg',s80*0.2*143.32e3,'25C',s25*0.2*143.32e3)
p('42 Q', (55.67e3+R*T*np.log(1e-9*1e-2))/1e3)
# 4.3
p('43 CrO4->AgCl K',1.2e-12/(1.8e-10)**2,'HF+OAc',6.76e-4/1.75e-5,'CaF2+H',3.9e-11/(6.8e-4)**2)
# Soal 13, gunakan Kb yang diberikan untuk reaksi pembentukan OH-.
Kb=1.754e-5
p('43 Mg(OH)2+2NH4+ K = Ksp/Kb^2',7.1e-12/Kb**2)
# 4.4
p('44 BaSO4 s',np.sqrt(1.1e-10),'mg/L',np.sqrt(1.1e-10)*233.39e3)
s=(6.5e-6/4)**(1/3); p('44 Ca(OH)2 s',s,'pH',14+L(2*s))
s=0.050/282.77; p('44 AgIO3 Ksp',s*s)
s=(7.1e-12/4)**(1/3); p('44 Mg(OH)2 s',s,'pH',14+L(2*s))
s=np.sqrt(1.1e-10); p('44 cuci BaSO4 air mg',s*0.2*233.39e3,'%',s*0.2*233.39e3/250*100,'Na2SO4 1e-3 s',1.1e-10/1e-3,'mg',1.1e-10/1e-3*0.2*233.39e3)
s=(1.7e-5/4)**(1/3); p('44 PbCl2 s',s,'g/L',s*278.1)
from scipy.optimize import brentq
s=brentq(lambda x:x*(.10+2*x)**2-1.7e-5,0,.1)
p('44 PbCl2 NaCl 0,10 M',s,s*278.10,'g/L')
# 4.5
ag1=1.8e-10/0.10; ag2=np.sqrt(1.2e-12/0.0050); p('45 Mohr Ag AgCl',ag1,'Ag2CrO4',ag2,'[Cl] sisa',1.8e-10/ag2,'%',1.8e-10/ag2/0.10*100)
p('45 Cu(OH)2 mulai pH',14+L(np.sqrt(4.8e-20/0.010)))
p('45 Ba/Sr',1.1e-8,3.2e-5,'Ba sisa',1.1e-10/3.2e-5,'%',1.1e-10/3.2e-5/0.010*100)
# campur 25 mL 0,0020 Pb(NO3)2 + 25 mL 0,0040 NaCl -> PbCl2? Pb 1e-3 Cl 2e-3 Q
p('45 PbCl2 Q',1e-3*(2e-3)**2,'vs',1.7e-5)
# campur CaCl2 & Na2C2O4: 0,0010 dan 1,0e-4 (setelah campur 5e-4, 5e-5)
p('45 CaC2O4 Q',5e-4*5e-5)
# 4.6
p('46 pH 3,20 OH',10**(3.20-14),'pOH',14-3.20)
p('46 pH 9,75 H',10**-9.75,'OH',10**(9.75-14))
p('46 50C netral',13.28/2)
# 4.7
p('47 HNO3 0,025',-L(0.025),'Ca(OH)2 0,0030',14+L(0.006))
c=2.0e-7; h=(c+np.sqrt(c*c+4*Kw))/2; p('47 HCl 2e-7',h,-L(h),'naive',-L(c))
c=5.0e-8; oh=(c+np.sqrt(c*c+4*Kw))/2; p('47 NaOH 5e-8 OH',oh,'pH',14+L(oh))
p('47 pengenceran 1 mL 0,10 -> 1 L',-L(1e-4))
# 4.8
x=wa(0.050,1.80e-4); p('48 format 0,050',x,-L(x),'approx',np.sqrt(9e-6),'alpha',x/0.050)
x=wa(0.020,2.95e-8); p('48 HOCl 0,020',x,-L(x),'alpha',x/0.020)
x=wa(0.0050,7.08e-4); p('48 HNO2 0,0050',x,-L(x),'approx',np.sqrt(0.005*7.08e-4),'alpha',x/0.005)
h=10**-2.87; p('48 Ka dari pH 2,87 F 0,10',h*h/(0.10-h),'pKa',-L(h*h/(0.10-h)))
Kb=Kw/2.29e-11; oh=wa(0.10,Kb); p('48 metilamina 0,10 Kb',Kb,'OH',oh,'pH',14+L(oh),'frac',oh/0.10)
Kb=Kw/5.89e-6; oh=wa(0.010,Kb); p('48 piridin 0,010 Kb',Kb,'OH',oh,'pH',14+L(oh))
# kloroasetat 0,010 (lemah agak kuat)
x=wa(0.010,1.36e-3); p('48 kloroasetat 0,010',x,-L(x),'approx',np.sqrt(0.01*1.36e-3),'alpha',x/0.01)
# fenol 1e-4 (air)
h=np.sqrt(10**-9.99*1e-4+Kw); p('48 fenol 1e-4',-L(h),'tanpa Kw',-L(np.sqrt(10**-9.99*1e-4)))
# Neraca muatan dengan autoionisasi air, untuk soal 43 dan 44
for Ka in (5.89e-6,10**-5.23):
    Kb=Kw/Ka
    oh=brentq(lambda v:v-Kw/v-.010*Kb/(Kb+v),1e-13,1,xtol=1e-22)
    p('43 Ka, pH piridin dengan air',Ka,14+L(oh))
Ka=10**-9.99
h=brentq(lambda v:v-Kw/v-1e-4*Ka/(Ka+v),1e-13,1,xtol=1e-22)
p('44 fenol pH, % terurai, % muatan negatif OH',-L(h),100*Ka/(Ka+h),100*Kw/h**2)
# 4.9
Kb=Kw/6.76e-4; oh=np.sqrt(Kb*0.10+Kw); p('49 NaF 0,10',14+L(oh))
h=np.sqrt(5.70e-10*0.050); p('49 NH4NO3 0,050',-L(h))
Kb=Kw/6.17e-10; oh=wa(0.010,Kb); p('49 KCN 0,010',14+L(oh),'frac',oh/0.01)
h=wa(0.020,5.89e-6); p('49 piridinium 0,020',-L(h))
h=wa(0.010,1e-5); p('49 Al 0,010',-L(h))
h=np.sqrt(10**-9.24*0.10); p('49 NH4Cl pakai 9,244',-L(np.sqrt(5.70e-11)))
# 4.10
lb=np.cumsum([2.21,2.29,2.36,2.03]); N=0.10; t=np.concatenate([[1],10**lb*N**np.arange(1,5)]); p('410 Zn-NH3 0,10',t/t.sum())
b2=10**7.22; p('410 Ag bebas 0,010 Ag dlm 1,0 M NH3 (bebas ~0,98)',0.010/(b2*0.98**2),'pakai 1,0',0.010/b2)
K=5.0e-13*10**13.46; r=np.sqrt(K); s=0.10*r/(1+2*r); p('410 AgBr tiosulfat K',K,'sqrt',r,'s',s,'g/L AgBr',s*187.77)
K=5.0e-13*10**7.22; p('410 AgBr dlm 0,10 NH3',np.sqrt(K)*0.10/(1+2*np.sqrt(K)))
# Ni-NH3 dominan pada [NH3]=1,0 -> log K6 0,03 -> pNH3 0 < 0,03 ... 
p('410 Ni p[NH3]=0: compare log K6 0,03, K5 0,67')
lb=np.cumsum([2.72,2.17,1.66,1.12,0.67,0.03]); t=np.concatenate([[1],10**lb*1.0**np.arange(1,7)]); p('  Ni fractions 1,0 M',t/t.sum())
# 4.11
p('411 HCO3/CO3 at 8,3: ratio H2CO3/HCO3',10**(6.351-8.3),'CO3/HCO3',10**(8.3-10.329))
p('411 fosfat pH 7,0 HPO4/H2PO4',10**(7.0-7.199))
p('411 NH4+ + CO3', 10**(10.329-9.244), 10.329-9.244)
p('57 fraksi bereaksi',1/(1+10**(-(10.329-9.244)/2)))
p('411 HSO4- + OAc', 10**(4.756-1.99))
# 4.12
p('412 mu K3PO4 0,010',0.5*(0.03+0.01*9),'CaCl2 0,020 + NaCl 0,010',0.5*(0.02*4+0.04+0.01+0.01))
p('412 mu MgSO4 0,025',0.5*(0.025*4*2))
# 4.13
for mu in (0.05,):
    gH=g(1,900,mu); p('413 HCl 0,050 g',gH,'pH',-L(gH*0.05))
gA=g(1,250,0.05); gC=g(1,300,0.05); p('413 AgCl KNO3 0,05 s',np.sqrt(1.8e-10/(gA*gC)),'ratio',1/np.sqrt(gA*gC))
mu=0.10; Kc=1.75e-5/(g(1,900,mu)*g(1,450,mu)); p('413 Kc HOAc 0,10',Kc,-L(Kc))
for mu in (0.01,0.1): p('413 Ca lim ext dav',mu,10**(-0.51*4*np.sqrt(mu)),g(2,600,mu),gd(2,mu))
# CaF2 di NaNO3, Ca 600 F 350 mu 0.050
p('413 CaF2 di NaNO3 0,050: s',(3.9e-11/(4*g(2,600,0.05)*g(1,350,0.05)**2))**(1/3),'vs air',(3.9e-11/4)**(1/3))
# HOAc 0,10 M in 0,10 M NaCl pH
Kc=1.75e-5/(g(1,900,0.1)*g(1,450,0.1)); x=wa(0.10,Kc); p('413 HOAc 0,10 dlm NaCl 0,10 [H]',x,'pH model (aH)',-L(x*g(1,900,0.1)),'tanpa garam',-L(wa(0.10,1.75e-5)))
# Soal 67, uji sensitivitas terhadap mu dengan ion dari asam
mu = 0.10+x
xc = wa(0.10,1.75e-5/(g(1,900,mu)*g(1,450,mu)))
p('413 uji mu, [H+], pH, perubahan relatif [H+]',mu,xc,-L(xc*g(1,900,mu)),(xc-x)/x)
