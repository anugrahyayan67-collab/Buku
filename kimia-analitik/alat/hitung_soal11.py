#!/usr/bin/env python3
"""Soal Bab 11 Titrasi Kompleksometri: menghitung jawaban dan menulis bab11/_soal.txt."""
import math, os
A=dict(H=1.008,C=12.011,N=14.007,O=15.999,Na=22.990,Mg=24.305,Al=26.982,Si=28.085,P=30.974,S=32.06,Cl=35.45,
       K=39.098,Ca=40.078,Fe=55.845,Ni=58.693,Cu=63.546,Zn=65.38,Br=79.904,Ag=107.868,I=126.904,Ba=137.327,Pb=207.2,B=10.81,Mn=54.938,Sr=87.62)
def M(f):
    import re
    tot=0
    for el,n in re.findall(r'([A-Z][a-z]?)(\d*)',f): tot+=A[el]*(int(n) if n else 1)
    return tot
AgCl=M('AgCl'); AgBr=M('AgBr'); AgI=M('AgI'); BaSO4=M('BaSO4'); SO3=M('SO3'); SO4=M('SO4'); Fe2O3=M('Fe2O3'); Fe3O4=M('Fe3O4'); FeO=M('FeO')
NiDMG=M('NiC8H14N4O4'); Mg2P2O7=M('Mg2P2O7'); P2O5=M('P2O5'); MgO=M('MgO'); AlOx=M('AlC27H18N3O3'); Al2O3=M('Al2O3'); KBPh4=M('KBC24H20')
K2O=M('K2O'); CaO=M('CaO'); CaCO3=M('CaCO3'); CaC2O4H2O=M('CaC2H2O5'); CaC2O4=M('CaC2O4'); CO2=M('CO2'); H2O=M('H2O'); MgCO3=M('MgCO3')
NaCl=M('NaCl'); KCl=M('KCl'); NaBr=M('NaBr'); MgOx2=M('MgC18H12N2O2'); SiO2=M('SiO2'); BaCO3=M('BaCO3'); Mg=A['Mg']
CaSO42=M('CaSO4H4O2'); CaSO4=M('CaSO4'); Na2CO3=M('Na2CO3'); NaHCO3=M('NaHCO3'); ZnO=M('ZnO'); Zn2P2O7=M('Zn2P2O7')
Ksp=dict(AgCl=1.8e-10,BaSO4=1.1e-10,CaOx=1.7e-9,AgBr=5.0e-13,PbSO4=1.6e-8,SrSO4=3.2e-7,FeOH3=2e-39,AlOH3=3e-34)
Ka_HSO4=10**-1.99; K1ox=10**-1.250; K2ox=10**-4.266
def a2ox(h): return K1ox*K2ox/(h*h+K1ox*h+K1ox*K2ox)

def f(x,d=2):
    s=f'{x:.{d}f}'.replace('.',',')
    # pemisah ribuan spasi untuk bilangan >= 10000
    ip,_,dp=s.partition(',')
    neg=ip.startswith('-'); ip=ip.lstrip('-')
    if len(ip)>4:
        g=[]
        while len(ip)>3: g.insert(0,ip[-3:]); ip=ip[:-3]
        g.insert(0,ip); ip=' '.join(g)
    return ('−' if neg else '')+ip+(','+dp if dp else '')
SUP=str.maketrans('-0123456789','⁻⁰¹²³⁴⁵⁶⁷⁸⁹')
def e(x,d=2):
    if x==0: return '0'
    ex=math.floor(math.log10(abs(x))); m=x/10**ex
    if round(m,d-1)>=10: m/=10; ex+=1
    return f'{m:.{d-1}f}'.replace('.',',')+' × 10'+str(ex).translate(SUP)

Kw=1.0e-14
from scipy.optimize import brentq
from scipy.optimize import brentq
L=math.log10
pK=[0.0,1.5,2.00,2.69,6.13,10.37]
def alphas(pH):
    h=10**-pH; t=[]
    for n in range(7):
        pr=1
        for k in pK[:n]: pr*=10**-k
        t.append(h**(6-n)*pr)
    s=sum(t); return [x/s for x in t]
def aY(pH): return alphas(pH)[6]
lKf=dict(Mg=8.79,Ca=10.65,Sr=8.72,Ba=7.88,Mn=13.89,Fe2=14.30,Co=16.45,Ni=18.4,Cu=18.78,Zn=16.5,Cd=16.5,Hg=21.5,Pb=18.0,Al=16.4,Fe3=25.1)
def Kp(m,pH): return 10**(lKf[m]+L(aY(pH)))
def Vp(pM,Ca,Va,Cb,K):
    m=10**-pM; g=1+1/(K*m); return g*Va*(Ca-m)/(Cb+g*m)
