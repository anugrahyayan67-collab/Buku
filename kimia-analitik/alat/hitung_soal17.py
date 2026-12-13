#!/usr/bin/env python3
"""Soal Bab 17 Pertukaran Ion dan Membran: menghitung jawaban dan menulis bab17/_soal.txt."""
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
from math import comb
L=math.log10
S=[]
def sub(t): S.append((t,[]))
def q(text,ans,key=None): S[-1][1].append((f'@{key} [P] ' if key else '')+text+' ||| '+ans)
def pc(x,d=1): return f(x*100,d)+' %'
def qn(D,Va,Vo,n=1): return (Va/(Va+D*Vo))**n
S=[]
def sub(t): S.append((t,[]))
def q(text,ans,key=None): S[-1][1].append((f'@{key} [P] ' if key else '')+text+' ||| '+ans)
def pc(x,d=1): return f(x*100,d)+' %'
Rg=0.083145; T=298.15; Fa=96485

sub('Resin penukar ion: struktur dan kapasitas')
cap=75.40*0.1200/2.000
q('Sebanyak 2,000 g resin penukar kation kering bentuk H⁺ dielusi dengan NaCl berlebih; eluatnya memerlukan 75,40 mL NaOH 0,1200 M. Hitung kapasitas resin (meq/g) dan massa Cu²⁺ maksimum yang dapat ditahan 1,000 g resin.', f'{f(cap,3)} meq/g; {f(cap/2*A["Cu"],0)} mg Cu²⁺', key='kapasitas')
nS=96/104.15; cap4=1000*nS/(100+nS*80.06)
q('Hitung kapasitas teoretis (meq/g) resin polistirena tersulfonasi dengan 4 % DVB, bila setiap cincin stirena membawa satu gugus –SO₃H dan cincin DVB tidak.', f'{f(cap4,2)} meq/g')
q('Kolom berisi 10,0 mL resin dengan kapasitas 1,9 meq/mL. Berapa mL larutan CuSO₄ 0,020 M yang dapat dilewatkan sebelum resin jenuh (anggap penahanan sempurna)?', f'{f(10*1.9/(0.020*2),0)} mL')
q('Mengapa resin penukar kation asam kuat dapat dipakai pada semua pH, sedangkan resin asam lemah tidak?', 'gugus sulfonat (asam kuat) selalu terion; gugus karboksilat hanya terion di atas pH ≈ 5–6, sehingga kapasitasnya bergantung pada pH')

rw=[]
for pH in (4.5,5.5,6.5):
    rw.append(f'pH {f(pH,1)}: {f(3.5/(1+10**(5.8-pH)),2)} meq/mL')
q('Resin karboksilat berkapasitas total 3,5 meq/mL dengan p*K*a semu 5,8. Hitung kapasitas efektif pada pH 4,5; 5,5; dan 6,5. Mengapa resin ini mudah diregenerasi dengan asam?', '; '.join(rw)+'; gugus –COOH tidak terion, H⁺ adalah ion yang paling disukai sehingga asam sedikit berlebih sudah cukup')
q('Mengapa resin kelat iminodiasetat menahan Cu²⁺ jauh lebih kuat daripada Ca²⁺, padahal muatannya sama?', 'ikatannya kompleks koordinasi, bukan tarikan elektrostatik semata; selektivitas mengikuti tetapan pembentukan kompleks (Cu jauh lebih besar dari Ca), seperti EDTA')

