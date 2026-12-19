#!/usr/bin/env python3
# Eksplorasi lama termasuk variasi data dan nomor lama. Untuk soal gunakan hitung_soal07.py.
import math
A=dict(H=1.008,C=12.011,N=14.007,O=15.999,Na=22.990,Mg=24.305,Al=26.982,Si=28.085,P=30.974,S=32.06,Cl=35.45,K=39.098,
       Ca=40.078,Fe=55.845,Ni=58.693,Cu=63.546,Zn=65.38,Br=79.904,Ag=107.868,I=126.90,Ba=137.327,Pb=207.2,B=10.81,Mn=54.938,Sr=87.62)
def M(f):  # f dict
    return sum(A[k]*v for k,v in f.items())
MM={}
def d(n,**f): MM[n]=M(f); return MM[n]
d('AgCl',Ag=1,Cl=1); d('NaCl',Na=1,Cl=1); d('KCl',K=1,Cl=1); d('BaSO4',Ba=1,S=1,O=4); d('SO4',S=1,O=4); d('SO3',S=1,O=3)
d('Fe2O3',Fe=2,O=3); d('Fe2SO43',Fe=2,S=3,O=12); d('NiDMG2',Ni=1,C=8,H=14,N=4,O=4); d('DMG',C=4,H=8,N=2,O=2)
d('AlOx3',Al=1,C=27,H=18,N=3,O=3); d('Al2O3',Al=2,O=3); d('Mg2P2O7',Mg=2,P=2,O=7); d('P2O5',P=2,O=5); d('MgO',Mg=1,O=1)
d('CaC2O4H2O',Ca=1,C=2,O=5,H=2); d('CaC2O4',Ca=1,C=2,O=4); d('CaCO3',Ca=1,C=1,O=3); d('CaO',Ca=1,O=1); d('H2O',H=2,O=1)
d('CO',C=1,O=1); d('CO2',C=1,O=2); d('KBPh4',K=1,B=1,C=24,H=20); d('SiO2',Si=1,O=2); d('BaCl2',Ba=1,Cl=2); d('Ba',Ba=1)
d('Na2SO4',Na=2,S=1,O=4); d('K2SO4',K=2,S=1,O=4); d('MgNH4PO46H2O',Mg=1,N=1,H=16,P=1,O=10); d('Ox',C=9,H=7,N=1,O=1)
d('C6H8O6',C=6,H=8,O=6); d('NiS',Ni=1,S=1); d('Ni',Ni=1); d('Fe',Fe=1); d('Al',Al=1); d('Cl',Cl=1); d('S',S=1); d('P',P=1)
d('Ca',Ca=1); d('Mg',Mg=1); d('K',K=1); d('BaNO32',Ba=1,N=2,O=6); d('BaO',Ba=1,O=1); d('SiF4',Si=1,F=0) if False else None
for k,v in MM.items(): print(f'M {k} = {v:.3f}')
print()
# Contoh 7.1 klorida dalam garam dapur
ms=0.2500; mA=0.6012
mCl=mA*MM['Cl']/MM['AgCl']; print('7.1 GF Cl/AgCl',MM['Cl']/MM['AgCl'],' mCl',mCl,' %Cl',100*mCl/ms,' %NaCl',100*mA*MM['NaCl']/MM['AgCl']/ms)
print('  perkiraan', 0.6/143*35.5/0.25*100)
# Contoh 7.2 kelarutan BaSO4 hilang dalam 300 mL
Ksp=1.1e-10; s=math.sqrt(Ksp); print('7.2 s air',s,'mg/300mL',s*0.300*MM['BaSO4']*1000)
for c in (1e-3,1e-2):
    s2=(-c+math.sqrt(c*c+4*Ksp))/2; print('  excess Ba',c,'s',s2,'mg/300mL',s2*0.3*MM['BaSO4']*1000)
