#!/usr/bin/env python3
"""Soal Bab 8 Dasar Titrimetri: menghitung jawaban dan menulis bab07/_soal.txt."""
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
def pH_sa(Ca,Va,Cb,Vb):
    D=(Ca*Va-Cb*Vb)/(Va+Vb); h=(D+math.sqrt(D*D+4*Kw))/2; return -math.log10(h)
def V_at_pH(Ca,Va,Cb,pH):
    return brentq(lambda v: pH_sa(Ca,Va,Cb,v)-pH, 0, 3*Ca*Va/Cb)
def pH_wa(Ca,Va,Ka,Cb,v):
    def g(p):
        h=10**-p; Vt=Va+v
        return Cb*v/Vt+h-Kw/h-(Ca*Va/Vt)*Ka/(Ka+h)
    return brentq(g,0,14)
KHP=M('KC8H5O4'); HOAc=M('C2H4O2'); NaCl=M('NaCl'); Tris=M('C4H11NO3'); H2Ox2=M('C2H6O6'); MgOH2=M('MgO2H2'); EtOAc=M('C4H8O2')
Fe=A['Fe']; Cl=A['Cl']; N=A['N']; Ca=A['Ca']

S=[]
def sub(t): S.append((t,[]))
def q(text,ans,key=None):
    S[-1][1].append((f'@{key} [P] ' if key else '')+text+' ||| '+ans)

# ---------------- 8.1
sub('Gagasan titrasi')
n=20.35*0.1012; mgml=n*HOAc/2.5
q('Sebanyak 10,00 mL cuka diencerkan menjadi 100,0 mL. Alikuot 25,00 mL memerlukan 20,35 mL NaOH 0,1012 M. Hitung kadar asam asetat dalam cuka (% b/v).', f'{f(mgml/10,2)} % b/v')
q('Sampel air 100,0 mL memerlukan 8,42 mL AgNO₃ 0,02005 M. Hitung kadar klorida dalam mg/L.', f'{f(8.42*0.02005*Cl/0.1,1)} mg/L')
q('Sebanyak 25,00 mL H₂SO₄ dititrasi sampai kedua protonnya habis dengan 31,24 mL NaOH 0,1000 M. Hitung konsentrasi H₂SO₄.', f'{f(31.24*0.1/2/25,5)} M')
nFe=5*22.15*0.02010
q('Bijih besi 0,2500 g dilarutkan dan besinya direduksi menjadi Fe²⁺, lalu dititrasi dengan 22,15 mL KMnO₄ 0,02010 M (MnO₄⁻ + 5Fe²⁺ + 8H⁺ → Mn²⁺ + 5Fe³⁺ + 4H₂O). Hitung % Fe.', f'{f(nFe*Fe/250*100,2)} %')
q('Gravimetri dan titrimetri sama-sama memakai reaksi yang diketahui stoikiometrinya. Apa yang diukur pada masing-masing, dan mengapa titrimetri jauh lebih cepat?', 'gravimetri menimbang hasil reaksi yang harus dikumpulkan murni; titrimetri mengukur jumlah pereaksi (volume atau massa titran) yang diperlukan, tanpa memisahkan hasil, sehingga tidak perlu pengendapan, pencernaan, penyaringan, dan pemijaran')
lo=30*0.1/2*M('Na2CO3')/0.95; hi=45*0.1/2*M('Na2CO3')/0.95
q('Soda abu teknis (sekitar 95 % Na₂CO₃) akan dititrasi dengan HCl 0,1 M sampai titik ekuivalen kedua memakai buret 50 mL. (a) Berapa rentang massa sampel supaya volume titran 30–45 mL? (b) Mengapa volume di bawah sekitar 20 mL dan di atas 50 mL sama-sama dihindari?', f'(a) {f(lo,0)}–{f(hi,0)} mg; (b) volume kecil membuat galat baca buret relatif besar (0,028/20 = 0,14 %), volume di atas 50 mL memaksa mengisi ulang buret sehingga galat baca berlipat dan peluang salah bertambah', key='rencana')
print('8.1',mgml,lo,hi)