sub('Kesetimbangan pertukaran ion dan selektivitas')
r=1.45*0.050/0.050; yK=r/(1+r)
q('Resin sulfonat disetimbangkan dengan larutan berisi KCl 0,050 M dan NaCl 0,050 M dalam jumlah besar sehingga komposisi larutan tidak berubah. Dengan *K*ᴷ_Na = 1,45, berapa fraksi gugus resin yang ditempati K⁺?', f'[K]r/[Na]r = {f(r,2)}; fraksi K⁺ = {f(yK,3)}', key='selektivitas')
q('Ion La³⁺ renik memiliki *D*v = 2000 pada HCl 0,20 M. Hitung *D*v pada HCl 1,0 M.', f'{f(2000*0.2**3,0)}')
q('Urutkan kekuatan penahanan pada resin sulfonat: Li⁺, Na⁺, K⁺, Mg²⁺, Ca²⁺, Ba²⁺, La³⁺. Jelaskan aturannya.', 'La³⁺ > Ba²⁺ > Ca²⁺ > Mg²⁺ > K⁺ > Na⁺ > Li⁺: muatan lebih besar lebih kuat; untuk muatan sama, jari-jari terhidrasi lebih kecil lebih kuat')
q('Mengapa *K*ᴬ_B disebut koefisien selektivitas, bukan tetapan kesetimbangan?', 'nilainya berubah dengan komposisi resin (fraksi A dan B di resin), kekuatan ion, dan derajat pengembangan, karena dinyatakan dengan konsentrasi, bukan keaktifan')

from scipy.optimize import brentq as _bq
def _y(K,Q,C,x):
    r=K*(Q/C)*x/(1-x)**2; return _bq(lambda y: y/(1-y)**2-r,1e-12,1-1e-12)
ya=_y(2.6,1.9,0.0050,0.20); yb=_y(2.6,1.9,0.50,0.20)
q('Dengan persamaan (17.3), *K*ᶜᵃ_Na = 2,6, dan *Q* = 1,9 eq/L, hitung fraksi resin yang ditempati Ca²⁺ bila larutan memiliki *x* = 0,20 pada normalitas total 0,0050 eq/L dan 0,50 eq/L. Jelaskan perbedaannya.', f'*y* = {f(ya,3)} dan {f(yb,3)}; larutan encer (*Q*/*C* besar) memihak ion bermuatan dua (elektroselektivitas)', key='isoterm')
q('Mengapa fraksi resin *y* yang ditempati satu ion tidak bergantung pada konsentrasi total pada pertukaran dua ion bermuatan satu (misalnya Na⁺–K⁺)?', 'untuk dua ion bermuatan sama, faktor *Q*/*C* tidak muncul: *y*/(1 − *y*) = *K x*/(1 − *x*); hanya pertukaran ion bermuatan berbeda yang peka terhadap pengenceran')

sub('Pemisahan dan pemekatan dengan pertukaran ion')
KLi=0.85/1.27; KNa=2.0/1.27
VLi=KLi*1.8/0.15*8.0; VNa=KNa*1.8/0.15*8.0
q('Kolom berisi 8,0 mL resin sulfonat (*Q* = 1,8 meq/mL) dielusi dengan HCl 0,15 M. Dengan selektivitas relatif Li⁺ 0,85, H⁺ 1,27, Na⁺ 2,0, hitung *D*v dan volume retensi Li⁺ dan Na⁺.', f'Li⁺: *D*v = {f(KLi*1.8/0.15,1)}, *V*R = {f(VLi,0)} mL; Na⁺: *D*v = {f(KNa*1.8/0.15,1)}, *V*R = {f(VNa,0)} mL', key='retensi')
meq=18.65*0.1000; cl=meq/25.00*1000
q('Sebanyak 25,00 mL air dilewatkan resin bentuk H⁺; eluat dan air bilasan memerlukan 18,65 mL NaOH 0,1000 M. Hitung kation total (meq/L) dan nyatakan sebagai mg/L NaCl.', f'{f(cl,1)} meq/L; {f(cl*NaCl,0)} mg/L NaCl', key='garam')
ktk=12.40*0.0500/5.00*100
q('Tanah 5,00 g dijenuhkan dengan NH₄⁺, dicuci dari kelebihan NH₄⁺, lalu NH₄⁺ yang terikat dipindahkan dengan KCl dan didistilasi seperti Kjeldahl ke asam borat, dan dititrasi dengan 12,40 mL HCl 0,0500 M. Hitung kapasitas tukar kation tanah dalam cmol(+)/kg.', f'{f(ktk,1)} cmol(+)/kg')
q('Dalam HCl 9 M, Fe(III), Co(II), dan Zn(II) ditahan resin anion, sedangkan Ni(II) tidak. Jelaskan, dan bagaimana ketiga logam itu dielusi satu per satu?', 'Fe, Co, Zn membentuk kompleks klorida bermuatan negatif (FeCl₄⁻, CoCl₄²⁻, ZnCl₄²⁻); Ni tidak. Dengan menurunkan [HCl] bertahap, kompleks terurai: Co keluar pada HCl ≈ 4 M, Fe pada ≈ 0,5 M, Zn pada HCl sangat encer')

