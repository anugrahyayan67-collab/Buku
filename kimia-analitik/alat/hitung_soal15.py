#!/usr/bin/env python3
"""Soal Bab 15 Distilasi: menghitung jawaban dan menulis bab15/_soal.txt."""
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
L=math.log10; R=8.314
S=[]
def sub(t): S.append((t,[]))
def q(text,ans,key=None): S[-1][1].append((f'@{key} [P] ' if key else '')+text+' ||| '+ans)
def pc(x,d=1): return f(x*100,d)+' %'
ANT=dict(air=(8.07131,1730.63,233.426),etanol=(8.20417,1642.89,230.300),benzena=(6.90565,1211.033,220.790),toluena=(6.95464,1344.8,219.482))
def p(s,T): a,b,c=ANT[s]; return 10**(a-b/(c+T))
def CC_T(T1,P1,P2,dH): return 1/(1/T1-R/dH*math.log(P2/P1))
def CC_P(T1,P1,T2,dH): return P1*math.exp(-dH/R*(1/T2-1/T1))

sub('Tekanan uap dan titik didih')
dHe=38.6e3; T=CC_T(351.45,760,400,dHe)-273.15
q('Etanol mendidih pada 78,3 °C pada 1 atm dengan Δ*H*uap 38,6 kJ/mol. Perkirakan titik didihnya pada 400 mmHg.', f'{f(T,1)} °C')
dH=R*math.log(149.04/23.69)/(1/298.15-1/333.15)
q('Tekanan uap air 23,69 mmHg pada 25,0 °C dan 149,0 mmHg pada 60,0 °C. Hitung Δ*H*uap rata-rata dari kedua data ini dan bandingkan dengan 43,99 kJ/mol (pada 25 °C) dan 40,7 kJ/mol (pada 100 °C).', f'{f(dH/1000,1)} kJ/mol; di antara kedua nilai, karena Δ*H*uap turun dengan naiknya suhu', key='cc')
Pt=CC_P(373.15,760,394.15,40.7e3)
q('Panci presto bekerja pada suhu 121 °C. Berapa tekanan uap air pada suhu itu (Δ*H*uap 40,7 kJ/mol)? Nyatakan dalam atm.', f'{f(Pt,0)} mmHg ≈ {f(Pt/760,2)} atm (nilai terukur ≈ 2,0 atm)')
tr=88*(80.1+273.15)
q('Perkirakan Δ*H*uap benzena (*T*b 80,1 °C) dengan aturan Trouton, dan bandingkan dengan nilai terukur 30,7 kJ/mol.', f'{f(tr/1000,1)} kJ/mol; selisih ≈ {f((tr/1000-30.7)/30.7*100,0)} %')
q('Mengapa titik didih normal tidak sama dengan "suhu tertinggi yang dapat dicapai cairan"?', 'titik didih bergantung pada tekanan luar; dalam wadah bertekanan (autoklaf, panci presto) cairan dapat lebih panas tanpa mendidih, dan pada tekanan rendah mendidih lebih dingin')

sub('Hukum Raoult dan diagram suhu–komposisi')
pb,pt=p('benzena',25),p('toluena',25); x=0.30; P=x*pb+(1-x)*pt; y=x*pb/P
q(f'Pada 25 °C, *p*\\*benzena = {f(pb,1)} mmHg dan *p*\\*toluena = {f(pt,1)} mmHg. Hitung tekanan uap total dan fraksi mol benzena dalam uap di atas campuran *x*B = 0,30.', f'*P* = {f(P,1)} mmHg; *y*B = {f(y,3)}', key='raoult')
xb=brentq(lambda x: x*pb+(1-x)*pt-50,0,1)
q('Pada 25 °C, berapa fraksi mol benzena dalam cairan yang tekanan uap totalnya 50,0 mmHg?', f'*x*B = {f(xb,3)}')
Tb=brentq(lambda T: 0.7*p('benzena',T)+0.3*p('toluena',T)-760,70,120); yb=0.7*p('benzena',Tb)/760
PB,PT=p('benzena',Tb),p('toluena',Tb)
q(f'Dengan persamaan Antoine, titik gelembung campuran *x*B = 0,70 pada 1 atm adalah {f(Tb,1)} °C, ketika *p*\\*B = {f(PB,0)} dan *p*\\*T = {f(PT,0)} mmHg. Periksa bahwa tekanan totalnya 760 mmHg dan hitung *y*B.', f'0,70 × {f(PB,0)} + 0,30 × {f(PT,0)} = {f(0.7*PB+0.3*PT,0)} mmHg; *y*B = {f(yb,3)}')
q('Pada diagram *T*–*x*–*y*, apa arti daerah di antara kurva titik gelembung dan kurva titik embun?', 'daerah dua fase: cairan dan uap hidup berdampingan; komposisi masing-masing dibaca pada kedua ujung garis horizontal (tie line) di suhu itu, dan jumlah relatifnya dari aturan tuas')
q('Hukum Raoult berlaku baik untuk benzena–toluena tetapi buruk untuk aseton–kloroform. Jelaskan dari sisi interaksi molekul.', 'benzena dan toluena berinteraksi hampir sama satu sama lain seperti dengan sesamanya; aseton dan kloroform membentuk ikatan hidrogen C–H···O yang lebih kuat daripada interaksi masing-masing, sehingga tekanan parsial lebih rendah dari Raoult (penyimpangan negatif)')

