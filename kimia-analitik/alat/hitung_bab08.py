#!/usr/bin/env python3
# Eksplorasi dengan nomor contoh draf awal. Audit soal tersedia di audit/putaran2/bab08.py.
# Angka Bab 8 Dasar Titrimetri (contoh dalam teks).
import math
from scipy.optimize import brentq
A=dict(H=1.008,C=12.011,N=14.007,O=15.999,Na=22.990,K=39.098,Ca=40.078,Fe=55.845,Ag=107.868,B=10.81,Cl=35.45)
M=lambda **f: sum(A[k]*v for k,v in f.items())
MHOAc=M(C=2,H=4,O=2); MKHP=M(K=1,H=5,C=8,O=4); MOx=M(H=6,C=2,O=6); MBz=M(C=7,H=6,O=2); MNa2CO3=M(Na=2,C=1,O=3)
MTris=M(C=4,H=11,N=1,O=3); MBor=M(Na=2,B=4,O=17,H=20); MCaCO3=M(Ca=1,C=1,O=3); MAsp=M(C=9,H=8,O=4); MFe2O3=M(Fe=2,O=3)
print('M HOAc',MHOAc,'KHP',MKHP,'Ox2H2O',MOx,'Bz',MBz,'Na2CO3',MNa2CO3,'Tris',MTris,'boraks',MBor,'CaCO3',MCaCO3,'aspirin',MAsp,'Fe2O3',MFe2O3)
# 8.1 cuka
c=0.1012; V=21.36; n=c*V; tot=n*10; g=tot*MHOAc/1000; print('8.1 mmol alikuot',n,' total',tot,' g/25 mL',g,' %w/v',g/25*100)
# 8.2 buret relative
for v in (5,10,25,40): print('8.2 V',v,' rel %', math.sqrt(2)*0.02/v*100)
# 8.3 blanko indikator
Vs=24.56; Vb=0.04; print('8.3 koreksi',Vs-Vb, ' galat jika tdk dikoreksi %', Vb/(Vs-Vb)*100)
# 8.4 galat titrasi HCl/NaOH endpoint pH 9 or pH 5
Kw=1e-14
def pH_sa(Ca,Va,Cb,Vb):
    # HCl + NaOH exact
    d=(Cb*Vb-Ca*Va)/(Va+Vb)
    oh=(d+math.sqrt(d*d+4*Kw))/2
    return 14+math.log10(oh)
def V_at_pH(Ca,Va,Cb,pH):
    return brentq(lambda v: pH_sa(Ca,Va,Cb,v)-pH, 0, 3*Ca*Va/Cb)
for C in (0.1,0.01,0.001):
    Ve=50.0
    for p in (5,9):
        v=V_at_pH(C,50,C,p); print(f'8.4 C {C} pH {p}: V {v:.5f} galat mL {v-Ve:.5f} rel % {(v-Ve)/Ve*100:.4f}')
# 8.5 K syarat
f=0.001
for C in (0.05,0.005):
    print('8.5 C',C,' K min',(1-f)/(f*f*C),' Ksp max',(f*C)**2)
print('  K HOAc+OH',1.75e-5/Kw,' NH4+ +OH (1/Kb)',1/(Kw/5.70e-10),' H3BO3 Ka',10**-9.24,'->K',10**-9.24/Kw)
# fraction unreacted at equivalence for given K, C: solve K=(1-f)/(f^2 C)
def fK(K,C): return brentq(lambda f:(1-f)/(f*f*C)-K,1e-12,1)
for K,nm in ((1e14,'HCl'),(1.75e9,'HOAc'),(5.7e4,'NH4+'),(5.8e4,'borat')):
    print(f'  {nm}: f pada C=0,05: {fK(K,0.05):.3g}')
# Otak-atik: f vs C for HOAc
for C in (0.1,0.01,0.001,1e-4): print('  oa HOAc C',C,' f',fK(1.75e9,C))
# Ksp: AgCl, PbSO4 f
for Ksp,nm in ((1.8e-10,'AgCl'),(1.6e-8,'PbSO4'),(1.1e-10,'BaSO4')):
    print('  ',nm,' f at C=0,05',math.sqrt(Ksp)/0.05)
print()
# 8.6 baku primer, 2,50 mmol titran (H+ / OH- setara)
sd=math.sqrt(2)*0.1  # mg
for nm,Mm,z in (('KHP',MKHP,1),('asam oksalat 2H2O',MOx,2),('asam benzoat',MBz,1),('Na2CO3',MNa2CO3,2),('Tris',MTris,1),('boraks',MBor,2)):
    m=2.5/z*Mm; print(f'8.6 {nm}: massa {m:.1f} mg, galat rel {sd/m*100:.3f} %')
