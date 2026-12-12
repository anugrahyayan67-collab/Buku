#!/usr/bin/env python3
# Angka Bab 9 Titrasi Asam–Basa (contoh dalam teks).
import math
from scipy.optimize import brentq
Kw=1.0e-14
A=dict(H=1.008,C=12.011,N=14.007,O=15.999,Na=22.990,K=39.098,Ca=40.078,Cl=35.45,P=30.974)
def M(**f): return sum(A[k]*v for k,v in f.items())
pKa=dict(HOAc=4.756,NH4=9.244,H3PO4=(2.148,7.199,12.35),H2CO3=(6.351,10.329),cit=(3.128,4.761,6.396),pyr=5.23,ox=(1.250,4.266))
def alphas(h,Ks):
    t=[1.0]; p=1.0
    for K in Ks: p*=K; t.append(p/1)
    den=[h**(len(Ks)-i)*t[i] for i in range(len(Ks)+1)]; s=sum(den)
    return [d/s for d in den]
def nbar_removed(h,Ks):  # rata-rata proton yang sudah dilepas per molekul asam HnA
    a=alphas(h,Ks); return sum(i*a[i] for i in range(len(a)))
# Persamaan induk de Levie: titrasi asam (Ca,Va,Ks, juga HCl Cs) dengan basa kuat Cb: V(pH)
def V_from_pH(pH,Ca,Va,Ks,Cb,Chcl=0.0):
    h=10**-pH; oh=Kw/h; d=h-oh
    # Cb V/(V+Va) + h = oh + Ca Va/(V+Va) nbar + Chcl Va/(V+Va)
    # => V (Cb + d) = Va (Ca nbar + Chcl - d)
    return Va*(Ca*nbar_removed(h,Ks)+Chcl-d)/(Cb+d)
def pH_at(V,Ca,Va,Ks,Cb,Chcl=0.0):
    return brentq(lambda p: V_from_pH(p,Ca,Va,Ks,Cb,Chcl)-V, 0, 14+math.log10(Cb)-1e-6)
# basa lemah B (pKa BH+) dengan asam kuat: proton bertambah
def V_base(pH,Cbase,Vb,KaBH,Ca):
    h=10**-pH; oh=Kw/h; aBH=h/(h+KaBH)
    # Ca V/(V+Vb) + oh = h + ... charge: [BH+]+h = oh + [Cl-]
    # Cbase Vb aBH/(V+Vb) + h = oh + Ca V/(V+Vb) -> V (Ca + oh - h) = Vb (Cbase aBH + h - oh)
    return Vb*(Cbase*aBH+h-oh)/(Ca+oh-h)
def pH_base(V,Cbase,Vb,KaBH,Ca): return brentq(lambda p: V_base(p,Cbase,Vb,KaBH,Ca)-V,-math.log10(Ca)+1e-6,14)
def pr(*a): print(*a)

# 9.1 indikator: fraksi bentuk basa hijau bromkresol pKa 4,66
pk=4.66
for p in (3.66,4.16,4.66,5.16,5.66): pr('9.1 pH',p,' frac In-',10**(p-pk)/(1+10**(p-pk)))
# 9.2 indikator yang ikut dititrasi: 3 tetes (0,15 mL) 0,04 % b/v hijau bromkresol M 698,0
mg=0.15*0.4; mmol=mg/698.0; pr('9.2 indikator mmol',mmol,' rel ke 2,5 mmol %',mmol/2.5*100)
# 9.3 NaOH 0,05000 M 25 mL dengan HCl 0,1000 M
for V in (0,6.25,12.0,12.4,12.5,12.6,13.0,15.0):
    Cb=0.05; d=(Cb*25-0.1*V)/(25+V); oh=(d+math.sqrt(d*d+4*Kw))/2; pr('9.3 V',V,' pH',round(14+math.log10(oh),2))
# 9.5 HOAc 0,1000 M 50 mL dengan NaOH 0,1000 M
Ka=10**-pKa['HOAc']
for V in (0,10,25,40,49,49.9,50,50.1,51,60):
    pr('9.5 V',V,' pH eksak',round(pH_at(V,0.1,50,[Ka],0.1),3))
# pendekatan per daerah
pr('  awal pendekatan', -math.log10(math.sqrt(Ka*0.1)))
pr('  10 mL HH', pKa['HOAc']+math.log10(1/4))
Cs=5/100; Kb=Kw/Ka; oh=math.sqrt(Kb*Cs); pr('  ek pendekatan pH',14+math.log10(oh),' [OAc-]',Cs)
pr('  60 mL', 14+math.log10(1/110))
# 9.6 Otak-atik: pKa 4,76 / 7 / 9 lompatan 49->51 dan 49,9->50,1 ; C 0,1
for pk in (4.756,7.0,9.0):
    K=10**-pk
    a=pH_at(49,0.1,50,[K],0.1); b=pH_at(51,0.1,50,[K],0.1); c=pH_at(49.9,0.1,50,[K],0.1); d=pH_at(50.1,0.1,50,[K],0.1); e=pH_at(50,0.1,50,[K],0.1)
    pr(f'9.6 pKa {pk}: pH49 {a:.2f} pH51 {b:.2f} lomp {b-a:.2f}; 49,9 {c:.2f} 50,1 {d:.2f} lomp {d-c:.2f}; ek {e:.2f}')