def pMat(V,Ca,Va,Cb,K): return brentq(lambda p: Vp(p,Ca,Va,Cb,K)-V,-L(Ca)+1e-9,L(K)+20)
def aM(beta,Lf): return 1/sum(b*Lf**i for i,b in enumerate(beta))
EDTA=M('C10H14N2O8Na2')+2*H2O
S=[]
def sub(t): S.append((t,[]))
def q(text,ans,key=None): S[-1][1].append((f'@{key} [P] ' if key else '')+text+' ||| '+ans)

sub('Kompleks, kelat, dan efek kelat')
q('Bedakan ligan monodentat dan multidentat, dan berikan dua contoh masing-masing.','monodentat: satu atom donor (NH₃, CN⁻, Cl⁻, H₂O); multidentat: beberapa atom donor dan membentuk cincin kelat (etilendiamina, EDTA, oksalat, trietilentetramina)')
dG1=-2.479*math.log(10)*6.55; dG2=-2.479*math.log(10)*10.62
q('Reaksi Ni²⁺ dengan enam NH₃ mempunyai log β₆ = 8,37, sedangkan dengan tiga etilendiamina log β₃ sekitar 18,3. Hitung selisih Δ*G*° pada 25 °C dan jelaskan mengapa keduanya membentuk enam ikatan Ni–N tetapi kestabilannya sangat berbeda.', f'ΔΔ*G*° = −2,479 × 2,303 × (18,3 − 8,37) = {f(-2.479*math.log(10)*(18.3-8.37),1)} kJ/mol; efek kelat, terutama entropi (lebih sedikit partikel yang bergabung)')
r=[]
for c in (0.1,0.001):
    a=1/(1+10**8.37*(2*c)**6) ; b=1/(1+10**18.3*c**3); r.append((c,a,b))
q('Dengan tetapan soal sebelumnya (abaikan spesies antara), hitung fraksi Ni²⁺ bebas dalam NH₃ 0,20 M dibandingkan en 0,10 M, lalu dalam NH₃ 0,0020 M dibandingkan en 0,0010 M.', '; '.join(f'en {f(c,4)} M: NH₃ {e(a) if a<0.5 else f(a,2)}, en {e(b)}' for c,a,b in r),key='kelat')
lk=[4.04,3.43,2.80,1.48]; bb=[1]
for k in lk: bb.append(bb[-1]*10**k)
fr=[bb[i]*0.010**i for i in range(5)]; s=sum(fr); fr=[x/s for x in fr]
q('Dalam larutan dengan NH₃ bebas 0,0100 M, hitung fraksi Cu²⁺, Cu(NH₃)²⁺, …, Cu(NH₃)₄²⁺ (log *K*₁…*K*₄ = 4,04; 3,43; 2,80; 1,48). Apa artinya bagi titrasi Cu²⁺ dengan amonia?', ', '.join(f(x,3) for x in fr)+'; beberapa spesies hadir bersamaan, tidak ada satu kompleks yang dominan, sehingga tidak ada lompatan pCu yang tajam')
print('11.1',r)

sub('Titrasi dengan ligan anorganik (metode Liebig)')
KCN=M('KCN'); NaCN=M('NaCN')
q('Sebanyak 0,4285 g sampel yang mengandung KCN dititrasi dengan AgNO₃ 0,1000 M (metode Liebig) sampai kekeruhan pertama pada 28,74 mL. Hitung % KCN.', f'{f(28.74*0.1*2*KCN/428.5*100,2)} %')
q('Berapa mL AgNO₃ 0,0500 M diperlukan untuk menitrasi 25,00 mL NaCN 0,0800 M dengan metode Liebig? Berapa bila titrasi diteruskan sampai semua sianida mengendap sebagai AgCN?', f'{f(25*0.08/2/0.05,2)} mL (titik akhir Liebig); {f(25*0.08/0.05,2)} mL (AgCN)')
q('Mengapa titrasi Liebig dikerjakan dalam larutan basa, dan apa fungsi amonia dan KI pada perbaikan Denigès?', 'HCN (p*K*a 9,2) mudah menguap dan sangat beracun; amonia mencegah Ag[Ag(CN)₂] mengendap terlalu dini, KI memberi kekeruhan AgI kuning yang lebih jelas sebagai titik akhir')
q('Klorida dititrasi dengan Hg(NO₃)₂ membentuk HgCl₂. Mengapa titrasi ini berhasil, padahal Cl⁻ ligan monodentat? Gunakan tetapan Lampiran D.', 'log *K*₁ dan *K*₂ besar (6,74; 6,48) sedangkan *K*₃ dan *K*₄ kecil (0,85; 1,05): pembentukan berhenti tajam di HgCl₂ sehingga larutan berperilaku seolah hanya satu kompleks')