ktk=12.85*0.1000/5.00*100
q('Sebanyak 5,00 g tanah dijenuhkan dengan NH₄⁺, dibilas etanol, lalu NH₄⁺ diusir dengan KCl, didistilasi, ditampung dalam asam borat, dan dititrasi dengan HCl 0,1000 M sampai 12,85 mL. Hitung KTK dalam cmol(+)/kg. Mengapa pH larutan penjenuh harus dicantumkan?', f'{f(ktk,1)} cmol(+)/kg; sebagian muatan tanah (bahan organik, tepi lempung) bergantung pada pH', key='ktk')
vol=1.5*1.9/(2*25/40.078+2*8/24.305)
q('Kolom 1,5 mL resin sulfonat (1,9 meq/mL) dipakai memekatkan Pb²⁺ dari air yang mengandung Ca²⁺ 25 mg/L dan Mg²⁺ 8 mg/L. Setelah berapa liter kapasitas habis oleh Ca²⁺ dan Mg²⁺? Usulkan resin yang lebih tepat.', f'{f(vol,2)} L; resin kelat iminodiasetat, yang menahan Pb²⁺ jauh lebih kuat daripada Ca²⁺ dan Mg²⁺')

sub('Pelunakan dan deionisasi air')
h=180/CaCO3*2; Vw=15*2.0*1000/h
q('Pelunak berisi 15 L resin (2,0 eq/L) dipakai untuk air berkesadahan 180 mg/L CaCO₃. Rumah tangga memakai 600 L per hari. Setelah berapa hari resin harus diregenerasi?', f'{f(h,3)} meq/L; {f(Vw,0)} L; {f(Vw/600,1)} hari', key='pelunak')
k=0.0551+1.0e-3*(50.1+76.3)
q('Air murni (0,0551 µS/cm) tercemar NaCl 1,0 × 10⁻⁶ M. Hitung konduktivitas dan resistivitasnya (λ Na⁺ 50,1; Cl⁻ 76,3 S cm² mol⁻¹).', f'{f(k,3)} µS/cm; {f(1/k,2)} MΩ cm')
hm=24/A['Mg']*2+60/A['Ca']*2
q('Air mengandung Ca²⁺ 60 mg/L dan Mg²⁺ 24 mg/L. Nyatakan kesadahan totalnya dalam meq/L dan mg/L CaCO₃.', f'{f(hm,2)} meq/L; {f(hm*CaCO3/2,0)} mg/L CaCO₃')
q('Mengapa deionisasi unggun campuran menghasilkan air lebih murni daripada dua kolom kation dan anion yang dipasang berurutan?', 'dalam unggun campuran H⁺ dan OH⁻ yang dilepas langsung bergabung menjadi air, sehingga tidak menumpuk dan menghambat pertukaran; air melewati banyak pasangan tahap kation–anion berselang-seling')

