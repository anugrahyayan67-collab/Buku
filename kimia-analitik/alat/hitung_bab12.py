#!/usr/bin/env python3
"""Angka Bab 12 Sel Elektrokimia dan Potensial Elektrode."""
import math
F=96485.332; R=8.314462; T=298.15
k=R*T*math.log(10)/F
print('RT ln10/F 25C',k)
for t in (0,20,25,37,50): print('slope',t,R*(t+273.15)*math.log(10)/F*1000)
L=math.log10
print('== 12.2 Daniell')
E=0.3419-(-0.762); print('E',E,'dG kJ',-2*F*E/1000)
# Daniell konsentrasi: Zn2+ 0.10, Cu2+ 0.0010
print('E Daniell Zn 0.1 Cu 0.001', E-k/2*L(0.10/0.0010))
# elektrolisis air minimal
print('== 12.3 Cu+/Cu dari kombinasi', (2*0.3419-0.153)/1)
print('== 12.4 Nernst Fe', [ (r,0.771-k*L(r)) for r in (100,10,1,0.1,0.01)])
# MnO4- 0.010 Mn2+ 0.0010 at pH 0,1,2,3
for pH in (0,1,2,3,5):
    Q=0.0010/(0.010*(10**-pH)**8); print('MnO4 pH',pH,1.507-k/5*L(Q))
# sel: Ag|AgCl|Cl- 0.10 || Cu2+ 0.020|Cu  -- Pt? use Cu vs Ag/AgCl
Ec=0.3419-k/2*L(1/0.020); Ea=0.2223-k*L(0.10); print('sel Cu vs AgCl',Ec,Ea,Ec-Ea)
print('== 12.5 AgCl dari Ag+ dan Ksp',0.7996+k*L(1.8e-10), 'AgBr',0.7996+k*L(5.0e-13),'AgI',0.7996+k*L(8.3e-17))
# Fe3+/Fe2+ formal dalam fosfat: implied ratio alpha
print('ratio aFe3/aFe2 untuk 0.44', 10**((0.44-0.771)/k))
# aktivitas: Fe3+ 0.001 Fe2+ 0.001 in mu 0.1 with Davies? use Debye-Huckel extended from Bab 4 alpha sizes Fe3+ 900 pm Fe2+ 600 pm
def g(z,a,mu): return 10**(-0.51*z*z*math.sqrt(mu)/(1+a*math.sqrt(mu)/305))
mu=0.1; g3=g(3,900,mu); g2=g(2,600,mu); print('gamma Fe3 Fe2',g3,g2,'E formal from activity',0.771+k*L(g3/g2))
print('== 12.6 K')
for name,n,dE in (('Ce-Fe H2SO4',1,1.44-0.68),('MnO4-Fe',5,1.507-0.771),('Cu+2Ag',2,0.7996-0.3419),('Cr2O7-Fe',6,1.33-0.771),('Sn2+ + 2Fe3+',2,0.771-0.151)):
    print(name,'logK',n*dE/k)
# kelengkapan Ce Fe ekuivalen
lK=1*(1.44-0.68)/k; K=10**lK; x=1/math.sqrt(K); print('frac Fe2 tersisa di ekuivalen', x)
# Ksp from E: AgCl E 0.2223
print('Ksp dari E AgCl', 10**((0.2223-0.7996)/k))
print('== 12.7 pembanding')
for Eshe in (0.771,0.2223,-0.126):
    print(Eshe,'vs SCE',Eshe-0.241,'vs AgCl sat',Eshe-0.197)
