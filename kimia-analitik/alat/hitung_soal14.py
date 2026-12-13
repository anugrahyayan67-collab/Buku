#!/usr/bin/env python3
"""Soal Bab 14 Dasar-dasar Pemisahan: menghitung jawaban dan menulis bab14/_soal.txt."""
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
L=math.log10
S=[]
def sub(t): S.append((t,[]))
def q(text,ans,key=None): S[-1][1].append((f'@{key} [P] ' if key else '')+text+' ||| '+ans)
def pc(x,d=1): return f(x*100,d)+' %'

sub('Mengapa analit harus dipisahkan')
k,r=0.015,20
q('Suatu metode spektrofotometri untuk Ni juga merespons Co dengan kepekaan 1,5 % dari kepekaan terhadap Ni (per mol). Sampel mengandung Co 20 kali lebih banyak daripada Ni. Berapa galat relatif hasil Ni tanpa pemisahan?', f'+{f(k*r*100,0)} %')
q('Metode yang sama dipakai untuk sampel dengan Co/Ni = 0,5. Berapa galatnya? Apa artinya bagi keputusan "perlu dipisahkan atau tidak"?', f'+{f(k*0.5*100,2)} %; kebutuhan pemisahan bergantung pada perbandingan jumlah pengganggu dan analit, bukan hanya pada jenis pengganggunya')
q('Pemisahan tidak gratis. Sebutkan tiga "biaya" yang ditambahkan setiap langkah pemisahan, sehingga analis hanya memisahkan bila perlu.', 'waktu dan pereaksi; kehilangan analit (*R*A < 1); kontaminasi dari pereaksi dan peralatan; tambahan ketidakpastian dari setiap langkah')
q('Sebutkan tiga alasan lain, selain gangguan, mengapa analis memisahkan analit dari matriksnya.', 'memekatkan analit di bawah batas deteksi; menyesuaikan bentuk/pelarut dengan alat ukur (mis. dari tanah ke larutan); membuang matriks yang merusak alat atau mengubah kepekaan (efek matriks)')

q('Hasil analisis Na dalam larutan berkadar garam tinggi berubah dari 12,0 mg/L (tanpa pengenceran) menjadi 14,6 mg/L setelah diencerkan lima kali lalu hasilnya dikalikan lima. Apa yang ditunjukkan data ini, dan bagaimana mengatasinya tanpa pemisahan?', 'ada efek matriks yang menekan sinyal (hasil bergantung pada pengenceran); atasi dengan adisi standar atau baku dengan matriks yang disamakan, atau encerkan sampai hasil tidak berubah lagi')
sub('Faktor perolehan kembali dan faktor pemisahan')
QA0,QI0,QA,QI=10.00,250.0,9.85,0.40
RA,RI=QA/QA0,QI/QI0; SIA=RI/RA; kk=0.010
E=(RA-1)+SIA*kk*(QI0/QA0)
q(f'Larutan awal mengandung analit 10,00 mg dan pengganggu 250,0 mg. Setelah pemisahan, fraksi analit berisi 9,85 mg analit dan 0,40 mg pengganggu. Hitung *R*A, *R*I, dan *S*I,A. Bila kepekaan metode terhadap pengganggu 1,0 % kepekaan terhadap analit, berapa galat relatif hasil?', f'*R*A = {f(RA,3)}; *R*I = {e(RI,2)}; *S*I,A = {e(SIA,2)}; galat = {f((RA-1)*100,2)} % + {f(SIA*kk*25*100,2)} % = {f(E*100,2)} %', key='faktor')
sp=(13.52-4.10)/10.0
q('Tanah mengandung Pb 4,10 mg/kg (hasil tanpa penambahan). Ke contoh kedua ditambahkan Pb setara 10,0 mg/kg sebelum ekstraksi, dan hasilnya 13,52 mg/kg. Hitung perolehan kembali. Apakah hasil 4,10 mg/kg perlu dikoreksi?', f'{pc(sp)}; koreksi (4,10/{f(sp,3)} = {f(4.10/sp,2)} mg/kg) hanya sah bila Pb asli dan Pb tambahan berperilaku sama; laporkan perolehan kembali bersama hasil, dan koreksi sesuai aturan metode', key='spike')
kr=0.02*100
RIneed=0.005/kr
q('Kepekaan metode terhadap pengganggu 2 % kepekaan terhadap analit, dan pengganggu 100 kali lebih banyak daripada analit. Dengan *R*A ≈ 1, berapa *R*I paling besar agar galat gangguan di bawah 0,5 %?', f'*R*I ≤ {e(RIneed,2)}')
q('Mengapa perolehan kembali analit yang mendekati 1 sama penting dengan perolehan kembali pengganggu yang mendekati 0?', 'galat total = (*R*A − 1) + *S*I,A·(kepekaan relatif)·(*Q*I/*Q*A); kehilangan analit dan sisa pengganggu sama-sama masuk ke hasil')
q('Dua galat dalam persamaan (14.3) dapat saling meniadakan. Mengapa analis tidak boleh mengandalkan pembatalan semacam itu?', 'kedua suku bergantung pada sampel (jumlah pengganggu, matriks) yang berbeda tiap kali; pembatalan pada satu sampel tidak berulang pada sampel lain')