for C in (0.1,0.01,0.001):
    K=Ka; a=pH_at(49,C,50,[K],C); b=pH_at(51,C,50,[K],C); e=pH_at(50,C,50,[K],C)
    pr(f'9.6 HOAc C {C}: pH49 {a:.2f} pH51 {b:.2f} lomp {b-a:.2f} ek {e:.2f}')
# 9.7 NH3 0,1000 M 50 mL dengan HCl 0,1000 M
KaN=10**-pKa['NH4']
for V in (0,10,25,40,49,50,51,60):
    pr('9.7 V',V,' pH',round(pH_base(V,0.1,50,KaN,0.1),3))
pr('  ek pendekatan', -math.log10(math.sqrt(KaN*0.05)))
# 9.9 galat indikator HOAc: titik akhir pH 9,0 (fenolftalein), 5,5 (merah metil), 7,0
for p in (5.5,7.0,8.0,9.0,10.0):
    V=V_from_pH(p,0.1,50,[Ka],0.1); pr('9.9 pH',p,' V',round(V,4),' galat %',round((V-50)/50*100,3))
# 9.10 NH3: indikator merah metil pH 5,3 vs fenolftalein 8,7? hijau bromkresol 4,7?
for p in (4.0,4.7,5.3,6.0,8.7):
    V=V_base(p,0.1,50,KaN,0.1); pr('9.10 NH3 pH',p,' V',round(V,4),' galat %',round((V-50)/50*100,3))
# 9.11 persamaan induk HOAc: V pada pH 4,756 / 7 / 8,72 / 10 / 11
for p in (3.0,4.756,7.0,8.72,10.0,11.0):
    pr('9.11 pH',p,' V',round(V_from_pH(p,0.1,50,[Ka],0.1),3), ' nbar', nbar_removed(10**-p,[Ka]))
# 9.13 H3PO4 0,1000 M 25 mL dengan NaOH 0,1000 M
Kp=[10**-x for x in pKa['H3PO4']]
for V in (0,5,12.5,20,25,30,37.5,45,50,55,60,75):
    pr('9.13 V',V,' pH',round(pH_at(V,0.1,25,Kp,0.1),2))
pr('  pH ek1 eksak',pH_at(25,0.1,25,Kp,0.1),' rerata',(2.148+7.199)/2)
pr('  pH ek2 eksak',pH_at(50,0.1,25,Kp,0.1),' rerata',(7.199+12.35)/2)
pr('  pH ek3 tidak ada? 75 mL', pH_at(75,0.1,25,Kp,0.1))
# lompatan di ek1: 24->26, ek2 49->51
for (a,b) in ((24,26),(49,51),(74,76)):
    pr('  lompatan',a,b,pH_at(b,0.1,25,Kp,0.1)-pH_at(a,0.1,25,Kp,0.1))
# 9.14 oksalat: apakah ek1 terpisah?
Ko=[10**-x for x in pKa['ox']]
for (a,b) in ((24,26),(49,51)):
    pr('9.14 oksalat lompatan',a,b,pH_at(a,0.1,25,Ko,0.1),pH_at(b,0.1,25,Ko,0.1))
pr('  oksalat ek1 pH',pH_at(25,0.1,25,Ko,0.1),' ek2',pH_at(50,0.1,25,Ko,0.1))
Kc=[10**-x for x in pKa['cit']]
for (a,b) in ((24,26),(49,51),(74,76)):
    pr('9.14 sitrat lompatan',a,b,round(pH_at(a,0.1,25,Kc,0.1),2),round(pH_at(b,0.1,25,Kc,0.1),2))
