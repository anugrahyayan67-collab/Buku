#!/usr/bin/env python3
"""Soal Bab 13 Titrasi Redoks: menghitung jawaban dan menulis bab13/_soal.txt."""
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

k=0.05916
def L(x): return math.log10(x)
S=[]
def sub(t): S.append((t,[]))
def q(text,ans,key=None): S[-1][1].append((f'@{key} [P] ' if key else '')+text+' ||| '+ans)
A.update(Cr=51.996,Ti=47.867,As=74.922,V=50.942); Fe=A['Fe']; K2Cr=M('K2Cr2O7'); Na2Ox=M('Na2C2O4')

sub('Kurva titrasi redoks')
def ECeFe(V,n0=2.5,c=0.1,E1=0.68,E2=1.44):
    x=c*V
    if x<n0-1e-12: return E1+k*L(x/(n0-x))
    if abs(x-n0)<1e-12: return (E1+E2)/2
    return E2+k*L((x-n0)/n0)
vals=[(V,ECeFe(V)) for V in (10,25,25.05,40)]
q('Sebanyak 25,00 mL Fe²⁺ 0,1000 M dititrasi dengan Ce⁴⁺ 0,1000 M dalam H₂SO₄ 1 M. Hitung *E* (terhadap SHE) pada 10,00; 25,00; 25,05; dan 40,00 mL.', '; '.join(f'{f(V,2)} mL: {f(E,3)} V' for V,E in vals), key='kurva')
def ESnFe(V):
    x=0.1*V; n0=0.0250*50*2  # mmol e of Sn2+ (1.25 mmol Sn) ; Fe 1 e
    if x<n0-1e-12: return 0.14+k/2*L(x/(n0-x))
    if abs(x-n0)<1e-12: return (2*0.14+0.70)/3
    return 0.70+k*L((x-n0)/n0)
vs=[(V,ESnFe(V)) for V in (5,12.5,24,26,30)]
q('Sebanyak 50,00 mL Sn²⁺ 0,0250 M dititrasi dengan Fe³⁺ 0,1000 M dalam HCl 1 M (*E*°′ Sn⁴⁺/Sn²⁺ 0,14 V, Fe³⁺/Fe²⁺ 0,70 V). Hitung volume ekuivalen dan *E* pada 5,00; 12,50; 24,00; 26,00; dan 30,00 mL.', '25,00 mL; '+'; '.join(f'{f(V,2)} mL: {f(E,3)} V' for V,E in vs))
lK=(1.44-0.68)/k
q('Hitung log *K* reaksi Ce⁴⁺ + Fe²⁺ dalam H₂SO₄ 1 M dan fraksi Fe²⁺ yang belum bereaksi di titik ekuivalen.', f'log *K* = {f(lK,2)}; fraksi {e(10**(-lK/2))}')
q('Mengapa titik setengah jalan titrasi redoks memberi *E*°′ pasangan analit? Bandingkan dengan titrasi asam lemah.', 'di titik itu [bentuk teroksidasi] = [bentuk tereduksi] analit sehingga suku log nol; sama seperti pH = p*K*a di titik setengah netralisasi asam lemah')
print('13.1',vals,vs)

def EMnFe(V,n0=2.0,c=0.02):
    x=5*c*V
    if x<n0-1e-12: return 0.68+k*L(x/(n0-x))
    return 1.507-k/5*L((n0/5)/((x-n0)/5))