RA=0.96*0.95*0.99; RI=0.05*0.10*0.20
q('Prosedur terdiri atas tiga tahap dengan *R*A 0,96; 0,95; 0,99 dan *R*I 0,05; 0,10; 0,20. Hitung *R*A, *R*I, dan *S*I,A total. Bila *k*I*C*I°/*C*A° = 50, berapa galat totalnya?', f'*R*A = {f(RA,3)}; *R*I = {e(RI)}; *S* = {e(RI/RA)}; *E* = {f((RA-1)*100,1)} % + {f(RI/RA*50*100,2)} % = {f(((RA-1)+RI/RA*50)*100,1)} %', key='bertahap')
q('Pedoman validasi menerima perolehan kembali 80–110 % untuk kadar 1 ppm, tetapi 98–102 % untuk kadar 10 %. Jelaskan mengapa.', 'pada kadar renik, kehilangan atau kontaminasi beberapa mikrogram (wadah, pereaksi, endapan) sudah merupakan bagian besar analit, dan ketidakpastian pengukurannya sendiri besar; pada kadar tinggi kehilangan yang sama tidak berarti')
print('bertahap',RA,RI)
sub('Menggolongkan pemisahan menurut sifat yang dimanfaatkan')
q('Untuk setiap pemisahan berikut, sebutkan sifat yang dimanfaatkan dan apakah pemisahan itu berbasis kesetimbangan atau laju: (a) penyaringan BaSO₄; (b) ekstraksi I₂ ke heksana; (c) sentrifugasi sel darah; (d) distilasi etanol; (e) dialisis.', '(a) ukuran/kelarutan, kesetimbangan (kelarutan) lalu mekanis; (b) distribusi antara dua pelarut, kesetimbangan; (c) massa jenis dan ukuran, laju; (d) keatsirian, kesetimbangan uap–cair; (e) ukuran molekul terhadap pori, laju difusi')
q('Pilih pemisahan yang cocok: (a) Hg dari limbah organik; (b) protein dari garam; (c) ion Fe³⁺ dari Ni²⁺ dalam larutan; (d) minyak atsiri dari daun.', '(a) penguapan/uap dingin setelah reduksi, atau destruksi tertutup; (b) dialisis/ultrafiltrasi (ukuran); (c) pengendapan hidroksida pada pH terkendali atau ekstraksi; (d) distilasi uap')
q('Mengapa pemisahan berbasis laju umumnya tidak pernah memberi pemisahan sempurna dalam satu langkah?', 'semua zat tetap bergerak, hanya dengan kecepatan berbeda; pita/kelompok saling tumpang tindih oleh difusi dan sebaran kecepatan, sehingga pemisahan sempurna perlu jarak/waktu yang cukup')

