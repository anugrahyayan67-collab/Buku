#!/usr/bin/env python3
# Jawaban soal Bab 5
import numpy as np
from scipy.optimize import brentq
p=print; L=np.log10; Kw=1.0e-14
def al(h,K):
    t=[1.0];pr=1.0
    for i,k in enumerate(K): pr*=k; t.append(pr/h**(i+1))
    t=np.array(t); return t/t.sum()
def nb(h,K): a=al(h,K); return sum(i*a[i] for i in range(len(a)))
def solve(f): return brentq(lambda pH: f(10**-pH), -1, 15)
k=lambda pk: 10**-pk
P=[k(2.148),k(7.199),k(12.35)]; C=[k(6.351),k(10.329)]; Ox=[k(1.250),k(4.266)]; Ac=k(4.756); NH4=k(9.244); HF=k(3.17)
p('5.1 Ag2CO3 naif s',(8.1e-12/4)**(1/3),'Kb1/[CO3]',Kw/C[1]/(8.1e-12/4)**(1/3))
p('5.1 BaCO3 s',np.sqrt(5.0e-9),'Kb/F',Kw/C[1]/np.sqrt(5e-9))
# 5.2
p('5.2 MgCl2 0,020+Na2SO4 0,010: kat',2*0.020+0.020,'an',0.040+2*0.010)
cat={'Ca':(60.1,40.078,2),'Mg':(9.7,24.305,2),'K':(2.0,39.098,1)}; an={'HCO3':(244,61.017,1),'Cl':(35.5,35.45,1),'SO4':(48.0,96.06,2)}
sc=sum(m/M*z for m,M,z in cat.values()); sa=sum(m/M*z for m,M,z in an.values()); p('  kat tanpa Na',sc,'an',sa,'Na meq',sa-sc,'mg',(sa-sc)*22.990)
for k_,(m,M,z) in {**cat,**an}.items(): p('   ',k_,m/M*z)
# jika Na terukur 46 mg/L
na=46.0/22.990; p('  Na terukur 46 mg -> galat',(sc+na-sa)/(sc+na+sa)*100)
# 5.3
c=1e-7; p('5.3 NaOH 1e-7 OH',(c+np.sqrt(c*c+4*Kw))/2,'pH',14+L((c+np.sqrt(c*c+4*Kw))/2))
s=(7.9e-16/4)**(1/3); p('5.3 Fe(OH)2 s',s,'pH',14+L(2*s))
p('5.3 HCN 1e-5 H',np.sqrt(6.2e-10*1e-5+Kw),'pH',-L(np.sqrt(6.2e-10*1e-5+Kw)),'tanpa air',-L(np.sqrt(6.2e-15)))
# Ag2CO3 sistematis tertutup: [Ag]=2 Ctot
def f(h):
    a=al(h,C); s=(8.1e-12/(4*a[2]))**(1/3)   # Ag=2s, CO3=a2 s: Ksp=(2s)^2 a2 s
    return 2*s+h-(a[1]*s+2*a[2]*s+Kw/h)
pH=solve(f); h=10**-pH; a=al(h,C); s=(8.1e-12/(4*a[2]))**(1/3); p('5.3 Ag2CO3 sistematis pH',pH,'s',s,'x naif',s/(8.1e-12/4)**(1/3),'a',a)
# 5.4
h=10**-2.5; aF=HF/(HF+h); p('5.4 CaF2 pH 2,5 s',(3.9e-11/(4*aF**2))**(1/3))
p('5.4 Mg(OH)2 pH 9 Mg max',7.1e-12/1e-10)
a2=al(1e-2,Ox)[2]; p('5.4 CaC2O4 pH 2 s',np.sqrt(1.7e-9/a2),'x pH7',np.sqrt(1.7e-9/a2)/np.sqrt(1.7e-9/al(1e-7,Ox)[2]),'mg hilang 200 mL',np.sqrt(1.7e-9/a2)*0.2*128.10e3)
# [P] pH min: Ca 0,010 -> sisa 1e-5; oksalat total 0,050 - 0,010 = 0,040
need=1.7e-9/(1e-5*0.040); pH=brentq(lambda pH: al(10**-pH,Ox)[2]-need,0,7); p('5.4P a2 perlu',need,'pH min',pH)
# 5.5
b1=10**3.31; b2=10**7.22
s=0
for _ in range(60): Lf=0.50-2*s; s=np.sqrt(1.8e-10*(1+b1*Lf+b2*Lf**2))
p('5.5 AgCl 0,50 NH3 s',s,'g/L',s*143.32)
s=0
for _ in range(60): Lf=2.0-2*s; s=np.sqrt(1.8e-10*(1+b1*Lf+b2*Lf**2))
p('   AgCl 2,0 M s',s)
p('5.5 AgI 1 M',np.sqrt(8.3e-17*b2),'AgCl/AgI', 0.04927/np.sqrt(8.3e-17*b2))
p("5.5 K'sp AgCl 0,10 NH3",1.8e-10/7.4058e-6)
bc=np.cumsum([4.04,3.43,2.80,1.48]); OH=10**(9.244-14); Cu=4.8e-20/OH**2
for Lf in [0.50,0.050]:
    S=1+sum(10**bc[i]*Lf**(i+1) for i in range(4)); p('5.5P Cu bebas maks',Cu,'L',Lf,'faktor',S,'total',Cu*S,'aCu',1/S)