# ---------------- 8.2
sub('Titik ekuivalen, titik akhir, dan galat titrasi')
q('Pembacaan awal buret 0,35 mL dan akhir 23,87 mL, masing-masing ±0,02 mL. Hitung volume, ketidakpastiannya, dan galat relatifnya.', f'23,52 ± 0,028 mL; {f(0.02*math.sqrt(2)/23.52*100,2)} %')
q('Berapa volume titran minimum supaya galat baca buret (±0,028 mL untuk selisih dua pembacaan) tidak lebih dari 0,1 %?', f'{f(0.02*math.sqrt(2)/0.001,0)} mL')
q('Titrasi sampel memerlukan 18,64 mL dan blanko 0,06 mL. Berapa galat relatif bila blanko diabaikan?', f'+{f(0.06/18.58*100,2)} %')
v4=V_at_pH(0.05,50,0.05,4.0); v10=V_at_pH(0.05,50,0.05,10.0)
q('Sebanyak 50,00 mL HCl 0,0500 M dititrasi dengan NaOH 0,0500 M. Hitung volume titran dan galat titrasi bila titik akhir terjadi pada (a) pH 4,0; (b) pH 10,0.', f'(a) {f(v4,3)} mL, {f((v4-50)/50*100,2)} %; (b) {f(v10,3)} mL, +{f((v10-50)/50*100,2)} %')
q('Dapatkah titik akhir terjadi sebelum titik ekuivalen? Beri satu contoh dan jelaskan tanda galatnya.', 'dapat: indikator yang berubah sebelum titik ekuivalen, misalnya merah metil pada titrasi asam kuat encer oleh basa (pH 5 dicapai sebelum pH 7); galat negatif (volume terlalu kecil)')
v9=V_at_pH(0.01,25,0.01,9.0); sys=(v9-25)/25*100; blk=0.03/25*100; rnd=0.02*math.sqrt(2)/25*100
q('Sebanyak 25,00 mL HCl 0,0100 M dititrasi dengan NaOH 0,0100 M. Indikator berubah pada pH 9,0, blanko 0,03 mL tidak dikurangkan, dan galat baca buret ±0,028 mL. (a) Hitung galat sistematik dari pH titik akhir. (b) Hitung galat sistematik total. (c) Bandingkan dengan galat acak. (d) Apa yang harus diperbaiki lebih dulu?', f'(a) titik akhir {f(v9,3)} mL, +{f(sys,2)} %; (b) +{f(sys+blk,2)} %; (c) galat acak ±{f(rnd,2)} %; (d) galat sistematik tiga kali galat acak: kurangkan blanko dan pilih indikator yang berubah lebih dekat ke pH 7 (misalnya biru bromtimol), atau bakukan titran dengan indikator dan warna akhir yang sama', key='galat')
print('8.2',v4,v10,v9,sys,blk,rnd)

