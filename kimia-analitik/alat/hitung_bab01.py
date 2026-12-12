#!/usr/bin/env python3
# Angka Bab 1 Kimia Analitik 1. Jalankan: python3 alat/hitung_bab01.py
import math
M = dict(H=1.008, C=12.011, N=14.007, O=15.999, Na=22.990, Mg=24.305, Cl=35.45, K=39.098, Ca=40.078, S=32.06,
         Fe=55.845, Mn=54.938, Ba=137.33, Ag=107.87, Cr=51.996, Pb=207.2, Cu=63.546, P=30.974)
def mm(d): return sum(M[k]*v for k,v in d.items())
KHP = mm(dict(C=8,H=5,O=4,K=1)); NaCl = mm(dict(Na=1,Cl=1)); Na2CO3 = mm(dict(Na=2,C=1,O=3)); HCl = mm(dict(H=1,Cl=1))
H2SO4 = mm(dict(H=2,S=1,O=4)); NH3 = mm(dict(N=1,H=3)); HNO3 = mm(dict(H=1,N=1,O=3)); AcOH = mm(dict(C=2,H=4,O=2))
BaSO4 = mm(dict(Ba=1,S=1,O=4)); SO4 = mm(dict(S=1,O=4)); KMnO4 = mm(dict(K=1,Mn=1,O=4)); K2Cr2O7 = mm(dict(K=2,Cr=2,O=7))
FeNH4 = mm(dict(Fe=1,N=2,H=20,S=2,O=14))  # Fe(NH4)2(SO4)2.6H2O
print('M KHP',KHP,'NaCl',NaCl,'Na2CO3',Na2CO3,'HCl',HCl,'H2SO4',H2SO4,'BaSO4',BaSO4,'KMnO4',KMnO4,'K2Cr2O7',K2Cr2O7,'Mohr',FeNH4)
print('\n# 1.7 mol')
print('NaCl 2.500 g -> mmol', 2.500/NaCl*1e3, ' ion Na', 2.500/NaCl*6.02214e23)
print('Fe 0.250 mg -> umol', 0.250e-3/M['Fe']*1e6)
print('\n# 1.8 konsentrasi')
print('NaCl 2.922 g / 500 mL ->', 2.922/NaCl/0.5)
Ka=1.75e-5; c=0.100; x=(-Ka+math.sqrt(Ka*Ka+4*Ka*c))/2
print('AcOH 0.100 F: [A-]',x,'[HA]',c-x,'persen terdisosiasi',x/c*100)
for nama,w,d,Mx in [('HCl',0.37,1.19,HCl),('H2SO4',0.96,1.84,H2SO4),('NH3',0.28,0.90,NH3),('HNO3',0.70,1.42,HNO3),('AcOH',0.997,1.05,AcOH)]:
    print(nama, 'M =', w*d*1000/Mx)
