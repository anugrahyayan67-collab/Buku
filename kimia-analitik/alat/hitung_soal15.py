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

p1t,p2t=p('toluena',80),p('toluena',110); dHt=R*math.log(p2t/p1t)/(1/353.15-1/383.15)
q(f'Dengan persamaan Antoine, tekanan uap toluena {f(p1t,0)} mmHg pada 80,0 °C dan {f(p2t,0)} mmHg pada 110,0 °C. Hitung Δ*H*uap rata-rata dan perbandingan Trouton (*T*b 110,6 °C).', f'{f(dHt/1000,1)} kJ/mol; {f(dHt/383.75,0)} J mol⁻¹ K⁻¹, dekat 88')
q('Entropi penguapan asam asetat pada titik didihnya hanya sekitar 60 J mol⁻¹ K⁻¹, jauh di bawah 88. Jelaskan.', 'asam asetat menguap sebagian sebagai dimer berikatan hidrogen; ikatan hidrogen itu tidak putus saat menguap dan jumlah partikel di uap lebih sedikit, sehingga pertambahan ketidakteraturan lebih kecil')
q('Mengapa batu didih tidak boleh dimasukkan ke cairan yang sudah panas?', 'cairan mungkin sudah lewat-didih; inti gelembung yang tiba-tiba tersedia memicu pendidihan mendadak dan semburan')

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

dw=brentq(lambda T: 0.7*760/p('benzena',T)+0.3*760/p('toluena',T)-1,80,111); xw=0.7*760/p('benzena',dw)
q(f'Uap benzena–toluena *y*B = 0,70 didinginkan pada 1 atm. Titik embunnya {f(dw,1)} °C, ketika *p*\\*B = {f(p("benzena",dw),0)} dan *p*\\*T = {f(p("toluena",dw),0)} mmHg. Periksa bahwa jumlah fraksi mol cairan sama dengan 1 dan hitung komposisi tetes pertama.', f'*x*B = {f(xw,3)}, *x*T = {f(0.3*760/p("toluena",dw),3)}; jumlah {f(xw+0.3*760/p("toluena",dw),3)}')
pb9,pt9=p('benzena',90),p('toluena',90); x9=(760-pt9)/(pb9-pt9); y9=x9*pb9/760; V9=(0.6-x9)/(y9-x9)
q(f'Campuran benzena–toluena *z*B = 0,60 dipanaskan sampai 90,0 °C pada 1 atm (*p*\\*B = {f(pb9,0)}, *p*\\*T = {f(pt9,0)} mmHg). Hitung komposisi cairan dan uap yang setimbang, lalu fraksi mol campuran yang berada di uap.', f'*x*B = {f(x9,3)}; *y*B = {f(y9,3)}; *V*/*F* = {f(V9,2)}', key='tuas')

sub('Volatilitas relatif')
a=(0.791/0.209)/(0.6/0.4)
q('Dari tabel subbab 15.2, hitung α benzena/toluena pada *x*B = 0,60 (*y*B = 0,791).', f'α = {f(a,2)}')
ae=p('etanol',90)/p('air',90)
q('Hitung α etanol/air pada 90 °C bila larutan dianggap ideal (*p*\\* etanol 1187 mmHg, *p*\\* air 526 mmHg). Mengapa nilai nyata pada larutan etanol encer jauh lebih besar?', f'α ideal = {f(1187/526,2)}; dalam larutan encer koefisien keaktifan etanol jauh di atas 1 (penyimpangan positif), sehingga α nyata bisa lebih dari 10')
ys=[2.0*x/(1+x) for x in (0.2,0.5,0.8)]
q('Dengan α = 2,0, hitung *y* untuk *x* = 0,20; 0,50; dan 0,80.', '; '.join(f(v,3) for v in ys), key='alpha')
n=math.log(100)/math.log(1.5)
q('Berapa tahap kesetimbangan diperlukan untuk menaikkan perbandingan A/B 100 kali bila α = 1,5? Dan bila α = 1,1?', f'{f(n,1)} tahap; {f(math.log(100)/math.log(1.1),1)} tahap')