# ---------------- 8.3
sub('Syarat reaksi titrasi')
def fK(K,C): return brentq(lambda x:(1-x)/(x*x*C)-K,1e-14,1)
Kf=10**-3.745/Kw; ff=fK(Kf,0.05)
q('Hitung tetapan reaksi HCOOH + OH⁻ → HCOO⁻ + H₂O (p*K*a asam format 3,745) dan fraksi asam yang belum bereaksi di titik ekuivalen bila konsentrasi garam di titik itu 0,050 M.', f'*K* = {e(Kf,2)}; *f* = {e(ff,2)}')
Kp=10**-9.99/Kw; fp=fK(Kp,0.05)
q('Ulangi untuk fenol (p*K*a 9,99). Dapatkah fenol dititrasi dengan NaOH dalam air?', f'*K* = {e(Kp,2)}; *f* = {f(fp*100,1)} %; tidak, reaksi terlalu tidak lengkap')
fb=math.sqrt(Ksp['AgBr'])/0.05; fs=math.sqrt(Ksp['SrSO4'])/0.05
q('Hitung fraksi analit yang tidak terendapkan di titik ekuivalen bila konsentrasi analit di titik itu dianggap 0,050 M untuk (a) AgBr (*K*sp 5,0 × 10⁻¹³) dan (b) SrSO₄ (*K*sp 3,2 × 10⁻⁷). Mana yang layak dititrasi?', f'(a) {e(fb,2)}; (b) {e(fs,2)} ({f(fs*100,1)} %); AgBr layak, SrSO₄ tidak')
q('Berapa *K* minimum reaksi asam lemah dengan OH⁻ supaya fraksi tak bereaksi di titik ekuivalen tidak lebih dari 0,1 % bila konsentrasi di titik itu 0,0010 M?', f'*K* ≥ {e(1/(0.001*1e-6),1)}')
q('Syarat reaksi titrasi mana yang dilanggar? (a) Tiosulfat dengan permanganat (hasil campuran sulfat dan tetrationat). (b) Oksalat dengan permanganat pada suhu kamar tanpa katalis. (c) NH₄⁺ dengan NaOH. (d) Reaksi cepat dan lengkap tetapi tanpa perubahan sifat apa pun yang dapat diamati.', '(a) stoikiometri tidak tunggal; (b) laju terlalu lambat (dipanaskan sampai sekitar 60 °C dan diautokatalisis Mn²⁺); (c) kelengkapan (*K* terlalu kecil); (d) titik akhir tidak dapat dideteksi')
Kmin=1/(0.05*1e-6); Kamin=Kmin*Kw
q('Turunkan rumus fraksi tak bereaksi *f* di titik ekuivalen untuk titrasi asam lemah HA dengan NaOH, lalu cari *K*a minimum dan p*K*a maksimum supaya *f* ≤ 0,1 % pada konsentrasi 0,050 M. Asam mana dari daftar ini yang memenuhi: asam benzoat (p*K*a 4,20), asam borat (9,24), ion amonium (9,24), H₂PO₄⁻ (7,20)?', f'dari *K* = (1 − *f*)/(*f*²*C*) dengan *K* = *K*a/*K*w, untuk *f* kecil *f* ≈ 1/√(*K*C); *K* ≥ {e(Kmin,1)}, *K*a ≥ {e(Kamin,1)}, p*K*a ≤ {f(-math.log10(Kamin),1)}; hanya asam benzoat', key='lengkap')
print('8.3',Kf,ff,fp,fb,fs,Kamin)

# ---------------- 8.4

ck=0.020*0.040/120.0; kk=5.0e3
q('Reaksi titrasi berorde dua dengan *k* = 5,0 × 10³ M⁻¹ s⁻¹. Titran 0,020 M ditambahkan setetes (0,040 mL) ke dalam 120 mL larutan yang sudah sangat dekat titik ekuivalen. (a) Hitung konsentrasi tetes itu setelah tercampur, waktu paruhnya, dan waktu sampai 99 % bereaksi. (b) Berapa waktu itu bila titran dan analit sepuluh kali lebih pekat? (c) Mengapa warna titik akhir pada titrasi seperti ini memudar?', f'(a) *c* = {e(ck,2)} M; *t*½ = {f(1/(kk*ck),0)} s; 99 %: {f(99/(kk*ck)/60,0)} menit; (b) sepuluh kali lebih singkat: *t*½ = {f(1/(kk*ck*10),0)} s, 99 % {f(99/(kk*ck*10)/60,1)} menit; (c) titran berlebih sesaat memberi warna, lalu habis dipakai analit yang masih bereaksi lambat', key='kinetika')
sub('Larutan baku: baku primer, standardisasi, baku sekunder')
q('Berapa gram KHP harus ditimbang supaya titrasi memerlukan sekitar 35 mL NaOH 0,08 M?', f'{f(0.035*0.08*KHP,4)} g')
c1=812.4/KHP/(38.62-0.03)
q('KHP 0,8124 g memerlukan 38,62 mL NaOH; blanko 0,03 mL. Hitung konsentrasi NaOH.', f'{f(c1,4)} M')
c2=2*251.6/M('Na2CO3')/46.30
q('Na₂CO₃ 0,2516 g memerlukan 46,30 mL HCl sampai titik ekuivalen kedua. Hitung konsentrasi HCl.', f'{f(c2,4)} M')
c3=601.2/Tris/48.24
q('Tris (C₄H₁₁NO₃, satu proton per molekul) 0,6012 g memerlukan 48,24 mL HCl. Hitung konsentrasi HCl, lalu bandingkan galat relatif penimbangan (0,14 mg) dengan pembakuan memakai Na₂CO₃ pada soal sebelumnya.', f'{f(c3,4)} M; Tris {f(0.14/601.2*100,3)} %, Na₂CO₃ {f(0.14/251.6*100,3)} %')
c4=27.85*0.0987/25
q('Sebanyak 25,00 mL HCl memerlukan 27,85 mL NaOH 0,0987 M. Hitung konsentrasi HCl.', f'{f(c4,4)} M')
q('Mengapa KHP lebih disukai daripada asam oksalat dihidrat untuk membakukan NaOH, padahal keduanya murah dan murni?', 'massa molar per proton KHP jauh lebih besar (204 lawan 63 g), sehingga galat penimbangan lebih kecil; KHP tidak berhidrat dan stabil saat dikeringkan, sedangkan asam oksalat dihidrat dapat kehilangan sebagian air hidratnya')
q('Larutan NaOH yang dibiarkan terbuka menyerap CO₂. Apa akibatnya bila NaOH itu dibakukan dengan KHP memakai fenolftalein, lalu dipakai menitrasi asam kuat dengan merah metil?', 'dengan fenolftalein, CO₃²⁻ hanya bereaksi menjadi HCO₃⁻ (satu H⁺); dengan merah metil, CO₃²⁻ bereaksi menjadi H₂CO₃ (dua H⁺); jadi titran tampak lebih pekat saat dipakai daripada saat dibakukan, dan hasil analisis terlalu rendah')
rd=math.sqrt((0.14/212.0)**2+(0.028/40)**2)*100
q('HCl dapat dibakukan langsung dengan 212 mg Na₂CO₃ (sekitar 40 mL titran) atau lewat NaOH yang sudah dibakukan dengan KHP (galat relatif 0,20 %, Contoh 8.9). Hitung galat relatif cara langsung (penimbangan ±0,14 mg, buret ±0,028 mL) dan simpulkan.', f'{f(rd,3)} %; cara langsung sekitar dua kali lebih teliti karena rantai bakunya lebih pendek', key='rambat')
print('8.4',c1,c2,c3,c4,rd)