vm=[(V,EMnFe(V)) for V in (10,19.9,20.1,30)]
q('Sebanyak 40,00 mL Fe²⁺ 0,0500 M dititrasi dengan KMnO₄ 0,0200 M ([H⁺] = 1 M, tetap). Hitung volume ekuivalen dan *E* pada 10,00; 19,90; 20,10; dan 30,00 mL. Mengapa cabang sesudah titik ekuivalen jauh lebih datar daripada cabang sebelumnya?', '20,00 mL; '+'; '.join(f'{f(V,2)} mL: {f(E,3)} V' for V,E in vm)+'; sesudah titik ekuivalen *E* ditentukan pasangan Mn yang memindahkan 5 elektron, sehingga setiap dekade perbandingan hanya mengubah *E* 0,0118 V', key='taksimetris')
q('Reaksi Ce⁴⁺ dengan As(III) mempunyai log *K* hampir 30, tetapi tidak dapat dititrasi pada suhu kamar tanpa OsO₄. Jelaskan, dan sebutkan dua tanda di laboratorium bahwa sebuah titrasi redoks dibatasi kinetika.', '*K* hanya menentukan keadaan akhir, bukan laju; reaksi yang melibatkan perpindahan dua elektron dan perubahan ikatan As–O lambat tanpa katalis; tanda: warna titik akhir memudar setelah beberapa detik, potensial terus bergeser setelah penambahan titran, hasil bergantung pada kecepatan titrasi atau suhu')
print('13.1b',vm)
sub('Titik ekuivalen pada titrasi simetris dan tak simetris')
q('Hitung *E*ek titrasi Fe²⁺ dengan Ce⁴⁺ dalam HClO₄ 1 M (*E*°′ Ce 1,70 V, Fe 0,735 V).', f'{f((1.70+0.735)/2,3)} V')
q('Hitung *E*ek titrasi Sn²⁺ dengan Ce⁴⁺ (anggap *E*°′ Sn 0,14 V dan Ce 1,44 V).', f'{f((2*0.14+1.44)/3,3)} V', key='ek')
q('Hitung *E*ek titrasi Fe²⁺ dengan MnO₄⁻ pada pH 1,50 (*E*° Mn 1,507 V; Fe 0,68 V).', f'{f((5*1.507+0.68)/6-8*k/6*1.5,3)} V')
q('Jelaskan mengapa *E*ek titrasi Fe²⁺ dengan dikromat bergantung pada konsentrasi Cr³⁺, sedangkan titrasi Fe²⁺ dengan Ce⁴⁺ tidak.', 'setengah reaksi dikromat tidak simetris (1 Cr₂O₇²⁻ → 2 Cr³⁺), sehingga suku log di titik ekuivalen tidak saling meniadakan dan tersisa 2[Cr³⁺] (serta [H⁺]¹⁴); pada Ce–Fe koefisien semua bentuk sama')

sub('Indikator redoks dan titik akhir potensiometri')
fr1=1/(1+10**((0.76-0.68)/k)); fr2=1/(1+10**((0.76-0.44)/k))
q('Difenilamina (*E*°′ 0,76 V) dipakai pada titrasi Fe²⁺ dengan dikromat. Hitung fraksi Fe²⁺ yang belum tertitrasi saat indikator berubah, dalam H₂SO₄ 1 M (*E*°′Fe 0,68 V) dan bila H₃PO₄ ditambahkan (0,44 V).', f'{f(fr1*100,1)} %; {e(fr2*100)} %', key='indikator')
up=0.14+k/2*3; lo=0.70-3*k
q('Untuk titrasi Sn²⁺ dengan Fe³⁺ (subbab 13.1), tentukan rentang potensial dari 99,9 % sampai 100,1 % titrasi. Apakah metilena biru (*E*°′ 0,53 V, *n* = 2) cocok?', f'{f(up,3)} V sampai {f(lo,3)} V; rentang metilena biru 0,50–0,56 V hanya bersinggungan dengan ujung atas lompatan, sehingga titik akhir cenderung lewat; titik akhir potensiometri lebih aman')
q('Berapa rentang perubahan warna asam difenilaminasulfonat (*n* = 2)?', f'{f(0.84-k/2,2)} V sampai {f(0.84+k/2,2)} V')
q('Kapan titik akhir potensiometri lebih baik dari indikator warna? Sebutkan tiga keadaan.', 'larutan berwarna atau keruh; lompatan potensial kecil sehingga tidak ada indikator yang cocok; titrasi otomatis atau berurutan dengan beberapa titik ekuivalen')
print('13.3',fr1,fr2,up,lo)

