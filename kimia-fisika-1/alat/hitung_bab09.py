"""Angka contoh Bab 9. python3 -B alat/hitung_bab09.py  (CoolProp 8.1.0, CODATA, JANAF)"""
from math import log,exp,sqrt,pi
import numpy as np, CoolProp.CoolProp as CP
from scipy.optimize import brentq
R=8.314;F=96485;T0=298.15
def c(n,*v): print(f'{n:34s}',*[f'{x:.6g}' if isinstance(x,float) else x for x in v])
P=CP.PropsSI
# --- seng-udara
dH,dS=-350.46,43.65-41.63-205.15/2
dG=dH-T0*dS/1e3;E=-dG*1e3/2/F
c('Zn dS,dG,E,TdS',dS,dG,E,T0*dS/1e3); c('E dari dH',-dH*1e3/2/F)
for V in (1.45,1.40,1.30,1.10): w=2*F*V/1e3; q=-(-dH-w); c(f'V={V} w,q,dSling,dStot',w,q,-q*1e3/T0,dS-q*1e3/T0,-dG-w)
c('bakar',350.46e3/T0,dS+350.46e3/T0,-T0*(dS+350.46e3/T0)/1e3); c('dE/dT mV/K',dS/2/F*1e3)
Eair=E+R*T0/(4*F)*log(.2095*1.01325);c('E udara',Eair,'Dieng 0.79bar',E+R*T0/(4*F)*log(.2095*.79),'-10C',E+dS/2/F*(-35),'0,5 persen O2',E+R*T0/(4*F)*log(.005))
c('620 mAh g Zn,J',.62*3600/2/F*65.38,.62*3600*1.3, .62*3600*1.3/1.8)
c('tab: dH dari E',-2*F*(E-T0*dS/2/F)/1e3)
# --- metana V vs p
dHm,dUm=-890.36,-890.36+2*R*T0/1e3; dSm=213.79+2*69.95-186.25-2*205.15; c('CH4 dU,dS,dA,dG',dUm,dSm,dUm-T0*dSm/1e3,dHm-T0*dSm/1e3)
# --- es
for t in (263.15,273.15,283.15): c(f'es {t}',6010-t*6010/273.15)
# CaCO3 Tabel 8.1, 178.5
dSc=38.1+213.79-92.9; c('CaCO3 dS,T',dSc,178.5e3/dSc,'dG298,1000,1200',178.5-T0*dSc/1e3,178.5-1000*dSc/1e3,178.5-1200*dSc/1e3)
# dinding geser: 1 dan 2 mol, 30 L 300K
A=lambda v:-R*300*(log(v)+2*log(30-v)); c('dinding A(15)-A(10),A(5)',A(15)-A(10),A(5)-A(10)); 
c('p di 15',R*300/15e-3/1e5,2*R*300/15e-3/1e5,'p eq',R*300/10e-3/1e5)
# ekspansi hampa / kerja berguna silinder udara 10 bar 1 L ->10 L pada 298, atm 1 bar
w=10e5*1e-3*log(10); c('silinder A,atm,guna',w,1e5*9e-3,w-900)
# H2
dHh,dSh=-285.83,69.95-130.68-205.15/2; dGh=dHh-T0*dSh/1e3; c('H2 dS,dG,E,Etn,eff',dSh,dGh,-dGh/2/F*1e3,-dHh/2/F*1e3,dGh/dHh); w=2*F*.7/1e3;c('0,7V w,q,eff',w,285.83-w,w/285.83); w=2*F*1.8/1e3; c('elektrolisis 1,8 V',w,w-285.83,285.83/w,'1,35V',2*F*1.35/1e3,285.83-2*F*1.35/1e3)
c('uap: H2O(g) dG',-241.83-T0*(188.84-130.68-102.575)/1e3)
# glukosa
c('glukosa dG',-2803-T0*.259,'per kg',2880/.18016); c('foton 680',6.02214e23*6.62607e-34*2.99792e8/680e-9/1e3)
c('Favre J',24327*4.184,25394*4.184,1067/25394,46781/41824)
# --- air langkah
v=P('V','T',T0,'P',1e5,'Water') if 0 else 1/P('DMOLAR','T',T0,'P',1e5,'Water');s=P('SMOLAR','T',T0,'P',1e5,'Water');
g=lambda T,p:P('GMOLAR','T',T,'P',p,'Water'); S=lambda T,p:P('SMOLAR','T',T,'P',p,'Water');Vm=lambda T,p:1/P('DMOLAR','T',T,'P',p,'Water')
off=69.95-s; G=lambda T,p:g(T,p)-off*(T-T0)-g(T0,1e5)
c('air V,S',v*1e6,s,off); c('air +1K,+10bar,both',G(T0+1,1e5),G(T0,11e5),G(T0+1,11e5)); c('+10K,+100 bar',G(T0+10,1e5),G(T0,101e5),G(T0+10,101e5),G(T0+10,1e5)+G(T0,101e5))
c('kemiringan S pada p berbeda',S(T0,1e5)-S(T0,101e5),'V pada T beda',(Vm(T0+10,1e5)-Vm(T0,1e5))*1e6,(Vm(T0+10,101e5)-Vm(T0,101e5))*1e6); a=P('ISOBARIC_EXPANSION_COEFFICIENT','T',T0,'P',1e5,'Water');c('-aVdp 100bar',-a*v*1e7)
c('tabel G air',*[G(T,1e5) for T in (288.15,293.15,298.15,303.15,308.15)]); 
c('pompa 1->100bar J/mol, kJ/kg',v*99e5,v*99e5/18.015); c('ekspansi dU',R*300/25e-3*.25e-3,300*R*log(1.01))
# uap
for (T,p1,p2) in ((473.15,1e5,2e5),(573.15,10e5,12e5)):
    pm=(p1*p2)**.5; dSdp=(S(T,p2)-S(T,p1))/(p2-p1); dVdT=(Vm(T+5,pm)-Vm(T-5,pm))/10; c(f'uap {T}',dSdp,-dVdT)
