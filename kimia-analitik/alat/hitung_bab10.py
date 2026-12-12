#!/usr/bin/env python3
# Angka Bab 10 Titrasi Pengendapan (contoh dalam teks).
import math
from scipy.optimize import brentq
A=dict(H=1.008,C=12.011,N=14.007,O=15.999,Na=22.990,K=39.098,Cl=35.45,Br=79.904,I=126.904,Ag=107.868,S=32.06,Cr=51.996)
def M(**f): return sum(A[k]*v for k,v in f.items())
Ksp=dict(AgCl=1.8e-10,AgBr=5.0e-13,AgI=8.3e-17,AgSCN=1.1e-12,Ag2CrO4=1.2e-12)
pr=print
# 10.1 kelengkapan di titik ekuivalen, C = 0,0500 M (konsentrasi di ek)
for k in ('AgCl','AgBr','AgI','AgSCN'):
    s=math.sqrt(Ksp[k]); pr('10.1',k,'K',1/Ksp[k],' [Ag]ek',s,' f% pada 0,05',s/0.05*100, ' pAg ek',-math.log10(s))
# pembakuan AgNO3 dengan NaCl
nNaCl=0.1462/M(Na=1,Cl=1)*1000; pr('10.1 NaCl mmol',nNaCl,' c',nNaCl/24.85)
# 10.2 kurva: Va mL X- Ca dengan AgNO3 Cb; V dari pAg dan pAg dari V
def V_from_pAg(pAg,Ca,Va,Cb,K):
    ag=10**-pAg; x=K/ag; d=ag-x
    return Va*(Ca+d)/(Cb-d)
def pAg_at(V,Ca,Va,Cb,K):
    return brentq(lambda p: V_from_pAg(p,Ca,Va,Cb,K)-V,-math.log10(Cb)+1e-6,30)
for V in (5,10,20,24,24.9,25,25.1,26,30):
    p=pAg_at(V,0.05,50,0.1,Ksp['AgCl']); pr('10.2 Cl V',V,' pAg',round(p,2),' pCl',round(-math.log10(Ksp['AgCl'])-p,2))
# pAg pendekatan sebelum ek di 24,9 (stoikiometri)
cl=(2.5-2.49)/74.9; pr('10.2 pendekatan 24,9 pCl',-math.log10(cl),' pAg',-math.log10(1.8e-10/cl))
# V dari pAg
for p in (6,5,4.87,4.5,3):
    pr('10.2 V(pAg)',p,V_from_pAg(p,0.05,50,0.1,Ksp['AgCl']))
# 10.3 lompatan pAg 24,95 -> 25,05 (±0,2 %) untuk C dan Ksp
for C in (0.1,0.01,0.001):
    for k in ('AgCl','AgBr','AgI'):
        Va=50; Ca=C/2; Cb=C  # supaya Ve=25
        a=pAg_at(24.95,Ca,Va,Cb,Ksp[k]); b=pAg_at(25.05,Ca,Va,Cb,Ksp[k])
        pr('10.3 Cb',C,k,' 24,95',round(a,2),' 25,05',round(b,2),' lompatan',round(b-a,2))
# 10.4 campuran I- 0,0500 + Cl- 0,0800 M, 50,00 mL, AgNO3 0,1000 M
Ca_I,Ca_Cl,Va,Cb=0.05,0.08,50,0.1
def V_mix(pAg):
    ag=10**-pAg; i=min(Ksp['AgI']/ag,None or 1e9); c=Ksp['AgCl']/ag
    # [I-] tak boleh melebihi total
    Vg=None
    def g(V):
        Vt=V+Va; I0=Ca_I*Va/Vt; C0=Ca_Cl*Va/Vt
        Ifree=min(Ksp['AgI']/ag,I0); Clfree=min(Ksp['AgCl']/ag,C0)
        return Cb*V/Vt - ag - (I0-Ifree) - (C0-Clfree)
    return brentq(g,0,200)
def pAg_mix(V): return brentq(lambda p: V_mix(p)-V,1.5,15.9)
for V in (5,15,24,24.9,25,25.1,26,40,64,64.9,65,65.1,66,70):
    pr('10.4 V',V,' pAg',round(pAg_mix(V),2))