# endapan 0.5 g relative
print('  relatif air pd 0,5 g', s*0.3*MM['BaSO4']/0.5*100,'%')
# HCl 0.1 M (pH~1): alpha SO4
Ka=10**-1.99; h=0.10; a=Ka/(Ka+h); s3=math.sqrt(Ksp/a); print('  in 0.1 M H+: alpha',a,'s',s3,'mg/300',s3*0.3*MM['BaSO4']*1000, 'ratio',s3/s)
c=0.01; # with excess Ba 0.01 in 0.1 M H+
s4=Ksp/(a*c); print('  0.1M H+ & 0.01 Ba: s',s4,'mg/300',s4*0.3*MM['BaSO4']*1000)
print()
# Contoh 7.3 RSS
S_Ba=1.05e-5; print('7.3 RSS BaSO4 dingin netral 0,010:', (0.010-S_Ba)/S_Ba)
S_acid=3.44e-5; print('  encer asam 0,0020 dlm 0,1 M HCl', (0.0020-S_acid)/S_acid)
S_Ag=math.sqrt(1.8e-10); print('  AgCl S',S_Ag,'RSS 0,010', (0.010-S_Ag)/S_Ag)
S_Fe=2e-39/(1e-7)**3; print('  Fe(OH)3 pH7 S',S_Fe,'RSS 0,010', 0.010/S_Fe)
S_Fe3=2e-39/(1e-11)**3; print('  Fe(OH)3 pH3 S',S_Fe3)
# Contoh 7.4 surface area AgCl
rho=5.56; a0=0.5549e-9; NA=6.02214e23
for a in (10e-9,100e-9,1e-6,10e-6):
    area=6/(rho*1e6*a)  # m2/g  rho g/cm3 ->g/m3 *1e6
    ions_surf=4/a0**2*area; ions_tot=2*NA/MM['AgCl']  # bidang (100) tipe NaCl: 4 ion per a0^2
    n=round(a/0.2775e-9); ions_surf=ions_tot*(1-(1-2/n)**3); sites=ions_surf/2/NA
    print(f'  a={a:g} area {area:.4g} m2/g frac surf {ions_surf/ions_tot:.3g} molAgsites {sites:.3g} NaCl mass frac {sites*MM["NaCl"]:.3g}')
# Schulze-Hardy
print('  SH 2^-6',2**-6,'3^-6',3**-6, 'data 49.5/0.69',49.5/0.69,'49.5/0.093',49.5/0.093)
# digestion: grow 0.1 um -> 1 um
print('  digest: number ratio',(1/0.1)**3,' area ratio',1/10)
print()
# Contoh 7.6 PFHS Ca oxalate
Ksp=1.7e-9; K1=10**-1.25; K2=10**-4.266
def a2(pH):
    h=10**-pH; return K1*K2/(h*h+K1*h+K1*K2)
Ca0=0.0050; Cox=0.050
need=Ksp/(Ca0*Cox); print('7.6 alpha2 needed',need)
lo,hi=0,7
for _ in range(80):
    m=(lo+hi)/2
    if a2(m)<need: lo=m
    else: hi=m
print('  pH mulai mengendap',m)
for pH in (2.0,2.5,3,3.5,4,4.5,5,6):
    # remaining Ca with oxalate excess (Cox - precipitated)
    lo2,hi2=0,Ca0
    for _ in range(100):
        r=(lo2+hi2)/2; ox=Cox-(Ca0-r)
        if r*a2(pH)*ox>Ksp: hi2=r
        else: lo2=r
    print(f'  pH {pH}: sisa Ca {r:.3g} M frac {r/Ca0*100:.3g}% alpha2 {a2(pH):.3g}')
# urea for 10 mmol HCl
print('  urea for 10 mmol H+ (2 NH3 per urea) mmol',5,'g',5e-3*60.056)
print('--- 7.6 versi akhir: Ca 0,0025 M, oksalat 0,010 M')
Ca0=0.0025; Cox=0.010; need=Ksp/(Ca0*Cox)
lo,hi=-1,7
for _ in range(80):
    m=(lo+hi)/2
    if a2(m)<need: lo=m
    else: hi=m
print('  alpha2 need',need,' pH mulai',m,' [H+]',10**-m)
for pH in (1,2,3,4,4.5,5):
    S=Ksp/(a2(pH)*Cox); print(f'  pH {pH}: S bersyarat {S:.3g}  RSS seketika {(Ca0-S)/S:.3g}')
for pH in (3,4,4.5):
    lo2,hi2=0,Ca0
    for _ in range(100):
        r=(lo2+hi2)/2; ox=Cox-(Ca0-r)
        if r*a2(pH)*ox>Ksp: hi2=r
        else: lo2=r
    print(f'  pH {pH}: sisa {r:.3g} M ({r/Ca0*100:.3g} %), mg Ca in 100 mL {r*0.1*40.078*1000:.3g}')