# 9.15 campuran HCl + H3PO4 : 25,00 mL, NaOH 0,1000 M: V1 (hijau bromkresol pH ~4,7) = 18,40 ; V2 (timolftalein ~9,8) = 29,15
V1=18.40; V2=29.15; nP=(V2-V1)*0.1; nHCl=V1*0.1-nP
pr('9.15 mmol H3PO4',nP,' HCl',nHCl,' M',nP/25,nHCl/25)
# cek pH ek1 dan ek2 campuran
cP=nP/25; cH=nHCl/25
pr('  pH pada V1', pH_at(V1,cP,25,Kp,0.1,cH),' pada V2',pH_at(V2,cP,25,Kp,0.1,cH))
# 9.17 Warder: HCl 0,1000 M, 25,00 mL sampel
for Vpp,Vtot in ((18.20,30.40),(8.00,26.50)):
    if Vpp>Vtot-Vpp:
        nCO3=(Vtot-Vpp)*0.1; nOH=(Vpp-(Vtot-Vpp))*0.1
        pr('9.17 OH+CO3: mmol NaOH',nOH,' Na2CO3',nCO3,' mg/L? g/L NaOH',nOH*40.00/25,' Na2CO3',nCO3*105.99/25)
    else:
        nCO3=Vpp*0.1; nHCO3=(Vtot-2*Vpp)*0.1
        pr('9.17 CO3+HCO3: mmol Na2CO3',nCO3,' NaHCO3',nHCO3,' g/L',nCO3*105.99/25,nHCO3*84.01/25)
# pH Na2CO3 / NaHCO3 titik ekuivalen indikator
Kc2=[10**-x for x in pKa['H2CO3']]
pr('9.16 pH NaHCO3 (ek1) ~',(6.351+10.329)/2)
h=brentq(lambda p: 0,0,1) if False else None
# pH ek2 CO2 jenuh ~0,05 M? untuk 0,0333 M H2CO3
c=2.5/75; pr('  pH H2CO3 0,0333 M', -math.log10(math.sqrt(10**-6.351*c)))
# 9.18 galat karbonat
c0=0.1000; co2=0.00100; NaOH=c0-2*co2; 
pp=NaOH+co2; mo=NaOH+2*co2
pr('9.18 NaOH sisa',NaOH,' kapasitas pp',pp,' mo',mo,' galat % (bakukan pp pakai mo)',(pp-mo)/mo*100)
# 9.19 Kjeldahl susu bubuk
V=14.85; Vb=0.15; n=(V-Vb)*0.1000; mgN=n*A['N']; pN=mgN/500*100
pr('9.19 mmol N',n,' mg',mgN,' %N',pN,' protein x6,38',pN*6.38)
# 9.20 melamin
Mmel=M(C=3,H=6,N=6); fN=6*A['N']/Mmel; pr('9.20 M melamin',Mmel,' %N',fN*100)
for w in (0.001,0.005,0.01):
    pr('   melamin',w*100,'% -> tambah protein semu %',w*fN*6.38*100)
# berapa melamin untuk menaikkan protein 1 % mutlak (faktor 6,38)
pr('   melamin per 1 % protein semu', 1/(fN*6.38),'%')
# 9.21 asam sitrat dalam jus
Mcit=M(C=6,H=8,O=7); n=12.40*0.1/3; pr('9.21 M sitrat',Mcit,' mmol',n,' mg',n*Mcit,' % b/v',n*Mcit/10/10)
pr('   pH ek ketiga sitrat 0,0413/22,4 mL? ' )
# 9.22 alkalinitas
n=5.80*0.0200*2; pr('9.22 mmol H+',n,' CaCO3 mg',n/2*M(Ca=1,C=1,O=3),' mg/L',n/2*M(Ca=1,C=1,O=3)*10)
# 9.23 piridin dalam air
Kpyr=1/10**-pKa['pyr']; C=0.05
f=brentq(lambda x:(1-x)/(x*x*C)-Kpyr,1e-9,1); pr('9.23 K piridin+H+',Kpyr,' f',f)
for p in (3.0,3.5,4.0):
    V=V_base(p,0.1,25,10**-pKa['pyr'],0.1); pr('   piridin pH',p,'V',V)
pr('   pH ek piridin 0,05 M', -math.log10(math.sqrt(10**-pKa['pyr']*0.05)))
# 9.24 HClO4 dalam asam asetat dibakukan KHP
MKHP=M(K=1,H=5,C=8,O=4); m=408.5; pr('9.24 mmol KHP',m/MKHP,' c',m/MKHP/20.15)
# koreksi suhu 0,0011/°C : dibakukan 20, dipakai 25
pr('   koreksi 5 °C',0.0011*5*100,'%', ' c25', m/MKHP/20.15*(1-0.0011*5))
# 9.5b asam kloroasetat 0,1000 M 50 mL: pH di setengah ekuivalen
Kcl=10**-2.865
pr('9.5b kloroasetat pH 25 mL eksak',pH_at(25,0.1,50,[Kcl],0.1),' HH',2.865,' pH 0 mL',pH_at(0,0.1,50,[Kcl],0.1))
h=10**-pH_at(25,0.1,50,[Kcl],0.1); pr('   [H+] di 25 mL',h,' konsentrasi nominal HA/A-',2.5/75)
pr('   HOAc 25 mL [H+]',10**-4.756)
# kuis
pr('kuis 9.1a',10**(7.0-7.81))
Cb=0.05; d=(Cb*25-0.1*12.45)/(25+12.45); pr('kuis 9.2a pH',14+math.log10(d))
for V in (10,25,40):
    e=pH_at(V,0.1,50,[Kcl],0.1); hh=2.865+math.log10(V/(50-V)); eo=pH_at(V,0.1,50,[Ka],0.1); hho=4.756+math.log10(V/(50-V))
    pr(f'9.5c V {V}: kloroasetat eksak {e:.3f} HH {hh:.3f} selisih {e-hh:.3f}; HOAc eksak {eo:.3f} HH {hho:.3f} selisih {eo-hho:.3f}')