sub('EDTA: struktur, spesies, dan kompleks logam')
a8=alphas(8); a3=alphas(3)
q('Hitung fraksi H₂Y²⁻, HY³⁻, dan Y⁴⁻ pada pH 8,00.', f'H₂Y²⁻ {f(a8[4],4)}; HY³⁻ {f(a8[5],3)}; Y⁴⁻ {e(a8[6],3)}')
q('Pada pH berapa [HY³⁻] = [Y⁴⁻]? Pada pH berapa [H₂Y²⁻] = [HY³⁻]?', '10,37 dan 6,13 (p*K*a₆ dan p*K*a₅)')
m=3.7224*0.5
q('Berapa gram Na₂H₂Y·2H₂O (372,24 g/mol) untuk 500,0 mL EDTA 0,02000 M?', f'{f(0.02*0.5*372.24,4)} g')
c=0.2512/M('CaCO3')*25/250/24.35*1000
q('Sebanyak 0,2512 g CaCO₃ dilarutkan dan diencerkan menjadi 250,0 mL. Alikuot 25,00 mL memerlukan 24,35 mL EDTA. Hitung konsentrasi EDTA dan nyatakan juga sebagai mg CaCO₃ per mL titran.', f'{f(c,5)} M; {f(c*M("CaCO3"),4)} mg CaCO₃/mL',key='baku')
cz=0.1635/A['Zn']*25/250/(20.44)*1000
q('Logam seng murni 0,1635 g dilarutkan dalam HCl dan diencerkan menjadi 250,0 mL. Alikuot 25,00 mL memerlukan 20,44 mL EDTA. Hitung konsentrasi EDTA.', f'{f(cz,5)} M')
q('Mengapa larutan EDTA disimpan dalam botol polietilena?', 'EDTA perlahan melarutkan ion logam (Ca, Mg, Al) dari kaca sehingga konsentrasi efektifnya turun')
print('11.3',c,cz)


RTl=8.314462*298.15*math.log(10)/1000
q('Hitung Δ*G*° pembentukan kompleks EDTA untuk Co²⁺, Ni²⁺, Cu²⁺, dan Zn²⁺ (Tabel D.2). Berapa selisih Δ*G*° Cu–Zn, dan mengapa selisih itu tidak dapat dijelaskan dengan ukuran ion saja?', ', '.join(f'{m} {f(-RTl*lKf[m],1)}' for m in ('Co','Ni','Cu','Zn'))+f' kJ/mol; Cu − Zn = {f(-RTl*(lKf["Cu"]-lKf["Zn"]),1)} kJ/mol; Zn²⁺ (d¹⁰) tidak mendapat energi stabilisasi medan ligan, sedangkan Cu²⁺ (d⁹) mendapatnya ditambah distorsi Jahn–Teller', key='irving')
nb=5.0*1.0; nh_=5.0*0.175; nH=2*25.00*0.0200
pH2=9.24+L((nb-nH)/(nh_+nH))
q('Sebanyak 25,00 mL Zn²⁺ 0,0200 M dititrasi dengan Na₂H₂Y 0,0200 M dalam 5,0 mL bufer amonia (NH₃ 1,00 M, NH₄Cl 0,175 M, pH 10,00; p*K*a 9,24). Berapa mmol H⁺ dilepaskan sampai titik ekuivalen, dan berapa pH akhirnya? Berapa log αY⁴⁻ pada pH itu?', f'{f(nH,2)} mmol H⁺; pH {f(pH2,2)}; log αY⁴⁻ = {f(L(aY(pH2)),2)}', key='proton')
q('Mengapa larutan Na₂H₂Y·2H₂O dalam air ber-pH sekitar 4,4? Spesies apa yang dominan?', 'H₂Y²⁻ adalah amfiprotik di antara p*K*a₄ (2,69) dan p*K*a₅ (6,13); pH ≈ ½(2,69 + 6,13) = 4,4, dan H₂Y²⁻ dominan (sekitar 93 % pada pH 4–5)')
sub('Fraksi αY⁴⁻ dan tetapan pembentukan bersyarat')
q('Hitung αY⁴⁻ pada pH 7,00, 9,00, dan 11,00.', ', '.join(e(aY(p),3) for p in (7,9,11)))
q('Hitung log *K*′f NiY²⁻ dan PbY²⁻ pada pH 4,00 dan 5,00.', '; '.join(f'{mm} pH {p}: {f(lKf[mm]+L(aY(p)),2)}' for mm in ('Ni','Pb') for p in (4,5)))
pm={mm:brentq(lambda p: lKf[mm]+L(aY(p))-8,0.5,14) for mm in ('Co','Cd','Mn','Sr','Fe2')}
q('Hitung pH minimum (log *K*′f = 8) untuk titrasi Co²⁺, Cd²⁺, Mn²⁺, Fe²⁺, dan Sr²⁺.', ', '.join(f'{k.replace("Fe2","Fe²⁺")} {f(v,1)}' for k,v in pm.items()),key='phmin')
x=brentq(lambda x: x*x/(0.0050-x)-1/Kp('Mg',9),1e-12,0.005*(1-1e-9))
q('Larutan MgY²⁻ 0,0050 M dibufer pada pH 9,00. Hitung [Mg²⁺] bebas dan persen disosiasinya.', f'log *K*′ = {f(lKf["Mg"]+L(aY(9)),2)}; [Mg²⁺] = {e(x,2)} M; {f(x/0.005*100,2)} %')
q('Mengapa logam dengan muatan +3 umumnya dapat dititrasi pada pH yang lebih rendah dari logam +2?', 'muatan tinggi memberi *K*f yang jauh lebih besar (log 16–25), sehingga masih ≳ 10⁸ walaupun αY⁴⁻ sangat kecil')
print('11.4',pm)