print('Fe 0.45 mg/250 mL -> ppm', 0.45/0.250)
print('Pb 12 ug in 0.500 g lipstik -> ppm', 12/0.500)
# pNa, pCl: 0.0200 M NaCl + 0.0050 M CaCl2
cNa=0.0200; cCl=0.0200+2*0.0050; cCa=0.0050
print('pNa',-math.log10(cNa),'pCl',-math.log10(cCl),'pCa',-math.log10(cCa))
# molalitas: 5.00 g NaCl in 250.0 g water
print('molal', 5.00/NaCl/0.2500)
# fraksi mol etanol 40 % b/b
ME=mm(dict(C=2,H=6,O=1)); MW=mm(dict(H=2,O=1)); nE=40/ME; nW=60/MW; print('x etanol', nE/(nE+nW), 'M EtOH', ME, 'M H2O', MW)
print('\n# 1.9 larutan')
print('Na2CO3 500 mL 0.1000 M ->', 0.1000*0.500*Na2CO3, 'g')
VHCl = 0.100*1.000/(0.37*1.19*1000/HCl); print('HCl 37 % for 1 L 0.100 M -> mL', VHCl*1000)
print('stok 1000 ppm Fe -> 10.0 ppm in 100 mL: mL', 10.0*100/1000)
print('Mohr salt for 1000 ppm Fe in 1 L:', 1.000*FeNH4/M['Fe'], 'g')
# pengenceran berseri: 1000 ppm -> 10 mL to 100 mL -> 100 ppm; 5 mL to 50 -> 10 ppm ; error tol? 
print('\n# 1.10 stoikiometri')
mK=0.5105; V=24.85e-3; cNaOH=mK/KHP/V; print('NaOH from KHP', cNaOH)
# Fe in ore: 0.4500 g sample, KMnO4 0.02000 M, 28.40 mL ; MnO4- + 5Fe2+
nFe=5*0.02000*28.40e-3; print('Fe % ore', nFe*M['Fe']/0.4500*100, 'mmol Fe', nFe*1e3)
# sulfate: 0.6000 g fertilizer gives 0.7354 g BaSO4
mB=0.7354; print('SO4 %', mB*SO4/BaSO4/0.6000*100, 'faktor', SO4/BaSO4, ' S %', mB*M['S']/BaSO4/0.6000*100)
# Ag by Gay-Lussac: NaCl solution such that 100 mL precipitates exactly 1.000 g Ag
print('NaCl g/L for 100 mL->1.000 g Ag', 1.000/M['Ag']*NaCl*10, 'M', 1.000/M['Ag']/0.100)
# perak coin 900: 1.0000 g alloy needs ? mL
print('mL salt for 0.900 g Ag', 90.0)
# dikromat Fe: K2Cr2O7 0.01667 M? use titer
titer = 6*0.01667*M['Fe']; print('titer K2Cr2O7 0.01667 M vs Fe (mg/mL)', titer)
print('\n# 1.11 normalitas')
print('KMnO4 0.02000 M ->', 5*0.02000,'N; g per L', 0.02000*KMnO4)
print('H2SO4 0.0500 M ->', 2*0.0500)
print('Ca 2.50 mmol/L ->', 2*2.50, 'mEq/L; Na 140 mmol/L', 140, 'mEq/L')
print('K2Cr2O7 0.1000 N -> M', 0.1000/6, 'g/L', 0.1000/6*K2Cr2O7)
# jebakan: 25.00 mL H2SO4 0.0500 M dititrasi NaOH 0.1000 M -> V
print('V NaOH', 25.00*0.0500*2/0.1000)
print('\n# 1.12 daya apung')
da=0.0012; dw=8.0
def koreksi(m, d): return m*(1+da*(1/d-1/dw))
for nama,d in [('air',0.997),('etanol',0.789),('NaCl',2.16),('KHP',1.64),('BaSO4',4.50),('baja',8.0),('Hg',13.53),('Au',19.3)]:
    print(nama, d, 'galat relatif %', (koreksi(1,d)-1)*100)
m=9.9814; print('air 9.9814 g -> m benar', koreksi(m,0.99705))
print('\n# 1.13 kalibrasi pipet')
rho25=0.99705; rho20=0.99820
def vol(m,rho): return koreksi(m,rho)/rho
print('mL per g @25', vol(1,rho25), '@20', vol(1,rho20))
V25=vol(9.9814,rho25); print('pipet 10 mL: V@25', V25)
# coefficient expansion glass borosilicate 1.0e-5 /K: V@20 = V25*(1+1e-5*(20-25))
print('V dikoreksi ke 20 C', V25*(1+1.0e-5*(20-25)))
# buret: water delivered between readings
for (vb,m) in [(10.00,9.9600),(20.00,19.9290),(30.00,29.8680),(40.00,39.8110),(50.00,49.7820)]:
    Vt=vol(m,rho25); print('buret',vb,'nyata',round(Vt,3),'koreksi',round(Vt-vb,3))
# ekspansi air: 1.000 L larutan dibuat 20 C dipakai 30 C (air)
rho30=0.99565; print('vol 1 L air 20->30', rho20/rho30*1000, 'molar change %', (rho30/rho20-1)*100)
print('\n# 1.14 basis kering')
# sampel 2.4 % air, analit 18.6 % (basis diterima) -> kering
print('kering', 18.6/(1-0.024))
# kehilangan massa pengeringan: 1.5034 g -> 1.4672
print('kadar air %', (1.5034-1.4672)/1.5034*100)
print('\n# 1.6 ciri kinerja')
sbl=0.0012; m_s=0.155; print('LOD ppm', 3*sbl/m_s, 'LOQ', 10*sbl/m_s)
# kepekaan analitik gamma = m/s_S with s_S=0.0040
print('gamma', m_s/0.0040)
# selektivitas: kNi,Cu? m_Cu=0.155, m_Ni=0.0062 -> k
print('k', 0.0062/0.155, ' sinyal 2 ppm Cu + 10 ppm Ni rel', (0.155*2+0.0062*10), 'galat %', 0.0062*10/(0.155*2)*100)