q('Hukum Raoult berlaku untuk pelarut, hukum Henry untuk zat terlarut encer. Mengapa keduanya tidak bertentangan?', 'pelarut dikelilingi molekul sejenis sehingga lingkungannya hampir seperti cairan murni (tetapan = *p*\\*); zat terlarut encer dikelilingi pelarut, sehingga kecenderungan lepasnya ditentukan interaksi dengan pelarut (tetapan *K*H ≠ *p*\\*); keduanya linear terhadap fraksi mol')
q('Bagaimana α campuran tak ideal ditentukan secara eksperimen?', 'campuran dididihkan dalam alat kesetimbangan yang mengembalikan kondensat sampai komposisi tetap, lalu uap (kondensat) dan cairan dicuplik dan dianalisis, misalnya dengan kromatografi gas; α = (*y*A/*y*B)/(*x*A/*x*B)')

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

xa,xDa=rayleigh(0.40,3.0,0.80); xb_,xDb=rayleigh(0.40,3.0,0.60)
cut=(0.40*xDb-0.20*xDa)/0.20
q('Campuran *x*₀ = 0,40 (α = 3,0) didistilasi sederhana. 20 % pertama ditampung di penampung A, 20 % berikutnya di penampung B. Hitung komposisi isi A dan isi B.', f'A: *x*D = {f(xDa,3)}; B: *x*D = {f(cut,3)}')

sub('Distilasi fraksional dan pelat teoretis')
q('Kolom Vigreux 25 cm setara 3 pelat teoretis, sedangkan kolom isian spiral 25 cm setara 15 pelat. Hitung HETP masing-masing.', f'{f(25/3,1)} cm dan {f(25/15,2)} cm')
q('Pemisahan memerlukan 12 tahap kesetimbangan termasuk labu pendidih. Berapa panjang minimum kolom dengan HETP 2,5 cm?', f'11 pelat di kolom × 2,5 = {f(11*2.5,1)} cm')
q('Mengapa kolom fraksionasi perlu diselubungi (isolasi atau selubung vakum)?', 'kehilangan panas di dinding mengembunkan uap terlalu banyak (refluks tak terkendali) atau tidak merata, sehingga kesetimbangan di setiap ketinggian terganggu dan HETP memburuk')
q('Jelaskan mengapa cairan yang turun dan uap yang naik di kolom bertukar komponen.', 'uap yang lebih panas mengembunkan komponen kurang atsirinya ke cairan, dan panas pengembunan itu menguapkan komponen atsiri dari cairan; pertukaran ini membawa sistem ke kesetimbangan di setiap ketinggian')

def langkah(Rr,xD,a,xs):
    n=0; y=xD; out=[]
    while True:
        x=y/(a-(a-1)*y); n+=1; out.append(x)
        if x<=xs or n>60: return n,out
        y=Rr/(Rr+1)*x+xD/(Rr+1)
nn,oo=langkah(4.0,0.98,2.0,0.50)
q('Distilat *x*D = 0,98 diambil dengan *R* = 4,0 pada α = 2,0. Hitung pelat demi pelat dari puncak (garis operasi dan kurva kesetimbangan) sampai cairan berkomposisi di bawah 0,50.', f'{nn} tahap: ' + '; '.join(f(v,3) for v in oo), key='operasi')
q('Tulis garis operasi bagian atas kolom untuk *R* = 4 dan *x*D = 0,95. Apa kemiringan dan titik potongnya dengan sumbu *y*?', f'*y* = 0,80*x* + 0,19; kemiringan *R*/(*R* + 1) = 0,80, titik potong *x*D/(*R* + 1) = 0,19')
q('Mengapa cairan tertahan (holdup) yang besar merugikan mikrodistilasi sampel kecil?', 'sebagian besar sampel berada di isian kolom, bukan di labu; komposisi distilat terganggu dan perolehan kembali turun karena cairan tertahan tidak pernah sampai ke penampung')