sub('Pemisahan mekanis: penyaringan, sentrifugasi, ayakan')
rcf=1.118e-5*15*4000**2
rpm=math.sqrt(5000/(1.118e-5*12))
q('Rotor dengan jari-jari 15,0 cm berputar 4000 rpm. Hitung gaya sentrifugal relatif (RCF). Berapa rpm yang diperlukan pada rotor 12,0 cm untuk mencapai RCF 5000?', f'RCF = {f(rcf,0)} × *g*; {f(rpm,0)} rpm', key='rcf')
g=9.81; eta=0.89e-3
def v_st(d,rho): return 2*(d/2)**2*(rho-997)*g/(9*eta)
v=v_st(2e-6,5560); t=0.04/v
q('Hitung kecepatan pengendapan partikel AgCl (ρ = 5560 kg/m³) berdiameter 2,0 µm dalam air 25 °C (η = 0,89 mPa·s) dan waktu untuk turun 4,0 cm. Berapa waktu itu dalam sentrifus dengan RCF 2000?', f'*v* = {e(v,2)} m/s; {f(t/60,0)} menit; dalam sentrifus {f(t/2000,1)} s', key='stokes')
q('Partikel endapan diperkecil diameternya sepuluh kali (dari 10 µm ke 1 µm). Berapa kali lebih lama waktu mengendapnya? Apa pelajarannya bagi pengendapan gravimetri?', '100 kali (*v* ∝ *d*²); endapan harus dibuat berbutir besar (pencernaan, pengendapan dari larutan encer dan panas)')
q('Kertas saring "bebas abu" dipakai untuk gravimetri. Mengapa "bebas abu", dan mengapa kertas saring tidak dipakai untuk endapan AgCl yang harus dikeringkan pada 110 °C saja?', 'kertas dibakar habis bersama endapan sehingga abunya tidak menambah massa; AgCl tidak dipijarkan (terurai/tereduksi oleh karbon kertas), jadi dipakai cawan saring kaca masir atau porselen berpori yang massanya tetap')
q('Larutan untuk analisis logam jejak disaring melalui membran 0,45 µm. Jelaskan mengapa hasil yang disebut "terlarut" sebenarnya didefinisikan oleh prosedur.', 'koloid dan partikel halus < 0,45 µm ikut lolos dan terhitung "terlarut"; batas 0,45 µm adalah kesepakatan operasional, bukan batas fisika antara larut dan tidak larut')

Vr=0.50; q1=Vr/(Vr+20); q4=(Vr/(Vr+5))**4
q('Endapan basah menahan 0,50 mL larutan induk. Bandingkan fraksi pengotor yang tersisa bila endapan dicuci dengan 20 mL sekaligus dan dengan 4 × 5 mL. Mengapa pencucian tidak mengurangi pengotor yang terperangkap di dalam kristal?', f'sekali: {e(q1)}; 4 × 5 mL: {e(q4)} ({f(q1/q4,0)} kali lebih bersih); pencuci hanya mencapai larutan di permukaan dan pori, bukan ion yang terperangkap di kisi kristal', key='cuci')
print('cuci',q1,q4)