sub('Volatilitas relatif')
a=(0.791/0.209)/(0.6/0.4)
q('Dari tabel subbab 15.2, hitung α benzena/toluena pada *x*B = 0,60 (*y*B = 0,791).', f'α = {f(a,2)}')
ae=p('etanol',90)/p('air',90)
q('Hitung α etanol/air pada 90 °C bila larutan dianggap ideal (*p*\\* etanol 1187 mmHg, *p*\\* air 526 mmHg). Mengapa nilai nyata pada larutan etanol encer jauh lebih besar?', f'α ideal = {f(1187/526,2)}; dalam larutan encer koefisien keaktifan etanol jauh di atas 1 (penyimpangan positif), sehingga α nyata bisa lebih dari 10')
ys=[2.0*x/(1+x) for x in (0.2,0.5,0.8)]
q('Dengan α = 2,0, hitung *y* untuk *x* = 0,20; 0,50; dan 0,80.', '; '.join(f(v,3) for v in ys), key='alpha')
n=math.log(100)/math.log(1.5)
q('Berapa tahap kesetimbangan diperlukan untuk menaikkan perbandingan A/B 100 kali bila α = 1,5? Dan bila α = 1,1?', f'{f(n,1)} tahap; {f(math.log(100)/math.log(1.1),1)} tahap')

sub('Distilasi sederhana')
def rayleigh(x0,a,fl):
    g=lambda x: (1/(a-1))*(math.log(x/x0)+a*math.log((1-x0)/(1-x)))-math.log(fl)
    x=brentq(g,1e-12,x0-1e-12); return x,(x0-fl*x)/(1-fl)
x,xD=rayleigh(0.40,3.0,0.60)
q('Campuran *x*₀ = 0,40 dengan α = 3,0 didistilasi sederhana sampai 40 % jumlah molnya tertampung (*L*/*L*₀ = 0,60). Hitung komposisi residu dan rata-rata distilat, serta persen komponen atsiri yang terambil.', f'residu *x* = {f(x,3)}; distilat *x*D = {f(xD,3)}; terambil {pc(0.4*xD/0.4)}', key='rayleigh')
x2,xD2=rayleigh(0.40,3.0,0.10)
q('Ulangi soal sebelumnya sampai 90 % tertampung. Apa yang terjadi pada perolehan kembali dan kemurnian?', f'residu *x* = {f(x2,4)}; distilat *x*D = {f(xD2,3)}; perolehan kembali naik ke {pc(0.9*xD2/0.4)}, kemurnian turun')
q('Turunkan neraca massa diferensial *L* d*x* = (*y* − *x*) d*L* untuk distilasi sederhana.', 'mol komponen atsiri di labu *Lx*; bila d*L* mol menguap dengan komposisi *y*: d(*Lx*) = *y* d*L*, sehingga *L* d*x* + *x* d*L* = *y* d*L*')
q('Kapan distilasi sederhana sudah cukup untuk keperluan analitik?', 'bila komponen yang ditinggalkan praktis tidak atsiri (α sangat besar): pelarut dari zat padat, NH₃ atau HCN dari matriks, air suling dari garam')

sub('Distilasi fraksional dan pelat teoretis')
q('Kolom Vigreux 25 cm setara 3 pelat teoretis, sedangkan kolom isian spiral 25 cm setara 15 pelat. Hitung HETP masing-masing.', f'{f(25/3,1)} cm dan {f(25/15,2)} cm')
q('Pemisahan memerlukan 12 tahap kesetimbangan termasuk labu pendidih. Berapa panjang minimum kolom dengan HETP 2,5 cm?', f'11 pelat di kolom × 2,5 = {f(11*2.5,1)} cm')
q('Mengapa kolom fraksionasi perlu diselubungi (isolasi atau selubung vakum)?', 'kehilangan panas di dinding mengembunkan uap terlalu banyak (refluks tak terkendali) atau tidak merata, sehingga kesetimbangan di setiap ketinggian terganggu dan HETP memburuk')
q('Jelaskan mengapa cairan yang turun dan uap yang naik di kolom bertukar komponen.', 'uap yang lebih panas mengembunkan komponen kurang atsirinya ke cairan, dan panas pengembunan itu menguapkan komponen atsiri dari cairan; pertukaran ini membawa sistem ke kesetimbangan di setiap ketinggian')