# 8.7 Na2CO3 -> HCl (2 H+ per CO3)
m=220.8; V=39.42; n=m/MNa2CO3; print('8.7 mmol Na2CO3',n,' c HCl',2*n/V)
# 8.8 rambatan: KHP->NaOH->HCl
rel=[0.0002/0.51, 0.02*math.sqrt(2)/25, 0.02*math.sqrt(2)/25, 0.02*math.sqrt(2)/25, 0.0001]
import functools
r1=math.sqrt((sd/510)**2+(0.02*math.sqrt(2)/25)**2); print('8.8 rel NaOH',r1*100,'%')
r2=math.sqrt(r1**2+2*(0.02*math.sqrt(2)/25)**2+(0.006/25)**2); print('  rel HCl (pipet 25 mL ±0,03→0.006? ) ',r2*100)
r2b=math.sqrt(r1**2+(0.02*math.sqrt(2)/25)**2+(0.03/25)**2); print('  rel HCl pipet ±0,03 buret ',r2b*100)
# 8.9 titer KMnO4 0,02000 M
c=0.02000; print('8.9 titer mg Fe/mL',5*c*A['Fe'],' mg Fe2O3/mL',5*c*MFe2O3/2)
# 8.10 berat faktor: 1,00 mL = 1,000 % Fe
print('8.10 massa sampel g',5*c*A['Fe']/1000/0.01)
print('   cek: 35,24 % -> mL', 35.24)
# 8.11 aspirin
cN=0.5000; Vb=49.85; Vs=16.62; nA=(Vb-Vs)*cN/2; mA=nA*MAsp; ms=1.5020
print('8.11 mmol aspirin',nA,' mg',mA,' %',mA/ms/10)
print('   tanpa blanko (pakai 50,00):',(50.00-Vs)*cN/2*MAsp/ms/10)
print('   titer mg/mL 0,5 M NaOH', MAsp/4)
# 8.12 Ca via oxalate KMnO4
ms=0.2500; V=45.26; nMn=0.02000*V; nCa=2.5*nMn; print('8.12 mmol MnO4',nMn,' Ca',nCa,' %CaCO3',nCa*MCaCO3/ms/10, ' %Ca',nCa*A['Ca']/ms/10)
# 8.13 Ag via Ni(CN)4
ms=0.2000; V=34.27; nNi=0.02500*V; nAg=2*nNi; print('8.13 mmol Ni',nNi,' Ag',nAg,' mg',nAg*A['Ag'],' %',nAg*A['Ag']/ms/10)
print()
# 8.14 kurva HCl 0,1000 M 50,00 mL dengan NaOH 0,1000 M ; dan 0,001 M
for C in (0.1,0.001):
    row=[(v,round(pH_sa(C,50,C,v),2)) for v in (0,10,25,40,49,49.9,50,50.1,51,60,70)]
    print('8.14 C',C,row)
    print('   lompatan 49,9->50,1', pH_sa(C,50,C,50.1)-pH_sa(C,50,C,49.9), ' 49->51', pH_sa(C,50,C,51)-pH_sa(C,50,C,49))
# 8.15 konduktometri HCl 0,0100 M? use 100 mL 0,0100 M HCl dengan NaOH 0,100 M (pengenceran kecil)
lam=dict(H=349.65,Na=50.08,Cl=76.31,OH=198.0)  # S cm2/mol
V0=100.0; Ca=0.0100; Cb=0.100; Ve=Ca*V0/Cb
print('8.15 Ve',Ve)
for v in (0,2,4,6,8,10,12,14,16):
    Vt=V0+v; nCl=Ca*V0; nNa=Cb*v
    nH=max(nCl-nNa,0); nOH=max(nNa-nCl,0)
    kap=(lam['H']*nH+lam['Na']*nNa+lam['Cl']*nCl+lam['OH']*nOH)/Vt  # mmol/mL=M ; kappa = sum lam*c/1000 S/cm -> *1000 mS/cm => lam*c (c in M) mS/cm? 
    # kappa(S/cm)=sum lam(S cm2/mol)*c(mol/cm3)= lam*c(M)/1000 ; mS/cm = lam*c(M)
    kc=kap*(Vt/V0)
    print(f'  V {v}: kappa {kap:.4f} mS/cm, terkoreksi {kc:.4f}')
print()
Ka=1.75e-5; Ca=0.1000; Va=25.00; Cb=0.1000
def pH_wa(v):
    def g(pH):
        h=10**-pH; Vt=Va+v
        return Cb*v/Vt + h - Kw/h - (Ca*Va/Vt)*Ka/(Ka+h)
    return brentq(g,0,14)