vk=v_st(0.20e-6,5560); tk=0.05/vk; rk=0.05/(vk*600)
kT=1.380649e-23*298.15
def Hsk(d,rho,G=1): return kT/(4/3*math.pi*(d/2)**3*(rho-997)*g*G)
q('Endapan AgCl yang baru terbentuk (ρ = 5560 kg/m³) berupa koloid dengan diameter 0,20 µm dan 20 nm. (a) Hitung waktu partikel 0,20 µm turun 5,0 cm dengan gaya berat dan RCF yang diperlukan agar waktu itu 10 menit. (b) Hitung tinggi skala sedimentasi (25 °C) kedua ukuran dengan gaya berat. (c) Mengapa pencernaan dan penambahan elektrolit (koagulasi) lebih praktis daripada sentrifus untuk gravimetri?', f'(a) *v* = {e(vk,2)} m/s, {f(tk/86400,1)} hari; RCF ≈ {f(rk,0)}; (b) *H* = {e(Hsk(0.2e-6,5560),2)} m dan {f(Hsk(20e-9,5560)*100,1)} cm; (c) koagulasi menggabungkan partikel menjadi gumpalan mikrometer yang mengendap dan tersaring biasa, sedangkan sentrifus tidak memperbesar partikel dan endapan tetap sukar dicuci', key='koloid')
sub('Pemisahan dengan pengendapan: mengatur pH dan pengendap')
KFe=2e-39; KNi=6e-16
def pHs(K,c,n): return 14+L((K/c)**(1/n))
fe_t=pHs(KFe,1e-6,3); ni_s=pHs(KNi,0.010,2)
q(f'Larutan mengandung Fe³⁺ 0,010 M dan Ni²⁺ 0,010 M. Dengan *K*sp Fe(OH)₃ = 2 × 10⁻³⁹ dan Ni(OH)₂ = 6 × 10⁻¹⁶, hitung pH saat Fe³⁺ tinggal 10⁻⁶ M dan pH saat Ni(OH)₂ mulai mengendap. Adakah jendela pH?', f'Fe tuntas pada pH {f(fe_t,2)}; Ni mulai pada pH {f(ni_s,2)}; jendela pH {f(fe_t,1)}–{f(ni_s,1)}', key='hidroksida')
OH=10**(5-14); fe_left=KFe/OH**3
q('Berapa [Fe³⁺] yang tersisa dalam larutan bila pH dijaga 5,00 dengan bufer asetat?', f'{e(fe_left,1)} M')
KMg=7.1e-12
q('Mg²⁺ diendapkan sebagai Mg(OH)₂ (*K*sp 7,1 × 10⁻¹²). Hitung [Mg²⁺] paling besar yang masih larut pada pH 9,00 dan pH 11,00. Bila larutan mengandung Mg²⁺ 0,010 M, pada pH mana Mg mengendap? Mengapa bufer NH₃/NH₄⁺ dengan pH di bawah 9 dipakai untuk mencegah Mg ikut mengendap bersama Fe dan Al?', f'pH 9: {e(KMg/1e-10,2)} M (lebih besar dari 0,010 M, Mg tidak mengendap); pH 11: {e(KMg/1e-6,2)} M (Mg hampir tuntas mengendap); di bawah pH ≈ 9,4 hasil kali [Mg²⁺][OH⁻]² masih di bawah *K*sp')
q('Bagaimana kromium dapat dipisahkan dari besi dengan NaOH berlebih ditambah H₂O₂?', 'Cr(III) dioksidasi menjadi kromat CrO₄²⁻ yang larut dalam basa, sedangkan Fe(OH)₃ tetap mengendap; kelebihan H₂O₂ diuraikan dengan pendidihan')
q('Mengapa hasil perhitungan jendela pH dari *K*sp hanya menjadi titik awal, bukan jaminan pemisahan?', 'kopresipitasi/adsorpsi pada endapan gelatinus, pembentukan kompleks hidrokso dan kompleks lain, kekuatan ion, laju pengendapan, dan nilai *K*sp yang berbeda antar-sumber dan bentuk endapan')

q('Pada pengendapan pertama Fe(OH)₃, 4,0 % Mn²⁺ ikut terseret. Bila jumlah yang terseret sebanding dengan konsentrasinya di larutan, berapa persen Mn semula yang tersisa pada endapan setelah dua dan tiga kali pengendapan?', f'{f(0.04**2*100,2)} %; {f(0.04**3*100,4)} %')

