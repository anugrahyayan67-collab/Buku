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

# ===== Pendalaman (remake) =====
import math
L=math.log10; s=0.05916
print('--- Fe dengan MnO4 0,0100 M, 50 mL Fe 0,0500 M, [H+]=1')
nFe=2.5; CMn=0.0100; Ve=nFe/5/CMn
print('Ve',Ve)
for V in [10,25,49.9,49.95]:
    fe3=5*V*CMn; fe2=nFe-fe3; print(V, 0.68+s*L(fe3/fe2))
Eek=(5*1.507+0.68)/6; print('Eek',Eek)
for V in [50.05,50.1,60,100]:
    ex=(V-Ve)*CMn; mn2=nFe/5; print(V, 1.507-s/5*L(mn2/ex))
print('tengah lompatan 49.9-50.1',(0.68+s*L(2.495/0.005)+1.507-s/5*L(0.5/0.001))/2)
print('--- galat feroin Ce-Fe: warna biru pada 1.06+0.059')
Eox=1.06+s; f=10**((Eox-1.44)/s); print('Eox',Eox,'Ce4+/Ce3+',f,'galat %',f*100)
Ered=1.06-s; g=10**((0.68-Ered)/s); print('Ered',Ered,'Fe2+/Fe3+',g,'galat %',-g*100)
print('--- nitrit dengan permanganat berlebih, titrasi balik oksalat')
# 25,00 mL KMnO4 0,02000 M + 20,00 mL sampel nitrit; sisa MnO4 dititrasi dengan 10,00 mL Na2C2O4 0,05000 M berlebih? simpler: sisa MnO4 + 15,00 mL oksalat 0,05000 M (berlebih), sisa oksalat dititrasi KMnO4 4,10 mL
Mn_tot=25.00*0.02000+4.10*0.02000; ox=15.00*0.05000
Mn_ox=ox*2/5; Mn_no2=Mn_tot-Mn_ox; no2=Mn_no2*5/2
print('Mn tot',Mn_tot,'Mn utk oksalat',Mn_ox,'Mn utk nitrit',Mn_no2,'NO2 mmol',no2,'mg N per L', no2*14.007/20.00*1000, 'mg NaNO2', no2*68.995)
print('--- Ce(IV) tablet besi(II) fumarat: FeC4H2O4 169,90')
# 1 tablet dilarutkan, ditit Ce 0,1000 M 11,85 mL
fe=11.85*0.1000; print('Fe mmol',fe,'Fe mg',fe*55.845,'fumarat mg',fe*169.90)
print('--- iodin: I2+I- = I3-, K=710; I2 larut air 1,33e-3 M')
K=710
for I in [0.05,0.1,0.3]:
    print('KI',I,'fraksi I2 bebas', 1/(1+K*I))
print('--- As(III)/I2 terhadap pH (abaikan disosiasi H3AsO4)')
for pH in [0,1,4,7,8]:
    E=0.560-s*pH; print(pH,E, 'logK I3- oks As(III)', 2*(0.536-E)/s)
print('--- pembakuan iodin dengan As2O3 197,84')
m=0.1250; As=2*m/197.84*1000; print('As mmol',As,'I2 mmol',As, 'V 0,05M?')
V=24.65; print('C I2',As/V)
print('--- BOD')
DO0=8.10; DO5=3.70; P=15/300; print('BOD5',(DO0-DO5)/P)
print('DO jenuh 0,20,25,30 (literatur) 14,62 9,09 8,26 7,56')
print('--- KF: titer dengan air murni 20,0 mg -> 4,05 mL', 20.0/4.05)
print('--- dikromat potensial campuran: E awal tidak terdefinisi')
print('--- Fe(II)+Sn(II) campuran titrasi Ce: Sn tidak; skip')
print('--- COD/BOD rasio', 342/88)
print('--- Mn baja bismutat + FAS berlebih')
fas=25.00*0.1000; sisa=12.30*0.02000*5; mno4=(fas-sisa)/5; print('Fe dipakai',fas-sisa,'Mn mmol',mno4,'mg',mno4*54.938,'%',mno4*54.938/1000*100)
print('neraca nitrit',(5*0.582-2*0.75)/2)
print('fumarat label 200 mg %',201.33/200*100)
print('logK Ce-As n=2',2*(1.44-0.56)/0.05916)
print('Sn/Fe pemisahan 1%: dE n=1 untuk K>=1e4',4*0.05916)

# Tinjauan Contoh 13.19 dan contoh lanjutan. Respon dalam mg ekuivalen.
print('Vit C, alikuot dan tablet',21.35*.025*176.12,21.35*.025*176.12*4)
for askorbat,pengganggu in [(376,0),(352,24)]:
    awal=askorbat+pengganggu
    akhir=awal+40
    print(awal,akhir,100*(akhir-awal)/40,100*(awal/askorbat-1))