sub('Jumlah pelat minimum dan perbandingan refluks')
def fen(xD,xW,a): return math.log((xD/(1-xD))*((1-xW)/xW))/math.log(a)
def rmin(xD,xF,a): return (1/(a-1))*(xD/xF-a*(1-xD)/(1-xF))
N1=fen(0.98,0.02,2.0); Rm=rmin(0.98,0.40,2.0)
q('Campuran *x*F = 0,40 dipisahkan menjadi *x*D = 0,98 dan *x*W = 0,02 dengan α = 2,0. Hitung *N*min dan *R*min, lalu *R* kerja = 1,3 *R*min.', f'*N*min = {f(N1,1)} tahap; *R*min = {f(Rm,2)}; *R* ≈ {f(1.3*Rm,2)}', key='fenske')
q('Dengan α = 1,10, berapa *N*min untuk *x*D = 0,95 dan *x*W = 0,05? Apa artinya bagi analis yang ingin memisahkan dua isomer?', f'{f(fen(0.95,0.05,1.1),0)} tahap; terlalu banyak untuk kolom laboratorium biasa, sehingga dipilih kromatografi atau metode lain')
an=math.exp(math.log(361)/8)
q('Kolom yang tersedia hanya memberi 8 tahap pada refluks total. Berapa α minimum agar pemisahan 95/5 masih dapat dicapai?', f'α ≥ 361^(1/8) = {f(an,2)}')
q('Apa yang terjadi pada jumlah pelat yang diperlukan bila *R* diturunkan mendekati *R*min? Dan bila *R* sangat besar?', 'mendekati *R*min jumlah pelat naik tanpa batas; pada *R* sangat besar jumlah pelat mendekati *N*min (refluks total), tetapi distilat diperoleh sangat lambat')

sub('Azeotrop dan cara melampauinya')
wE=0.956; nE=wE/46.07; nW=(1-wE)/18.015
q('Hitung fraksi mol etanol dalam azeotrop 95,6 % massa dan konsentrasinya dalam % volume (ρ etanol 0,789; ρ air 0,997 g/mL; abaikan perubahan volume pencampuran).', f'*x* = {f(nE/(nE+nW),3)}; ≈ {f((95.6/0.789)/((95.6/0.789)+(4.4/0.997))*100,1)} % v/v (nilai terukur ≈ 97 % v/v pada 20 °C karena volume menyusut saat pencampuran)', key='azeotrop')
c=1.098*1000*0.2022/36.46
q('Sebanyak 25,00 mL NaOH dititrasi dengan HCl bertitik didih tetap (20,22 % massa, ρ = 1,098 g/mL) yang diencerkan 10 kali, menghabiskan 20,55 mL. Hitung konsentrasi NaOH.', f'HCl encer = {f(c/10,4)} M; NaOH = {f(c/10*20.55/25,4)} M')
q('Larutan HCl 10 % dididihkan di labu terbuka cukup lama. Apa yang tertinggal? Bagaimana bila dimulai dari HCl 30 %?', 'pada keduanya residu menuju azeotrop ± 20 % HCl: dari 10 % airnya lebih cepat pergi; dari 30 % gas HCl yang lebih cepat pergi')
q('Sebutkan tiga cara memperoleh etanol mutlak dari etanol 95 %.', 'distilasi azeotrop dengan zat ketiga (sikloheksana, benzena) yang membawa air; distilasi ekstraktif dengan glikol; pengeringan dengan penyaring molekul 3 Å (atau distilasi tekanan berubah)')

sub('Distilasi vakum')
def tr(TbC,P):
    Tb=TbC+273.15; return 1/(1/Tb-R/(88*Tb)*math.log(P/760))-273.15
q('Dengan aturan Trouton, perkirakan titik didih zat bertitik didih normal 300 °C pada 1,0 mmHg dan pada 10 mmHg.', f'{f(tr(300,1),0)} °C dan {f(tr(300,10),0)} °C', key='vakum')
Pn=760*math.exp(-88*(200+273.15)/R*(1/(130+273.15)-1/(473.15)))
q('Zat bertitik didih normal 200 °C harus didistilasi tanpa melebihi 130 °C. Berapa tekanan maksimum yang boleh dipakai?', f'≈ {f(Pn,0)} mmHg')
q('Mengapa distilasi vakum sering memakai kapiler udara atau pengaduk magnet?', 'mencegah lewat didih dan semburan (bumping): gelembung kecil atau pengadukan menyediakan inti pendidihan; batu didih kurang efektif di bawah vakum')