crit=2*L((10**0.2-10**-0.2)/0.001)
rr=[]
for C_ in (5e-3,5e-4):
    need=crit-L(C_); rr.append((C_,need,brentq(lambda p: lKf['Mg']+L(aY(p))-need,6,14) if need<lKf['Mg'] else None))
q('Dengan syarat log (*K*′*C*) ≥ 6, hitung pH minimum titrasi magnesium bila *C*MgY di titik ekuivalen 5,0 × 10⁻³ M dan 5,0 × 10⁻⁴ M. Apa masalah praktis pH yang diperoleh untuk larutan yang lebih encer?', '; '.join(f'*C* {e(c_,1)} M: log *K*′ ≥ {f(nd,2)}, '+(f'pH ≥ {f(pm,2)}' if pm else f'tidak pernah tercapai (log *K*f MgY hanya {f(lKf["Mg"],2)})') for c_,nd,pm in rr)+'; magnesium yang sangat encer tidak dapat dititrasi dengan galat 0,1 % pada pH berapa pun; selain itu di atas pH sekitar 11 Mg(OH)₂ mengendap dan EBT berubah menjadi jingga', key='galat')
q('Turunkan persamaan galat titrasi (11.3) dari [M′] = [M′]ek·10^−Δ*p*M^ dan [Y′] = [M′]ek·10^Δ*p*M^. Mengapa galat sama dengan ([Y′] − [M′])/*C*?', 'EDTA total = [Y′] + [MY] dan logam total = [M′] + [MY]; kelebihan titran relatif = (EDTA total − logam total)/logam total = ([Y′] − [M′])/*C*; dengan [M′]ek = √(*C*/*K*′) diperoleh (11.3)')
sub('Kurva titrasi EDTA')
K=Kp('Mg',10)
vals=[(V,pMat(V,0.0200,25,0.0200,K)) for V in (5,12.5,24.9,25,25.1,30)]
q('Sebanyak 25,00 mL Mg²⁺ 0,0200 M dititrasi dengan EDTA 0,0200 M pada pH 10,00. Hitung pMg pada 5,00; 12,50; 24,90; 25,00; 25,10; dan 30,00 mL.', '; '.join(f'{f(V,2)} mL: {f(p,2)}' for V,p in vals),key='kurva')
K=Kp('Ca',10); v=Vp(5.0,0.01,50,0.02,K); v2=Vp(7.0,0.01,50,0.02,K)
q('Pada titrasi Contoh 11.10 (50,00 mL Ca²⁺ 0,0100 M, EDTA 0,0200 M, pH 10), pada volume berapa pCa = 5,00 dan pCa = 7,00? Berapa galat titrasinya bila titik akhir diambil di masing-masing pCa?', f'{f(v,3)} mL ({f((v-25)/25*100,2)} %); {f(v2,3)} mL ({f((v2-25)/25*100,3)} %)')
K=Kp('Zn',5.5)
q('Hitung pZn di titik ekuivalen titrasi 50,00 mL Zn²⁺ 0,00500 M dengan EDTA 0,0100 M pada pH 5,50 (tanpa ligan bantu).', f'log *K*′ = {f(L(K),2)}; pZn = {f(pMat(25,0.005,50,0.01,K),2)}')
q('Mengapa bagian kurva titrasi EDTA sebelum titik ekuivalen tidak bergantung pada pH, sedangkan bagian sesudahnya bergantung?', 'sebelum titik ekuivalen [M] ditentukan oleh logam berlebih saja; sesudahnya [M] = [MY]/(*K*′[Y′]) dan *K*′ bergantung pada αY⁴⁻')
print('11.5',vals)