# karbonat dititrasi HCl (sistem tertutup): 25,00 mL Na2CO3 0,0500 M, HCl 0,1000 M
K1,K2=10**-6.351,10**-10.329
def V_co3(pH,Cc,Vb,Ca):
    h=10**-pH; oh=Kw/h; a=alphas(h,[K1,K2]); 
    return Vb*(Cc*(2-a[1]-2*a[2])+h-oh)/(Ca-h+oh)
def pH_co3(V,Cc,Vb,Ca): return brentq(lambda p: V_co3(p,Cc,Vb,Ca)-V,1.0,13.5)
for V in (0,6.25,12.0,12.5,13.0,18.75,24.0,25.0,26.0):
    pr('9.co3 V',V,' pH',round(pH_co3(V,0.05,25,0.1),2))
# kuis
Kbz=10**-4.202; pr('kuis 9.3a setengah',pH_at(12.5,0.05,25,[Kbz],0.05),' ek',pH_at(25,0.05,25,[Kbz],0.05))
pr('kuis 9.4a metilamina ek',pH_base(25,0.1,25,10**-10.64,0.1))
h=1e-6; pr('kuis 9.5a galat %',((Kw/h-h)/0.05 - h/(h+Ka))*100)
pr('kuis 9.6a V',V_from_pH(5.756,0.1,50,[Ka],0.1))
pr('9.24 c25 (bagi)', 408.5/M(K=1,H=5,C=8,O=4)/20.15/(1+0.0011*5))
# ---- tambahan 9.7–9.11 ----
Km=[10**-1.92,10**-6.27]
pr('kuis 9.7a maleat ek1 rata',(1.92+6.27)/2,' eksak',pH_at(25,0.1,25,Km,0.1),' 24->26',pH_at(24,0.1,25,Km,0.1),pH_at(26,0.1,25,Km,0.1),' 49->51',pH_at(49,0.1,25,Km,0.1),pH_at(51,0.1,25,Km,0.1))
pr('kuis 9.8a Na2CO3 M',12.5*0.05/50)
pr('kuis 9.9a pp',0.1-0.005+0.0025,' mo',0.1-0.005+0.005)
# alkalinitas P dan T
P=0.60; T=5.80; c=0.0200
mgL=lambda v: v*c*2/2*M(Ca=1,C=1,O=3)/0.1
pr('alk P',mgL(P),' T',mgL(T),' CO3(2P)',mgL(2*P),' HCO3(T-2P)',mgL(T-2*P))
# kjeldahl
N=(14.85-0.15)*0.1; mgN=N*A['N']; pr('kjel mmol',N,' mg',mgN,' %N',mgN/500*100,' prot',mgN/500*100*6.38)
Mmel=M(C=3,H=6,N=6); pr('melamin M',Mmel,' %N',6*A['N']/Mmel*100,' per1% prot',6*A['N']/Mmel*6.38)
pr('melamin utk 1% prot',1/(6*A['N']/Mmel*6.38)*100)
# kuis 9.10: protein gandum 1,000 g, asam borat, HCl 0,1000 M 13,20 mL blanko 0,10
N2=(13.20-0.10)*0.1; pr('kuis9.10 %N',N2*A['N']/1000*100,' prot5,70',N2*A['N']/1000*100*5.70,' prot6,25',N2*A['N']/1000*100*6.25)
# kuis 9.10b titrasi balik Kjeldahl: 50,00 mL HCl 0,1000, sisa NaOH 0,1000 M 32,40 mL
N3=50*0.1-32.40*0.1; pr('kuis9.10b mmol N',N3,' mg',N3*A['N'])
# piridin dalam air
Kpy=10**-5.23; C=0.05
x=(-Kpy+math.sqrt(Kpy**2+4*Kpy*C))/2; pr('piridin f',x/C*100,' pH',-math.log10(x),' K',1/Kpy)
# kuis 9.11: KHP 0,3000 g titran HClO4 14,50 mL ; suhu 
nk=300.0/M(K=1,H=5,C=8,O=4); pr('kuis9.11 c',nk/14.50, ' pada 28C dari 20C',nk/14.50/(1+0.0011*8))
