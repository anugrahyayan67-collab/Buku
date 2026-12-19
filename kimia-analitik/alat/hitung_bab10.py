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
# ===================== Pendalaman (remake) =====================
import numpy as np
L=math.log10
# n1 aktivitas: Davies, s = sqrt(Ksp)/gamma
def gam(I,z=1): sI=math.sqrt(I); return 10**(-0.51*z*z*(sI/(1+sI)-0.3*I))
for I in (0,0.01,0.05,0.10,0.50):
    g=gam(I) if I else 1.0; s=math.sqrt(Ksp['AgCl'])/g
    pr('n1 I',I,' gamma',round(g,3),' s',s,' naik %',(s/math.sqrt(Ksp['AgCl'])-1)*100)
# n2 kompleks klorida: K1 10^3.31, K2 10^2.00, K3 10^0.04 (Ag+ + Cl -> AgCl(aq) ...)
K1,K2,K3=10**3.31,10**2.00,10**0.04
b1=K1; b2=K1*K2; b3=b2*K3
def sAg(cl): ag=Ksp['AgCl']/cl; return ag*(1+b1*cl+b2*cl**2+b3*cl**3), ag, ag*b1*cl, ag*b2*cl**2, ag*b3*cl**3
for cl in (1e-5,1.34e-5,1e-4,1e-3,3e-3,1e-2,0.1,1.0):
    s=sAg(cl); pr('n2 [Cl]',cl,' s total',s[0],' Ag+',s[1],' AgCl(aq)',s[2],' AgCl2',s[3],' AgCl3',s[4])
from scipy.optimize import minimize_scalar
r=minimize_scalar(lambda x: sAg(10**x)[0],bounds=(-5,0),method='bounded'); pr('n2 minimum [Cl]',10**r.x,' s',sAg(10**r.x)[0], ' analitik sqrt(Ksp/b2)', math.sqrt(1/b2))
pr('n2 AgCl(aq) intrinsik',Ksp['AgCl']*b1)
# pada 1 M Cl, relatif thd air murni
pr('n2 rasio s(1M)/s(air)',sAg(1.0)[0]/math.sqrt(Ksp['AgCl']))
# n3/n4 potensiometri: E = 0.558 + 0.05916 log[Ag] (vs SCE); Cl 50,00 mL, Ve sebenarnya 24,62 (Cb 0,1000)
Cb=0.1; Va=50.0; Ve=24.62; Ca=Cb*Ve/Va
def Ecell(V): p=pAg_at(V,Ca,Va,Cb,Ksp['AgCl']); return 0.558-0.05916*p
data=[]
for V in (24.40,24.50,24.60,24.70,24.80):
    E=round(Ecell(V)*1000,1); data.append((V,E)); pr('n3 V',V,' E mV',E)
# turunan pertama & kedua
d1=[((data[i][0]+data[i+1][0])/2,(data[i+1][1]-data[i][1])/(data[i+1][0]-data[i][0])) for i in range(4)]
pr('n3 d1',[(round(a,3),round(b,1)) for a,b in d1])
d2=[((d1[i][0]+d1[i+1][0])/2,(d1[i+1][1]-d1[i][1])/(d1[i+1][0]-d1[i][0])) for i in range(3)]
pr('n3 d2',[(round(a,3),round(b,0)) for a,b in d2])
# interpolasi linear titik nol d2
for i in range(2):
    (x1,y1),(x2,y2)=d2[i],d2[i+1]
    if y1*y2<0: pr('n3 Ve dari d2',x1+(0-y1)*(x2-x1)/(y2-y1))
# Gran sesudah titik ekuivalen
gd=[]
for V in (26.00,27.00,28.00,29.00):
    E=round(Ecell(V)*1000,1); G=(Va+V)*10**((E/1000-0.558)/0.05916)  # = (Va+V)[Ag]
    gd.append((V,E,G)); pr('n4 V',V,' E',E,' (V0+V)10^(E/S) relatif',G)
x=np.array([g[0] for g in gd]); y=np.array([g[2] for g in gd]); m,c=np.polyfit(x,y,1); pr('n4 Gran Ve',-c/m,' slope',m,' (harus Cb=0,1)')
# Gran dengan E0 salah 10 mV (konstanta tidak perlu tepat)
y2=np.array([(Va+g[0])*10**((g[1]/1000-0.568)/0.05916) for g in gd]); m2,c2=np.polyfit(x,y2,1); pr('n4 E0 salah 10 mV: Ve',-c2/m2,' slope',m2)
# Gran sebelum ek (Cl berlebih): (Va+V)*10^(-E/S) ~ (Va+V)/[Ag] ~ (Va+V)[Cl]/Ksp
gb=[]
for V in (20.00,21.00,22.00,23.00):
    E=round(Ecell(V)*1000,1); G=(Va+V)*10**(-(E/1000-0.558)/0.05916)*Ksp['AgCl']; gb.append((V,E,G))
x=np.array([g[0] for g in gb]); y=np.array([g[2] for g in gb]); m,c=np.polyfit(x,y,1); pr('n4 Gran sebelum Ve',-c/m, gb)
# n5 galat titik akhir sebagai fungsi pAg akhir: 50,00 mL Cl 0,0500 M, Ag 0,1000 M, V tot ~75 mL
for p in (3.5,4.0,4.5,4.87,5.0,5.5,6.0,6.5):
    ag=10**-p; cl=Ksp['AgCl']/ag; Et=(ag-cl)*75/2.5*100; pr('n5 pAg',p,' galat %',round(Et,3))