sub('Pengaruh pH dan ligan bantu')
bC=[1,10**4.04,10**7.47,10**10.27,10**11.75]
a=aM(bC,0.05); KK=lKf['Cu']+L(aY(10))+L(a)
q('Hitung αCu dan log *K*″f CuY²⁻ pada pH 10,00 dengan NH₃ bebas 0,050 M (log β Cu(NH₃)ₙ²⁺ = 4,04; 7,47; 10,27; 11,75).', f'αCu = {e(a,2)}; log *K*″ = {f(KK,2)}',key='ligan')
bZ=[1,10**2.21,10**4.50,10**6.86,10**8.89]
az=aM(bZ,0.20); Kz=10**(lKf['Zn']+L(aY(10)))*az
pz=pMat(20,0.00200,20,0.00200,Kz)
q('Sebanyak 20,00 mL Zn²⁺ 0,00200 M dalam bufer pH 10,00 dengan NH₃ bebas 0,20 M dititrasi dengan EDTA 0,00200 M. Hitung pZn′ dan pZn di titik ekuivalen.', f'log αZn = {f(L(az),2)}; log *K*″ = {f(L(Kz),2)}; pZn′ = {f(pz,2)}; pZn = {f(pz-L(az),2)}')
q('Mengapa titrasi Ni²⁺, Cu²⁺, dan Zn²⁺ pada pH 10 memerlukan amonia, sedangkan titrasi Ca²⁺ tidak?', 'tanpa amonia, Ni, Cu, Zn mengendap sebagai hidroksida pada pH 10; Ca(OH)₂ cukup larut sehingga Ca tetap dalam larutan')
q('Tartrat ditambahkan pada titrasi Pb²⁺ pada pH 10. Apa fungsinya, dan apa syarat yang harus dipenuhi oleh tetapan kompleks Pb–tartrat?', 'ligan bantu untuk mencegah Pb(OH)₂; kompleksnya harus cukup kuat untuk menahan Pb dalam larutan tetapi jauh lebih lemah dari PbY sehingga *K*″ tetap ≳ 10⁸')

sub('Indikator logam')
def aIn(pH):
    h=10**-pH; k2=10**-6.3; k3=10**-11.6; return k2*k3/(h*h+h*k2+k2*k3)
q('Hitung pMg transisi EBT pada pH 9,50 dan 10,50 (log *K*f MgIn⁻ = 7,0; p*K*a₂ 6,3; p*K*a₃ 11,6).', f'{f(7+L(aIn(9.5)),2)} dan {f(7+L(aIn(10.5)),2)}')
K=Kp('Mg',10)
vt=Vp(7+L(aIn(10)),0.0100,50,0.0100,K)
q('Sebanyak 50,00 mL Mg²⁺ 0,0100 M dititrasi dengan EDTA 0,0100 M pada pH 10,00 dengan EBT. Di volume berapa warna berubah (pMg = log *K*′MgIn), dan berapa galat titrasinya?', f'pMg transisi {f(7+L(aIn(10)),2)}; {f(vt,3)} mL; galat {f((vt-50)/50*100,3)} %',key='indikator')
q('Jelaskan mengapa sedikit MgY²⁻ ditambahkan ke larutan EDTA untuk titrasi kalsium dengan EBT, dan mengapa tidak menimbulkan galat.', 'Ca menggeser Mg dari MgY (K = 72); Mg²⁺ membentuk MgIn merah dan baru dilepas di titik ekuivalen, sehingga perubahan warna tajam; MgY mengandung Mg dan Y sama banyak sehingga tidak mengubah stoikiometri')
q('Apa yang dimaksud dengan penghalangan indikator? Sebutkan tiga logam yang menghalangi EBT dan cara mengatasinya.', 'kompleks logam–indikator terlalu kuat atau terlalu lambat terurai sehingga EDTA tidak dapat merebut logamnya; Cu, Ni, Co, Fe, Al; titrasi balik atau penopengan')
q('Indikator mana yang kamu pilih untuk (a) Ca di samping Mg, (b) Bi³⁺ pada pH 1,5, (c) Mg dalam air? Jelaskan.', '(a) murexida atau kalkon pada pH 12–13 (Mg mengendap); (b) jingga xilenol (bekerja dalam asam); (c) EBT atau kalmagit pada pH 10')
print('11.7',vt)