q('Air hasil unggun campuran dibiarkan terbuka sampai setimbang dengan udara yang *p*CO₂-nya 8,4 × 10⁻⁴ atm (ruang berventilasi buruk). Dengan *K*H = 0,034 M/atm dan *K*a1 = 4,45 × 10⁻⁷, hitung pH dan resistivitasnya (λ H⁺ 349,8; HCO₃⁻ 44,5 S cm² mol⁻¹).', f'[H⁺] = {e(math.sqrt(4.45e-7*0.034*8.4e-4),2)} M, pH {f(-L(math.sqrt(4.45e-7*0.034*8.4e-4)),2)}; resistivitas {f(1/(math.sqrt(4.45e-7*0.034*8.4e-4)*1e3*394.3),2)} MΩ cm')
q('Mengapa silika, bukan daya hantar, yang dipantau untuk mendeteksi kebocoran pertama unggun deionisasi?', 'silikat adalah anion yang paling lemah ditahan resin basa kuat dan sedikit terion, sehingga bocor lebih dulu tanpa menaikkan daya hantar secara berarti')

sub('Pemisahan berdasarkan ukuran: dialisis dan eksklusi ukuran')
fd=(2.0/202)**2
q('Sebanyak 2,0 mL protein dalam (NH₄)₂SO₄ 1,0 M didialisis dua kali terhadap 200 mL penyangga. Hitung [(NH₄)₂SO₄] akhir. Berapa kali penggantian diperlukan agar di bawah 1 µM?', f'{e(fd,2)} M; 3 kali ({e((2.0/202)**3,2)} M)', key='dialisis')
q('Pada kolom eksklusi ukuran dengan *V*₀ = 7,5 mL dan *V*i = 15,0 mL, dua protein keluar pada 9,0 mL dan 13,5 mL. Hitung *K*SEC masing-masing.', f'{f((9-7.5)/15,2)} dan {f((13.5-7.5)/15,2)}')
lm=math.log10(150000)+(13-10)/6*(math.log10(15000)-math.log10(150000))
q('Baku protein 150 kDa keluar pada 10,0 mL dan 15 kDa pada 16,0 mL. Anggap log *M* linear terhadap *V*e. Perkirakan massa molar protein yang keluar pada 13,0 mL.', f'≈ {f(10**lm/1000,0)} kDa')
q('Mengapa zat yang keluar setelah *V*₀ + *V*i pada kromatografi eksklusi ukuran menandakan masalah?', 'pada eksklusi ukuran murni tidak ada zat yang keluar setelah *V*₀ + *V*i; keterlambatan berarti ada penyerapan atau interaksi ionik dengan bahan kolom')

b_=(L(66500)-L(17000))/(0.62-0.34); a_=L(66500)+b_*0.34; Ku=(15.2-7.5)/14.0
q('Kolom SEC (*V*₀ = 7,5 mL, *V*i = 14,0 mL) dikalibrasi dengan albumin serum sapi (66,5 kDa, *K*SEC = 0,34) dan mioglobin (17,0 kDa, *K*SEC = 0,62). Taksir massa molar protein globular yang keluar pada 15,2 mL.', f'*K*SEC = {f(Ku,3)}; log *M* = {f(a_,2)} − {f(b_,2)}*K*; *M* ≈ {f(10**(a_-b_*Ku)/1000,0)} kDa', key='sec')
q('Mengapa protein yang memanjang keluar lebih awal dari kolom SEC daripada protein globular bermassa sama?', 'kolom memilah menurut volume hidrodinamik; molekul memanjang menyapu volume lebih besar sehingga lebih sedikit pori yang dapat dimasukinya')
q('Dialisis larutan protein bermuatan negatif terhadap air murni menggeser pH dan kekuatan ion di dalam kantong. Jelaskan dengan efek Donnan.', 'protein bermuatan yang tertahan menahan kation lawannya di dalam kantong; ion bergerak tidak terdistribusi sama di kedua sisi, sehingga komposisi ion di dalam berbeda dari luar')