sub('Jumlah pelat minimum dan perbandingan refluks')
def fen(xD,xW,a): return math.log((xD/(1-xD))*((1-xW)/xW))/math.log(a)
def rmin(xD,xF,a): return (1/(a-1))*(xD/xF-a*(1-xD)/(1-xF))
N1=fen(0.98,0.02,2.0); Rm=rmin(0.98,0.40,2.0)
q('Campuran *x*F = 0,40 dipisahkan menjadi *x*D = 0,98 dan *x*W = 0,02 dengan α = 2,0. Hitung *N*min dan *R*min, lalu *R* kerja = 1,3 *R*min.', f'*N*min = {f(N1,1)} tahap; *R*min = {f(Rm,2)}; *R* ≈ {f(1.3*Rm,2)}', key='fenske')
q('Dengan α = 1,10, berapa *N*min untuk *x*D = 0,95 dan *x*W = 0,05? Apa artinya bagi analis yang ingin memisahkan dua isomer?', f'{f(fen(0.95,0.05,1.1),0)} tahap; terlalu banyak untuk kolom laboratorium biasa, sehingga dipilih kromatografi atau metode lain')
an=math.exp(math.log(361)/8)
q('Kolom yang tersedia hanya memberi 8 tahap pada refluks total. Berapa α minimum agar pemisahan 95/5 masih dapat dicapai?', f'α ≥ 361^(1/8) = {f(an,2)}')
q('Apa yang terjadi pada jumlah pelat yang diperlukan bila *R* diturunkan mendekati *R*min? Dan bila *R* sangat besar?', 'mendekati *R*min jumlah pelat naik tanpa batas; pada *R* sangat besar jumlah pelat mendekati *N*min (refluks total), tetapi distilat diperoleh sangat lambat')

def gil(Rr,Rm_,Nm):
    X=(Rr-Rm_)/(Rr+1); Y=0.75*(1-X**0.5668); return (Nm+Y)/(1-Y)
q(f'Untuk pemisahan *x*F = 0,40 → *x*D = 0,98, *x*W = 0,02 (α = 2,0; *N*min = {f(N1,1)}, *R*min = {f(Rm,2)}), perkirakan jumlah tahap dengan korelasi Gilliland pada *R* = 1,3 *R*min dan *R* = 2 *R*min.', f'{f(gil(1.3*Rm,Rm,N1),1)} tahap dan {f(gil(2*Rm,Rm,N1),1)} tahap')

sub('Azeotrop dan cara melampauinya')
wE=0.956; nE=wE/46.07; nW=(1-wE)/18.015
q('Hitung fraksi mol etanol dalam azeotrop 95,6 % massa dan konsentrasinya dalam % volume (ρ etanol 0,789; ρ air 0,997 g/mL; abaikan perubahan volume pencampuran).', f'*x* = {f(nE/(nE+nW),3)}; ≈ {f((95.6/0.789)/((95.6/0.789)+(4.4/0.997))*100,1)} % v/v (nilai terukur ≈ 97 % v/v pada 20 °C karena volume menyusut saat pencampuran)', key='azeotrop')
c=1.098*1000*0.2022/36.46
q('Sebanyak 25,00 mL NaOH dititrasi dengan HCl bertitik didih tetap (20,22 % massa, ρ = 1,098 g/mL) yang diencerkan 10 kali, menghabiskan 20,55 mL. Hitung konsentrasi NaOH.', f'HCl encer = {f(c/10,4)} M; NaOH = {f(c/10*20.55/25,4)} M')
q('Larutan HCl 10 % dididihkan di labu terbuka cukup lama. Apa yang tertinggal? Bagaimana bila dimulai dari HCl 30 %?', 'pada keduanya residu menuju azeotrop ± 20 % HCl: dari 10 % airnya lebih cepat pergi; dari 30 % gas HCl yang lebih cepat pergi')
q('Sebutkan tiga cara memperoleh etanol mutlak dari etanol 95 %.', 'distilasi azeotrop dengan zat ketiga (sikloheksana, benzena) yang membawa air; distilasi ekstraktif dengan glikol; pengeringan dengan penyaring molekul 3 Å (atau distilasi tekanan berubah)')

