#!/usr/bin/env python3
# Angka isi Bab 5 (Kesetimbangan ganda dan penyangga). Kw = 1,0e-14; tetapan dari Lampiran B–D.
import numpy as np
from scipy.optimize import brentq
p=print; L=np.log10; Kw=1.0e-14
Ka_ac=10**-4.756; Ka_nh4=10**-9.244; P=[10**-2.148,10**-7.199,10**-12.35]; C=[10**-6.351,10**-10.329]
Ox=[10**-1.250,10**-4.266]; Ka_hf=10**-3.17; Ka_tris=10**-8.07; Gly=[10**-2.35,10**-9.78]
def alphas(h,K):
    t=[1.0]; prod=1.0
    for k in K: prod*=k; t.append(prod/h**len(t))
    # t[i] = K1..Ki / h^i ; fraksi H(n-i)A
    t=np.array(t); return t/t.sum()
def nbar_minus(h,K):  # muatan negatif rata-rata per A (untuk asam netral HnA)
    a=alphas(h,K); return sum(i*a[i] for i in range(len(a)))
def pH_of(fun): return -L(brentq(lambda lh: fun(10**lh), -14, 0)) if False else None
def solve(f,lo=-14,hi=1):
    x=brentq(lambda pH: f(10**-pH), lo, hi) if False else brentq(lambda pH: f(10**-pH), -1, 15)
    return x
p('== Hook darah')
p('pH darah 6,1+log(24/1,2)',6.1+L(24/1.2))
p('tutup: HCO3 14, CO2 11,2',6.1+L(14/11.2),' buka: CO2 1,2 ->',6.1+L(14/1.2),' air: pH',-L(0.010))
p('== 5.1 CaCO3 naif')
s=np.sqrt(4.5e-9); Kb1=Kw/C[1]; p('s naif',s,'Kb1',Kb1,'Kb1/s',Kb1/s)
p('== 5.2 neraca ion air')
cat={'Ca':(48.1,40.078,2),'Mg':(14.6,24.305,2),'Na':(18.4,22.990,1),'K':(3.9,39.098,1)}
an={'HCO3':(195,61.017,1),'Cl':(28.4,35.45,1),'SO4':(43.2,96.06,2),'NO3':(6.2,62.004,1)}
sc=0; sa=0
for k,(m,M,z) in cat.items(): e=m/M*z; sc+=e; p(k,round(e,3))
for k,(m,M,z) in an.items(): e=m/M*z; sa+=e; p(k,round(e,3))
p('sum kat',sc,'an',sa,'galat %',(sc-sa)/(sc+sa)*100)
p('cek HOAc 0,10: H=',(-Ka_ac+np.sqrt(Ka_ac**2+4*Ka_ac*0.1))/2)
p('== 5.3 CaCO3 sistematis (tertutup, tanpa CO2 udara)')
Ksp=4.5e-9
def f(h):
    a=alphas(h,C)  # H2CO3, HCO3, CO3
    # s = [Ca] = total karbonat; [CO3]=a2 s -> s^2 a2 = Ksp
    s=np.sqrt(Ksp/a[2]); return 2*s+h-(a[1]*s+2*a[2]*s+Kw/h)
pH=solve(f); h=10**-pH; a=alphas(h,C); s=np.sqrt(Ksp/a[2]); p('pH',pH,'s',s,'fraksi',a,'s/snaif',s/np.sqrt(Ksp),'mg/L CaCO3',s*100.09e3)
p('== 5.3b Mg(OH)2 dalam air: s',(7.1e-12/4)**(1/3),'pH',14+L(2*(7.1e-12/4)**(1/3)))
p('== 5.3c HCl 1e-8 ulang: ', (1e-8+np.sqrt(1e-16+4e-14))/2)
p('== 5.4 CaF2 vs pH')
for pH in [7,4,3.17,3,2,1]:
    h=10**-pH; aF=Ka_hf/(Ka_hf+h); s=(3.9e-11/(4*aF**2))**(1/3); p(pH,'aF',aF,'s',s,'x air',s/(3.9e-11/4)**(1/3))
