#!/usr/bin/env python3
# Angka isi Bab 6 (analisis kualitatif). Ka1 H2S = 10^-7,02; Ka2 = 1,3e-14 (konvensi, p*K*a2 ~ 13,9); [H2S] jenuh 0,10 M
import numpy as np
p=print; L=np.log10; Kw=1.0e-14
K1=10**-7.02; K2=1.3e-14; KK=K1*K2; H2S=0.10
p('Ka1Ka2',KK,'x [H2S]',KK*H2S)
for pH in [0,0.5,1,2,3,5,7]:
    h=10**-pH; p('pH',pH,'[S2-]',KK*H2S/h**2)
ksp={'Ag2S':6.3e-50,'HgS':1.6e-52,'CuS':6.3e-36,'PbS':8.0e-28,'CdS':8.0e-27,'SnS':1.0e-25,'Bi2S3':1e-97,
     'ZnS(sfalerit)':1.6e-24,'ZnS(segar)':2.5e-22,'CoS':4.0e-21,'NiS':3.2e-19,'FeS':6.3e-18,'MnS(hijau)':2.5e-13,'MnS(merah muda)':2.5e-10}
M=0.010
p('-- pH mulai mengendap (M 0,010, H2S 0,10 M jenuh)')
for k,v in ksp.items():
    if k=='Ag2S': S=v/M**2
    elif k=='Bi2S3': S=(v/M**2)**(1/3)
    else: S=v/M
    h=np.sqrt(KK*H2S/S); p(f'{k:16s} Ksp {v:.1e} [S2-] perlu {S:.2e}  pH mulai {-L(h):.2f}')
p('-- golongan II pada [H+] = 0,30 M')
S=KK*H2S/0.3**2; p('[S2-]',S)
for k in ['CuS','PbS','CdS','SnS','ZnS(sfalerit)','ZnS(segar)','NiS','CoS','FeS']:
    v=ksp[k]; p(f'{k:16s} sisa M {v/S:.2e}  % {v/S/M*100:.2e}  Q/Ksp {M*S/v:.2e}')
for hh in [1.0,0.1]:
    S=KK*H2S/hh**2; p('H+',hh,'S',S,'Cd sisa %',ksp['CdS']/S/M*100,'Pb %',ksp['PbS']/S/M*100,'ZnS segar Q/K',M*S/ksp['ZnS(segar)'],'CoS Q/K',M*S/ksp['CoS'])
p('-- golongan I [Cl-] 0,10')
p('Ag sisa',1.8e-10/0.1,'Hg2 sisa',1.2e-18/0.01,'Pb sisa',1.7e-5/0.01,'% Pb',1.7e-5/0.01/M*100)
p('Pb mulai mengendap pada Cl',np.sqrt(1.7e-5/0.01))
p('-- golongan III pH 9,24')
OH=10**(9.244-14)
for k,v,n in [('Fe(OH)3',2e-39,3),('Al(OH)3',3e-34,3),('Cr(OH)3',6.3e-31,3),('Mg(OH)2',7.1e-12,2),('Mn(OH)2',1.6e-13,2)]:
    p(k,'M maks',v/OH**n)
h=10**-9.244; aS=KK/(h*h+K1*h+KK); p('sulfida total 0,10 pH 9,24: a S2-',aS,'[S2-]',0.1*aS)
S=0.1*aS
for k in ['ZnS(segar)','NiS','CoS','FeS','MnS(hijau)','MnS(merah muda)']: p(k,'sisa',ksp[k]/S)
p('NH3 0,5 M tanpa NH4: pH',14+L(np.sqrt(1.75e-5*0.5)))
p('-- golongan IV')
Ka2c=10**-10.329; a2=Ka2c/(h+Ka2c); p('a CO3 pH 9,24',a2,'[CO3] bila total 0,10',0.1*a2,'Ca sisa',4.5e-9/(0.1*a2),'Ba sisa',5.0e-9/(0.1*a2))
p('-- kromat pH 4,7')
h=10**-4.7; ac=10**-6.51/(10**-6.51+h); cro=0.010*ac; p('a CrO4',ac,'[CrO4]',cro,'Ba sisa',2.1e-10/cro,'% ',2.1e-10/cro/M*100,'Sr Q',M*cro,'vs 2,2e-5','Ca Q vs 7,1e-4')
h=10**-7; ac=10**-6.51/(10**-6.51+h); p('pH 7 CrO4',0.010*ac,'Sr Q',M*0.010*ac)
p('-- anion: AgX dalam NH3')
b2=10**7.22
for F in [1.0,6.0]:
    for n,k in [('AgCl',1.8e-10),('AgBr',5.0e-13),('AgI',8.3e-17)]:
        s=0
        for _ in range(80): Lf=F-2*s; s=np.sqrt(k*(1+10**3.31*Lf+b2*Lf**2))
        Mw={'AgCl':143.32,'AgBr':187.77,'AgI':234.77}[n]; p(F,n,'s',s,'mg/mL',s*Mw)