K4Al=Ksp['AlOH3']*1e33; C=0.0050; tol=C*1e-3
lo=14+math.log10((Ksp['AlOH3']/tol)**(1/3)); hi=14+math.log10(tol/K4Al); up=14+math.log10(C/K4Al)
S10=Ksp['AlOH3']/1e-12+K4Al*1e-4
q('Larutan Al³⁺ 0,0050 M (*K*sp Al(OH)₃ = 3 × 10⁻³⁴, log *β*₄ Al(OH)₄⁻ = 33,0). (a) Tentukan rentang pH tempat sedikitnya 99,9 % Al mengendap. (b) Di atas pH berapa semua Al larut kembali? (c) Berapa persen Al hilang bila pengendapan dilakukan pada pH 10,0?', f'(a) pH {f(lo,1)}–{f(hi,1)}; (b) pH {f(up,1)}; (c) *S* = {e(S10,2)} M, {f(S10/C*100,1)} % hilang', key='amfoter')
q('Mengapa Zn²⁺ dapat dipisahkan dari Fe³⁺ baik dengan NaOH berlebih maupun dengan amonia berlebih, sedangkan Mg²⁺ tidak dapat dipisahkan dari Fe³⁺ dengan NaOH berlebih?', 'Zn(OH)₂ amfoter (larut sebagai Zn(OH)₄²⁻ dalam NaOH) dan membentuk kompleks Zn(NH₃)₄²⁺ dalam amonia; Mg(OH)₂ tidak amfoter dan tidak membentuk kompleks amina yang berarti, sehingga dalam NaOH berlebih ia mengendap bersama Fe(OH)₃')
sub('Pengendapan sulfida dan hidroksida yang terkendali')
KK=1.24e-21
def S2(h): return KK*0.10/h**2
KZn=2.5e-22
hz=math.sqrt(KK*0.1*0.020/KZn)
q('Larutan Zn²⁺ 0,020 M dijenuhkan dengan H₂S (0,10 M). Pada pH berapa ZnS mulai mengendap? (*K*a1*K*a2 = 1,24 × 10⁻²¹, *K*sp ZnS = 2,5 × 10⁻²².)', f'pH {f(-L(hz),2)}')
KPb=8.0e-28; KNiS=3.2e-19
h=10**-0.30; s=S2(h)
q('Pb²⁺ dan Ni²⁺ masing-masing 0,010 M dalam HCl dengan pH 0,30, dijenuhkan H₂S 0,10 M. Hitung [S²⁻], [Pb²⁺] sisa, dan *Q*/*K*sp untuk NiS (*K*sp PbS = 8,0 × 10⁻²⁸; NiS = 3,2 × 10⁻¹⁹).', f'[S²⁻] = {e(s,2)} M; [Pb²⁺] sisa = {e(KPb/s,2)} M ({pc(KPb/s/0.01,2)} tertinggal); *Q*/*K*sp NiS = {e(0.01*s/KNiS,2)}: Ni tidak mengendap', key='sulfida')
q('Mengapa CuS, PbS, dan CdS diendapkan dari HCl encer (pH ≈ 0,5), sedangkan ZnS, NiS, CoS, dan MnS baru mengendap dalam larutan amonia/amonium sulfida?', 'sulfida golongan pertama punya *K*sp sangat kecil sehingga [S²⁻] yang kecil dalam asam sudah cukup; golongan kedua punya *K*sp jauh lebih besar dan perlu [S²⁻] yang hanya tercapai pada pH tinggi ([S²⁻] ∝ [H⁺]⁻²)')
q('Jelaskan bagaimana urea dipakai untuk mengendapkan Al(OH)₃ atau Fe(OH)₃ secara homogen.', 'urea terhidrolisis perlahan saat dipanaskan (CO(NH₂)₂ + 3H₂O → CO₂ + 2NH₄⁺ + 2OH⁻), sehingga pH naik merata dan endapan tumbuh lambat, padat, dan mudah disaring')

q('Mengapa ZnS dapat ditemukan pada endapan CuS yang dibiarkan semalam dalam larutan H₂S pada pH 0,5, padahal perhitungan *K*sp menyatakan ZnS tidak mengendap? Bagaimana mencegahnya?', 'pengendapan susulan: larutan sedikit lewat jenuh terhadap ZnS dan permukaan CuS menjadi tempat tumbuh inti ZnS; saring segera setelah pengendapan, jangan dicerna lama')
q('Bagaimana Cd dapat dipisahkan dari Cu sebagai sulfida padahal keduanya mengendap pada pH yang sama? Jelaskan dengan *K*f dan *K*sp.', 'tambahkan sianida berlebih dalam amonia: Cu terikat sangat kuat sebagai Cu(CN)₄³⁻ sehingga [Cu⁺] bebas di bawah batas *K*sp Cu₂S; kompleks sianida Cd lemah sehingga CdS tetap mengendap')
sub('Penguapan, sublimasi, dan pembentukan zat atsiri')
w0=21.3374-20.8650; w1=20.8771-20.8650
q('Cawan platina kosong 20,8650 g. Setelah residu silika tak murni dari 0,7500 g batuan dipijarkan, massa 21,3374 g. Setelah diuapkan dengan HF + H₂SO₄ dan dipijarkan lagi: 20,8771 g. Hitung % SiO₂ dalam batuan.', f'SiO₂ = {f(w0-w1,4)} g = {f((w0-w1)/0.75*100,2)} %', key='silika')
wa=2.5000-2.4312
q('Sebanyak 2,5000 g tepung dikeringkan pada 105 °C sampai massa tetap 2,4312 g. Hitung kadar air. Mengapa hasilnya disebut "hilang pada pengeringan" dan bukan "air"?', f'{f(wa/2.5*100,2)} %; semua zat atsiri lain pada 105 °C ikut hilang, dan sebagian air terikat kuat mungkin tidak keluar')
ash=0.0418/3.1250*100
q('Abu 3,1250 g daun setelah pengabuan kering pada 550 °C adalah 0,0418 g. Hitung kadar abu. Sebutkan dua unsur yang mungkin hilang pada pengabuan kering ini.', f'{f(ash,2)} %; Hg, As, Se, Cd, Pb (sebagian), dan halogen dapat menguap')
q('Iodin dapat dimurnikan dengan sublimasi. Sifat apa yang membuat sublimasi mungkin, dan mengapa teknik ini jarang dipakai untuk pemisahan kuantitatif?', 'tekanan uap padatan cukup tinggi di bawah titik leleh; hanya sedikit zat yang memiliki sifat ini, dan kehilangan/penempelan pada dinding sulit dikendalikan secara kuantitatif')