p('CaC2O4 vs pH')
for pH in [7,5,4,3,2,1]:
    h=10**-pH; a=alphas(h,Ox); s=np.sqrt(1.7e-9/a[2]); p(pH,'a2',a[2],'s',s,'mg/L',s*128.10e3)
p('CaC2O4 4.0 dibanding 7.0', np.sqrt(1.7e-9/alphas(1e-4,Ox)[2])/np.sqrt(1.7e-9/alphas(1e-7,Ox)[2]))
p('== 5.5 AgCl dalam NH3')
b1=10**3.31; b2=10**(3.31+3.91)
for F in [0.010,0.10,1.0]:
    # s = sqrt(Ksp(1+b1 L + b2 L^2)), L = F - [AgNH3+] - 2[Ag(NH3)2+] ~ F-2s ; iterasi; abaikan protonasi NH3
    s=0
    for _ in range(50):
        Lf=F-2*s; s=np.sqrt(1.8e-10*(1+b1*Lf+b2*Lf**2))
    p(F,'s',s,'g/L',s*143.32,'x air',s/np.sqrt(1.8e-10),'alpha_Ag',1/(1+b1*Lf+b2*Lf**2))
p('AgBr 1.0 M NH3 s',np.sqrt(5.0e-13*b2)*1.0,'AgI', np.sqrt(8.3e-17*b2))
p('== Zn(OH)2 dalam penyangga NH3/NH4+ pH 9,24, NH3 bebas 0,50 M')
bz=np.cumsum([2.21,2.29,2.36,2.03]); Lf=0.50; S=1+sum(10**bz[i]*Lf**(i+1) for i in range(4))
OH=10**(9.244-14); Zn=3.0e-16/OH**2; p('[OH]',OH,'Zn bebas maks',Zn,'faktor',S,'s total',Zn*S,'alpha Zn2+',1/S)
p('tanpa NH3 pada pH yg sama: Zn bebas',Zn)
p('== 5.6 penyangga asetat')
F_a=0.100; F_b=0.080; pH0=4.756+L(F_b/F_a); p('pH HH',pH0)
# 100 mL + 1.0 mL 1.0 M HCl
na=0.100*100+1.0; nb=0.080*100-1.0; p('setelah HCl pH',4.756+L(nb/na),'dpH',4.756+L(nb/na)-pH0)
p('air + HCl: pH',-L(1.0e-3/0.101))
nb2=0.080*100+1.0; na2=0.100*100-1.0; p('setelah NaOH pH',4.756+L(nb2/na2))
# uji HH: HF 0,0010 / NaF 0,0010 tepat
Fa=1e-3; Fb=1e-3
def f(h): return h+Fb - (Kw/h + (Fa+Fb)*Ka_hf/(Ka_hf+h))   # muatan: Na + H = F- + OH
pH=solve(f); p('HF/NaF 1e-3 tepat pH',pH,'HH',3.17)
for Fa,Fb in [(0.10,0.10),(0.010,0.010)]:
    def f(h,Fa=Fa,Fb=Fb): return h+Fb-(Kw/h+(Fa+Fb)*Ka_hf/(Ka_hf+h))
    p(' HF/NaF',Fa,'pH',solve(f))
def f(h): return h+0.10-(Kw/h+(0.2)*Ka_ac/(Ka_ac+h))
p('asetat 0,10/0,10 tepat',solve(f))
p('== 5.7 kapasitas')
def beta(pH,Ct,Ka):
    h=10**-pH; return 2.303*(Kw/h+h+Ct*Ka*h/(Ka+h)**2)