# saat AgCl mulai mengendap
Vt=75; clc=Ca_Cl*Va/Vt; ag=Ksp['AgCl']/clc; Ileft=Ksp['AgI']/ag; I0=Ca_I*Va/Vt
pr('10.4 AgCl mulai: [Cl]',clc,' [Ag]',ag,' pAg',-math.log10(ag),' [I] sisa',Ileft,' fraksi',Ileft/I0)
# Br/Cl
pr('10.4 Br/Cl rasio Ksp',Ksp['AgCl']/Ksp['AgBr'])
# 10.5 Mohr
agek=math.sqrt(Ksp['AgCl']); pr('10.5 [CrO4] perlu di ek',Ksp['Ag2CrO4']/agek**2)
for cr in (0.0067,0.0025,0.005):
    ag=math.sqrt(Ksp['Ag2CrO4']/cr); cl=Ksp['AgCl']/ag; ex=(ag-cl)*100  # mmol dalam 100 mL
    pr('10.5 CrO4',cr,' [Ag]',ag,' [Cl]',cl,' Ag lebih mmol/100mL',ex,' galat % thd 2,5 mmol',ex/2.5*100)
# pengaruh pH pada kromat (pKa HCrO4- 6,51)
for pH in (5,6,6.5,7,8):
    a=10**-6.51/(10**-pH+10**-6.51); cr=0.0025*a; ag=math.sqrt(Ksp['Ag2CrO4']/cr); cl=Ksp['AgCl']/ag
    pr('10.5 pH',pH,' alfa CrO4',round(a,4),' [Ag]',ag,' galat% (100 mL, 2,5 mmol)',(ag-cl)*100/2.5*100)
# 10.6 Volhard: K konversi
pr('10.6 K AgCl+SCN',Ksp['AgCl']/Ksp['AgSCN'])
# Contoh Volhard: 0,2500 g sampel, AgNO3 0,1000 M 50,00 mL, KSCN 0,0800 M 14,60 mL
nAg=5.0; nS=14.60*0.08; nCl=nAg-nS; pr('10.6 Cl mmol',nCl,' mg',nCl*A['Cl'],' %Cl (0,2500 g)',nCl*A['Cl']/250*100)
# galat bila AgCl tidak disaring: FeSCN2+ teramati 6,4e-6 M, Fe3+ 0,010 M, Kf=10^3,03
Kf=10**3.03; fescn=6.4e-6; scn=fescn/(Kf*0.010); ag=Ksp['AgSCN']/scn; cl=Ksp['AgCl']/ag
pr('10.6 [SCN]',scn,' [Ag]',ag,' [Cl] lepas',cl,' mmol dalam 100 mL',cl*100,' galat % thd',nCl, -(cl*100)/nCl*100)
# 10.7 Fajans infus
nCl2=11.20*0.0500; pr('10.7 infus 5,00 mL: mmol',nCl2,' mg NaCl',nCl2*M(Na=1,Cl=1),' %b/v',nCl2*M(Na=1,Cl=1)/5000*100)
# 10.8 kecap Volhard: 5,000 g diencerkan 250,0 mL; 25,00 mL + 25,00 mL AgNO3 0,1000; KSCN 0,1000 7,40 mL
nCl3=(2.5-0.74)*10; pr('10.8 kecap NaCl g',nCl3*M(Na=1,Cl=1)/1000,' %',nCl3*M(Na=1,Cl=1)/5000*100)
# garam dapur Mohr: 0,2000 g? => 1,000 g dalam 100 mL, alikuot 10,00 mL, AgNO3 0,1000 16,92 mL, blanko 0,08
nCl4=(16.92-0.08)*0.1*10; pr('10.8 garam %NaCl',nCl4*M(Na=1,Cl=1)/1000*100)
# air: 100,0 mL, AgNO3 0,0141 M 6,85 mL blanko 0,20
pr('10.8 air Cl mg/L',(6.85-0.20)*0.0141*A['Cl']/0.1)
# --- tambahan ---
nAg=41.70*0.1; pr('10.6 koin Ag mmol',nAg,' mg',nAg*A['Ag'],' %',nAg*A['Ag']/500*100)
nC=15.38*0.05; pr('10.7 infus mmol',nC,' mg NaCl',nC*M(Na=1,Cl=1),' %',nC*M(Na=1,Cl=1)/5000*100)
pr('10.1 larutan normal Gay-Lussac: NaCl g/L untuk 1 g Ag per 100 mL',1/A['Ag']*M(Na=1,Cl=1)*10)
pr('hook: Ag terlarut di ek 100 mL mmol',math.sqrt(1.8e-10)*0.1,' thd 1 g Ag (mmol)',1000/A['Ag'],' %',math.sqrt(1.8e-10)*0.1/(1000/A['Ag'])*100)
pr('air: 1 mL AgNO3 0,0141 M = mg Cl',0.0141*A['Cl'])