p('   Fe3+ maks',2e-39/OH**3)
# 5.6
p('5.6 format',3.745+L(0.075/0.050))
nB=0.10*0.250*10**(4.50-4.202); p('5.6 benzoat mol',nB,'g',nB*144.10)
na=0.050*200; nb_=0.050*200; p('5.6 asetat +2 mmol NaOH',4.756+L((nb_+2)/(na-2)))
Ka=k(2.865)
for c in [0.010,0.10]:
    pH=solve(lambda h,c=c: h+c-(Kw/h+2*c*Ka/(Ka+h))); p('5.6P kloroasetat',c,'tepat',pH,'HH',2.865)
pH=solve(lambda h: h+0.010-(Kw/h+0.020*Ka/(Ka+h))); h=10**-pH; p('   H',h,'HA',0.010-h,'A',0.010+h)
r=10**(9.244-9.50); nNH3=0.020; nNH4=nNH3*r; p('5.6 NH4Cl mol',nNH4,'g',nNH4*53.49,'ratio NH4/NH3',r)
# 5.7
def beta(pH,Ct,Ka): h=10**-pH; return 2.303*(Kw/h+h+Ct*Ka*h/(Ka+h)**2)
p('5.7 beta asetat 0,10 pH5',beta(5.0,0.10,Ac))
r=10**(7.80-8.07); fH=1/(1+r); p('5.7 Tris 0,10 pH7,80 500 mL: g',0.05*121.14,'mL HCl',0.05*fH*1000)
x=brentq(lambda x:(5-x)/(5+x)-0.1,0,5); p('5.7P mmol asam turun 1 pH',x,'beta*V*1',beta(4.756,0.10,Ac)*0.050*1000)
x2=brentq(lambda x:(5-x)/(5+x)-10**-0.5,0,5); p('   turun 0,5',x2)
r=10**(7.40-7.199); fB=r/(1+r); p('5.7 fosfat 7,40 1L 0,050: K2HPO4 mol',0.05*fB,'g',0.05*fB*174.18,'KH2PO4 g',0.05*(1-fB)*136.09)
# 5.8
for F,K,nm in [(0.020,Ox,'H2C2O4 0,020'),(0.050,[k(1.86),k(7.17)],'H2SO3 0,050'),(0.050,[k(3.128),k(4.761),k(6.396)],'sitrat 0,050')]:
    pH=solve(lambda h: h-(Kw/h+F*nb(h,K))); K1=K[0]; xq=(-K1+np.sqrt(K1**2+4*K1*F))/2; p('5.8',nm,'tepat',pH,'mono',-L(xq),'a',al(10**-pH,K))