Eb=1.06+k; gal=10**((Eb-1.70)/k)
q('Fe²⁺ dititrasi dengan Ce⁴⁺ dalam HClO₄ 1 M (*E*°′ Ce 1,70 V, Fe 0,735 V) memakai feroin (*E*°′ 1,06 V). Anggap biru terlihat pada [Inoks]/[Inred] = 10. Apakah titik akhir terlalu awal atau terlambat, dan berapa galatnya? Bandingkan *E*°′In dengan *E*ek.', f'warna biru pada {f(Eb,3)} V; *E*ek = {f((1.70+0.735)/2,3)} V, jadi titik akhir sebelum titik ekuivalen, masih di cabang besi: sisa Fe²⁺ = {e(10**((0.735-Eb)/k)*100)} %, praktis nol karena lompatan sangat lebar')
sub('Pra-perlakuan analit: reduktor Jones dan Walden, oksidator bantu')
q('Dari Fe³⁺, Ti⁴⁺, Cr³⁺, Cu²⁺, dan VO₂⁺, mana yang direduksi oleh reduktor Jones dan mana oleh reduktor Walden? Tuliskan hasil reduksinya.', 'Jones: Fe²⁺, Ti³⁺, Cr²⁺, Cu (logam), V²⁺; Walden: Fe²⁺, Cu⁺ (CuCl), VO²⁺; Ti⁴⁺ dan Cr³⁺ tidak')
eJ=38.40*0.05; eW=30.10*0.05
q('Sebanyak 0,4000 g paduan dilarutkan; dua alikuot yang masing-masing setara 0,2000 g direduksi dengan reduktor Jones dan Walden, ditampung di bawah Fe³⁺ berlebih, lalu dititrasi dengan Ce⁴⁺ 0,05000 M sampai 38,40 mL dan 30,10 mL. Hitung % Fe dan % Cr (Cr³⁺ → Cr²⁺ pada Jones).', f'Fe {f(eW*Fe/200*100,2)} %; Cr {f((eJ-eW)*A["Cr"]/200*100,2)} %', key='reduktor')
mn=8.12*0.05/5
q('Mangan dalam 1,000 g baja dioksidasi menjadi MnO₄⁻ dengan peroksodisulfat dan Ag⁺; kelebihan oksidator didihkan. MnO₄⁻ dititrasi dengan Fe²⁺ 0,05000 M sampai 8,12 mL. Hitung % Mn.', f'{f(mn*A["Mn"]/1000*100,3)} %')
q('Tuliskan reaksi penghilangan kelebihan SnCl₂ dengan HgCl₂. Mengapa endapan harus putih halus, dan mengapa endapan hitam membuat analisis harus diulang?', 'Sn²⁺ + 2HgCl₂ → Sn⁴⁺ + Hg₂Cl₂(s) + 2Cl⁻; endapan hitam berarti Hg logam terbentuk dari SnCl₂ yang terlalu banyak, dan Hg (serta Sn²⁺ sisa) ikut dioksidasi titran sehingga hasil terlalu tinggi')
print('13.4',eW*Fe/2,(eJ-eW)*A['Cr']/2, mn)

fas=25.00*0.1000; sisa=9.80*0.02000*5; mn=(fas-sisa)/5
q('Sebanyak 1,000 g baja diolah dengan bismutat sehingga Mn menjadi MnO₄⁻; filtrat diberi 25,00 mL FAS 0,1000 M, dan sisa Fe²⁺ dititrasi dengan KMnO₄ 0,02000 M sampai 9,80 mL. Hitung % Mn. Mengapa bismutat harus disaring dengan gelas sinter, bukan kertas saring?', f'{f(mn*A["Mn"]/1000*100,3)} %; kelebihan bismutat akan mengoksidasi Fe²⁺ yang ditambahkan, dan kertas saring (selulosa) mereduksi MnO₄⁻')
q('Mengapa larutan Ti³⁺ yang keluar dari reduktor Jones ditampung di bawah permukaan larutan Fe³⁺?', 'Ti³⁺ cepat dioksidasi udara; Fe³⁺ langsung mengubahnya menjadi Fe²⁺ setara yang stabil terhadap udara selama titrasi, sehingga tidak ada reduktor yang hilang')
print('13.4b',mn*A['Mn']/5)
sub('Permanganometri')
c=152.0/Na2Ox*2/5/30.25
q('Sebanyak 0,1520 g Na₂C₂O₄ memerlukan 30,25 mL KMnO₄ (blanko diabaikan). Hitung *C*KMnO₄.', f'{f(c,5)} M', key='baku')
q('Sebanyak 0,5000 g bijih besi dilarutkan dalam HCl, direduksi dengan SnCl₂/HgCl₂, diberi pereaksi Zimmermann–Reinhardt, lalu dititrasi dengan KMnO₄ 0,02005 M sampai 38,40 mL. Hitung % Fe dan % Fe₂O₃.', f'Fe {f(38.40*0.02005*5*Fe/500*100,2)} %; Fe₂O₃ {f(38.40*0.02005*5/2*M("Fe2O3")/500*100,2)} %')
h=10*17.60*0.02005*5/2*M('H2O2')/1000/2.000*100
q('Sebanyak 2,000 mL larutan H₂O₂ pekat (bahan baku industri) diencerkan menjadi 100,0 mL; alikuot 10,00 mL memerlukan 17,60 mL KMnO₄ 0,02005 M. Hitung kadar H₂O₂ dalam g per 100 mL.', f'{f(h,2)} g/100 mL')
ox=402.0/Na2Ox; back=12.40*0.02005*5/2; mno2=(ox-back)*M('MnO2')
q('Sebanyak 0,2500 g pirolusit dipanaskan dengan 0,4020 g Na₂C₂O₄ dalam H₂SO₄ (MnO₂ + H₂C₂O₄ + 2H⁺ → Mn²⁺ + 2CO₂ + 2H₂O). Kelebihan oksalat dititrasi dengan KMnO₄ 0,02005 M sampai 12,40 mL. Hitung % MnO₂.', f'{f(mno2/250*100,2)} %')
q('Jelaskan mengapa tetes-tetes pertama KMnO₄ pada pembakuan dengan oksalat memudar lambat, sedangkan tetes berikutnya seketika.', 'reaksi dikatalisis oleh Mn²⁺ yang merupakan produknya sendiri (autokatalisis); di awal Mn²⁺ belum ada')
print('13.5',c,h,mno2/250*100)