# ---------------- 8.5
sub('Perhitungan volumetri: mol, titer, normalitas')
q('Hitung titer AgNO₃ 0,05000 M dalam mg NaCl/mL.', f'{f(0.05*NaCl,3)} mg/mL')
q('Hitung titer KMnO₄ 0,02000 M dalam mg H₂C₂O₄·2H₂O/mL (2MnO₄⁻ + 5H₂C₂O₄ + 6H⁺ → 2Mn²⁺ + 10CO₂ + 8H₂O).', f'{f(2.5*0.02*H2Ox2,3)} mg/mL')
q('Nyatakan normalitas: (a) KMnO₄ 0,02000 M dalam asam (menjadi Mn²⁺); (b) K₂Cr₂O₇ 0,01667 M (menjadi Cr³⁺); (c) H₃PO₄ 0,1000 M dititrasi sampai titik ekuivalen kedua.', '(a) 0,1000 *N*; (b) 0,1000 *N*; (c) 0,2000 *N*')
q('Berapa gram sampel harus ditimbang supaya setiap 1,00 mL AgNO₃ 0,1000 M berarti 1,00 % Cl?', f'{f(0.1*Cl/10,4)} g')
q('Berapa mL HCl pekat (37,0 % b/b, massa jenis 1,19 g/mL) diperlukan untuk membuat 1,000 L HCl sekitar 0,1 M?', f'{f(0.1*M("HCl")/(0.37*1.19),2)} mL')
q('Berapa mL NaOH 50 % b/b (massa jenis 1,52 g/mL) diperlukan untuk 1,000 L NaOH sekitar 0,1 M? Mengapa larutan NaOH 50 % justru dipakai untuk membuat NaOH bebas karbonat?', f'{f(0.1*M("NaOH")/(0.5*1.52),2)} mL; Na₂CO₃ hampir tidak larut dalam NaOH 50 % dan mengendap, sehingga cairan jernih di atasnya bebas karbonat')
nFe=200/Fe; nMn=nFe/5
q('Prosedur lama menyebut "KMnO₄ 0,1 *N*" untuk titrasi besi dalam asam. (a) Berapa molaritasnya? (b) Berapa mL larutan itu untuk 0,2000 g Fe? (c) Bila larutan yang sama dipakai dalam larutan netral, tempat MnO₄⁻ menjadi MnO₂, berapa normalitasnya? (d) Apa pelajaran tentang normalitas?', f'(a) 0,02 M; (b) {f(nMn/0.02,2)} mL; (c) 0,06 *N*; (d) normalitas bergantung pada reaksi; tulis molaritas dan persamaan reaksi supaya tidak ambigu', key='titer')
print('8.5',nMn/0.02)