# kawat perak dalam titrasi Cl- (Bab 10): pAg -> E vs SCE
for pAg in (8.31,7.60,5.87,4.87,3.87,2.20): print('pAg',pAg,'E vs SCE',0.7996-k*pAg-0.241)
# elektrode jenis kedua AgCl/Ag: Cl- 0.0010 vs SCE
print('AgCl/Ag Cl 0.001 vs SCE',0.2223-k*L(0.001)-0.241)
print('== 12.8 kalibrasi pH')
E1,E2=0.1764,0.0094; pH1,pH2=4.005,6.865
s=(E1-E2)/(pH2-pH1); print('slope mV/pH',s*1000,'efisiensi',s/k*100)
Es=-0.1123; pHs=pH2+(E2-Es)/s; print('pH sampel',pHs)
# galat potensial sambungan 1 mV
print('1 mV -> pH',0.001/k)
# suhu 37
print('slope 37',R*310.15*math.log(10)/F*1000)
print('== 12.9 ISE fluorida')
import numpy as np
cF=np.array([1e-5,1e-4,1e-3,1e-2]); Em=np.array([0.2391,0.1806,0.1215,0.0626])
p=np.polyfit(np.log10(cF),Em,1); print('fit slope mV',p[0]*1000,'intercept',p[1])
Ex=0.1950; print('logF',(Ex-p[1])/p[0],'F M',10**((Ex-p[1])/p[0]),'mg/L',10**((Ex-p[1])/p[0])*18.998*1000)
# standar adisi: 50.00 mL sampel E1, tambah 0.50 mL Ca 0.0100 M -> E2 ; Ca ISE slope 29.58 mV
S=k/2; dE=0.0128  # naik untuk kation
Cs=0.100; Vs=0.50; Vx=50.00
Cx=Cs*Vs/(Vx+Vs)/(10**(dE/S)-Vx/(Vx+Vs)); print('Ca std adisi M',Cx,'mg/L',Cx*40.078*1000)
# selektivitas K+ ISE terhadap Na+ kNa 2e-4 (valinomisin): K 1e-4, Na 0.14 -> galat
kNaK=2e-4; aK=4.0e-3; aNa=0.14; print('apparent K',aK+kNaK*aNa,'galat %',kNaK*aNa/aK*100)
# galat alkali elektrode kaca: pH 12,5 Na 1 M k=1e-11? -> 
kH=10**-12; aH=10**-12.5; print('pH tampak',-L(aH+kH*1.0))
print('== 12.10 elektrogravimetri')
# Cu 0.10 M -> 1e-6 M ; Pb2+ 0.010
print('E katode Cu mulai',0.3419+k/2*L(0.10),'Cu tuntas',0.3419+k/2*L(1e-6),'Pb mulai',-0.126+k/2*L(0.010))
# kuningan: 0.5000 g, Cu deposit 0.3214 g
print('Cu %',0.3214/0.5000*100)
# Pb sebagai PbO2 di anode 0.0582 g
print('Pb %',0.0582/(207.2+32)*207.2/0.5*100)
# IR drop
print('IR',0.5*1.2)
print('== 12.11 kulometri')
print('C per mg H2O KF',2*F/18.015/1000)
# As(III) dengan I2 dibangkitkan, 10.00 mA 245.6 s
Q=0.01000*245.6; n=Q/F/2; print('Q',Q,'mol As',n,'mg As2O3',n/2*197.84*1000)
# KF: 12.43 C -> mg H2O ; sampel 0.5012 g
print('mg H2O',12.43/(2*F/18.015/1000),'ppm', 12.43/(2*F/18.015/1000)/501.2*1e6)
# Faraday: Ag deposited 1 A 1 h
print('Ag 1 A 1 jam g',3600/F*107.868)

print('cek std adisi E2-E1 dari Cx', S*L((Cx*Vx+Cs*Vs)/(Vx+Vs)/Cx))
# ===================== Pendalaman (remake) =====================
import math
L=math.log10; F=96485.33; R=8.31446
print('== pendalaman')
# n1 Daniell: S° (J/mol K) Zn 41.6, Cu2+ -99.6, Zn2+ -112.1, Cu 33.15
dS=(-112.1+33.15)-(41.6-99.6); dEdT=dS/(2*F); E25=1.100
dG=-2*F*E25; dH=dG+298.15*dS
print('n1 dS',dS,' dE/dT V/K',dEdT,' dG kJ',dG/1000,' dH kJ',dH/1000,' -TdS kJ',-298.15*dS/1000)
E15=E25+dEdT*(-10); E35=E25+dEdT*10; print('n1 E15',E15,' E35',E35)
# dari data E15, E35 dibulatkan 4 desimal
e15,e35=round(E15,4),round(E35,4); dS2=2*F*(e35-e15)/20; dH2=-2*F*E25+298.15*dS2
print('n1 dari data: dS',dS2,' dH kJ',dH2/1000,' qrev kJ',298.15*dS2/1000)
# n2 jendela air
for pH in (0,7,14):
    print('n2 pH',pH,' O2/H2O',1.229-0.05916*pH,' H+/H2',-0.05916*pH)
# Co3+/Co2+ 1.92, Ce4+ 1.70 (HClO4) 1.44 (H2SO4), MnO4- 1.507, Cr2O7 1.36 ; K reaksi 4Ce4+ + 2H2O -> O2 + 4H+ + 4Ce3+ at pH 0: logK = 4*(1.44-1.229)/0.05916
for nm,E0 in (('Ce H2SO4',1.44),('Ce HClO4',1.70),('MnO4',1.507),('Co',1.92)):
    print('n2',nm,' logK oksidasi air pH0',4*(E0-1.229)/0.05916)