for T,pa,pb in ((573.15,9e5,11e5),): c('tabel uap S9,S11,V295,V305',S(T,pa),S(T,pb),Vm(568.15,10e5)*1e6,Vm(578.15,10e5)*1e6,(S(T,pb)-S(T,pa))/(pb-pa)*1e6,-(Vm(578.15,10e5)-Vm(568.15,10e5))/10*1e6)
# vdW N2
c('N2 pi 1L bar, dU 1->10L',1.370,1.370*.9*100); u=lambda V:P('UMOLAR','T',300,'DMOLAR',1/V,'Nitrogen'); c('N2 nyata dU',u(1e-2)-u(1e-3)); cv=P('CVMOLAR','T',300,'DMOLAR',500,'Nitrogen'); c('Joule dT',123.3/20.8,(u(1e-2)-u(1e-3))/cv)
c('CO2 vdW .5->5',3.640*(2-.2)*100)
# karet
c('karet 2,0 N .10 m',2.0*.1,2*.1/300)
# air a, k
for T in (277.13,293.15,298.15,323.15):
    a=P('ISOBARIC_EXPANSION_COEFFICIENT','T',T,'P',1e5,'Water');kt=P('ISOTHERMAL_COMPRESSIBILITY','T',T,'P',1e5,'Water');cp=P('CPMOLAR','T',T,'P',1e5,'Water');vv=Vm(T,1e5)
    c(f'air {T}',a,kt,'a/k bar/K',a/kt/1e5,'cp-cv',T*vv*a*a/kt,'dT/dp_S K/100bar',T*vv*a/cp*1e7,'JT K/100bar',vv*(a*T-1)/cp*1e7,'H',vv*(1-a*T)*1e7)
Tl=brentq(lambda T:P('P','T',T,'DMASS',P('DMASS','T',293.15,'P',1e5,'Water'),'Water')-50e5,293.2,310); c('botol 20C penuh sampai 50 bar di',Tl-273.15); c('botol 20->30',P('P','T',303.15,'DMASS',P('DMASS','T',293.15,'P',1e5,'Water'),'Water')/1e5)
c('Cu cp-cv',T0*7.11e-6*(4.95e-5)**2/7.3e-12, 'p V tetap bar/K',4.95e-5/7.3e-12/1e5)
rho=997.05;ks=4.5246e-10*74.54/75.33;c('bunyi air',ks,1/sqrt(rho*ks),1/sqrt(rho*4.5246e-10)); c('bunyi udara',1/sqrt(1.184*(1/101325)/1.4),1/sqrt(1.184/101325))
# JT
for gas in ('Nitrogen','Helium','Hydrogen','CarbonDioxide','Argon'):
    b=lambda T:P('Bvirial','T',T,'DMOLAR',1e-3,gas); 
    try: Ti=brentq(lambda T:T*(b(T+.5)-b(T-.5))-b(T),*( (300,1200) if gas in('Nitrogen','Argon') else (20,100) if gas=='Helium' else (100,400) if gas=='Hydrogen' else (600,1900)))
    except Exception as e: Ti=0.
    c(gas,'muJT K/bar',P('d(T)/d(P)|H','T',T0,'P',1e5,gas)*1e5,'aT-1',P('ISOBARIC_EXPANSION_COEFFICIENT','T',T0,'P',1e5,gas)*T0-1,'Cp',P('CPMOLAR','T',T0,'P',1e5,gas),'V',1e3/P('DMOLAR','T',T0,'P',1e5,gas),'Tinv',Ti)