# HCl 0.30 M in 100 mL=30 mmol -> urea 15 mmol
print('  urea 15 mmol g',15e-3*60.056)
print()
# Contoh 7.7 tanda galat kopresipitasi; BaSO4 sebenarnya 0,5000 g
m=2.0
fe=m*MM['Fe2O3']/MM['Fe2SO43']; equiv=m*3*MM['BaSO4']/MM['Fe2SO43']
print('7.7 Fe2(SO4)3 2 mg: Fe2O3',fe,' BaSO4 seharusnya',equiv,' selisih',fe-equiv,' rel %',(fe-equiv)/500*100)
print('  BaCl2 2mg rel %',2/500*100)
bao=m*MM['BaO']/MM['BaNO32']; print('  Ba(NO3)2 2 mg -> BaO',bao,' rel %',bao/500*100)
# Na2SO4 occluded 2 mg: sulfate as Na2SO4 instead of BaSO4
na=m; eq=m*MM['BaSO4']/MM['Na2SO4']; print('  Na2SO4 2 mg: tertimbang',na,' seharusnya BaSO4',eq,' selisih',na-eq,' rel%',(na-eq)/500*100)
# when determining Ba (not sulfate): Na2SO4 occluded adds +2 mg
# Contoh 7.8 reprecipitation
print('  reprecip: 200 mg Ni, 2% each: ',200*0.02, 200*0.02*0.02)
print()
# Contoh 7.9 TGA CaC2O4.H2O
m0=MM['CaC2O4H2O']
for k in ('CaC2O4','CaCO3','CaO'): print(f'7.9 {k} {MM[k]/m0*100:.2f} % sisa; dari 25,00 mg: {25*MM[k]/m0:.3f} mg')
print('  loss H2O',MM['H2O']/m0*100,'CO',MM['CO']/m0*100,'CO2',MM['CO2']/m0*100)
# Otak-atik: 3 % Ca still CaCO3 when weighing as CaO
f=0.03; # fraction of Ca as CaCO3
ratio=(1-f)+f*MM['CaCO3']/MM['CaO']; print('  oa 3% CaCO3: galat +',(ratio-1)*100,'%')
for f in (0.01,0.05,0.10): print('   f',f,((1-f)+f*MM['CaCO3']/MM['CaO']-1)*100)
# Contoh 7.10 washing AgCl
s=1.34e-5*MM['AgCl']*1000 # mg/L
print('7.10 AgCl s mg/L',s,' 3x20 mL loss mg',s*0.060,' rel on 0.4 g',s*0.06/400*100)
res=0.5*0.10*(0.5/20.5)**3; print('  NaNO3 0.05 mmol ->',res,'mmol, mg',res*84.99)
for n in (1,2,3): print('   n',n, 0.05*(0.5/20.5)**n*84.99,'mg')
# 1 wash with 60 mL
print('   1x60', 0.05*(0.5/60.5)*84.99)
print()
# Contoh 7.11 GF
pairs=[('Fe','Fe2O3',2,1),('S','BaSO4',1,1),('SO3','BaSO4',1,1),('Ni','NiDMG2',1,1),('P2O5','Mg2P2O7',1,1),('P','Mg2P2O7',2,1),('MgO','Mg2P2O7',2,1),('Al','AlOx3',1,1),('Al','Al2O3',2,1),('K','KBPh4',1,1),('Cl','AgCl',1,1),('Ca','CaO',1,1),('Ca','CaC2O4H2O',1,1)]
for a,p,na,npp in pairs: print(f'7.11 GF {a}/{p} = {na*MM[a]/(npp*MM[p]):.4f}')
print()
# 7.12 ukuran sampel: bijih Fe ~ 25-35 %, ingin Fe2O3 0,30 g
gf=2*MM['Fe']/MM['Fe2O3']
for pFe in (0.25,0.35): print('7.12 pFe',pFe,'sampel utk 0,30 g Fe2O3',0.30*gf/pFe)
print('  0,50 g sampel 30%: Fe2O3', 0.5*0.30/gf)
# rel error weighing 0.2 mg (two weighings) on 0.3 g
print('  0,2 mg/300 mg', 0.2/300*100)
# 7.13 campuran NaCl+KCl
mt=0.5000; mAg=1.0476
fN=MM['AgCl']/MM['NaCl']; fK=MM['AgCl']/MM['KCl']
x=(mAg-fK*mt)/(fN-fK); print('7.13 fN',fN,'fK',fK,' NaCl g',x,' KCl g',mt-x,' %NaCl',x/mt*100)
print('  perkiraan: jika semua NaCl',mt*fN,' semua KCl',mt*fK)
# otak-atik: AgCl ±0.5 mg
for dm in (0.0005,-0.0005):
    x2=(mAg+dm-fK*mt)/(fN-fK); print('  oa dAgCl',dm,' NaCl %',x2/mt*100,' delta %',(x2-x)/mt*100)