# Na/Zn reduce water? Zn2+/Zn -0.762 ; pH 7 H+/H2 -0.414
print('n2 logK Zn + 2H+ pH7 per mol',2*(-0.414+0.762)/0.05916)
# n3 E°' Fe3+/Fe2+ dengan Davies pada mu 0,1 dan 0,5
def lg(z,I): s=math.sqrt(I); return -0.51*z*z*(s/(1+s)-0.3*I)
for I in (0.01,0.1,0.5):
    d=0.05916*(lg(3,I)-lg(2,I)); print('n3 mu',I,' log g3',lg(3,I),' log g2',lg(2,I),' geser mV',d*1000,' E0p',0.771+d)
# n4 potensial sambungan cair Lewis-Sargent: Lambda° HCl 426.2, KCl 149.9, NaCl 126.5 S cm2/mol
for nm,lam in (('KCl',149.9),('NaCl',126.5)):
    print('n4 HCl 0,1 |',nm,' 0,1 Ej mV',0.05916*L(426.2/lam)*1000)
for Ej in (3.1,27):
    print('n4 Ej',Ej,' pH galat',Ej/59.16,' aktivitas galat %',(10**(Ej/59.16)-1)*100)
# n5 suhu pH: kalibrasi 25 C, pH isopotensial 7,00
S25=R*298.15*math.log(10)/F*1000; S37=R*310.15*math.log(10)/F*1000; S0=R*273.15*math.log(10)/F*1000
print('n5 S0 S25 S37',S0,S25,S37)
for pht in (4.0,7.0,9.5):
    read=7+(pht-7)*S37/S25; print('n5 pH benar',pht,' terbaca tanpa kompensasi',read,' galat',read-pht)
# n6 ESI batas deteksi: E = 250,0 - 59,0 log(a + 2e-6)  (F-)
E0,Sl,a0=-80.0,-59.0,2.0e-6
data=[]
for a in (1e-7,1e-6,1e-5,1e-4,1e-3,1e-2):
    E=round(E0+Sl*L(a+a0),1); data.append((a,E)); print('n6 a',a,' E',E)
# garis Nernst dari 3 titik tertinggi, garis datar dari 1e-7
import numpy as np
x=np.array([L(a) for a,_ in data[3:]]); y=np.array([E for _,E in data[3:]]); m,c=np.polyfit(x,y,1)
Ef=data[0][1]; xLOD=(Ef-c)/m; print('n6 slope',m,' c',c,' LOD',10**xLOD)
# sampel 3e-6 : E -> naive conc from Nernst line vs true
for at in (3e-6,1e-5):
    E=E0+Sl*L(at+a0); naive=10**((E-c)/m); print('n6 sampel benar',at,' E',round(E,1),' dibaca dari garis',naive,' galat %',(naive/at-1)*100)
# n7 elektrode CO2: pKa' 6,1 (darah 37 C), alpha 0,0307 mM/mmHg, HCO3- dalam 10 mM
for p in (20,40,80):
    co2=0.0307*p; pH=6.1+L(10/co2); print('n7 pCO2',p,' CO2 mM',co2,' pH dalam',pH)
print('n7 dE untuk 40->80',61.54*L(2))
# n8 kulometri potensial terkendali: I(60)=120,0 mA, I(300)=48,0 mA
k=math.log(120/48)/240; I0=120*math.exp(60*k); Q=I0/1000/k
print('n8 k',k,' I0 mA',I0,' Q C',Q,' mol Cu',Q/(2*F),' mg Cu',Q/(2*F)*63.546*1000, ' t99,9',math.log(1000)/k)
# delta dari k = D A /(V delta)
D=7.0e-6; A=150; V=200
print('n8 delta cm',D*A/(V*k))
# n0 dikromat-etanol: 25,00 mL K2Cr2O7 0,01667 M; sisa dengan Fe2+ 0,1000 M 16,85 mL; alikuot 10,00 mL dari 500,0 mL yang berisi 5,00 mL anggur
cr=25.00*0.01667; fe=16.85*0.1000; cr_sisa=fe/6; cr_pakai=cr-cr_sisa; et=cr_pakai*3/2
mg=et*46.07; mg_tot=mg*50; mL_et=mg_tot/0.789/1000
print('n0 Cr total',cr,' sisa',cr_sisa,' pakai',cr_pakai,' etanol mmol',et,' mg',mg,' total mg',mg_tot,' mL etanol',mL_et,' %v/v',mL_et/5*100)