ab=(31.2240-31.2011)/(36.2318-31.2011)*100
q('Krus kosong 31,2011 g; krus + susu bubuk 36,2318 g; krus + abu 31,2240 g. Hitung kadar abu, dan sebutkan satu akibat bila suhu tanur dinaikkan ke 800 °C.', f'{f(ab,2)} %; sebagian klorida alkali menguap sehingga kadar abu terlalu rendah')
print('abu',ab)

Vg99=math.log(100)*25.0/0.27
q('Toluena (tetapan Henry tak berdimensi 0,27) dilucuti dari 25,0 mL air dengan nitrogen 40 mL/menit. Berapa lama pelucutan agar 99 % toluena terambil, dengan anggapan setiap gelembung setimbang? Bila sampel hanya 5,0 mL, berapa lama?', f'*V*g = {f(Vg99,0)} mL, {f(Vg99/40,1)} menit; untuk 5,0 mL: {f(Vg99/5/40,1)} menit', key='lucut')
q('Mengapa pelucutan nyata dapat memerlukan volume gas lebih besar dari perhitungan persamaan (14.8), dan mengapa sampel sering dihangatkan untuk senyawa seperti MTBE?', 'gelembung yang besar dan naik cepat tidak sempat setimbang dengan cairan, sehingga setiap gelembung membawa uap kurang dari *H*cc*C*; pada contoh ini pemanasan dapat menaikkan *H*cc (kelarutan gas turun dan tekanan uap naik), sehingga eksponen membesar')
sub('Pemisahan sebagai pemekatan')
R,Vs,Vf=0.92,500.0,5.00; F=R*Vs/Vf
q('Cd dalam 500,0 mL air laut dipekatkan dengan kolom penukar ion lalu dielusi menjadi 5,00 mL; perolehan kembali 92 %. Hitung faktor pemekatan. Bila batas deteksi alat 0,20 µg/L, berapa batas deteksi metode untuk air laut?', f'*F* = {f(F,0)}; {f(0.20/F,4)} µg/L', key='pekat')
Vneed=10.0*1.0/(0.95*0.020)
q('Batas deteksi alat untuk Pb 1,0 µg/L. Batas deteksi metode yang diminta 0,020 µg/L, perolehan kembali 95 %, dan ekstrak akhir 10,0 mL. Berapa volume sampel minimal?', f'{f(Vneed,0)} mL')
blank=0.050*Vs/Vf
q('Pereaksi untuk prosedur pemekatan 500,0 mL → 5,00 mL ternyata membawa Cd 0,050 ng per mL sampel yang diolah. Berapa kontribusi blanko dalam ekstrak (ng/mL)? Apa pelajarannya?', f'{f(blank,1)} ng/mL = {f(blank,1)} µg/L dalam ekstrak; kontaminasi ikut dipekatkan dengan faktor yang sama, jadi blanko prosedur harus diukur dan pereaksi harus sangat murni')
q('Jelaskan prinsip kopresipitasi pengumpul (mis. jejak Pb dikumpulkan dengan sedikit Fe(OH)₃).', 'analit jejak terlalu encer untuk mengendap sendiri; endapan pengumpul yang dibuat sengaja menyerap/menjebak analit, lalu dilarutkan dalam volume kecil sehingga analit terpekatkan')