q('Berapa gram penyaring molekul 3 Å (kapasitas 20 % massa) minimum untuk mengeringkan 500 mL etanol 95,6 % massa (ρ 0,804 g/mL)?', f'air = {f(500*0.804*0.044,1)} g; penyaring ≥ {f(500*0.804*0.044/0.20,0)} g')
q('Jelaskan dengan aturan Konovalov mengapa komposisi azeotrop harus terletak di titik minimum atau maksimum kurva titik didih.', 'uap lebih kaya komponen yang penambahannya menurunkan titik didih; di titik ekstrem penambahan komponen mana pun tidak mengubah titik didih, sehingga uap tidak lebih kaya komponen mana pun (*y* = *x*)')

sub('Distilasi vakum')
def tr(TbC,P):
    Tb=TbC+273.15; return 1/(1/Tb-R/(88*Tb)*math.log(P/760))-273.15
q('Dengan aturan Trouton, perkirakan titik didih zat bertitik didih normal 300 °C pada 1,0 mmHg dan pada 10 mmHg.', f'{f(tr(300,1),0)} °C dan {f(tr(300,10),0)} °C', key='vakum')
Pn=760*math.exp(-88*(200+273.15)/R*(1/(130+273.15)-1/(473.15)))
q('Zat bertitik didih normal 200 °C harus didistilasi tanpa melebihi 130 °C. Berapa tekanan maksimum yang boleh dipakai?', f'≈ {f(Pn,0)} mmHg')
q('Mengapa distilasi vakum sering memakai kapiler udara atau pengaduk magnet?', 'mencegah lewat didih dan semburan (bumping): gelembung kecil atau pengadukan menyediakan inti pendidihan; batu didih kurang efektif di bawah vakum')

q(f'Ekstrak dalam toluena akan dipekatkan dengan penguap putar dengan suhu uap 50 °C. Dengan Antoine, *p*\\* toluena pada 50 °C = {f(p("toluena",50),0)} mmHg. Pada tekanan berapa pompa diatur, dan berapa suhu penangas serta pendingin menurut aturan selisih 20?', f'≈ {f(p("toluena",50),0)} mmHg; penangas ≈ 70 °C, pendingin ≤ 30 °C')
q('Mengapa distilasi molekuler hanya bekerja pada tekanan sangat rendah?', 'jarak tempuh rata-rata molekul gas harus lebih panjang dari jarak permukaan panas–dingin, sehingga molekul yang lepas langsung mengembun tanpa bertumbukan dan kembali; itu memerlukan tekanan di bawah sekitar 10⁻³ mmHg')

sub('Distilasi uap')
def po(T,TbC): Tb=TbC+273.15; return 760*math.exp(-88*Tb/R*(1/(T+273.15)-1/Tb))
T1=brentq(lambda T: p('air',T)+po(T,211)-760,60,100.5); p1=po(T1,211); w1=p('air',T1)
q('Nitrobenzena (*T*b 211 °C, *M* = 123,1 g/mol) didistilasi uap. Dengan aturan Trouton untuk nitrobenzena dan Antoine untuk air, campuran mendidih pada ' + f(T1,1) + ' °C, ketika *p*\\*air = ' + f(w1,0) + ' mmHg. Hitung *p*\\* nitrobenzena dan perkirakan massa nitrobenzena per gram air di distilat.', f'*p*\\* = {f(760-w1,0)} mmHg; {f((760-w1)*123.11/(w1*18.015),3)} g per g air', key='uap')
q('Mengapa distilat distilasi uap berupa dua lapisan, dan bagaimana analit diambil?', 'kedua zat tidak bercampur, sehingga setelah mengembun memisah lagi; lapisan organik dipisahkan dengan corong pisah atau dikumpulkan di tabung berskala (Clevenger), sisa yang larut dapat diekstraksi')
vol=(2.35/50.0)*100
q('Daun nilam kering 50,0 g didistilasi uap dalam alat Clevenger dan menghasilkan 1,20 mL minyak (ρ = 0,96 g/mL). Hitung kadar minyak dalam % v/b dan % b/b.', f'{f(1.20/50*100,2)} % v/b; {f(1.20*0.96/50*100,2)} % b/b')