# sensitivity factor
print('  dx/dm =',1/(fN-fK))
# 7.14 Ni baja
ms=1.0045; mp=0.2153; pNi=mp*MM['Ni']/MM['NiDMG2']/ms*100; print('7.14 %Ni',pNi)
nNi=mp/MM['NiDMG2']; print('  mmol Ni',nNi*1000,' DMG stoik g',2*nNi*MM['DMG'],' mL 1% (10 g/L) stoik',2*nNi*MM['DMG']/0.010)
print('  pakai 50 % lebih -> mL',1.5*2*nNi*MM['DMG']/0.010)
# 7.15 Al 10,0 mg -> AlOx3 dan Al2O3
print('7.15 10 mg Al -> AlOx3',10*MM['AlOx3']/MM['Al'],' Al2O3',10*MM['Al2O3']/(2*MM['Al']))
print('   galat 0,2 mg relatif: oxinat',0.2/(10*MM['AlOx3']/MM['Al'])*100,' Al2O3',0.2/(10*MM['Al2O3']/(2*MM['Al']))*100)
# 7.16 kadar air beras
wc=15.8326; w1=20.8412; w2=20.1715
print('7.16 sampel',w1-wc,' air',w1-w2,' %',(w1-w2)/(w1-wc)*100)
# 7.17 CHN vitamin C
m=4.982
mCO2=m*6*MM['CO2']/MM['C6H8O6']; mH2O=m*4*MM['H2O']/MM['C6H8O6']
print('7.17 mCO2',mCO2,' mH2O',mH2O)
mCO2r=round(mCO2,3); mH2Or=round(mH2O,3)
C=mCO2r*A['C']/MM['CO2']; H=mH2Or*2*A['H']/MM['H2O']; O=m-C-H
print('  rounded',mCO2r,mH2Or,' C',C,'H',H,'O',O,' %C',C/m*100,'%H',H/m*100,'%O',O/m*100)
nC=C/A['C']; nH=H/A['H']; nO=O/A['O']; mn=min(nC,nH,nO); print('  ratio',nC/mn,nH/mn,nO/mn)
print('  teori %C',6*A['C']/MM['C6H8O6']*100,'%H',8*A['H']/MM['C6H8O6']*100)
# 7.18 CO2 ascarite batu kapur
ms=0.8000; dco2=0.3416; print('7.18 %CO2',dco2/ms*100,' %CaCO3',dco2*MM['CaCO3']/MM['CO2']/ms*100)
# 7.19 sulfat air
for c in (250,25):
    V=100/ (c*MM['BaSO4']/MM['SO4']); print('7.19 sulfat',c,'mg/L: volume utk 100 mg BaSO4 L',V)
# 7.20 silika HF
before=25.3176; after=24.8915; cr=24.8806
print('7.20 SiO2 murni',before-after,' endapan kotor',before-cr,' % kemurnian',(before-after)/(before-cr)*100)
ms=1.2500; print('  %SiO2 sampel',(before-after)/ms*100)
print('  residu',after-cr)

# ---- kuis cepat Bab 7
print('\nKUIS')
gS=A['S']/MM['BaSO4']; print('k7.1 %S',0.4000*gS/0.6000*100)
print('k7.2 RSS',(0.05-1e-5)/1e-5)
print('k7.3 SH 3^6',3**6)
print('k7.4 urea g untuk 20 mmol H+',10e-3*60.055)
print('k7.6 CaCO3 dari 50 mg',50*MM['CaCO3']/MM['CaC2O4H2O'])
Fe3O4=3*A['Fe']+4*A['O']; print('k7.7 Fe3O4',Fe3O4,' GF 2Fe3O4/3Fe2O3',2*Fe3O4/(3*MM['Fe2O3']),' P2O5 dari 0,2000 Mg2P2O7',0.2*MM['P2O5']/MM['Mg2P2O7'])
print('k7.8 NiDMG2 dari 10 mg Ni',10*MM['NiDMG2']/MM['Ni'])
print('k7.9 %C',0.2200*A['C']/MM['CO2']/0.1*100)