mnt=(30.00+2.35)*0.02000; oks=10.00*0.05000; no2=(5*mnt-2*oks)/2
q('Sebanyak 25,00 mL larutan nitrit dialirkan ke 30,00 mL KMnO₄ 0,02000 M yang diasamkan; lalu ditambahkan 10,00 mL Na₂C₂O₄ 0,05000 M, dan sisa oksalat dititrasi dengan KMnO₄ yang sama sampai 2,35 mL. Hitung mg NO₂⁻ per liter. Mengapa nitrit tidak dititrasi langsung?', f'{f(no2*46.005/25.00*1000,0)} mg/L (NO₂⁻ = {f(no2,4)} mmol); HNO₂ terurai dan menguap dalam asam sebelum bereaksi dengan titran', key='nitrit')
q('Jelaskan apa yang dimaksud reaksi terinduksi pada titrasi Fe²⁺ dengan KMnO₄ dalam HCl dan bagaimana pereaksi Zimmermann–Reinhardt mengatasinya.', 'Cl⁻ sendiri lambat dioksidasi MnO₄⁻, tetapi spesies Mn antara yang terbentuk selama reaksi Fe²⁺–MnO₄⁻ mengoksidasi Cl⁻ menjadi Cl₂ (hasil tinggi); Mn²⁺ berlebih menurunkan potensial Mn(III)/Mn(II) dan H₃PO₄ mengompleks Fe³⁺ serta Mn(III)')
print('13.5b',no2)
sub('Dikromatometri dan serimetri')
g=1.000/Fe/6*294.181 if False else (1/Fe)/6*K2Cr
q('Berapa gram K₂Cr₂O₇ untuk 1,000 L larutan yang setiap mL-nya setara 1,000 mg Fe?', f'{f(g,4)} g ({f((1/Fe)/6,6)} M)', key='dikromat')
q('Sebanyak 0,3500 g bijih besi direduksi lalu dititrasi dengan K₂Cr₂O₇ 0,01667 M sampai 25,40 mL. Hitung % Fe.', f'{f(25.40*0.01667*6*Fe/350*100,2)} %')
fas=400.0/M('FeN2H20S2O14')
q('Larutan Ce(IV) dibakukan dengan 0,4000 g Fe(NH₄)₂(SO₄)₂·6H₂O (392,13 g/mol) dan memerlukan 20,45 mL (feroin). Hitung *C*Ce.', f'{f(fas/20.45,5)} M')
q('Sebutkan dua keunggulan dan dua kelemahan K₂Cr₂O₇ dibandingkan KMnO₄.', 'keunggulan: baku primer, larutan stabil, tidak mengoksidasi Cl⁻; kelemahan: lebih lemah, perlu indikator (Cr³⁺ hijau), beberapa reaksi lambat, Cr(VI) karsinogen')
print('13.6',g,fas/20.45, M('FeN2H20S2O14'))