for pH in [3.76,4.26,4.756,5.26,5.76,6.76]: p('asetat 0,10 total pH',pH,'beta',beta(pH,0.10,Ka_ac))
p('beta maks 0,10 = 0,576 C',0.576*0.10)
p('mmol HCl utk turun 0,10 pH dari 4,756 utk 1 L ~',beta(4.756,0.10,Ka_ac)*0.10*1000)
# tepat: berapa asam kuat hingga pH 4,656
n0a=0.05; n0b=0.05; x=(n0b - n0a*10**(4.656-4.756))/(1+10**(4.656-4.756)); p('tepat mmol',x*1000)
p('-- fosfat pH 7,00 total 0,100 M 500 mL')
r=10**(7.00-7.199); fb=r/(1+r); nB=0.100*0.5*fb; nA=0.100*0.5*(1-fb)
p('rasio',r,'HPO4 mol',nB,'H2PO4 mol',nA,'g Na2HPO4',nB*141.96,'g NaH2PO4.H2O',nA*137.99)
p('-- Tris pH 8,00, 0,050 M Tris total, 1,000 L; HCl 1,00 M')
r=10**(8.00-8.07); fB=r/(1+r); nH=0.050*(1-fB); p('rasio B/BH',r,'mol HCl',nH,'mL',nH*1000,'g Tris',0.050*121.14)
p('Tris pada 37 C (dpKa/dT -0,028): pKa',8.07-0.028*12,'pH',8.07-0.028*12+L(r))
p('-- pengenceran penyangga asetat 0,10/0,10')
for c in [0.10,0.010,0.0010,1e-4]:
    def f(h,c=c): return h+c-(Kw/h+2*c*Ka_ac/(Ka_ac+h))
    pH=solve(f); p(c,'pH',pH,'beta',beta(pH,2*c,Ka_ac))
p('== 5.8 poliprotik')
def acid_pH(F,K,nH):  # asam HnA dengan F; muatan: h = OH + sum
    return solve(lambda h: h-(Kw/h+F*nbar_minus(h,K)))
pH=acid_pH(0.10,P,3); p('H3PO4 0,10 pH',pH,'H',10**-pH,'monoprotik kuadrat',-L((-P[0]+np.sqrt(P[0]**2+4*P[0]*0.10))/2),'a',alphas(10**-pH,P))
p('HPO4 dari Ka2 ~',P[1])
# Na3PO4 0,10
F=0.10; pH=solve(lambda h: h+3*F-(Kw/h+F*nbar_minus(h,P))); p('Na3PO4 0,10 pH',pH,'a',alphas(10**-pH,P))
Kb1=Kw/P[2]; x=(-Kb1+np.sqrt(Kb1**2+4*Kb1*F))/2; p(' Kb1',Kb1,'x',x,'pH',14+L(x),'frac',x/F)
# Na2CO3 0,050
F=0.050; pH=solve(lambda h: h+2*F-(Kw/h+F*nbar_minus(h,C))); Kb=Kw/C[1]; x=np.sqrt(Kb*F); xq=(-Kb+np.sqrt(Kb**2+4*Kb*F))/2
p('Na2CO3 0,050 pH',pH,'Kb1',Kb,'x approx',x,'xq',xq,'pH q',14+L(xq),'frac',xq/F)
# H2C2O4 0,050
F=0.050; pH=solve(lambda h: h-(Kw/h+F*nbar_minus(h,Ox))); p('H2C2O4 0,050',pH,alphas(10**-pH,Ox))
p('== 5.9 NaHA')
def nahA(F,K): return solve(lambda h: h+F-(Kw/h+F*nbar_minus(h,K)))
def rumus(F,K1,K2): return -L(np.sqrt((K1*K2*F+K1*Kw)/(K1+F)))
for F in [0.10,0.010,0.0010]:
    p('NaHCO3',F,'tepat',nahA(F,C),'rumus',rumus(F,*C),'rata pKa',(6.351+10.329)/2)
for F in [0.10,0.010,0.0010]:
    p('NaH2PO4',F,'tepat',nahA(F,P),'rumus',rumus(F,P[0],P[1]),'rata',(2.148+7.199)/2)