for tgt in (0.1,-0.1):
    pp=brentq(lambda p: (10**-p-Ksp['AgCl']/10**-p)*75/2.5*100-tgt,2,8); pr('n5 pAg untuk galat',tgt,pp)
# sama untuk 0,005 M (encer)
for tgt in (0.1,-0.1):
    pp=brentq(lambda p: (10**-p-Ksp['AgCl']/10**-p)*75/0.25*100-tgt,2,8); pr('n5 encer (0,25 mmol) pAg galat',tgt,pp)
# n6 campuran Cl/Br tak langsung
AgClM=M(Ag=1,Cl=1); AgBrM=M(Ag=1,Br=1); NaClM=M(Na=1,Cl=1); NaBrM=M(Na=1,Br=1)
pr('n6 massa molar AgCl AgBr',AgClM,AgBrM,' selisih',AgBrM-AgClM)
nT=40.00*0.1000; mP=626.6  # mg endapan
y=(mP-nT*AgClM)/(AgBrM-AgClM); xx=nT-y
pr('n6 Br mmol',y,' Cl mmol',xx,' NaCl mg',xx*NaClM,' NaBr mg',y*NaBrM,' % (400 mg)',xx*NaClM/4,y*NaBrM/4)
# kepekaan
pr('n6 dy per 0,1 mg',0.1/(AgBrM-AgClM),' rel %',0.1/(AgBrM-AgClM)/y*100)
pr('n6 dy per 0,02 mL',0.002*AgClM/(AgBrM-AgClM),' rel %',0.002*AgClM/(AgBrM-AgClM)/y*100)
# n7 Mohr batas pH atas dan amonia
agE=math.sqrt(Ksp['Ag2CrO4']/0.0025); KAgOH=10**-7.71
pr('n7 [Ag] titik akhir',agE,' [OH] batas',KAgOH/agE,' pH',14+L(KAgOH/agE))
for agl in (1e-3,1e-2):
    pr('n7 Ag setempat',agl,' pH batas',14+L(KAgOH/agl))
bN1,bN2=10**3.31,10**7.22
for pH in (7.0,8.0,9.0):
    fr=10**-9.25/(10**-pH+10**-9.25); nh3=0.010*fr; alfa=1/(1+bN1*nh3+bN2*nh3**2)
    agtot=agE/alfa; err=(agtot-Ksp['AgCl']/agE)*100/2.5*100
    pr('n7 pH',pH,' [NH3]',nh3,' alfa_Ag',alfa,' Ag total M',agtot,' galat %',err)
# n8 ketidakpastian titrasi balik
def ub(nCl,VAg=50.0,cAg=0.1,cS=0.08):
    nAg=VAg*cAg; nS=nAg-nCl; VS=nS/cS
    u=math.sqrt((0.05*cAg)**2+(nAg*0.001)**2+(0.02*cS)**2+(nS*0.001)**2)
    return VS,u,u/nCl*100
for nCl in (4.6,3.832,2.5,1.0):
    pr('n8 nCl',nCl,' VS, u mmol, u%',ub(nCl))
# langsung (Mohr): V = nCl/0.1, u: buret 0.02 mL & c 0.1 %
for nCl in (3.832,1.0):
    u=math.sqrt((0.02*0.1)**2+(nCl*0.001)**2); pr('n8 langsung',nCl,u/nCl*100)
# pembakuan KSCN: 25,00 mL AgNO3 0,1000 -> 31,28 mL KSCN
cS=25*0.1/31.28; pr('n8 c KSCN',cS)
# n9 Fajans pKa indikator
for pH in (4,5,6,7,8):
    pr('n9 pH',pH,' fluoresein (6,4)',round(10**-6.4/(10**-6.4+10**-pH),3),' DCF (4,0)',round(10**-4.0/(10**-4.0+10**-pH),3))
# luas permukaan AgCl 2,5 mmol
mA=2.5e-3*AgClM; rho=5.56e6  # g/m3
for d in (0.05e-6,1e-6,10e-6):
    a=6/(rho*d); pr('n9 d',d,' m2/g',a,' total m2',a*mA,' mol zat warna 1 per nm2',a*mA/1e-18/6.022e23)
# n10 Liebig sianida
nAg=4.35*0.0100; nCN=2*nAg; pr('n10 CN mmol',nCN,' mg',nCN*26.017,' mg/L (100 mL)',nCN*26.017/0.1)
pr('n10 1 mL AgNO3 0,0100 = mg CN',0.0100*2*26.017)
# n11 klorinitas
nX=19.70*0.2800; mCl=nX*A['Cl']; ms=10.00*1.025
pr('n11 mmol',nX,' mg Cl',mCl,' g/kg',mCl/ms,' S',1.80655*mCl/ms)
# Gran dengan acuan 400 mV supaya angka mudah dibaca: G = (V0+V)*10^((E-400)/59,16)
gg=[(V,E,(Va+V)*10**((E-400)/59.16)) for V,E,_ in gd]
x=np.array([g[0] for g in gg]); y=np.array([g[2] for g in gg]); m,c=np.polyfit(x,y,1)
pr('n4b',[(V,E,round(G,2)) for V,E,G in gg],' slope',m,' Ve',-c/m)