fu=12.20*0.1000*169.90
q('Satu tablet berlabel 200 mg besi(II) fumarat (169,90 g/mol) dititrasi dengan Ce(IV) 0,1000 M (feroin) sampai 12,20 mL. Hitung persen terhadap label, dan jelaskan mengapa KMnO₄ hangat tidak dipakai.', f'{f(fu,1)} mg, {f(fu/200*100,1)} %; permanganat ikut mengoksidasi ikatan rangkap C=C fumarat sehingga hasil terlalu tinggi')
q('Mengapa *E*°′ Ce⁴⁺/Ce³⁺ lebih rendah dalam H₂SO₄ daripada dalam HClO₄?', 'sulfat membentuk kompleks yang jauh lebih stabil dengan Ce(IV) daripada dengan Ce(III), sehingga bentuk teroksidasi distabilkan dan potensialnya turun; perklorat hampir tidak membentuk kompleks')
sub('Iodometri dan iodimetri')
st=122.5/K2Cr*6/24.95
q('Sebanyak 0,1225 g K₂Cr₂O₇ diberi KI berlebih dalam asam, dan iodin yang terbentuk memerlukan 24,95 mL tiosulfat. Hitung *C*tiosulfat.', f'{f(st,5)} M', key='iodo')
q('Sebanyak 0,5000 g bijih tembaga diolah secara iodometri dan memerlukan 22,15 mL tiosulfat 0,1001 M. Hitung % Cu.', f'{f(22.15*0.1001*A["Cu"]/500*100,2)} %')
cI=150.0/M('As2O3')*2/30.20
q('Larutan iodin dibakukan dengan 0,1500 g As₂O₃ yang dilarutkan sebagai H₃AsO₃ (H₃AsO₃ + I₂ + H₂O → H₃AsO₄ + 2I⁻ + 2H⁺) dan memerlukan 30,20 mL. Hitung *C*I₂.', f'{f(cI,5)} M')
so2=3.85*0.01000*M('SO2')/0.05
q('Sebanyak 50,00 mL anggur putih dititrasi langsung dengan iodin 0,01000 M (amilum) sampai 3,85 mL. Hitung SO₂ bebas dalam mg/L (SO₂ + I₂ + 2H₂O → SO₄²⁻ + 2I⁻ + 4H⁺).', f'{f(so2,1)} mg/L')
q('Mengapa titrasi iodometri tembaga dikerjakan pada pH sekitar 4, tidak dalam asam kuat dan tidak dalam larutan netral?', 'asam kuat mempercepat oksidasi I⁻ oleh udara (hasil tinggi); pada pH netral Cu²⁺ terhidrolisis dan reaksi lambat/tidak tuntas')
print('13.7',st,cI,so2)

q('Dengan *K* = 7 × 10² untuk I₂ + I⁻ ⇌ I₃⁻, hitung persen iodin yang berada sebagai I₂ bebas dalam KI 0,05 M dan 0,20 M. Apa gunanya KI berlebih?', f'{f(100/(1+700*0.05),1)} %; {f(100/(1+700*0.20),2)} %; menaikkan kelarutan iodin dan menekan penguapannya')
EpH=0.560-k*7.0; lk=2*(0.536-EpH)/k
q('Hitung log *K* oksidasi H₃AsO₃ oleh I₃⁻ pada pH 7,0 (abaikan disosiasi asam arsenat; *E*° As 0,560 V, I₃⁻/I⁻ 0,536 V). Mengapa titrasi ini tidak dikerjakan pada pH 11?', f'log *K* = {f(lk,1)}; pada pH 11 iodin bereaksi dengan OH⁻ menjadi hipoiodit/iodat sehingga stoikiometri berubah', key='arsen')
sub('Bromatometri dan titrasi Karl Fischer')
br=3*25*0.02; ex=18.40*0.1/2; ox8=(br-ex)/2; al=ox8/3*A['Al'] if 'Al' in A else ox8/3*26.982
q('Aluminium diendapkan sebagai Al(C₉H₆NO)₃, endapan dilarutkan dalam HCl, lalu diberi 25,00 mL KBrO₃ 0,02000 M dan KBr. Setiap 8-hidroksikuinolina mengikat 2 Br₂. Kelebihan brom membebaskan iodin yang memerlukan 18,40 mL tiosulfat 0,1000 M. Hitung mg Al.', f'{f(al,3)} mg', key='oksin')
q('Pereaksi KF dibakukan dengan 25,0 mg air murni dan memerlukan 5,12 mL. Sebanyak 0,8000 g gula memerlukan 2,64 mL. Hitung titer dan % air.', f'{f(25/5.12,3)} mg/mL; {f(2.64*25/5.12/800*100,2)} %')
w=1.85*4.977
q('Sebanyak 5,000 g minyak memerlukan 1,85 mL pereaksi KF bertiter 4,977 mg/mL. Hitung kadar air dalam % dan ppm. Apakah cara volumetri tepat untuk sampel ini?', f'{f(w,2)} mg; {f(w/5000*100,3)} % = {f(w/5000*1e6,0)} ppm; volume titran kecil (1,85 mL), cara kulometri lebih teliti', key='kf')
q('Hitung jumlah Br₂ (mmol) yang dibangkitkan oleh 10,00 mL KBrO₃ 0,02000 M dengan KBr berlebih, dan setara berapa mmol fenol?', f'{f(3*10*0.02,3)} mmol Br₂; {f(10*0.02,3)} mmol fenol')
print('13.8',al,w)