# ---------------- 8.6
sub('Titrasi langsung, balik, tidak langsung, dan penggantian')
nH=50*0.5-18.40*0.2; mMg=nH/2*MgOH2
q('Tablet antasida ditambah 50,00 mL HCl 0,5000 M; kelebihan asam memerlukan 18,40 mL NaOH 0,2000 M. Hitung massa Mg(OH)₂ dalam tablet.', f'{f(mMg,1)} mg')
nN=50*0.1-21.35*0.1; pN=nN*N/500*100
q('Amonia dari 0,5000 g sampel didistilasi ke dalam 50,00 mL HCl 0,1000 M; kelebihan HCl memerlukan 21,35 mL NaOH 0,1000 M. Hitung % N dan kadar protein (faktor 6,25).', f'{f(pN,3)} % N; {f(pN*6.25,2)} % protein')
nCa=2.5*0.01985*38.42
q('Kalsium dari 0,3000 g sampel diendapkan sebagai oksalat; oksalatnya memerlukan 38,42 mL KMnO₄ 0,01985 M. Hitung % Ca.', f'{f(nCa*Ca/300*100,2)} %')
q('Larutan 50,00 mL yang mengandung Ca²⁺ ditambah MgY²⁻ berlebih (Ca²⁺ + MgY²⁻ → CaY²⁻ + Mg²⁺). Mg²⁺ yang dilepaskan memerlukan 22,46 mL EDTA 0,01000 M. Hitung kadar Ca dalam mg/L.', f'{f(22.46*0.01*Ca/0.05,1)} mg/L')
nE=(49.92-41.10)*0.5
q('Etil asetat 0,4000 g disabunkan dengan 50,00 mL KOH sekitar 0,5 M. Kelebihan KOH memerlukan 41,10 mL HCl 0,5000 M; blanko memerlukan 49,92 mL. Hitung kemurnian etil asetat.', f'{f(nE*EtOAc/400*100,2)} %')
q('Pilih cara titrasi dan beri alasan: (a) CaCO₃ dalam tablet yang tidak larut; (b) Al³⁺ yang bereaksi lambat dengan EDTA; (c) sulfat (tidak bereaksi dengan titran baku yang umum); (d) HCl dalam asam lambung.', '(a) balik dengan HCl berlebih; (b) balik: EDTA berlebih dipanaskan, sisanya dititrasi dengan Zn²⁺; (c) tidak langsung, misalnya diendapkan sebagai BaSO₄ dengan Ba²⁺ berlebih yang lalu dititrasi; (d) langsung dengan NaOH')
def rel(nadd,nback):
    u=math.sqrt((0.05*0.1)**2+(0.028*0.1)**2); return u/((nadd-nback))*100
r1=rel(5.0,4.5); r2=rel(5.0,3.0)
q('Analit ditentukan dengan menambahkan 50,00 mL HCl 0,1000 M (pipet ±0,05 mL) lalu menitrasi kelebihannya dengan NaOH 0,1000 M (buret ±0,028 mL). Hitung galat relatif hasil bila titrasi balik memerlukan (a) 45,00 mL; (b) 30,00 mL. Apa pelajarannya untuk merancang titrasi balik?', f'(a) analit 0,500 mmol, galat {f(r1,2)} %; (b) analit 2,000 mmol, galat {f(r2,2)} %; pereaksi berlebih jangan terlalu banyak dibanding analit, karena hasil adalah selisih dua bilangan besar dan galat mutlaknya tetap', key='balik')
print('8.6',mMg,pN,nCa,nE,r1,r2)

# ---------------- 8.7

def sback(nA,VR,CR=0.1000):
    nR=CR*VR; nT=nR-nA
    sR=math.hypot(0.001*nR,CR*0.03); sT=math.hypot(0.001*nT,0.1000*0.028); s=math.hypot(sR,sT); return nT/0.1000, s, s/nA*100