lI=L(1/(1+10**(11.6-10)+10**(11.6+6.3-20)))
Kmg=Kp('Mg',10); Cq=0.0005; peq=0.5*(L(Kmg)-L(Cq)); pend=7.0+lI
q('Sebanyak 25,00 mL Mg²⁺ 1,00 × 10⁻³ M dititrasi dengan EDTA 1,00 × 10⁻³ M pada pH 10 memakai EBT (log *K*f MgIn 7,0; p*K*a 6,3 dan 11,6). Hitung pMg di titik ekuivalen, pMg perubahan warna, dan galat titrasi. Bandingkan dengan titrasi Mg 0,0100 M (+0,07 %).', f'pMg ek = {f(peq,2)}; pMg warna = {f(pend,2)}; Δ*p*M = {f(pend-peq,2)}; galat {f((10**(pend-peq)-10**(peq-pend))/math.sqrt(Kmg*Cq)*100,2)} %', key='ebtgalat')
q('Mengapa pengenceran sepuluh kali dapat membalik tanda galat indikator logam (dari sedikit terlambat menjadi terlalu dini)?', 'pM transisi indikator tetap (log *K*′MIn), sedangkan pM titik ekuivalen = ½(log *K*′ + p*C*) naik setengah satuan untuk setiap pengenceran sepuluh kali; titik ekuivalen bergeser melewati titik transisi')
sub('Cara titrasi: langsung, balik, penggantian, tidak langsung')
nn=(50*0.0100-21.40*0.0100)/25
q('Sebanyak 25,00 mL larutan Ni²⁺ diberi 50,00 mL EDTA 0,01000 M; kelebihannya dititrasi dengan Mg²⁺ 0,01000 M sampai 21,40 mL. Hitung [Ni²⁺] dan mg Ni per liter.', f'{f(nn,5)} M; {f(nn*A["Ni"]*1000,1)} mg/L')
al=(25*0.02000-26.80*0.01000)*Al2O3/2
q('Sebanyak 0,3412 g batuan dilebur dan dilarutkan menjadi 250,0 mL. Alikuot 25,00 mL diberi 25,00 mL EDTA 0,02000 M, didihkan, lalu kelebihannya dititrasi dengan Zn²⁺ 0,01000 M sampai 26,80 mL. Hitung % Al₂O₃ (anggap tidak ada logam lain yang bereaksi).', f'{f(al*10/341.2*100,1)} %',key='balik')
q('Sebanyak 0,1250 g amalgam dilarutkan, diberi MgY²⁻ berlebih dalam bufer pH 10, lalu Mg²⁺ yang terlepas dititrasi dengan EDTA 0,02000 M sampai 18,22 mL (EBT). Hitung % Hg. Apa nama cara titrasi ini?', f'{f(18.22*0.02*200.59/125*100,2)} %; titrasi penggantian')
po=(25*0.05-12.48*0.05)*P2O5/2
q('Fosfat dalam 0,5000 g pupuk diendapkan sebagai MgNH₄PO₄·6H₂O, disaring, dicuci, dan dilarutkan dalam HCl. Mg²⁺ dalam larutan dititrasi dengan EDTA 0,05000 M sampai 24,60 mL. Hitung % P₂O₅.', f'{f(24.60*0.05*P2O5/2/500*100,2)} %')
q('Sebanyak 100,0 mL air diberi 20,00 mL BaCl₂ 0,01500 M (dengan MgY²⁻ dalam titran). Setelah BaSO₄ mengendap, kelebihan Ba²⁺ memerlukan 11,85 mL EDTA 0,01000 M. Hitung sulfat dalam mg/L. Mengapa kation sampel harus dihilangkan dahulu?', f'{f((20*0.015-11.85*0.01)*SO4/0.1,1)} mg/L; Ca²⁺ dan Mg²⁺ sampel ikut dititrasi sebagai barium sisa')
print('11.8',nn,al*10/341.2*100)


rs=[]
for nm,Ks,lk in (('PbSO₄',1.6e-8,lKf['Pb']),('CaC₂O₄',1.7e-9,lKf['Ca']),('BaSO₄',1.1e-10,lKf['Ba'])):
    Kd=Ks*10**(lk+L(aY(10))); s_=brentq(lambda s:s*s/(0.050-s)-Kd,0,0.050*(1-1e-12)); rs.append((nm,Kd,s_))