sub('Membran: jenis dan gaya dorong')
J=3.6/0.020/1.5
q('Membran ultrafiltrasi seluas 0,020 m² menghasilkan 3,6 L permeat dalam 1,5 jam pada Δ*P* = 2,0 bar. Hitung fluks dan permeabilitas *L*p.', f'{f(J,0)} L m⁻² h⁻¹; {f(J/2,0)} L m⁻² h⁻¹ bar⁻¹')
q('Umpan mengandung NaCl 800 mg/L dan permeat 6 mg/L. Hitung rejeksi.', f'{f(1-6/800,4)} ({pc(1-6/800,2)})')
q('Membran RO dengan *L*p = 1,5 L m⁻² h⁻¹ bar⁻¹ bekerja pada Δ*P* = 60 bar, dengan Δπ rata-rata 45 bar. Hitung fluksnya. Bagaimana fluks bila Δ*P* diturunkan menjadi 45 bar?', f'{f(1.5*15,1)} L m⁻² h⁻¹; nol')
q('Sebutkan gaya dorong untuk ultrafiltrasi, dialisis, dan elektrodialisis.', 'beda tekanan; beda konsentrasi; beda potensial listrik')

J_=30/1000/3600; fp=math.exp(J_/1.5e-5); cm_=5+(150-5)*fp
q('Membran NF menghasilkan permeat 5 mg/L dari umpan 150 mg/L pada fluks 30 LMH; *k* = 1,5 × 10⁻⁵ m/s. Hitung faktor polarisasi, konsentrasi di permukaan, rejeksi semu, dan rejeksi sejati. Apa yang terjadi bila fluks dinaikkan menjadi 60 LMH dengan *k* tetap?', f'exp(*J*/*k*) = {f(fp,2)}; *c*m = {f(cm_,0)} mg/L; semu {f(1-5/150,3)}, sejati {f(1-5/cm_,3)}; pada 60 LMH faktornya {f(fp**2,2)} (dikuadratkan)', key='polar')
q('Mengapa menaikkan kecepatan aliran silang memperbaiki kinerja membran tetapi menaikkan tekanan saja tidak selalu?', 'aliran silang menipiskan lapisan batas dan menaikkan *k*; tekanan menaikkan fluks yang justru memperparah polarisasi secara eksponensial')

sub('Mikrofiltrasi, ultrafiltrasi, dan nanofiltrasi')
cr=0.20*25**0.995; rec=(1/25)**0.005
q('Sebanyak 250 mL larutan protein 0,20 mg/mL dipekatkan dengan ultrafiltrasi menjadi 10 mL (rejeksi 0,995). Hitung konsentrasi akhir dan perolehan kembali.', f'{f(cr,2)} mg/mL; {pc(rec,1)}', key='uf')
q('Pada diafiltrasi dengan volume tetap, konsentrasi garam yang tidak ditahan (*R* = 0) turun menurut exp(−*N*), dengan *N* jumlah diavolume. Berapa diavolume untuk membuang 99,9 % garam?', f'*N* = ln 1000 = {f(math.log(1000),1)}')
q('Mengapa nanofiltrasi dapat melunakkan air tanpa membuang sebagian besar NaCl?', 'NF menahan ion bermuatan dua (Ca²⁺, Mg²⁺, SO₄²⁻) karena ukuran dan muatan permukaan membran (eksklusi Donnan lebih kuat untuk ion bermuatan dua), sedangkan Na⁺ dan Cl⁻ sebagian besar lolos')

q('Larutan 20 mL protein dalam NaCl 0,15 M didiafiltrasi pada volume tetap. Rejeksi NaCl 0,05 dan rejeksi protein 0,995. Berapa diavolume agar NaCl turun di bawah 1 mM, dan berapa perolehan protein?', f'*N* = ln(150)/0,95 = {f(math.log(150)/0.95,2)}, jadi 6 diavolume; NaCl {f(150*math.exp(-6*0.95),2)} mM; protein {pc(math.exp(-6*0.005),1)}', key='diaf')
q('Pemekatan dengan ultrafiltrasi lalu diafiltrasi sering dilakukan berurutan. Mengapa diafiltrasi biasanya dilakukan setelah volume diperkecil, bukan sebelumnya?', 'volume retentat yang kecil berarti satu diavolume memerlukan penyangga lebih sedikit dan waktu lebih singkat untuk penurunan garam yang sama')