F=0.10; pH=solve(lambda h: h+2*F-(Kw/h+F*nbar_minus(h,P))); p('Na2HPO4 0,10 tepat',pH,'rumus',rumus(F,P[1],P[2]),'rata',(7.199+12.35)/2)
# NH4OAc 0,10 : rata pKa
def f(h,F=0.10): return h+F*(h/(h+Ka_nh4)) - (Kw/h + F*Ka_ac/(Ka_ac+h))
p('NH4OAc 0,10',solve(f),'rata',(4.756+9.244)/2)
p('NaHCO3 0,10 fraksi pd pH tepat', alphas(10**-nahA(0.10,C),C))
p('== 5.10 alfa')
a=alphas(10**-7.40,P); p('fosfat pH 7,40',a)
a=alphas(1e-4,Ox); p('oksalat pH 4,00',a)
a=alphas(10**-8.2,C); p('karbonat pH 8,2',a)
for pH in [6.351,8.34,10.329]: p(' karbonat',pH,alphas(10**-pH,C))
p('== 5.11 diagram log')
F=0.010
pH=solve(lambda h: h-(Kw/h+F*Ka_ac/(Ka_ac+h))); p('HOAc 0,010 pH',pH)
pH=solve(lambda h: h+F-(Kw/h+F*Ka_ac/(Ka_ac+h))); p('NaOAc 0,010 pH',pH)
for pH in [2,3,4,4.756,6,8,10]:
    h=10**-pH; p(' tabel',pH,'logHA',L(F*h/(h+Ka_ac)),'logA',L(F*Ka_ac/(h+Ka_ac)),'logH',-pH,'logOH',pH-14)
p('== 5.12 glisin')
p('pI',(2.35+9.78)/2)
F=0.10; pH=solve(lambda h: h+F*0 - (Kw/h + F*(alphas(h,Gly)[2]-alphas(h,Gly)[0]))); p('glisin 0,10 pH',pH,'rumus',rumus(F,*Gly))
p('glisin pH 7,40',alphas(10**-7.40,Gly))
p('glisin pH 2,35 / 9,78 kapasitas di 6', alphas(1e-6,Gly))
p('== 5.13 campuran')
# 25 mL 0,10 H3PO4 + 35 mL 0,10 NaOH -> 100 mL : PT=0,025, Na=0,035
PT=0.025; Na=0.035
pH=solve(lambda h: h+Na-(Kw/h+PT*nbar_minus(h,P))); p('campuran pH',pH,'HH',7.199+L(0.010/0.015),alphas(10**-pH,P))
# tambah NH4Cl 0,020 juga
pH=solve(lambda h: h+Na+0.020*h/(h+Ka_nh4)-(Kw/h+PT*nbar_minus(h,P)+0.020)); p('+NH4Cl 0,020 pH',pH)
p('== Otak-atik CaCO3 terbuka')
CO2=0.034*4.2e-4
def f(h):
    hco3=C[0]*CO2/h; co3=C[1]*hco3/h; ca=4.5e-9/co3
    return 2*ca+h-(2*co3+hco3+Kw/h)
pH=solve(f); h=10**-pH; hco3=C[0]*CO2/h; co3=C[1]*hco3/h; ca=4.5e-9/co3; p('CO2aq',CO2,'pH',pH,'Ca',ca,'x tertutup',ca/1.2417e-4,'mg/L',ca*100.09e3)
p('Kb2 karbonat',Kw/C[0])
s=(3.9e-11/4)**(1/3); p('CaF2 s',s,'F',2*s,'Kb',Kw/Ka_hf,'Kb/F',Kw/Ka_hf/(2*s))

# ===== Pendalaman (remake Des 2026) =====
import math as _m
from scipy.optimize import brentq as _bq
_Kw=1e-14
# n1 AgCl dalam amonia total 0,50 M pada berbagai pH (Ksp 1,8e-10; log b1 3,31, b2 7,22; pKa NH4+ 9,244)
b1,b2=10**3.31,10**7.22; KspAgCl=1.8e-10; KaN=10**-9.244
for pH in (8.0,9.244,11.0):
    h=10**-pH; aN=KaN/(KaN+h)
    def g(s):
        L=aN*(0.50-2*s)  # amonia terikat kira-kira 2 per Ag
        aM=1/(1+b1*L+b2*L*L); return s*s*aM-KspAgCl
    s=_bq(g,1e-12,0.2); L=aN*(0.50-2*s); print('n1 pH',pH,'aNH3',aN,'[NH3]',L,'s',s,'mg AgCl/L',s*143.32e3)