q('Hitung tetapan pelarutan endapan oleh EDTA (*K* = *K*sp*K*′f) pada pH 10 dan kelarutan dalam EDTA 0,050 M untuk PbSO₄ (*K*sp 1,6 × 10⁻⁸), CaC₂O₄ (1,7 × 10⁻⁹), dan BaSO₄ (1,1 × 10⁻¹⁰). Endapan mana yang praktis larut habis?', '; '.join(f'{nm}: *K* = {e(Kd,2)}, *s* = {f(s_,4)} M' for nm,Kd,s_ in rs)+'; PbSO₄ dan CaC₂O₄ larut hampir habis (EDTA hampir seluruhnya terpakai), BaSO₄ hanya sebagian', key='barit')
q('Mengapa sulfat dapat ditentukan dengan melarutkan BaSO₄ dalam EDTA berlebih lalu menitrasi balik, padahal titrasi langsung Ba²⁺ dengan EDTA tidak tajam?', 'pada titrasi balik yang dititrasi adalah EDTA berlebih dengan Mg²⁺ (titik akhir EBT yang tajam); BaY²⁻ cukup stabil untuk menahan barium selama titrasi balik, dan jumlah EDTA terpakai sama dengan jumlah barium (sulfat)')
sub('Selektivitas: pengaturan pH, penopengan, dan pembukaan topeng')
q('Hitung log *K*′ BiY⁻ (log *K*f 27,8) dan PbY²⁻ pada pH 1,50. Apakah Bi³⁺ dapat dititrasi tanpa gangguan Pb²⁺ pada pH ini?', f'Bi {f(27.8+L(aY(1.5)),2)}, Pb {f(lKf["Pb"]+L(aY(1.5)),2)}; ya')
bi=15.20*0.02000*208.98; pb=7.50*0.02000*207.2
q('Sebanyak 0,5000 g paduan Bi–Pb–Sn dilarutkan dalam HNO₃ (timah tertinggal sebagai endapan asam metastanat dan disaring), lalu filtratnya diencerkan menjadi 100,0 mL. Alikuot 25,00 mL dititrasi pada pH 1,5 (jingga xilenol) dengan EDTA 0,02000 M sampai 15,20 mL; kemudian pH dinaikkan ke 5,5 dan titrasi dilanjutkan dengan tambahan 7,50 mL. Hitung % Bi, % Pb, dan % Sn (dari selisih).', f'Bi {f(bi*4/500*100,2)} %; Pb {f(pb*4/500*100,2)} %; Sn {f(100-bi*4/5-pb*4/5,1)} %',key='solder')
q('Sebanyak 50,00 mL larutan berisi Zn²⁺ dan Ca²⁺. Titrasi pada pH 10 (EBT, tanpa penopeng) memerlukan 32,40 mL EDTA 0,01000 M. Alikuot kedua diberi KCN lalu dititrasi sampai 12,15 mL. Hitung konsentrasi Zn²⁺ dan Ca²⁺.', f'Ca {f(12.15*0.01/50,6)} M; Zn {f((32.40-12.15)*0.01/50,6)} M')
q('Sebutkan zat penopeng yang cocok untuk (a) Al³⁺ pada titrasi Mg, (b) Cu²⁺ pada titrasi Ca, (c) Fe³⁺ pada titrasi kesadahan air.', '(a) fluorida atau trietanolamina; (b) sianida; (c) trietanolamina (atau sianida dengan askorbat)')
q('Mengapa formaldehida membebaskan Zn²⁺ dari Zn(CN)₄²⁻ tetapi tidak membebaskan Cu dan Ni dari kompleks sianidanya?', 'formaldehida bereaksi dengan CN⁻ bebas membentuk glikolonitril; Zn(CN)₄²⁻ labil dan relatif lemah sehingga terurai, sedangkan kompleks sianida Cu(I) dan Ni jauh lebih kuat dan tidak cukup terurai')