h=P('HMOLAR','T',T0,'P',200e5,'Nitrogen'); c('N2 200->1',P('T','HMOLAR',h,'P',1e5,'Nitrogen')); h=P('HMOLAR','T',T0,'P',200e5,'Helium'); c('He 200->1',P('T','HMOLAR',h,'P',1e5,'Helium'))
a=P('ISOBARIC_EXPANSION_COEFFICIENT','T',T0,'P',1e5,'Nitrogen');vv=1/P('DMOLAR','T',T0,'P',1e5,'Nitrogen');c('N2 a,V,mu',a,vv*1e3,vv*(a*T0-1)/29.17*1e5)
# amonia
dHa,dSa=2*-45.94,2*192.77-191.61-3*130.68;dGa=dHa-T0*dSa/1e3;c('NH3 dH,dS,dG,T0',dHa,dSa,dGa,dHa/dSa*1e3)
gh=lambda G1,H,T1,T2:T2*(G1/T1+H*(1/T2-1/T1))
for T,j in ((400,-5.941),(500,4.800),(600,15.879),(700,27.190)): c(f'NH3 {T} GH, JANAF',gh(dGa,dHa,T0,T),2*j)
dCp=2*35.65-29.12-3*28.84; 
def gk(T): return dHa*1e3+dCp*(T-T0)-T*(dSa+dCp*log(T/T0))
c('dCp, GK500,700',dCp,gk(500)/1e3,gk(700)/1e3)
g5,g7=2*4.800,2*27.190; c('dH dari JANAF 500-700',(g7/700-g5/500)/(1/700-1/500),2*-51.374)
for T,g_ in ((400,-11.882),(500,9.6),(600,31.758),(700,54.38)): c('G/T, 1/T',T,g_/T*1e3,1e3/T)
# sel: E 3 suhu
for t in (278.15,298.15,318.15): c(f'E Zn {t}',-(dH-t*dS/1e3)/2/F*1e3)
# tekanan
c('air 1->1000 bar',18.07e-6*999e5,'gas',R*T0*log(1000)); c('gas 10',R*T0*log(10),'air 100',18.07e-6*99e5)
Vg,Vd=12.011/2.267,12.011/3.513; dGd=1.895-T0*(2.38-5.74)/1e3; c('intan',Vg,Vd,Vd-Vg,dGd,dGd*1e3/((Vg-Vd)*1e-6)/1e8,'kbar') 
c('uap air',exp(-(-228.58+237.14)*1e3/R/T0)); gv=44.00-T0*(188.84-69.95)/1e3;c('dGvap',gv,exp(-gv*1e3/R/T0))
B=-149.7e-6;c('CO2 virial',R*273.15*log(10),B*9e5,R*273.15*log(10)+B*9e5,exp(B*9e5/R/273.15))
# reaksi
print('Tabel dGf'); 
H=dict(H2Ol=(-285.83,69.95-130.68-102.575),H2Og=(-241.826,188.835-130.68-102.576),CO2=(-393.51,213.785-5.74-205.152),CO=(-110.53,197.66-5.74-102.576),NH3=(-45.94,dSa/2),ZnO=(dH,dS),CH4=(-74.873,186.251-5.74-261.36))
for k_,(h_,s_) in H.items(): c(k_,h_-T0*s_/1e3)
gf=dict(NH3=-16.4,NO=86.6,H2Og=-228.6,O3=163.2)
c('oksidasi NH3',4*86.6+6*-228.6-4*-16.4,'ke N2',6*-228.6-4*-16.4,'O3',-2*163.2)
hm,sm=-74.873,-80.849;c('CH4 1000,T0',hm-1000*sm/1e3,hm/sm*1e3,'JANAF 19.49; T0 JANAF ~815')
# CaCO3 udara
gc=178.5-T0*dSc/1e3; c('CaCO3 udara 420ppm',gc+R*T0*log(420e-6*1.01325)/1e3,'p eq',exp(-gc*1e3/R/T0)); fT=lambda T,p:178.5e3-T*dSc+R*T*log(p); c('T udara',brentq(lambda T:fT(T,420e-6),400,1200),fT(1000,1)/1e3)
# N2O4
gN=2*51.31-97.89;K=exp(-gN*1e3/R/T0);xi=sqrt(K/(4+K));c('N2O4 dG,K,xi',gN,K,xi)
def Gx(x): n=1+x; a_=(1-x)/n;b_=2*x/n; return gN*1e3*x+R*T0*((1-x)*log(a_)+2*x*log(b_)) if 0<x<1 else (0 if x==0 else gN*1e3)
c('G(xi)',*[Gx(x) for x in (0,.1,xi,.3,.5,.8,1)]); c('kemiringan .1,.5',gN+R*T0/1e3*log(4*.01/(1-.01)),gN+R*T0/1e3*log(4*.25/.75))
# Ellingham
c('ell C',2*-110.53,2*197.66-2*5.74-205.15); c('ell Zn',2*dH,2*dS); c('potong ZnO/C',(2*-110.53-2*dH)/((2*197.66-2*5.74-205.15)-2*dS)*1e3)
hfe,sfe=-272.0*2,2*(57.6-27.28)-205.15;c('ell FeO',hfe,sfe,(2*-110.53-hfe)/((178.69)-sfe)*1e3); hal,sal=-1675.7*2/3,(50.92*2/3-28.30*4/3-205.15);c('ell Al',hal,sal,(2*-110.53-hal)/(178.69-sal)*1e3)
# dissosiasi air
c('H2O(g) T0',241.826e3/(130.68+102.576-188.835),'2500K',241.826-2.5*(44.421))
print('--- tambahan')
c('NH4NO3',25.7-T0*.1087, 25.7/.1087)
c('fase 0C S es,uap',Sl:=69.95-75.3*log(T0/273.15),Sl-6010/273.15,188.84-33.6*log(T0/273.15))
c('didih 100C',L:=P('HMOLAR','T',373.15,'Q',1,'Water')-P('HMOLAR','T',373.15,'Q',0,'Water'),dv:=1/P('DMOLAR','T',373.15,'Q',1,'Water')-1/P('DMOLAR','T',373.15,'Q',0,'Water'),L/373.15,L/373.15/dv/1e3,(P('P','T',374.15,'Q',0,'Water')-P('P','T',372.15,'Q',0,'Water'))/2e3)
aa,bb=1.370e-1,3.87e-5;c('JT vdW N2',2*aa/R/T0*1e6,(2*aa/R/T0-bb)/29.17*1e5,2*aa/R/bb)
c('dGvap 373 GH',gh(gv,44.0,T0,373.15))
c('CH4 GH 1000',gh(-50.77,-74.87,T0,1000)); c('amonia ln K?',0)
c('glukosa foton',2880/(48*175.92)); c('ATP',14.2-30.5)
c('metana G kerja',817.95/890.36,(890.36-817.95)*1e3/T0)
c('Cp dari kedua', -(G(303.15,1e5)+G(293.15,1e5)-2*G(298.15,1e5))/25*T0)
c('gas B: CO2 0C 10 bar V',R*273.15/10e5*1e6,B*1e6)
c('uji A gas 2 mol 300K 10->20L',-2*R*300*log(2),2*R*log(2))
c('sel suhu dE',(1.6503-1.6712)/40,2*F*(1.6503-1.6712)/40)
c('Zn p O2 0,01 bar',E+R*T0/(4*F)*log(.01)); c('dG Zn udara',dG-R*T0/2*log(.2095*1.01325)/1e3)
c('NH3 pada 298 reaksi Q: 200bar?',0)
c('Trouton-like S uap 25',188.84-69.95,44000/T0)
c('kerja ekspansi terhadap 1 bar es',(18.02-19.65)*1e-6*1e5)
c('es->air p 1000 bar dG', (18.02-19.65)*1e-6*1e8)
c('Poynting',exp(18.07e-6*99e5/R/T0))
c('air bertekanan S&H tot 100bar dH', v*(1-a*T0) if 0 else 166.8,  T0*-.04649, 180.7)
c('pemanasan air tertutup dU?',0)
c('Cu',63.546/8.96)
