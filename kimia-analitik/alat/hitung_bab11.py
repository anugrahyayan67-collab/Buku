#!/usr/bin/env python3
"""Angka Bab 11 Titrasi Kompleksometri."""
import math
from scipy.optimize import brentq
R=8.314; T=298.15
L=math.log10
# EDTA pKa (25 C, mu 0,1): H6Y2+ ... Y4-
pK=[0.0,1.5,2.00,2.69,6.13,10.37]; Ka=[10**-p for p in pK]
def alphas(pH):
    h=10**-pH; t=[1.0]
    # terms for H6Y..Y: h^6, h^5 K1, ..., K1..K6
    terms=[]
    for n in range(7):
        prod=1
        for k in Ka[:n]: prod*=k
        terms.append(h**(6-n)*prod)
    s=sum(terms); return [x/s for x in terms]
def aY(pH): return alphas(pH)[6]
logKf=dict(Mg=8.79,Ca=10.65,Sr=8.72,Ba=7.88,Mn=13.89,Fe2=14.30,Co=16.45,Ni=18.4,Cu=18.78,Zn=16.5,Cd=16.5,Hg=21.5,Pb=18.0,Al=16.4,Fe3=25.1,Ag=7.20)
print('== 11.1 efek kelat Cd')
for n,lb,dH in (('MeNH2 x4',6.55,-57.3),('en x2',10.62,-56.5)):
    dG=-R*T*math.log(10**lb)/1000; TdS=dH-dG; print(n,'dG',round(dG,1),'TdS',round(TdS,1),'dS',round(TdS*1000/T,1))
# fraksi Cd bebas pada ligan berbagai konsentrasi (donor N sama: [MeNH2]=2[en])
for c in (1.0,0.1,0.01,0.001):
    a=1/(1+10**6.55*(2*c)**4); b=1/(1+10**10.62*c**2)
    print('en',c,'MeNH2',2*c,'frac free MeNH2',f'{a:.3e}','en',f'{b:.3e}','ratio',f'{a/b:.3g}')
print('== Contoh 11.2 Cu NH3 stoikiometri 1:4')
lk=[4.04,3.43,2.80,1.48]; b=[1]; 
for k in lk: b.append(b[-1]*10**k)
def cu_species(Ccu,CN):
    def g(lnL):
        Lf=math.exp(lnL); D=sum(b[i]*Lf**i for i in range(5)); bound=Ccu*sum(i*b[i]*Lf**i for i in range(5))/D
        return Lf+bound-CN
    Lf=math.exp(brentq(g,math.log(1e-15),math.log(CN)))
    D=sum(b[i]*Lf**i for i in range(5)); return Lf,[b[i]*Lf**i/D for i in range(5)]
for CN in (0.01,0.02,0.03,0.04,0.05,0.08):
    Lf,fr=cu_species(0.01,CN); print('CN',CN,'NH3 bebas',f'{Lf:.3e}','pCu',round(-L(0.01*fr[0]),2),[round(x,3) for x in fr],'nbar',round(sum(i*x for i,x in enumerate(fr)),2))
print('== 11.2 Liebig')
M_KCN=39.098+12.011+14.007; M_NaCN=22.990+12.011+14.007
n=18.42*0.1000*2/1000; print('NaCN g/L dalam 10 mL',n*M_NaCN/0.010)
print('KCN contoh: 0,5012 g, 37,85 mL AgNO3 0,1000; %',37.85*0.1*2*M_KCN/501.2*100)
print('== 11.3 spesies EDTA')
for pH in (1,2,3,4,5,6,7,8,9,10,11,12,13,14):
    a=alphas(pH); print(pH,' '.join(f'{x:.3g}' for x in a),'aY',f'{a[6]:.3e}','log',round(L(a[6]),2))
M_Na2H2Y2H2O=2*22.990+10*12.011+18*1.008+2*14.007+10*15.999
print('M Na2H2Y.2H2O',M_Na2H2Y2H2O,'0.0100 M 1 L g',M_Na2H2Y2H2O*0.01)
print('pembakuan CaCO3 0.1001 g /100 mL ; 25 mL aliquot 24.85 mL ->',0.1001/100.087/0.1*0.025/0.02485)
print('== 11.4 K bersyarat')
for m in ('Ca','Mg','Zn','Fe3','Al','Ni','Cu','Pb','Ba'):
    row=[]
    for pH in (2,4,6,8,10,12):
        row.append(round(logKf[m]+L(aY(pH)),2))
    # minimum pH log K' = 8
    pmin=brentq(lambda p: logKf[m]+L(aY(p))-8,0.5,14) if logKf[m]>8.01 else float('nan')
    print(m,row,'pHmin',round(pmin,2))
print('Ca pH10 K\'',10**(logKf['Ca']+L(aY(10))))
print('== 11.5 kurva Ca 50 mL 0,0100 M dengan EDTA 0,0200 pH 10')
def V_from_pM(pM,Ca,Va,Cb,Kc):
    m=10**-pM; g=1+1/(Kc*m); return g*Va*(Ca-m)/(Cb+g*m)
def pM_at(V,Ca,Va,Cb,Kc): return brentq(lambda p: V_from_pM(p,Ca,Va,Cb,Kc)-V,-L(Ca)-0.0+1e-9,L(Kc)+20)
for pH in (6,8,10,12):
    Kc=10**(logKf['Ca']+L(aY(pH)))
    out=[]
    for V in (0,5,10,20,24,24.9,25,25.1,26,30,40):
        if V==0: out.append(2.0); continue
        out.append(round(pM_at(V,0.01,50,0.02,Kc),2))
    print('pH',pH,'logK\'',round(L(Kc),2),out)