lHg=-(29.8+4*L(0.10)); lKHg=lKf['Hg']+L(aY(10))+lHg
q('Raksa(II) ditopengi dengan iodida berlebih (I⁻ bebas 0,10 M, log β₄ HgI₄²⁻ = 29,8) pada pH 10. Hitung log αHg dan log *K*″ HgY²⁻. Apakah Hg²⁺ ikut terhitung bila seng dititrasi dengan EDTA (log *K*′ZnY 15,98)?', f'log αHg = {f(lHg,2)}; log *K*″HgY = {f(lKHg,2)}; tidak, kompleks HgY hampir tidak terbentuk, sedangkan seng tetap dapat dititrasi', key='topeng')
q('Mengapa KCN dapat menopengi Zn²⁺ dan Ni²⁺ tetapi tidak Mg²⁺ dan Ca²⁺?', 'CN⁻ adalah ligan lunak yang terikat kuat pada logam transisi (dengan ikatan balik π), sedangkan Mg²⁺ dan Ca²⁺ adalah asam keras yang hampir tidak membentuk kompleks sianida')
sub('Kesadahan air dan penerapan lain')
tot=14.62*0.01/100*1000; ca=10.05*0.01/100*1000
q('Sebanyak 100,0 mL air memerlukan 14,62 mL EDTA 0,01000 M pada pH 10 (EBT), dan alikuot 100,0 mL lain memerlukan 10,05 mL pada pH 12,5 (murexida). Hitung kesadahan total (mg CaCO₃/L dan °dH), Ca (mg/L), dan Mg (mg/L).', f'{f(tot*100.087,1)} mg CaCO₃/L; {f(tot*100.087/17.85,2)} °dH; Ca {f(ca*40.078,1)} mg/L; Mg {f((tot-ca)*24.305,1)} mg/L',key='sadah')
q('Air dengan kesadahan 18 °dH. Nyatakan dalam mg CaCO₃/L, °fH, dan mmol/L. Termasuk golongan apa?', f'{f(18*17.85,0)} mg CaCO₃/L; {f(18*1.785,1)} °fH; {f(18*17.85/100.087,2)} mmol/L; sangat sadah')
q('Air dari contoh yang sama dididihkan 30 menit, didinginkan, disaring, dan diencerkan kembali ke volume semula; titrasinya memerlukan 7,40 mL pada pH 10 untuk 100,0 mL (soal kesadahan pertama di subbab ini). Hitung kesadahan sementara dan tetap.', f'tetap {f(7.40*0.01/100*1000*100.087,1)} mg CaCO₃/L; sementara {f((14.62-7.40)*0.01/100*1000*100.087,1)} mg CaCO₃/L')
q('Berapa mL EDTA 0,01000 M diperlukan untuk 100,0 mL air berkesadahan 85 mg CaCO₃/L?', f'{f(85/100.087*0.1/0.01,2)} mL')
q('Sebanyak 5,000 g susu bubuk diabukan, abunya dilarutkan dalam HCl dan diencerkan menjadi 100,0 mL. Alikuot 25,00 mL pada pH 12,5 (kalkon) memerlukan 15,38 mL EDTA 0,01000 M. Hitung Ca dalam mg per 100 g susu.', f'{f(15.38*0.01*40.078*4/5*100,0)} mg/100 g')
q('Mengapa pada pH 12,5 magnesium tidak ikut terhitung, padahal *K*′MgY lebih besar dari pada pH 10?', 'Mg²⁺ mengendap sebagai Mg(OH)₂ dan endapannya bereaksi sangat lambat dengan EDTA, sehingga tidak tertitrasi')
print('11.10',tot,ca)

def aG(pH):
    h=10**-pH; pk=[2.0,2.68,8.85,9.46]; t=[]
    for n in range(5):
        pr=1
        for k in pk[:n]: pr*=10**-k
        t.append(h**(4-n)*pr)
    return t[-1]/sum(t)
ge=[(p_, 10.97+L(aG(p_)), 5.21+L(aG(p_))) for p_ in (8.0,9.0,10.0)]
q('EGTA mempunyai log *K*f Ca 10,97 dan Mg 5,21; p*K*a 2,0; 2,68; 8,85; 9,46. Hitung log *K*′ CaEGTA dan MgEGTA pada pH 8, 9, dan 10. Pada pH berapa kalsium (*C* di titik ekuivalen 5 × 10⁻³ M) memenuhi syarat log (*K*′*C*) ≥ 6? Bandingkan selisih log *K*′ Ca–Mg dengan EDTA.', '; '.join(f'pH {f(p_,0)}: Ca {f(a_,2)}, Mg {f(b_,2)}' for p_,a_,b_ in ge)+f'; syarat dipenuhi di atas pH {f(brentq(lambda p:10.97+L(aG(p))+L(5e-3)-crit,5,12),1)}; selisih {f(10.97-5.21,2)} (EDTA {f(lKf["Ca"]-lKf["Mg"],2)})', key='egta')

NOTE='> Data: massa atom dari Lampiran A; log *K*f kompleks EDTA dari Tabel D.2 (25 °C, kekuatan ion 0,1 M); p*K*a EDTA 0,0; 1,5; 2,00; 2,69; 6,13; 10,37; tetapan lain dari Lampiran C dan D. EBT: p*K*a₂ 6,3, p*K*a₃ 11,6, log *K*f MgIn⁻ 7,0, CaIn⁻ 5,4. Soal bertanda **[P]** dibahas di akhir bab.'
lines=[]
for i,(t,qs) in enumerate(S):
    lines.append(f'## Subbab 11.{i+1}: {t}\n')
    if i==0: lines.append(NOTE+'\n')
    lines += qs; lines.append('')
open(os.path.join(os.path.dirname(__file__),'..','bab11','_soal.txt'),'w').write('\n'.join(lines))
print('jumlah soal',sum(len(qs) for _,qs in S))