q('Rimpang jahe 100,0 g (kadar air 85,0 %) didistilasi dalam alat Clevenger dan menghasilkan 0,42 mL minyak. Nyatakan kadar minyak dalam % v/b basah dan % v/b kering. Mengapa basis kering lebih berguna untuk membandingkan panen?', f'{f(0.42/100*100,2)} % v/b basah; {f(0.42/15.0*100,1)} % v/b kering; kadar air berubah dengan umur panen dan penyimpanan, basis kering menghilangkan pengaruh itu')
q('Sebutkan kelebihan distilasi uap langsung dibanding distilasi air untuk minyak yang mengandung ester.', 'bahan tidak terendam air mendidih sehingga hidrolisis ester dan gosong berkurang; suhu dan laju uap dapat diatur')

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

fr=1/(1+10**(9.25-10.5))
q('Berapa persen nitrogen amonia masih berbentuk NH₄⁺ (tidak atsiri) pada pH 10,5? Berapa pH minimum agar bentuk ion kurang dari 0,1 %?', f'{f((1-fr)*100,1)} %; pH ≥ {f(9.25+3,2)}')
Nt=0.540; npn=0.031; Nt2=0.540
q('Susu A: N total 0,540 %, NPN 0,031 %. Susu B: N total 0,540 %, NPN 0,148 %. Hitung protein kasar dan protein sejati (faktor 6,38) serta persen NPN terhadap N total, lalu nilailah susu B.', f'A: kasar {f(Nt*6.38,2)} %, sejati {f((Nt-npn)*6.38,2)} %, NPN {f(npn/Nt*100,1)} %; B: kasar {f(Nt*6.38,2)} %, sejati {f((Nt-0.148)*6.38,2)} %, NPN {f(0.148/Nt*100,1)} %: mencurigakan, nitrogen bukan protein ditambahkan (misalnya urea atau melamin)', key='npn')
q('Mengapa metode Dumas biasanya memberi %N sedikit lebih tinggi dari Kjeldahl untuk sampel yang sama, dan apakah Dumas dapat mendeteksi melamin?', 'pembakaran mengubah semua bentuk nitrogen, termasuk nitrat dan nitrit, menjadi N₂; Kjeldahl biasa tidak menangkapnya. Dumas tetap mengukur nitrogen total, jadi melamin juga terbaca sebagai "protein"')
q('Pada Kjeldahl, mengapa K₂SO₄ ditambahkan, dan mengapa tidak boleh berlebihan?', 'menaikkan titik didih campuran asam sehingga destruksi lebih cepat; suhu terlalu tinggi (garam berlebih) menguraikan amonium sulfat sehingga nitrogen hilang')

NOTE='> Data: tetapan Antoine (mmHg, °C): air 8,07131/1730,63/233,426; etanol 8,20417/1642,89/230,300; benzena 6,90565/1211,033/220,790; toluena 6,95464/1344,8/219,482. Aturan Trouton 88 J mol⁻¹ K⁻¹; *R* = 8,314 J mol⁻¹ K⁻¹; massa atom dari Lampiran A. Soal bertanda **[P]** dibahas di akhir bab.'
lines=[]
for i,(t,qs) in enumerate(S):
    lines.append(f'## Subbab 15.{i+1}: {t}\n')
    if i==0: lines.append(NOTE+'\n')
    lines += qs; lines.append('')
open(os.path.join(os.path.dirname(__file__),'..','bab15','_soal.txt'),'w').write('\n'.join(lines))
print('jumlah soal',sum(len(qs) for _,qs in S))