r1=sback(2.000,25.00); r2=sback(2.000,50.00)
q('Batu kapur yang mengandung CaCO₃ 1,000 mmol dilarutkan dalam HCl 0,1000 M berlebih, lalu sisa HCl dititrasi dengan NaOH 0,1000 M. Ketidakpastian relatif kedua konsentrasi 0,10 %, volume HCl yang dipipet 0,03 mL, pembacaan buret 0,028 mL. Hitung volume NaOH dan ketidakpastian relatif mmol HCl yang dipakai CaCO₃ bila HCl yang ditambahkan 25,00 mL dan 50,00 mL. Mengapa HCl tetap harus berlebih?', f'25,00 mL: NaOH {f(r1[0],2)} mL, *s* = {e(r1[1],2)} mmol ({f(r1[2],2)} %); 50,00 mL: NaOH {f(r2[0],2)} mL, *s* = {e(r2[1],2)} mmol ({f(r2[2],2)} %); kelebihan asam diperlukan agar CaCO₃ larut sempurna dan CO₂ dapat diusir sebelum titrasi balik', key='kelebihan')
sub('Kurva titrasi: sigmoid dan segmen garis')
q('Sebanyak 50,00 mL HCl 0,0500 M dititrasi dengan NaOH 0,0500 M. Hitung pH setelah penambahan (a) 25,00 mL; (b) 55,00 mL.', f'(a) {f(pH_sa(0.05,50,0.05,25),2)}; (b) {f(pH_sa(0.05,50,0.05,55),2)}')
q('Pada titrasi 50,00 mL HCl 0,1000 M dengan NaOH 0,1000 M, hitung pH pada 49,95 mL dan 50,05 mL.', f'{f(pH_sa(0.1,50,0.1,49.95),2)} dan {f(pH_sa(0.1,50,0.1,50.05),2)}')
j=pH_sa(0.01,50,0.01,50.1)-pH_sa(0.01,50,0.01,49.9)
q('Hitung lompatan pH antara 49,9 dan 50,1 mL pada titrasi 50,00 mL HCl 0,0100 M dengan NaOH 0,0100 M, lalu periksa dengan rumus kasar Otak-atik subbab 8.7.', f'{f(j,2)} satuan; rumus kasar 14 + 2 log(0,01 × 0,001) = 4')
q('Hitung daya hantar awal 100 mL HCl 0,00500 M dan daya hantar di titik ekuivalen (abaikan pengenceran) bila dititrasi dengan NaOH pekat. Gunakan λ dari Contoh 8.17.', f'{f((349.65+76.31)*0.005,3)} mS/cm dan {f((50.08+76.31)*0.005,3)} mS/cm')
q('Pada Contoh 8.17, berapa faktor koreksi pengenceran pada 16 mL? Apa yang terjadi pada titik ekuivalen hasil perpotongan bila koreksi itu dilupakan dan titran sama encernya dengan analit?', '1,16; kedua cabang melengkung dan perpotongan garis yang ditarik melalui titik-titik itu bergeser, sehingga titran yang jauh lebih pekat dari analit dianjurkan')
q('Gambarkan bentuk kasar kurva konduktometri titrasi asam asetat 0,01 M dengan NaOH dan jelaskan mengapa berbeda dari kurva HCl.', 'awalnya daya hantar rendah (asam lemah sedikit terionisasi), lalu naik landai karena Na⁺ dan CH₃COO⁻ terbentuk, sesudah titik ekuivalen naik lebih curam karena OH⁻ berlebih; tidak ada cabang turun yang tajam karena tidak ada H⁺ bebas dalam jumlah besar yang diganti')
Cmin=brentq(lambda C: pH_sa(C,50,C,50.05)-pH_sa(C,50,C,49.95)-2,1e-5,1)
q('Supaya indikator dengan rentang perubahan 2 satuan pH memberi titik akhir dalam ±0,1 % pada titrasi asam kuat oleh basa kuat dengan konsentrasi sama, lompatan pH antara 99,9 % dan 100,1 % harus sekurang-kurangnya 2 satuan. Perkirakan konsentrasi minimum dengan rumus kasar, lalu periksa dengan hitungan lengkap.', f'rumus kasar: 14 + 2 log(*C* × 0,0005) ≥ 2, *C* ≥ 2 × 10⁻³ M; hitungan lengkap {e(Cmin,2)} M', key='encer')
print('8.7',j,Cmin)