Kb=Kw/Ox[1]; p('5.8 Na2C2O4 0,10 pH',14+L(np.sqrt(Kb*0.10)),'Kb',Kb)
F=0.020; pH=solve(lambda h: h+3*F-(Kw/h+F*nb(h,P))); p('5.8 Na3PO4 0,020 pH',pH,'frac HPO4',al(10**-pH,P)[2])
CO2=0.034*4.2e-4; pH=solve(lambda h: h-(Kw/h+C[0]*CO2/h+2*C[0]*C[1]*CO2/h**2)); h=10**-pH
p('5.8P hujan CO2',CO2,'pH',pH,'HCO3',C[0]*CO2/h,'CO3',C[0]*C[1]*CO2/h**2,'pakai 400ppm? pCO2 4,2e-4')
# 5.9
def nahA(F,K): return solve(lambda h: h+F-(Kw/h+F*nb(h,K)))
def rum(F,K1,K2): return -L(np.sqrt((K1*K2*F+K1*Kw)/(K1+F)))
p('5.9 NaHC2O4 0,10 tepat',nahA(0.10,Ox),'rumus',rum(0.10,*Ox),'rata',(1.25+4.266)/2)
Ph=[k(2.950),k(5.408)]; p('5.9 KHP 0,050 tepat',nahA(0.050,Ph),'rumus',rum(0.050,*Ph),'rata',(2.950+5.408)/2)
S3=[k(1.86),k(7.17)]; p('5.9 NaHSO3 0,10',nahA(0.10,S3),rum(0.10,*S3),'rata',(1.86+7.17)/2)
for F in [1e-3,1e-4]: p('5.9P NaH2PO4',F,'tepat',nahA(F,P),'rumus',rum(F,P[0],P[1]))
# 5.10
for pH in [6.0,8.0,10.0]: p('5.10 karbonat',pH,al(10**-pH,C))
p('5.10 sitrat pH 5',al(1e-5,[k(3.128),k(4.761),k(6.396)]))
hm=10**-((1.25+4.266)/2); p('5.10 oksalat pH rata',(1.25+4.266)/2,al(hm,Ox))
hm=10**-((7.199+12.35)/2); p('5.10 HPO4 maks pH',(7.199+12.35)/2,al(hm,P))
# 5.11
F=0.010; p('5.11 HF 0,010',solve(lambda h: h-(Kw/h+F*HF/(HF+h))),'NaF',solve(lambda h: h+F-(Kw/h+F*HF/(HF+h))))
p('5.11 HOAc pH9 log',L(0.010*1e-9/(1e-9+Ac)))
p('5.11 NH4Cl 0,10',solve(lambda h: h+0.10*h/(h+NH4)-(Kw/h+0.10)),'NH3 0,10',solve(lambda h: h+0.10*h/(h+NH4)-(Kw/h)))
# 5.12
A=[k(2.34),k(9.69)]; p('5.12 alanin pI',(2.34+9.69)/2,'0,050 pH',nahA_z:=solve(lambda h: h-(Kw/h+0.05*(al(h,A)[2]-al(h,A)[0]))))
p('5.12 glisin pH 2',al(1e-2,[k(2.35),k(9.78)]))
p('5.12 his pI',(6.00+9.17)/2,'asp pI',(1.99+3.90)/2)
pk37=8.07-0.028*12; r=10**(7.40-pk37); p('5.12P Tris pKa37',pk37,'rasio',r,'pH di 25',8.07+L(r),'fraksi BH',1/(1+r))
# 5.13
p('5.13 bisection n',np.ceil(np.log2(14/0.001)))
pH=solve(lambda h: h+0.010*h/(h+NH4)-(Kw/h+0.020*Ac/(Ac+h))); p('5.13 HOAc0,02+NH3 0,01',pH,'HH',4.756)
pH=solve(lambda h: h+0.020-(Kw/h+0.015+0.010*nb(h,C))); p('5.13P Na2CO3 0,010+HCl0,015',pH,'HH',6.351,al(10**-pH,C))
pH=solve(lambda h: h+0.020-(Kw/h+0.005+0.010*nb(h,C))); p('   +HCl 0,005 ->',pH,'HH',10.329)
# kuis teks
p('K5.6 NH3 0,20 50 + NH4Cl 0,30 50 -> pH',9.244+L(10/15),' +1 mmol NaOH',9.244+L(11/14))
p('K5.7 beta NH3 0,20 pH9,5',beta(9.5,0.20,NH4))
p('K5.8 H2CO3 0,010 pH', -L((-C[0]+np.sqrt(C[0]**2+4*C[0]*0.010))/2),'CO3',C[1])
p('K5.9 Na2HPO4',rum(0.10,P[1],P[2]))
p('K5.10 a',7.199,'b',(2.148+7.199)/2,'c',8.199)
p('K5.3 CaF2 Kb/F',Kw/HF/(2*(3.9e-11/4)**(1/3)))
p('K5.4 CaC2O4 pH4',np.sqrt(1.7e-9/al(1e-4,Ox)[2]),'pH7',np.sqrt(1.7e-9/al(1e-7,Ox)[2]))
p('K5.5 AgBr 1 M', np.sqrt(5.0e-13*b2))
p('K5.11 NH4Cl',solve(lambda h: h+0.10*h/(h+NH4)-(Kw/h+0.10)))
# ===== Pendalaman (remake Des 2026) =====
b1a,b2a=10**3.31,10**7.22
for pH_ in (9.0,10.5):
    aN=NH4/(NH4+10**-pH_)
    def g_(s): Lf=aN*(1.0-2*s); return s*s/(1+b1a*Lf+b2a*Lf*Lf)-1.8e-10
    s_=brentq(g_,1e-12,0.4); p('ligbasa pH',pH_,'aNH3',aN,'s',s_)
def bpair(pH_,pairs):
    h=10**-pH_; return 2.303*(Kw/h+h+sum(c_*K_*h/(K_+h)**2 for c_,K_ in pairs))
for pH_ in (4.756,7.0,9.24):
    p('universal pH',pH_,bpair(pH_,[(0.050,Ac),(0.050,k(9.24))]))
p('   minimum antara',min((bpair(x/100,[(0.050,Ac),(0.050,k(9.24))]),x/100) for x in range(476,925)))
def var_(pH_,K,Ct):
    a=al(10**-pH_,K); m=nb(10**-pH_,K); return len(K)-m, 2.303*Ct*sum(a[i]*(i-m)**2 for i in range(len(a)))
p('nbar oksalat pH 2,758',var_(2.758,Ox,0.050),'pH 1,25',var_(1.25,Ox,0.050),'pH 4,266',var_(4.266,Ox,0.050))
pHx=solve(lambda h: h+0.010*al(h,P)[0]-(Kw/h+0.010*(al(h,P)[2]+2*al(h,P)[3])))
p('diagram NaH2PO4 0,010 lengkap',pHx,'garis', (2.148+7.199)/2,'log H3PO4 garis',-2-(7.199-4.6735))