sub('Osmosis balik')
c=4.0/NaCl; p0=2*c*Rg*T
q('Air payau NaCl 4000 mg/L diolah dengan RO pada perolehan air 75 %. Hitung tekanan osmotik umpan dan konsentrat, dan tekanan minimum yang diperlukan (anggap rejeksi sempurna).', f'umpan {f(p0,2)} bar; konsentrat (4 kali pekat) {f(4*p0,1)} bar; tekanan harus > {f(4*p0,1)} bar', key='ro')
q('Dengan koefisien osmotik 0,90, berapa tekanan osmotik air laut setara NaCl 35 g/L pada 25 °C?', f'{f(0.90*2*35/NaCl*Rg*T,1)} bar')
q('Hitung tekanan osmotik larutan glukosa 0,30 M dan NaCl 0,15 M pada 25 °C. Apa artinya untuk cairan infus?', f'keduanya {f(0.30*Rg*T,2)} bar (0,30 osmol/L); larutan setara isotonik dengan darah (≈ 0,29–0,30 osmol/L)')
q('Mengapa membran RO tidak dapat menahan CO₂ dan NH₃ dengan baik?', 'keduanya molekul netral kecil yang larut dan berdifusi dalam lapisan poliamida seperti air; mekanisme difusi–larutan menahan ion terhidrasi, bukan molekul netral kecil')

pi5=2*5.0/58.44*0.08314*298.15
rr=[]
for dP in (15,25):
    Jw=1.2*(dP-pi5); rr.append(f'{dP} bar: *J*w = {f(Jw,1)} LMH, *c*p = {f(0.10*5000/Jw,0)} mg/L')
q('Membran RO (*A* = 1,2 L m⁻² h⁻¹ bar⁻¹; *B* = 0,10 L m⁻² h⁻¹) mengolah air payau NaCl 5,0 g/L. Hitung π umpan, lalu fluks dan konsentrasi permeat pada 15 dan 25 bar.', f'π = {f(pi5,2)} bar; '+'; '.join(rr), key='rotekanan')
q('Air tanah dipekatkan oleh RO dengan perolehan 80 %. Berapa faktor pemekatan konsentrat? Bila umpan berisi Ca²⁺ 1,5 × 10⁻³ M dan SO₄²⁻ 2,0 × 10⁻³ M, apakah CaSO₄ (*K*sp ≈ 2,4 × 10⁻⁵, abaikan koefisien keaktifan) melewati jenuh di konsentrat?', f'faktor {f(1/(1-0.8),1)}; hasil kali ion = {e(1.5e-3*5*2.0e-3*5,2)}, melewati *K*sp, berisiko kerak')
q('Mengapa permeat RO yang pertama keluar setelah instalasi dihidupkan kembali sebaiknya dibuang?', 'selama berhenti, garam terus berdifusi melalui membran tanpa aliran air yang mengencerkannya; permeat awal lebih asin')

sub('Elektrodialisis dan membran penukar ion')
I=Fa*(500/3600)*0.036/(50*0.85)
q('Air payau NaCl 0,040 M diturunkan menjadi 0,004 M dengan laju 0,50 m³/jam, memakai 50 pasangan sel dengan efisiensi arus 85 %. Hitung arus.', f'{f(I,1)} A', key='ed')
X=3.0; c=0.050; clm=(-X+math.sqrt(X*X+4*c*c))/2
q('Membran penukar kation dengan muatan tetap 3,0 M direndam dalam NaCl 0,050 M. Hitung [Cl⁻] di dalam membran dan faktor eksklusinya.', f'{e(clm,2)} M; {f(c/clm,0)} kali lebih encer')
q('Mengapa NaOH dari sel membran klor-alkali hampir bebas klorida?', 'membran perfluorosulfonat bermuatan negatif meloloskan Na⁺ dari ruang anode tetapi menolak Cl⁻ (eksklusi Donnan), dan menahan OH⁻ di ruang katode')