# ---------------- 8.8

lH,lNa,lCl,lOH,lOAc,lNH4=349.65,50.08,76.31,198.0,40.9,73.5
q('Campuran HCl dan asam asetat (masing-masing 0,00500 M, 100,0 mL) dititrasi konduktometri dengan NH₃ 0,100 M, bukan NaOH. Perkirakan kemiringan ketiga cabang kurva terkoreksi pengenceran (mS/cm per mL; λ NH₄⁺ 73,5, OAc⁻ 40,9, H⁺ 349,65 S cm² mol⁻¹). Mengapa NH₃ memberi titik ekuivalen kedua yang lebih tajam daripada NaOH?', f'cabang 1: −0,1 × ({f(lH,2)} − {f(lNH4,1)})/100 = {f(-0.1*(lH-lNH4)/100,3)}; cabang 2: +0,1 × ({f(lNH4,1)} + {f(lOAc,1)})/100 = +{f(0.1*(lNH4+lOAc)/100,3)}; cabang 3: ≈ 0 (NH₃ berlebih hampir tidak terionisasi); perubahan dari naik ke datar lebih kontras daripada dari +0,087 ke +0,248, dan sisa amonia tidak menaikkan daya hantar', key='konduktocampur')
sub('Mendeteksi titik akhir: indikator, potensiometri, turunan, dan Gran')
pts=[(24.8,pH_sa(0.1,25,0.1,24.8)),(24.9,pH_sa(0.1,25,0.1,24.9)),(25.0,pH_sa(0.1,25,0.1,25.0)),(25.1,pH_sa(0.1,25,0.1,25.1)),(25.2,pH_sa(0.1,25,0.1,25.2))]
pr=[(v,round(p,2)) for v,p in pts]
d1=[((pr[i][0]+pr[i+1][0])/2,(pr[i+1][1]-pr[i][1])/0.1) for i in range(4)]
tab='; '.join(f'{f(v,2)} mL pH {f(p,2)}' for v,p in pr)
q(f'Data titrasi 25,00 mL HCl dengan NaOH 0,1000 M: {tab}. Hitung turunan pertama dan tentukan titik ekuivalen.', 'ΔpH/Δ*V* = '+'; '.join(f'{f(d,1)} di {f(v,2)} mL' for v,d in d1)+'; puncak simetris di 25,00 mL')
q('Dari kurva Contoh 8.16 (0,1 M), indikator mana yang cocok: hijau bromkresol (3,8–5,4), biru timol bentuk basa (8,0–9,6), kuning alizarin (10,1–12,0)?', 'hijau bromkresol dan biru timol cocok (berubah di dalam lompatan 49,9–50,1 mL); kuning alizarin baru berubah penuh sekitar 51–60 mL, terlambat lebih dari 2 %')
q('Asam lemah 0,1 M dititrasi dengan NaOH; pada setengah titik ekuivalen pH 4,20. Perkirakan *K*a dan sebut anggapan yang dipakai.', f'*K*a ≈ {e(10**-4.2,2)}; [HA] = [A⁻] dan konsentrasi tidak terlalu encer sehingga disosiasi asam dan hidrolisis dapat diabaikan')
q('Sebut tiga keadaan yang membuat titrasi potensiometri lebih baik daripada indikator visual.', 'larutan berwarna atau keruh; lompatan kecil (asam lemah atau encer); campuran dengan beberapa titik ekuivalen, atau kebutuhan otomatisasi dan rekaman data')
q('Mengapa turunan kedua dari data yang berderau dapat memberi beberapa titik nol palsu? Bagaimana mengatasinya?', 'setiap penurunan membagi selisih kecil dengan Δ*V* kecil sehingga derau diperbesar; atasi dengan pembacaan yang mantap (menunggu elektrode stabil), penghalusan data, mencocokkan kurva, atau memakai plot Gran dari data jauh dari titik ekuivalen')
Ve=40.0; Caa=0.1*Ve/50
gd=[(v,round(pH_sa(Caa,50,0.1,v),3)) for v in (10,20,30)]
G=[(v,(50+v)*10**-p) for v,p in gd]
import numpy as np
x=np.array([g[0] for g in G]); y=np.array([g[1] for g in G]); b,a=np.polyfit(x,y,1)
tab='; '.join(f'{v} mL pH {f(p,3)}' for v,p in gd)
q(f'Sebanyak 50,00 mL HCl dengan konsentrasi tidak diketahui dititrasi dengan NaOH 0,1000 M. Data sebelum titik ekuivalen: {tab}. (a) Tunjukkan bahwa untuk asam kuat (*V*a + *V*b)·10⁻ᵖᴴ = *C*b(*V*e − *V*b). (b) Tentukan *V*e dengan plot Gran. (c) Hitung konsentrasi HCl.', f'(a) [H⁺] = (*C*a*V*a − *C*b*V*b)/(*V*a + *V*b) dan *C*a*V*a = *C*b*V*e; (b) *G* = '+'; '.join(f'{f(gg,3)}' for _,gg in G)+f' mmol; kemiringan {f(b,4)} M (= −*C*b), *V*e = {f(-a/b,2)} mL; (c) {f(-a/b*0.1/50,4)} M', key='gran')
print('8.8',pr,d1,G,b,a,-a/b)