# cek analitik di ekuivalen pH10
Kc=10**(logKf['Ca']+L(aY(10))); C=0.01*50/75; m=(-1+math.sqrt(1+4*Kc*C))/(2*Kc); print('eq pCa',-L(m),'C',C)
# setelah eq 26 mL
print('pCa pada 26 mL analitik', L(Kc)+L(((26-25)*0.02/76)/(0.5/76)))
# Mg titration pH 10 (untuk indikator)
KcMg=10**(logKf['Mg']+L(aY(10)))
for V in (24.9,25,25.1): print('Mg pH10',V,round(pM_at(V,0.01,50,0.02,KcMg),2))
print('logK\' Mg pH10',L(KcMg))
print('== 11.6 Zn dengan NH3')
bZ=[1,10**2.21,10**4.50,10**6.86,10**8.89]
for NH3 in (0.01,0.1,1.0):
    aZn=1/sum(bZ[i]*NH3**i for i in range(5)); print('NH3',NH3,'aZn',f'{aZn:.3e}','log',round(L(aZn),2),'logK\'\'',round(logKf['Zn']+L(aY(10))+L(aZn),2))
# kurva Zn 50 mL 1e-3 M, EDTA 1e-3, pH 10, NH3 0,1
for NH3 in (0.1,1.0):
    aZn=1/sum(bZ[i]*NH3**i for i in range(5)); Kc=10**(logKf['Zn']+L(aY(10)))*aZn
    res=[]
    for V in (20,49.9,50,50.1,60):
        pZnp=pM_at(V,0.001,50,0.001,Kc)  # pZn' (total Zn tidak terikat EDTA)
        res.append((V,round(pZnp,2),round(pZnp-L(aZn),2)))
    print('NH3',NH3,res)
print('== 11.7 indikator EBT')
pKi2,pKi3=6.3,11.6
for pH in (8,9,10,11,12):
    h=10**-pH; D=h*h+h*10**-pKi2+10**-pKi2*10**-pKi3
    aIn=10**-pKi2*10**-pKi3/D; aH=h*10**-pKi2/D
    print('pH',pH,'aIn3-',f'{aIn:.3e}','frac HIn',round(aH,3),"pMg trans",round(7.0+L(aIn),2),'pCa trans',round(5.4+L(aIn),2))
# Ca titration pH10 eq pCa computed above; pCa at 0.1 mL before? 
Kc=10**(logKf['Ca']+L(aY(10)))
for V in (20,23,24,24.5,24.9,24.95,25): print('Ca V',V,round(pM_at(V,0.01,50,0.02,Kc),2))
# with Mg trace: titration pMg at eq for Mg-EDTA exchange: in Ca solution at eq, MgY added; pMg?
# Mg added as MgY 1e-4 M approx; near Ca eq: Ca + MgY -> CaY + Mg ; K=10^(10.65-8.79)
print('K tukar Ca+MgY',10**(10.65-8.79))
print('== 11.8 cara titrasi')
M_Al=26.982; M_Al_OH3=26.982+3*17.007
nE=25.00*0.05000; nZn=14.62*0.02000
print('Al(OH)3 antasid mg',(nE-nZn)*M_Al_OH3,'alikuot')
# antasid: tablet 0,7832 g dilarutkan 250 mL; alikuot 10 mL; 25,00 mL EDTA 0,05000; sisa Zn 0,02000 14,62 mL
mg=(nE-nZn)*M_Al_OH3*25; print('per tablet mg',mg)
# sulfat tidak langsung: sampel 50 mL + 25,00 mL BaCl2 0,02000 ; sisa Ba dititrasi EDTA 0,01000 (dengan MgY) 18,40 mL
nBa=25*0.02; nB=18.40*0.01; print('SO4 mg/L',(nBa-nB)*96.06/50*1000)
# penggantian Hg? : Ca-Ca dengan MgY: tidak perlu angka
print('== 11.9 selektivitas Fe/Zn pH 2')
for m in ('Fe3','Zn','Ca','Al'): print(m,'logK\' pH2',round(logKf[m]+L(aY(2)),2),'pH1.5',round(logKf[m]+L(aY(1.5)),2))
# fraksi Zn terikat EDTA pada titik ekuivalen Fe: [Y'] = sqrt(C/K'Fe)
KF=10**(logKf['Fe3']+L(aY(2))); KZ=10**(logKf['Zn']+L(aY(2)))
C=0.005; Yp=math.sqrt(C/KF); print('[Y\'] eq',Yp,'ZnY/Zn',KZ*Yp)
# pembukaan topeng: Zn + Mg; contoh
M_Zn=65.38; M_Mg=24.305
print('Mg mg',12.40*0.01000*M_Mg,'Zn mg',8.75*0.01000*M_Zn)
print('== 11.10 kesadahan')
V=50.0; E=0.01000
tot=21.38*E/V*1000; ca=14.06*E/V*1000
print('total mmol/L',tot,'mg CaCO3/L',tot*100.087,'Ca mg/L',ca*40.078,'Mg mg/L',(tot-ca)*24.305)
for unit,fac in (('dH',10/56.077*100.087),('fH',10),('Clark',64.8/4.546)):
    print(unit,tot*100.087/fac)
# suplemen kalsium: tablet 1,2486 g -> 250 mL; 10,00 mL alikuot 23,18 mL EDTA 0,01000? 
print('Ca per tablet mg',23.18*0.01*40.078*25)
