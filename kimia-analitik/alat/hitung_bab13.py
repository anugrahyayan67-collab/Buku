#!/usr/bin/env python3
"""Angka Bab 13 Titrasi Redoks."""
import math
k=0.05916; L=math.log10
A=dict(H=1.008,C=12.011,N=14.007,O=15.999,Na=22.990,K=39.098,Ca=40.078,Ti=47.867,Cr=51.996,Mn=54.938,Fe=55.845,Cu=63.546,Br=79.904,I=126.904,S=32.06)
print('== 13.1 Ce-Fe: 50,00 mL Fe 0,0500 M, Ce 0,1000 M, H2SO4 1 M')
EFe=0.68; ECe=1.44; nFe=2.5
for V in (1,5,12.5,20,24.9,25,25.1,26,30,50):
    nce=0.1*V
    if nce<nFe: E=EFe+k*L(nce/(nFe-nce))
    elif abs(nce-nFe)<1e-9: E=(EFe+ECe)/2
    else: E=ECe+k*L((nce-nFe)/nFe)
    print(V, round(E,4), round(E-0.241,4))
# exact eq: Fe2+ fraction at eq
lK=(ECe-EFe)/k; print('logK',lK,'frac Fe2 at eq',10**(-lK/2))
print('== 13.2 MnO4-/Fe eq potential, Fe formal 0.68 H2SO4; MnO4 1.507')
for pH in (0,0.5,1):
    Eeq=(5*1.507+EFe)/6-(8*k/6)*pH
    print(pH,round(Eeq,4))
print('== Cr2O7/Fe eq: Cr formal 1.11 (H2SO4 2M?) use 1.33 baku, [H+]=1, Cr3+ at eq')
# 50 mL Fe 0.0500 with Cr2O7 0.008333 M -> Veq 50 mL; total 100 mL; Cr3+ = 2*n(Cr2O7)/100
n=2.5/6; cr3=2*n/100
for E0 in (1.33,):
    Eeq=(6*E0+EFe)/7 - k/7*L(2*cr3)  # standard result: Eeq=(6E1+E2)/7 - (0.05916/7) log(2[Cr3+]/[H+]^14)
    print('Cr3+',cr3,'Eeq',round(Eeq,4))
print('== 13.3 indikator')
print('ferroin range',1.06-k,1.06+k)
for Ef in (0.68,0.44):
    r=10**((0.84-Ef)/k); print('DPAS 0.84, Fe formal',Ef,'Fe2 left frac',1/(1+r))
r=10**((1.06-0.68)/k); print('ferroin Ce-Fe: fraction Fe2 left',1/(1+r))
# ferroin: after eq Ce excess at 1.06? E<eq ->before eq. ok
print('== 13.4 Jones/Walden')
eJ=31.25*0.02000*5; eW=21.40*0.02000*5
Ti=(eJ-eW)*A['Ti']; Fe=eW*A['Fe']
print('mmol e',eJ,eW,'Ti mg',Ti,Ti/500*100,'Fe mg',Fe,Fe/500*100)
print('== 13.5 KMnO4')
Na2C2O4=2*A['Na']+2*A['C']+4*A['O']; print('Na2C2O4',Na2C2O4)
mox=267.8/Na2C2O4; cM=mox*2/5/(39.90-0.03); print('ox mmol',mox,'C KMnO4',cM)
cM=round(cM,5)
CaO=A['Ca']+A['O']
nCa=35.62*cM*5/2; print('Ca mmol',nCa,'CaO %',nCa*CaO/250*100)
H2O2=2*A['H']+2*A['O']
nh=18.45*cM*5/2; print('H2O2 mmol aliq',nh,'g/100mL', nh*10*H2O2/1000/25*100)
print('self-indicator: 1 drop 0.05 mL of 0.02 M in 100 mL ->',0.05*0.02/100,'M')
print('== 13.6 dikromat')
K2Cr=2*A['K']+2*A['Cr']+7*A['O']; print('K2Cr2O7',K2Cr)
c=4.9030/K2Cr; print('C',c)
nFe=30.12*c*6; print('Fe mmol',nFe,'%Fe',nFe*A['Fe']/400*100,'%Fe2O3',nFe/2*(2*A['Fe']+3*A['O'])/400*100)
print('== 13.7 iodometri')
KIO3=A['K']+A['I']+3*A['O']; print('KIO3',KIO3)
nio=120.0/KIO3/4; s=nio*6/33.65; print('IO3 aliq',nio,'S2O3 M',s)
s=round(s,5)
ncu=29.80*0.1000; print('Cu mg',ncu*A['Cu'],'%',ncu*A['Cu']/300*100)
print('== 13.8 bromat, KF')
nb=25.00*0.01667; br2=3*nb; ex=15.30*0.1000/2; ph=(br2-ex)/3; print('Br2',br2,'ex',ex,'phenol mmol',ph,'mg/L',ph*94.11/25*1000)
tart=0.1500*1000*(2*A['H']+A['O'])*2/(2*A['Na']+4*A['C']+4*A['H']+6*A['O']+2*(2*A['H']+A['O']))
print('tartrat air mg',tart,'frac',tart/150)
tit=tart/4.72; print('titer',tit,'sample water',3.15*tit,'%',3.15*tit/1250*100)
print('== 13.9 COD, Winkler, vit C')
print('COD',(24.85-16.30)*0.1000*8000/20.00)
o2=6.45*0.02500/4*32; print('O2 mg',o2,'mg/L',o2/200*1000)
# Winkler volume correction 300 mL bottle with 2 mL reagents: 200*300/298
print('vol koreksi',200*300/298)
C6=6*A['C']+8*A['H']+6*A['O']; print('askorbat',C6)
nv=21.35*0.02500; print('vitC mg aliq',nv*C6,'tablet x4',nv*C6*4)
print('== tambahan')
print('E Cu2+/CuI', 0.153-k*L(1.27e-12))
print('Otak 1.00: 25.1',1.00+k*L(0.010/2.5),'eq',(0.68+1.00)/2)
print('Jones only Fe%',3.125*A['Fe']/500*100)
print('kuis13.1',0.68+k*L(2/0.5),1.44+k*L(0.1/2.5))
print('kuis13.2 Sn-Fe',(2*0.14+0.70)/3)
nFe=5/A['Fe']; c=nFe/6; print('kuis13.6 g K2Cr2O7 500mL',c*0.5*294.181)
print('kuis13.5 H2O2 g/100mL',18.45*0.02005*5/2*10*(2*1.008+2*15.999)/1000/25*100)
print('kuis13.7 Cl2 g/L',13.40*0.1/2*70.90)
print('kuis13.8 tartrat %',2*(2*1.008+15.999)/230.08*100)
print('DO % jenuh',6.45/8.26*100)
print('dikromat pengenceran 10x',k/7)
print('otak warna: mmol',1e-5*100,'mL 0.02M',1e-3/0.02,'mL 0.002M',1e-3/0.002,'galat 40mL',0.05/40*100,'galat 20mL',0.5/20*100)