# ---------------- 8.9
sub('Titrasi gravimetri dan titrator otomatis')
mk=0.5106/KHP*1000/25.402
q('KHP 0,5106 g memerlukan 25,402 g larutan NaOH. Hitung konsentrasi NaOH dalam mmol/g (= mol/kg larutan).', f'{f(mk,6)} mol/kg')
q('Ubah konsentrasi pada soal sebelumnya menjadi mol/L bila massa jenis larutan 1,0026 g/mL.', f'{f(mk*1.0026,6)} M')
q('Hitung galat relatif penimbangan 25 g titran bila ketidakpastian selisih dua penimbangan 0,14 mg, lalu bandingkan dengan buret 25 mL (±0,028 mL).', f'{f(0.14/25000*100,5)} % lawan {f(0.028/25*100,3)} %')
q('Koefisien muai volume air sekitar 2,1 × 10⁻⁴ per °C. Bila larutan dibakukan pada 20 °C dan dipakai pada 25 °C, berapa galat relatif titrasi volumetri? Berapa pada titrasi gravimetri?', f'sekitar {f(2.1e-4*5*100,2)} %; praktis nol, karena massa tidak bergantung suhu')
q('Sebut dua keuntungan titrator otomatis dan dua hal yang tetap harus diperiksa analis.', 'keuntungan: penambahan titran adaptif dan sangat teliti, kurva lengkap terekam dan dapat ditelusuri, kerja tanpa henti dan konsisten; yang diperiksa: kalibrasi dan waktu tanggap elektrode, kemurnian dan pembakuan titran, bentuk kurva dan titik ekuivalen yang dipilih algoritme')
q('Pada titrasi gravimetri klorida dengan AgNO₃ 0,05023 mol/kg, 18,46 g titran diperlukan. (a) Hitung galat relatif dari satu tetes titik akhir bermassa 0,030 g. (b) Berapa bila titik akhir didekati dengan tetes 0,003 g dari alat suntik? (c) Bandingkan keduanya dengan galat penimbangan (0,2 mg) dan simpulkan bagian mana yang membatasi ketelitian.', f'(a) {f(0.030/18.46*100,2)} %; (b) {f(0.003/18.46*100,3)} %; (c) penimbangan {f(0.0002/18.46*100,4)} %; ketelitian dibatasi deteksi titik akhir, bukan neraca', key='gravtitr')
print('8.9',mk)

NOTE='> Data: massa atom dari Lampiran A; *K*sp dari Lampiran B dan p*K*a dari Lampiran C, semua pada 25 °C; *K*w = 1,0 × 10⁻¹⁴. Abaikan aktivitas kecuali disebut. Soal bertanda **[P]** dibahas di akhir bab.'
lines=[]
for i,(t,qs) in enumerate(S):
    lines.append(f'## Subbab 8.{i+1}: {t}\n')
    if i==0: lines.append(NOTE+'\n')
    lines += qs
    lines.append('')
out=os.path.join(os.path.dirname(__file__),'..','bab08','_soal.txt')
open(out,'w').write('\n'.join(lines))
print('jumlah soal',sum(len(qs) for _,qs in S))