p('-- semimikro')
for v,V,n in [(0.05,1.0,1),(0.05,1.0,2),(0.05,2.0,1),(0.05,0.5,4)]: p('cuci',v,V,n,'sisa frac',(v/(v+V))**n)
p('RCF r=10 cm 3000 rpm',1.118e-5*10*3000**2,' r 8 cm 2000 rpm',1.118e-5*8*2000**2)
p('tetes 0,05 mL Ag 0,1 M -> mmol',0.05*0.1,'mg Ag',0.05*0.1*107.87)
p('-- batas deteksi')
LOI=0.16; V=0.05; c=LOI/V; p('Grenz konsentrasi ug/mL',c,'pengenceran 1:',1e6/c,'pD',-L(c*1e-6))
p('mol Ni dalam 0,16 ug',0.16e-6/58.693,'M',0.16e-6/58.693/0.05e-3)
p('-- Gutzeit arsen 10 ug/L, sampel 50 mL ->',10*0.050,'ug')

print('-- tambahan')
import math
Kw=1e-14
# Mg(OH)2 dalam NH3 0,5 M tanpa NH4+
pH=11.471004026511157; OH=10**(pH-14); print('OH',OH,'Mg maks',7.1e-12/OH**2)
# Ag2SO4 vs BaSO4 pada sulfat 0,10
print('Ag maks sulfat 0,1',math.sqrt(1.5e-5/0.10),'Ba sisa',1.1e-10/0.10)
# PbCl2 dari Ksp
print('s PbCl2',(1.7e-5/4)**(1/3),'g/L',(1.7e-5/4)**(1/3)*278.1)
# Cd, Sn pada H+ 2 M dan 1 M
for H in (1.0,2.0):
    S=1.2414903618278681e-22/H**2
    print('H',H,'Cd %',8e-27/S/0.01*100,'Sn %',1e-25/S/0.01*100,'Pb %',8e-28/S/0.01*100)
# ZnS pada pH 5 (penyangga asetat) untuk uji Zn
S5=1.2414903618278681e-22/1e-10; print('pH5 S',S5,'Q ZnS 0,01',0.01*S5,'Q/K segar',0.01*S5/2.5e-22)
# Tioasetamida 0,5 mL 1 M -> H2S
n=0.5e-3; V=n*24.465; print('H2S mL',V*1000,'ppm dalam 50 m3',V/1000/50*1e6, 'dalam 1 m3', V/1000/1*1e6)
# Kipp: 1 L H2S per menit selama 10 menit di 50 m3
print('Kipp 10 L di 50 m3 ppm',10e-3/50*1e6)
# NH4+ ditambahkan vs sampel
print('NH4Cl 0,5 mL 6 M mmol',0.5*6,'sampel 1 mL 0,010 M mmol',0.010,'rasio',3/0.010)
# BaSO4 / Ag dalam soal contoh rancang
print('Cu batas (bab5) 5,8 M')
# Fe(SCN) contoh: tidak perlu
# SrSO4 vs CaSO4 pada sulfat 0,5 M (amonium sulfat)
print('Sr sisa',3.2e-7/0.5,'Ca maks',2.4e-5/0.5)
# Pengendapan BaCrO4 % Sr Q pH 7 vs Ksp
print('Sr Q/K pH7',7.55518882071197e-05/2.2e-5)
print('-- kromat dengan dimerisasi')
import math
Ka=10**-6.51; KD=10**1.5
for pH in (4.7,7.0):
    H=10**-pH; c=0.010
    # c = [HCrO4](1+Ka/H) + 2KD[HCrO4]^2
    a=2*KD; b=1+Ka/H
    h=(-b+math.sqrt(b*b+4*a*c))/(2*a); cro4=h*Ka/H
    print(pH,'HCrO4',h,'CrO4',cro4,'Cr2O7',KD*h*h,'Ba sisa',2.1e-10/cro4,'% ',2.1e-10/cro4/0.01*100,'Sr Q',0.01*cro4,'Q/K',0.01*cro4/2.2e-5)
print('rasio CaSO4/SrSO4',2.4e-5/3.2e-7)
# Mg dengan karbonat (naif)
print('Mg naif Ksp/CO3',3.5e-8/0.0075977)
print('-- kompatibilitas Ag 0,01 Ba 0,01')
print('Cl maks',1.8e-10/0.01,'SO4 maks',1.1e-10/0.01,'CO3 maks (BaCO3)',5.0e-9/0.01,'CrO4 maks',2.1e-10/0.01,'I maks',8.3e-17/0.01)
print('Ag2CrO4 CrO4 maks',1.2e-12/0.01**2)
# kuis 6.8 b
Ka2=10**-10.33
for pH in (10.0,9.24): H=10**-pH; print(pH,'CO3',0.10*Ka2/(Ka2+H))

# Pelengkap Contoh 6.7 dan 6.8
from pathlib import Path
from runpy import run_path
model=run_path(str(Path(__file__).resolve().parents[1]/'audit/putaran2/bab06.py'))
print('Mg setelah pengendapan: OH, pH, Mg bebas',model['mg']())
for t in (4.7,7.0):print('Kromat, keadaan B, pH',t,'Cr bebas, Ba sisa, Q/K Sr',model['chrom'](t))