q('Tumpukan elektrodialisis 150 pasangan sel menawarkan 2,0 m³/jam air dari 0,040 M menjadi 0,010 M NaCl dengan efisiensi arus 0,88 dan tegangan 0,9 V per pasangan sel. Hitung arus, daya, dan energi per m³.', f'*I* = {f(96485*(2000/3600)*0.030/(150*0.88),1)} A; daya {f(96485*(2000/3600)*0.030/(150*0.88)*150*0.9/1000,2)} kW; {f(96485*(2000/3600)*0.030/(150*0.88)*150*0.9/1000/2,2)} kWh/m³')
q('Apa yang terjadi bila elektrodialisis dijalankan di atas rapat arus batas, dan bagaimana elektrodeionisasi memanfaatkan gejala yang sama?', 'ion di permukaan membran sisi diluat habis; arus dibawa H⁺ dan OH⁻ dari penguraian air, pH bergeser, kerak dapat terbentuk; EDI memakai H⁺ dan OH⁻ itu untuk terus meregenerasi resin di bilik diluat')

sub('Membran dalam analisis dan industri')
q('Eluen kromatografi anion NaOH 20 mM diubah supresor menjadi air. Hitung konduktivitas eluen sebelum supresor (λ Na⁺ 50,1; OH⁻ 198,6) dan bandingkan dengan air murni (0,055 µS/cm).', f'{f(20*(50.1+198.6),0)} µS/cm; turun sekitar {e(20*(50.1+198.6)/0.055,1)} kali')
q('Fraksi amonia dalam bentuk NH₃ (p*K*a NH₄⁺ 9,25) pada pH 11,00 dan pada pH 8,00. Apa artinya untuk elektrode difusi gas amonia?', f'pH 11: {f(1/(1+10**(9.25-11)),3)}; pH 8: {f(1/(1+10**(9.25-8)),3)}; sampel harus dibasakan (pH > 11) agar hampir semua amonium menjadi NH₃ yang dapat menembus membran')
q('Mengapa ultrafiltrasi plasma dipakai untuk mengukur kadar obat "bebas", bukan kadar total?', 'protein plasma (albumin) dan obat yang terikat padanya ditahan membran; hanya obat bebas yang lolos ke ultrafiltrat, dan fraksi bebas inilah yang aktif secara farmakologis')

q('Plasma mengandung asam valproat total 80 µg/mL; ultrafiltrat mengandung 7,2 µg/mL. Uji larutan baku dalam penyangga memberi perolehan filtrat 90 %. Hitung fraksi bebas sebelum dan sesudah koreksi penyerapan membran.', f'tanpa koreksi {pc(7.2/80,1)}; terkoreksi {pc(7.2/0.90/80,1)}', key='bebas')
q('Alat TDS membaca 35 mg/L pada air isi ulang. Apa yang dapat dan tidak dapat disimpulkan?', 'garam terlarut rendah, membran RO menahan ion; tidak ada informasi tentang mikroba, pestisida, atau logam renik yang terlalu sedikit untuk mengubah daya hantar')

NOTE='> Data: selektivitas relatif resin sulfonat X8 (tipikal): Li⁺ 0,85; H⁺ 1,27; Na⁺ 2,0; K⁺ 2,9. *R* = 0,08314 L bar mol⁻¹ K⁻¹; *F* = 96 485 C/mol; suhu 25 °C bila tidak disebut. Soal bertanda **[P]** dibahas di akhir bab.'
lines=[]
for i,(t,qs) in enumerate(S):
    lines.append(f'## Subbab 17.{i+1}: {t}\n')
    if i==0: lines.append(NOTE+'\n')
    lines += qs; lines.append('')
open(os.path.join(os.path.dirname(__file__),'..','bab17','_soal.txt'),'w').write('\n'.join(lines))
print('jumlah soal',sum(len(qs) for _,qs in S))