print('   air murni s',_m.sqrt(KspAgCl))
# n2 asam ftalat 0,010 M: monoprotik vs lengkap
K1,K2=10**-2.950,10**-5.408; F=0.010
hm=(-K1+_m.sqrt(K1*K1+4*K1*F))/2
def cb(h): D=h*h+K1*h+K1*K2; return h-_Kw/h-F*(K1*h+2*K1*K2)/D
hf=_bq(cb,1e-12,1); print('n2 mono pH',-_m.log10(hm),'lengkap',-_m.log10(hf),'[A2-]',F*K1*K2/(hf*hf+K1*hf+K1*K2),'K2',K2)
for nm,a,b in (('suksinat',4.21,5.64),('maleat',1.92,6.27)):
    k1,k2=10**-a,10**-b
    hm=(-k1+_m.sqrt(k1*k1+4*k1*F))/2
    def cb2(h): D=h*h+k1*h+k1*k2; return h-_Kw/h-F*(k1*h+2*k1*k2)/D
    hf=_bq(cb2,1e-12,1); print('  ',nm,'mono',-_m.log10(hm),'lengkap',-_m.log10(hf))
# n3 Britton-Robinson: asetat, fosfat, borat masing-masing 0,040 M
def beta_mix(pH,acids):
    h=10**-pH; s=_Kw/h+h
    for C,Ks in acids:
        # beta = 2,303 C * sum_i alpha_i (n_i - nbar)^2
        terms=[1.0]; 
        for K in Ks: terms.append(terms[-1]*K/h)
        D=sum(terms); al=[t/D for t in terms]  # al[i] = fraksi spesies yang sudah melepas i proton
        nb=sum(i*a for i,a in enumerate(al)); s+=C*sum(a*(i-nb)**2 for i,a in enumerate(al))
    return 2.303*s
BR=[(0.040,[10**-4.756]),(0.040,[10**-2.148,10**-7.199,10**-12.35]),(0.040,[10**-9.24])]
for pH in (3,4,5,6,7,8,9,10,11):
    print('n3 pH',pH,'beta BR',beta_mix(pH,BR),'asetat 0,12',beta_mix(pH,[(0.12,[10**-4.756])]))
# n4 Bjerrum nbar fosfat
Ks=[10**-2.148,10**-7.199,10**-12.35]
def nbar(pH):
    h=10**-pH; terms=[1.0]
    for K in Ks: terms.append(terms[-1]*K/h)
    D=sum(terms); al=[t/D for t in terms]; return 3-sum(i*a for i,a in enumerate(al)), al
for pH in (2.148,4.67,7.199,7.40,9.77,12.35):
    nb,al=nbar(pH); print('n4 pH',pH,'nbar',nb,'beta 0,10 M (tanpa air)',2.303*0.10*sum(a*((3-i)-nb)**2 for i,a in enumerate(al)))
# n3b BR dengan penjumlahan suku pasangan (5.7) -- cek pendekatan
def pairsum(pH,pairs):
    h=10**-pH; return 2.303*(_Kw/h+h+sum(C*K*h/(K+h)**2 for C,K in pairs))
prs=[(0.04,10**-4.756),(0.04,10**-2.148),(0.04,10**-7.199),(0.04,10**-12.35),(0.04,10**-9.24)]
print('n3b',[round(pairsum(p,prs),4) for p in (3,5,7,9,11)])
# n5 diagram karbonat F=0,010
c1,c2=10**-6.351,10**-10.329; F=0.010
def sp(h): D=h*h+c1*h+c1*c2; return F*h*h/D,F*c1*h/D,F*c1*c2/D
for pH in (2,4,6,6.351,8,8.34,10,10.329,12):
    h=10**-pH; a=sp(h); print('n5 pH',pH,[round(_m.log10(x),2) for x in a])
for nm,cond in (('H2CO3',lambda h: h-(sp(h)[1]+2*sp(h)[2]+_Kw/h)),('NaHCO3',lambda h: h+sp(h)[0]-(sp(h)[2]+_Kw/h)),('Na2CO3',lambda h: h+2*sp(h)[0]+sp(h)[1]-_Kw/h)):
    # Cari akar pada skala pH agar toleransi mutlak konsisten hingga daerah basa.
    ph_root = _bq(lambda ph: cond(10**(-ph)), 0, 14)
    print('n5',nm,'pH tepat',ph_root)
print('   garis: H2CO3 pH',(6.351+2)/2,'Na2CO3 pH',(10.329-2+14)/2,'NaHCO3',(6.351+10.329)/2)