q('Sampel aseton akan ditentukan kadar airnya dengan pereaksi KF biasa (bermetanol). Ramalkan galatnya dan jelaskan cara mengatasinya.', 'aseton bereaksi dengan metanol membentuk ketal dan melepaskan air, sehingga hasil terlalu tinggi dan titik akhir tidak stabil; pakai pereaksi KF tanpa metanol khusus keton')
sub('Penerapan: COD, oksigen terlarut (Winkler), vitamin C')
cod=(24.60-19.85)*0.0995*8000/25
q('Sebanyak 25,00 mL air sungai direfluks dengan dikromat. Titrasi kembali memerlukan 19,85 mL FAS 0,0995 M; blanko 24,60 mL. Hitung COD.', f'{f(cod,0)} mg O₂/L', key='cod')
q('Pada metode Winkler, 200,0 mL sampel (setelah koreksi) memerlukan 8,10 mL tiosulfat 0,02500 M. Hitung DO dan persen kejenuhannya pada 25 °C (8,26 mg/L).', f'{f(8.10,2)} mg/L; {f(8.10/8.26*100,0)} %', key='winkler')
bod=(8.10-3.45)/0.05
q('Untuk BOD₅, limbah diencerkan 20 kali (5 % sampel). DO awal 8,10 mg/L dan setelah lima hari 3,45 mg/L. Hitung BOD₅ (abaikan koreksi benih).', f'{f(bod,0)} mg/L')
vc=11.30*0.005*176.12/25*100
q('Sebanyak 25,00 mL sari jeruk dititrasi dengan iodin 0,00500 M sampai 11,30 mL. Hitung vitamin C dalam mg per 100 mL.', f'{f(vc,1)} mg/100 mL')
q('Mengapa titrasi vitamin C dikerjakan dalam asam metafosfat atau asam asetat dan segera setelah sampel disiapkan?', 'asam memperlambat oksidasi askorbat oleh udara (yang dikatalisis logam dan pH tinggi); askorbat terus berkurang bila sampel didiamkan')
bd=(7.85-4.10)/(10/300)
q('Sebanyak 10,0 mL limbah dimasukkan ke botol BOD 300 mL. DO awal 7,85 mg/L, setelah lima hari 4,10 mg/L. Hitung BOD₅, periksa syarat kesahihannya, dan tafsirkan bila COD limbah itu 160 mg/L.', f'{f(bd,1)} mg/L; penurunan 3,75 mg/L (≥ 2) dan sisa 4,10 mg/L (≥ 1) sah; BOD/COD = {f(bd/160,2)}, limbah cukup mudah diurai secara biologis')
print('13.9',cod,bod,vc,bd)

NOTE='> Data: massa atom dari Lampiran A; potensial baku dan formal dari Lampiran E (25 °C); 0,05916 V = (*RT* ln 10)/*F*. Kecuali disebut lain, potensial terhadap SHE. Soal bertanda **[P]** dibahas di akhir bab.'
lines=[]
for i,(t,qs) in enumerate(S):
    lines.append(f'## Subbab 13.{i+1}: {t}\n')
    if i==0: lines.append(NOTE+'\n')
    lines += qs; lines.append('')
open(os.path.join(os.path.dirname(__file__),'..','bab13','_soal.txt'),'w').write('\n'.join(lines))
print('jumlah soal',sum(len(qs) for _,qs in S))