vs=[24.00,24.50,24.80,24.90,25.00,25.10,25.20,25.50,26.00]
data=[(v,round(pH_wa(v),2)) for v in vs]; print('8.16 data',data)
print('   eksak pH ek',pH_wa(25.0))
# first derivative midpoints
d1=[((data[i][0]+data[i+1][0])/2,(data[i+1][1]-data[i][1])/(data[i+1][0]-data[i][0])) for i in range(len(data)-1)]
print('   d1',[(round(a,3),round(b,2)) for a,b in d1])
d2=[((d1[i][0]+d1[i+1][0])/2,(d1[i+1][1]-d1[i][1])/(d1[i+1][0]-d1[i][0])) for i in range(len(d1)-1)]
print('   d2',[(round(a,3),round(b,1)) for a,b in d2])
# zero crossing interpolation
for i in range(len(d2)-1):
    if d2[i][1]>0 and d2[i+1][1]<0:
        x0=d2[i][0]-d2[i][1]*(d2[i+1][0]-d2[i][0])/(d2[i+1][1]-d2[i][1]); print('   Ve d2=0 ->',x0)
# Gran
gv=[10,12,14,16,18,20,22]
gd=[(v,round(pH_wa(v),2)) for v in gv]; print('8.17 data',gd)
G=[(v,v*10**-p) for v,p in gd]
import numpy as np
x=np.array([g[0] for g in G]); y=np.array([g[1] for g in G])
b,a=np.polyfit(x,y,1); print('   G (×1e5)',[(v,round(gg*1e5,3)) for v,gg in G])
print('   slope',b,' intercept',a,' Ve',-a/b,' Ka est',-b)
# eksak Gran tanpa pembulatan
G2=[(v,v*10**-pH_wa(v)) for v in gv]; x2=np.array([g[0] for g in G2]); y2=np.array([g[1] for g in G2]); b2,a2=np.polyfit(x2,y2,1); print('   unrounded Ve',-a2/b2,'Ka',-b2)

# 8.18 titrasi gravimetri
cAg=0.05023; mt=18.4612; n=cAg*mt; print('8.18 mmol',n,' mg Cl',n*35.45)
print('  rel massa',0.0002/mt*100,' rel volume',0.028/mt*100)

# ===== Pendalaman (remake Des 2026) =====
import math as _m
import numpy as _np
from scipy.optimize import brentq as _bq
# n1 waktu paruh reaksi orde dua dengan konsentrasi sama c: t1/2 = 1/(k c)
for k in (1.4e11,1e6,1e4,1e2):
    print('n1 k',k,'awal (0,05 M)',1/(k*0.05),'dekat TE (5e-5 M)',1/(k*5e-5),'99,9 % pada 5e-5 M',999/(k*5e-5))
# n2 titrasi balik: analit 2,500 mmol, R dan T 0,1000 M (rel 0,1 % masing-masing), V_R sd 0,03 (pipet/buret), V_T sd 0,028
nA=2.500
for ex in (0.10,0.50,1.00,3.00):
    nR=nA*(1+ex); VR=nR/0.1; VT=nA*ex/0.1
    sR=_m.hypot(0.001*nR, 0.1*0.03); sT=_m.hypot(0.001*nA*ex, 0.1*0.028)
    s=_m.hypot(sR,sT); print('n2 ex',ex,'VR',VR,'VT',VT,'s mmol',s,'rel %',s/nA*100)
# bandingkan titrasi langsung: 25 mL, rel 0,1 % konsentrasi + buret
print('   langsung rel %',_m.hypot(0.001*nA,0.1*0.028)/nA*100)
# n3 konduktometri campuran HCl 0,0050 + HOAc 0,0050 dalam 100 mL, NaOH 0,100 M
lam=dict(H=349.65,Na=50.08,Cl=76.31,OH=198.0,OAc=40.9); Ka=10**-4.756; Kw=1e-14
def kappa(V):
    Vt=100+V; Cl=0.5/Vt; Ac=0.5/Vt; Na=0.1*V/Vt
    f=lambda h: h+Na-(Cl+Ac*Ka/(Ka+h)+Kw/h)
    h=10**-_bq(lambda pH: f(10**-pH),0,14,xtol=1e-12); OAc=Ac*Ka/(Ka+h); OH=Kw/h
    k=lam['H']*h+lam['Na']*Na+lam['Cl']*Cl+lam['OAc']*OAc+lam['OH']*OH
    return k, k*Vt/100, -_m.log10(h)
for V in (0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15):
    k,kc,pH=kappa(V); print('n3 V',V,'kappa',round(k,4),'terkoreksi',round(kc,4),'pH',round(pH,2))
# n3b garis lurus dan perpotongan (data terkoreksi)
VV=_np.arange(0,16); KC=_np.array([kappa(v)[1] for v in VV])
a1=_np.polyfit(VV[0:5],KC[0:5],1); a2=_np.polyfit(VV[7:10],KC[7:10],1); a3=_np.polyfit(VV[11:16],KC[11:16],1)
x12=(a2[1]-a1[1])/(a1[0]-a2[0]); x23=(a3[1]-a2[1])/(a2[0]-a3[0])
print('n3b kemiringan',a1[0],a2[0],a3[0],'TE1',x12,'TE2',x23)