lod=3*1.2/((0.92*500/5))
q('Pada prosedur pemekatan dengan *F* = 92, simpangan baku blanko prosedur dalam larutan ukur 1,2 μg/L, sedangkan batas deteksi alat 2,0 μg/L. Hitung batas deteksi metode menurut blanko dan menurut alat. Mana yang membatasi?', f'blanko: {f(3*1.2,1)}/92 = {f(3*1.2/92,3)} μg/L; alat: {f(2.0/92,3)} μg/L; blanko yang membatasi', key='blanko')
sub('Satu gambaran untuk semua pemisahan: kesetimbangan dan perpindahan')
D,V1,V2=5.0,50.0,25.0; qq=V1/(V1+D*V2)
n=math.ceil(math.log(0.001)/math.log(qq))
q(f'Analit dengan nisbah distribusi *D* = 5,0 diekstraksi dari 50,0 mL air dengan 25,0 mL pelarut organik setiap kali. Hitung fraksi yang tertinggal setelah satu ekstraksi dan jumlah ekstraksi minimal agar yang tertinggal < 0,1 %.', f'*q* = {f(qq,4)} (={f(qq*100,1)} %); {n} kali (sisa {f(qq**n*100,3)} %)', key='distribusi')
qA,qB=1/(1+20),1/(1+0.5)
pur1=(1-qA)/((1-qA)+(1-qB)); pur3=(1-qA**3)/((1-qA**3)+(1-qB**3))
q('Campuran A (*D* = 20) dan B (*D* = 0,5) dalam jumlah mol sama diekstraksi dengan volume organik sama dengan volume air. Hitung kemurnian A dalam fase organik setelah satu kali ekstraksi dan setelah tiga kali ekstraksi (fase organik digabung).', f'satu kali: A {pc(1-qA)}, B {pc(1-qB)}, kemurnian {pc(pur1)}; tiga kali: A {pc(1-qA**3,2)}, B {pc(1-qB**3)}, kemurnian {pc(pur3)}')
one=1-1/(1+4*1); four=1-(1/(1+4*0.25))**4
q('Bandingkan satu ekstraksi 100 mL dengan empat ekstraksi 25 mL untuk *D* = 4 dan 100 mL fase air.', f'satu kali {pc(one)}; empat kali {pc(four)}')
q('Mengapa ekstraksi berulang tidak dapat memisahkan dua zat yang *D*-nya sama, berapa pun banyaknya pengulangan?', 'kedua zat terbagi dengan perbandingan yang sama pada setiap langkah; nisbah keduanya di setiap fase tetap sama dengan nisbah awal, sehingga faktor pemisahan = 1')
q('Apa gagasan kunci Martin dan Synge yang membuat ekstraksi lawan arus berkembang menjadi kromatografi?', 'membuat satu fase diam (ditahan pada padatan) dan fase lain mengalir terus, sehingga ratusan sampai ribuan langkah kesetimbangan terjadi berurutan di dalam satu kolom')

import math as _m
nt=[_m.log(1e4)/_m.log(a) for a in (1.05,1.2)]
q('Berapa tahap ideal diperlukan untuk memperkaya perbandingan dua zat sepuluh ribu kali bila faktor pemisahan per tahap 1,05 dan 1,20?', f'{f(nt[0],0)} tahap; {f(nt[1],1)} tahap', key='tahap')
fDH=1-0.01**(1/3); fBN=99/(3+99)
q('Ion renik mengendap bersama pembawa dengan λ = *D* = 3. Berapa fraksi pembawa yang harus mengendap agar 99 % renik terkumpul bila distribusinya (a) logaritmik, (b) homogen? Pengendapan mana yang lebih hemat pembawa, dan bagaimana kamu mengusahakannya di laboratorium?', f'(a) {pc(fDH)}; (b) {pc(fBN)}; logaritmik lebih hemat; endapkan pembawa perlahan (pengendapan homogen) tanpa pencernaan panjang yang menyeimbangkan ulang kristal', key='doerner')

NOTE='> Data: *K*sp dan tetapan asam dari Lampiran B–C (25 °C); massa atom dari Lampiran A; *g* = 9,81 m/s²; RCF = 1,118 × 10⁻⁵ *r* (cm) × rpm². Soal bertanda **[P]** dibahas di akhir bab.'
lines=[]
for i,(t,qs) in enumerate(S):
    lines.append(f'## Subbab 14.{i+1}: {t}\n')
    if i==0: lines.append(NOTE+'\n')
    lines += qs; lines.append('')
open(os.path.join(os.path.dirname(__file__),'..','bab14','_soal.txt'),'w').write('\n'.join(lines))
print('jumlah soal',sum(len(qs) for _,qs in S))