sub('Distilasi uap')
def po(T,TbC): Tb=TbC+273.15; return 760*math.exp(-88*Tb/R*(1/(T+273.15)-1/Tb))
T1=brentq(lambda T: p('air',T)+po(T,211)-760,60,100.5); p1=po(T1,211); w1=p('air',T1)
q('Nitrobenzena (*T*b 211 °C, *M* = 123,1 g/mol) didistilasi uap. Dengan aturan Trouton untuk nitrobenzena dan Antoine untuk air, campuran mendidih pada ' + f(T1,1) + ' °C, ketika *p*\\*air = ' + f(w1,0) + ' mmHg. Hitung *p*\\* nitrobenzena dan perkirakan massa nitrobenzena per gram air di distilat.', f'*p*\\* = {f(760-w1,0)} mmHg; {f((760-w1)*123.11/(w1*18.015),3)} g per g air', key='uap')
q('Mengapa distilat distilasi uap berupa dua lapisan, dan bagaimana analit diambil?', 'kedua zat tidak bercampur, sehingga setelah mengembun memisah lagi; lapisan organik dipisahkan dengan corong pisah atau dikumpulkan di tabung berskala (Clevenger), sisa yang larut dapat diekstraksi')
vol=(2.35/50.0)*100
q('Daun nilam kering 50,0 g didistilasi uap dalam alat Clevenger dan menghasilkan 1,20 mL minyak (ρ = 0,96 g/mL). Hitung kadar minyak dalam % v/b dan % b/b.', f'{f(1.20/50*100,2)} % v/b; {f(1.20*0.96/50*100,2)} % b/b')

sub('Distilasi dalam analisis: Kjeldahl, sianida, fluorida, minyak atsiri')
N=(25.60-0.20)*0.1000*14.007/1000; m=0.5000
q('Sebanyak 0,5000 g tepung kedelai dianalisis dengan Kjeldahl; titrasi memerlukan 25,60 mL HCl 0,1000 M dan blanko 0,20 mL. Hitung %N dan protein (faktor 6,25).', f'{f(N/m*100,3)} % N; protein {f(N/m*100*6.25,1)} %', key='kjeldahl')
n_exc=50.00*0.1000; back=18.40*0.1020; NH3=n_exc-back
q('Pada cara lama, amonia dari 0,8000 g pakan ditangkap dalam 50,00 mL HCl 0,1000 M, lalu kelebihan asam dititrasi dengan 18,40 mL NaOH 0,1020 M. Hitung %N.', f'NH₃ = {f(NH3,3)} mmol; {f(NH3*14.007/800*100,2)} % N')
urea=2*14.007/60.056
q('Urea (CO(NH₂)₂) ditambahkan ke pakan ternak. Berapa "protein semu" (faktor 6,25) yang dihasilkan oleh 1,00 % urea?', f'urea {pc(urea,1)} N → {f(urea*6.25,2)} % protein semu')
cn=(4.25*0.01000*2*26.02)
q('Sianida dari 500,0 mL limbah didistilasi ke dalam NaOH dan dititrasi dengan AgNO₃ 0,01000 M (cara Liebig: 2CN⁻ + Ag⁺ → Ag(CN)₂⁻), menghabiskan 4,25 mL. Hitung CN⁻ dalam mg/L.', f'CN⁻ = {f(cn,3)} mg; {f(cn/0.5,2)} mg/L')
q('Mengapa nitrogen nitrat tidak terukur pada Kjeldahl biasa, dan bagaimana mengatasinya?', 'nitrat tidak tereduksi menjadi NH₄⁺ (sebagian hilang sebagai oksida nitrogen) dalam H₂SO₄ panas; tambahkan asam salisilat dan tiosulfat (atau paduan Devarda) untuk mereduksinya lebih dulu')

NOTE='> Data: tetapan Antoine (mmHg, °C): air 8,07131/1730,63/233,426; etanol 8,20417/1642,89/230,300; benzena 6,90565/1211,033/220,790; toluena 6,95464/1344,8/219,482. Aturan Trouton 88 J mol⁻¹ K⁻¹; *R* = 8,314 J mol⁻¹ K⁻¹; massa atom dari Lampiran A. Soal bertanda **[P]** dibahas di akhir bab.'
lines=[]
for i,(t,qs) in enumerate(S):
    lines.append(f'## Subbab 15.{i+1}: {t}\n')
    if i==0: lines.append(NOTE+'\n')
    lines += qs; lines.append('')
open(os.path.join(os.path.dirname(__file__),'..','bab15','_soal.txt'),'w').write('\n'.join(lines))
print('jumlah soal',sum(len(qs) for _,qs in S))
