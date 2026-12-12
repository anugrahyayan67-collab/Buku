#!/usr/bin/env python3
"""Soal Bab 7 Gravimetri: menghitung jawaban dan menulis bab07/_soal.txt."""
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

S=[]  # list of (subbab title, [lines])
def sub(t): S.append((t,[]))
def q(text,ans,key=None):
    S[-1][1].append((f'@{key} [P] ' if key else '')+text+' ||| '+ans)

# ---------------- 7.1
sub('Prinsip gravimetri dan sifat endapan yang diinginkan')
ms=0.4500; mA=0.8125; pCl=mA*A['Cl']/AgCl/ms*100
q('Sebanyak 0,4500 g sampel garam klorida menghasilkan 0,8125 g AgCl. Hitung kadar klorida.', f'{f(pCl)} % Cl')
ms=0.5012; mB=0.2846
q('Pupuk 0,5012 g menghasilkan 0,2846 g BaSO₄. Nyatakan kadarnya sebagai % S dan sebagai % SO₃.', f'{f(mB*A["S"]/BaSO4/ms*100)} % S; {f(mB*SO3/BaSO4/ms*100)} % SO₃')
s0=math.sqrt(Ksp['AgCl']); l0=s0*0.250*AgCl*1000; s1=Ksp['AgCl']/0.005; l1=s1*0.250*AgCl*1000
q('Berapa miligram AgCl larut dalam 250 mL (a) air murni; (b) larutan yang mengandung Cl⁻ berlebih 0,0050 M? Abaikan kompleks klorida.', f'(a) {f(l0)} mg; (b) {f(l1,4)} mg')
sC=math.sqrt(Ksp['CaOx']); lC=sC*0.200*CaC2O4H2O*1000; sC2=Ksp['CaOx']/0.010; lC2=sC2*0.200*CaC2O4H2O*1000
q('Kalsium oksalat monohidrat diendapkan pada pH 7 (oksalat praktis seluruhnya C₂O₄²⁻) dalam volume 200 mL. Hitung massa CaC₂O₄·H₂O yang larut tanpa oksalat berlebih dan dengan oksalat berlebih 0,010 M.', f'{f(lC)} mg; {f(lC2,4)} mg')
q('Sebutkan sifat endapan yang dilanggar pada setiap kasus dan cara mengatasinya: (a) Fe(OH)₃ ditimbang setelah dikeringkan pada 110 °C; (b) CaO dibiarkan di udara sebelum ditimbang; (c) Pb²⁺ diendapkan sebagai PbCl₂; (d) As₂S₃ yang baru mengendap disaring dengan kertas biasa.', '(a) komposisi tidak pasti (air tak tentu): pijarkan menjadi Fe₂O₃; (b) bereaksi dengan udara (menyerap H₂O dan CO₂): timbang cepat dalam wadah tertutup; (c) terlalu larut: pakai PbSO₄ atau PbCrO₄ dengan ion senama; (d) partikel koloid menembus penyaring: gumpalkan dengan elektrolit dan panas, lalu cerna')
mKCl=0.2000; mAgCl=mKCl*AgCl/KCl
q('Berapa gram AgCl yang terbentuk dari 0,2000 g KCl murni? Berapa galat relatif hasil bila penimbangan endapan mempunyai galat 0,2 mg?', f'{f(mAgCl,4)} g; {f(0.2/(mAgCl*1000)*100,3)} %')
V=0.400; h=0.050; al=Ka_HSO4/(Ka_HSO4+h); s=math.sqrt(Ksp['BaSO4']/al); loss=s*V*BaSO4*1000
lim=0.05e-3/(V*BaSO4); Ba_need=Ksp['BaSO4']/(al*lim)
q('BaSO₄ diendapkan dalam 400 mL larutan dengan [H⁺] = 0,050 M (p*K*a HSO₄⁻ = 1,99). (a) Berapa miligram BaSO₄ larut bila barium tidak berlebih? (b) Berapa konsentrasi Ba²⁺ berlebih yang diperlukan supaya kehilangan tidak lebih dari 0,05 mg? (c) Mengapa analis tetap memilih mengendapkan dalam asam?', f'(a) α(SO₄²⁻) = {f(al,3)}, *s* = {e(s,3)} M, {f(loss)} mg; (b) [Ba²⁺] ≥ {e(Ba_need,2)} M; (c) asam menaikkan kelarutan sehingga RSS kecil (kristal besar) dan mencegah pengendapan karbonat, fosfat, dan oksida terhidrat; kehilangan diatasi dengan Ba²⁺ berlebih', key='larut')
print('7.1 larut',al,s,loss,Ba_need)

# ---------------- 7.2
sub('Ukuran partikel dan supersaturasi relatif')
q('Hitung RSS bila konsentrasi sesaat 0,020 M dan kelarutan 2,0 × 10⁻⁵ M.', f'{f((0.02-2e-5)/2e-5,0)}')
SAg=math.sqrt(Ksp['AgCl'])
q('Satu tetes AgNO₃ 0,10 M jatuh ke larutan klorida. Andaikan di titik jatuhnya tetes konsentrasi AgCl sesaat 0,050 M. Hitung RSS.', f'{e((0.05-SAg)/SAg,2)}')
q('Pengendapan diubah dari larutan pekat dingin menjadi larutan lima kali lebih encer yang dipanaskan sehingga kelarutan naik tiga kali. Berapa kali RSS turun (anggap *Q* ≫ *S*)?', 'sekitar 15 kali')
for pH in (5,):
    S5=Ksp['FeOH3']/(10**(pH-14))**3
q('Hitung kelarutan bersyarat Fe(OH)₃ pada pH 5 (*K*sp = 2 × 10⁻³⁹) dan RSS untuk Fe³⁺ 0,010 M. Mengapa endapan ini tidak dapat dibuat kristal besar dengan mengatur pH?', f'*S* = {e(S5,1)} M; RSS ≈ {e(0.01/S5,1)}; bahkan pada pH yang masih dapat mengendapkan besi, *S* jauh terlalu kecil')
q('Urutkan tiga kondisi berikut menurut ukuran partikel yang diharapkan, dari terkecil: (a) BaCl₂ 1 M dituang cepat ke Na₂SO₄ 0,5 M dingin; (b) BaCl₂ 0,05 M diteteskan perlahan ke sulfat 0,01 M dalam HCl 0,05 M panas; (c) sulfat dibangkitkan perlahan dari asam sulfamat dalam larutan barium panas. Jelaskan dengan persamaan von Weimarn.', '(a) < (b) < (c); RSS turun berurutan karena *Q* lokal mengecil (pengenceran, penetesan, pembangkitan merata) dan *S* membesar (asam, panas)')
Ca=0.005; ox=0.010
r=[]
for pH in (2,7):
    Sb=Ksp['CaOx']/(a2ox(10**-pH)*ox); r.append((pH,Sb,(Ca-Sb)/Sb))
q('Larutan Ca²⁺ 0,0050 M dan oksalat total 0,010 M. Hitung kelarutan bersyarat kalsium dan RSS sesaat bila pH tiba-tiba menjadi (a) 2 dan (b) 7 (p*K*a asam oksalat 1,250 dan 4,266). Mengapa prosedur klasik mencampur kalsium dan oksalat dalam suasana asam, lalu menaikkan pH perlahan?', f'(a) *S* = {e(r[0][1],3)} M, RSS {f(r[0][2],0)}; (b) *S* = {e(r[1][1],2)} M, RSS {e(r[1][2],1)}; dalam asam RSS kecil saat inti pertama terbentuk, lalu kenaikan pH perlahan menurunkan kelarutan sedikit demi sedikit sehingga kristal tumbuh tanpa ledakan pengintian', key='rss')
print('7.2 rss',r)

# ---------------- 7.3
sub('Endapan koloid: koagulasi, peptisasi, pencernaan')
rho=5.56
q('Hitung luas permukaan per gram AgCl (ρ = 5,56 g/cm³) bila partikelnya kubus dengan sisi 50 nm.', f'{f(6/(rho*1e6*50e-9),1)} m²/g')
q('AgCl diendapkan dengan Cl⁻ berlebih dalam larutan NaCl. Tuliskan ion lapisan adsorpsi primer dan ion lawannya. Apa yang berubah bila Ag⁺ yang berlebih?', 'Cl⁻ primer, Na⁺ lawan (partikel negatif); dengan Ag⁺ berlebih: Ag⁺ primer, NO₃⁻ lawan (partikel positif)')
q('Mengapa koloid AgCl paling mudah menggumpal di sekitar titik ekuivalen?', 'tidak ada ion kisi yang berlebih untuk diadsorpsi, sehingga muatan partikel dan lapisan listrik ganda paling kecil')
q('Sol bermuatan positif (misalnya Fe(OH)₃) akan digumpalkan dengan NaCl, Na₂SO₄, atau Na₃PO₄. Menurut aturan Schulze–Hardy, berapa perbandingan konsentrasi koagulasi ketiganya?', 'yang menentukan anion: 1 : 1/64 : 1/729 (Cl⁻ : SO₄²⁻ : PO₄³⁻)')
q('Seorang praktikan mencuci endapan Fe₂O₃·*x*H₂O dengan air suling panas dan mendapati filtrat menjadi coklat keruh. Jelaskan gejalanya dan perbaikannya.', 'peptisasi: elektrolit tercuci, lapisan ion lawan mengembang, koloid tersebar lagi; cuci dengan NH₄NO₃ encer panas yang menguap saat dipijarkan')
n10=10/0.2775
q('Untuk kubus AgCl bersisi 20 nm (jarak antarion 0,2775 nm), perkirakan bagian ion yang berada di permukaan. Bandingkan dengan kubus 10 nm (16,7 %).', f'sekitar {f(6/(20/0.2775)*100,1)} % (6/*n* dengan *n* ≈ {f(20/0.2775,0)} ion per sisi); separuh dari kubus 10 nm')
ratio=49.5/0.093
q('Data klasik untuk sol As₂S₃: konsentrasi koagulasi KCl 49,5 mM, BaCl₂ 0,691 mM, AlCl₃ 0,093 mM. (a) Hitung perbandingan terhadap KCl dan bandingkan dengan 1/*z*⁶. (b) Mengapa data ini menunjukkan bahwa ion lawan, bukan ion sejenis, yang menentukan? (c) Mengapa analis gravimetri tetap tidak memakai AlCl₃ untuk menggumpalkan endapan?', f'(a) 49,5/0,691 = {f(49.5/0.691,0)} (teori 64), 49,5/0,093 = {f(ratio,0)} (teori 729); (b) ketiga garam mempunyai anion yang sama (Cl⁻) dan sol bermuatan negatif, sehingga perbedaan hanya berasal dari muatan kation, yaitu ion lawan; (c) Al³⁺ ikut terbawa endapan dan tidak menguap saat dipanaskan, sehingga menambah massa', key='koagulasi')

# ---------------- 7.4
sub('Endapan kristal dan pengendapan dari larutan homogen')
q('Berapa gram urea paling sedikit untuk menetralkan 50 mL HCl 0,40 M?', f'{f(0.05*0.4/2*60.055,2)} g')
q('Partikel endapan tumbuh rata-rata dari 0,2 µm menjadi 2 µm melalui pematangan Ostwald, tanpa kehilangan massa. Berapa kali jumlah partikel dan luas permukaan total berubah?', 'jumlah partikel turun 1000 kali; luas turun 10 kali')
q('Tuliskan reaksi pembangkitan ion sulfat dari asam sulfamat. Ion apa yang paling cocok diendapkan dengan cara ini, dan apa keuntungannya dibanding menambahkan H₂SO₄ encer?', 'NH₂SO₃H + H₂O → NH₄⁺ + H⁺ + SO₄²⁻; Ba²⁺; sulfat muncul merata dan perlahan, RSS kecil, BaSO₄ kristal besar dan murni')
q('Mengapa pematangan Ostwald lebih cepat pada suhu tinggi?', 'kelarutan dan laju pelarutan–pengendapan naik, sehingga partikel kecil melarut dan zatnya pindah ke partikel besar lebih cepat')
need=Ksp['CaOx']/(0.004*0.020)
lo,hi=1e-6,10.0
for _ in range(200):
    mid=math.sqrt(lo*hi)
    if a2ox(mid)>need: lo=mid
    else: hi=mid
pHs=-math.log10(lo)
q('Larutan Ca²⁺ 0,0040 M dan oksalat total 0,020 M. Pada pH berapa CaC₂O₄ mulai mengendap (p*K*a 1,250 dan 4,266, *K*sp 1,7 × 10⁻⁹)?', f'α₂ = {e(need,2)}, [H⁺] = {f(lo,3)} M, pH {f(pHs)}')
# PFHS Al urea
nAl=0.1  # g Al? use 50 mg Al in 0.1 M HCl 100 mL
q('Aluminium 50 mg dalam 100 mL HCl 0,10 M diendapkan dengan hidrolisis urea. (a) Berapa mmol OH⁻ diperlukan untuk menetralkan asam dan mengendapkan semua Al sebagai Al(OH)₃? (b) Berapa gram urea paling sedikit?', f'(a) {f(10+3*50/A["Al"],2)} mmol; (b) {f((10+3*50/A["Al"])/2*60.055/1000,2)} g')
# soal P: PFHS CaC2O4 sisa
Ca0=0.0030; C=0.015
def sisa(pH):
    lo,hi=0,Ca0
    for _ in range(200):
        r=(lo+hi)/2; ox=C-(Ca0-r)
        if r*a2ox(10**-pH)*ox>Ksp['CaOx']: hi=r
        else: lo=r
    return r
out=[(pH,sisa(pH)) for pH in (3,4,5)]
target=Ca0*0.001
pp=1
while sisa(pp)>target: pp+=0.001
q('Kalsium 0,0030 M dan oksalat total 0,015 M dalam 150 mL diendapkan dengan urea. (a) Hitung sisa Ca²⁺ pada pH 3, 4, dan 5. (b) Pada pH berapa sisa kalsium tinggal 0,1 %? (c) Mengapa pemanasan tidak perlu diteruskan sampai pH 8?', f'(a) pH 3: {e(out[0][1],3)} M; pH 4: {e(out[1][1],3)} M; pH 5: {e(out[2][1],3)} M; (b) sekitar pH {f(pp,1)}; (c) di atas pH sekitar 5 oksalat sudah hampir seluruhnya C₂O₄²⁻, sisa kalsium tidak turun lagi berarti, sedangkan pH tinggi menambah risiko pengendapan oksida terhidrat atau magnesium oksalat', key='urea')
print('7.4 urea',out,pp)

# ---------------- 7.5
sub('Kopresipitasi: adsorpsi permukaan, kristal campuran, oklusi, inklusi')
q('Untuk setiap pengotor, sebutkan jenis kopresipitasinya: (a) K⁺ dalam MgNH₄PO₄·6H₂O; (b) Zn²⁺ pada Fe₂O₃·*x*H₂O; (c) kantong larutan induk di antara kristal BaSO₄ yang tumbuh berdempet; (d) NO₃⁻ yang terkubur dalam BaSO₄ yang tumbuh cepat dari larutan Ba(NO₃)₂.', '(a) kristal campuran; (b) adsorpsi permukaan; (c) inklusi mekanis; (d) oklusi')
x=3.0; mFe=x*Fe2O3/M('Fe2S3O12'); mB=3*x/M('Fe2S3O12')*BaSO4
q('Endapan BaSO₄ yang semestinya 0,4000 g membawa 3,0 mg Fe₂(SO₄)₃, yang menjadi Fe₂O₃ saat dipijarkan. Hitung galat relatif.', f'Fe₂O₃ {f(mFe,3)} mg menggantikan BaSO₄ {f(mB,3)} mg; galat {f((mFe-mB)/400*100,2)} %')
mK=2.0;
q('Endapan BaSO₄ 0,5000 g membawa 2,0 mg K₂SO₄ yang sulfatnya berasal dari sampel. Hitung galat relatif dan tandanya.', f'K₂SO₄ 2,0 mg menggantikan BaSO₄ {f(2.0*BaSO4/M("K2SO4"),3)} mg; galat {f((2.0-2.0*BaSO4/M("K2SO4"))/500*100,2)} %')
q('AgCl diendapkan dengan AgNO₃ berlebih dan teroklusi 1,5 mg AgNO₃. Bila endapan semestinya 0,6000 g, berapa galat relatif kadar klorida?', f'+{f(1.5/600*100,2)} % (AgNO₃ tidak mengandung klorida)')
q('Sebutkan cara terbaik mengurangi kopresipitasi Pb²⁺ dalam BaSO₄ dan jelaskan mengapa pencernaan tidak membantu.', 'singkirkan Pb²⁺ sebelum pengendapan (atau topengi); Pb²⁺ menempati posisi kisi Ba²⁺ (kristal campuran) di seluruh kristal, sehingga pematangan tidak melepaskannya')
q('Mengapa kalsium oksalat yang dibiarkan semalam dalam larutan yang mengandung banyak magnesium dapat memberi hasil terlalu tinggi?', 'pascapengendapan: MgC₂O₄ lewat jenuh perlahan mengendap di permukaan CaC₂O₄; saring tidak lama setelah pencernaan singkat')
q('Pengendapan oksida besi terhidrat membawa 4 % Zn²⁺ dari larutan pada setiap pengendapan. Sampel mengandung 150 mg Zn. Berapa seng yang terbawa setelah satu, dua, dan tiga kali pengendapan?', f'{f(150*0.04,1)} mg; {f(150*0.04**2,2)} mg; {f(150*0.04**3,4)} mg')
# P: tanda galat gabungan
fe=2.0; bacl=1.5
mFe=fe*Fe2O3/M('Fe2S3O12'); mB=3*fe/M('Fe2S3O12')*BaSO4
tot=(mFe-mB)+bacl
q('Endapan BaSO₄ yang semestinya 0,5000 g membawa 2,0 mg Fe₂(SO₄)₃ dan 1,5 mg BaCl₂ sekaligus. (a) Hitung galat relatif masing-masing dan galat total. (b) Seorang analis melaporkan bahwa "hasilnya hampir benar, jadi prosedurnya baik". Tanggapi.', f'(a) Fe₂(SO₄)₃: {f((mFe-mB)/500*100,2)} %; BaCl₂: +{f(bacl/500*100,2)} %; total {f(tot/500*100,2)} %; (b) galat besar yang saling meniadakan kebetulan; dengan sampel lain (lebih sedikit besi atau pengendapan lebih lambat) hasilnya bergeser; prosedur harus menghilangkan kedua sumber galat', key='tanda')
print('7.5 tanda',(mFe-mB)/5,bacl/5,tot/5)

# ---------------- 7.6
sub('Penyaringan, pencucian, pengeringan, dan pemijaran; termogravimetri')
q('Endapan menahan 0,4 mL larutan berisi garam asing 8,0 mg. Berapa garam tersisa setelah tiga kali pencucian dengan 10 mL?', f'{f(8.0*(0.4/10.4)**3,5)} mg')
q('Berapa kali paling sedikit endapan yang menahan 0,5 mL cairan harus dicuci dengan 15 mL supaya pengotor tersisa kurang dari 10⁻⁴ bagian?', f'{math.ceil(math.log(1e-4)/math.log(0.5/15.5))} kali')
mg=M('MgNH6PO10H12') if False else None
MgNH4PO4=M('MgNH4PO4'); MgAP6=MgNH4PO4+6*H2O
q('Hitung persentase massa sisa ketika MgNH₄PO₄·6H₂O dipijarkan menjadi Mg₂P₂O₇.', f'{f(Mg2P2O7/(2*MgAP6)*100,2)} %')
q('Suatu termogram 20,00 mg hidrat CuSO₄·5H₂O menunjukkan sisa 14,23 mg setelah dataran kedua penguraian air. Berapa molekul air yang lepas sampai dataran itu, dan zat apa yang tersisa?', f'{f((20-14.23)/H2O/(20/M("CuSO9H10")),2)} mol H₂O per mol, yaitu 4 H₂O; sisa CuSO₄·H₂O (teori {f(M("CuSO5H2")/M("CuSO9H10")*20,2)} mg)')
q('Mengapa krus yang masih hangat ditimbang lebih ringan dari massa sebenarnya?', 'arus konveksi udara panas yang naik di sekitar krus mengangkatnya; selain itu permukaan dingin di desikator menyerap lapisan air berbeda')
q('Kalsium ditimbang sebagai CaO, tetapi 4 % kalsium masih berupa CaCO₃. Berapa galat relatifnya?', f'+{f(0.04*CO2/CaO*100,2)} %')
# P: TGA campuran
x=0.40  # fraction CaC2O4·H2O; MgC2O4·2H2O other
MgOx2H=M('MgC2O6H4')
m0=30.00; mCa=x*m0; mMg=(1-x)*m0
m_end=mCa*CaO/CaC2O4H2O + mMg*MgO/MgOx2H
# MgC2O4 → MgO directly ~500°C; at 600 °C: CaCO3 + MgO
m600=mCa*CaCO3/CaC2O4H2O + mMg*MgO/MgOx2H
diff=m600-m_end
xr=(diff/(CO2/CaC2O4H2O))/m0
q(f'Campuran CaC₂O₄·H₂O dan MgC₂O₄·2H₂O bermassa 30,00 mg dipanaskan. Pada 600 °C sisanya CaCO₃ dan MgO ({f(m600,3)} mg); pada 1000 °C sisanya CaO dan MgO ({f(m_end,3)} mg). (a) Hitung massa CaC₂O₄·H₂O dalam campuran. (b) Mengapa selisih dua dataran itu hanya berasal dari kalsium?', f'(a) selisih {f(diff,3)} mg = CO₂ dari CaCO₃, sehingga CaC₂O₄·H₂O = {f(diff,3)} × {f(CaC2O4H2O,2)}/{f(CO2,2)} = {f(xr*m0,2)} mg ({f(xr*100,1)} %); (b) magnesium oksalat terurai langsung menjadi MgO di bawah sekitar 500 °C, sedangkan MgCO₃ tidak stabil pada 600 °C; hanya CaCO₃ yang melepas CO₂ di antara 600 dan 1000 °C', key='tga')
print('7.6 tga',m600,m_end,diff,xr)

# ---------------- 7.7
sub('Menghitung hasil: faktor gravimetri')
for an,fo,a,b in []: pass
q('Hitung faktor gravimetri untuk: (a) FeO dari Fe₂O₃; (b) K₂O dari KB(C₆H₅)₄; (c) MgO dari Mg(C₉H₆NO)₂; (d) Zn dari Zn₂P₂O₇.', f'(a) {f(2*FeO/Fe2O3,4)}; (b) {f(K2O/(2*KBPh4),4)}; (c) {f(MgO/MgOx2,4)}; (d) {f(2*A["Zn"]/Zn2P2O7,4)}')
q('Bijih 0,7500 g menghasilkan 0,4012 g Fe₂O₃. Nyatakan kadar besi sebagai % Fe dan % Fe₃O₄.', f'{f(0.4012*2*A["Fe"]/Fe2O3/0.75*100,2)} % Fe; {f(0.4012*2*Fe3O4/(3*Fe2O3)/0.75*100,2)} % Fe₃O₄')
q('Pupuk 1,2500 g menghasilkan 0,1985 g Mg₂P₂O₇. Hitung kadar P₂O₅ dan P.', f'{f(0.1985*P2O5/Mg2P2O7/1.25*100,2)} % P₂O₅; {f(0.1985*2*A["P"]/Mg2P2O7/1.25*100,2)} % P')
q('Pupuk kalium 0,5000 g diendapkan dengan tetrafenilborat menghasilkan 0,4520 g KB(C₆H₅)₄. Hitung kadar sebagai % K₂O.', f'{f(0.4520*K2O/(2*KBPh4)/0.5*100,2)} % K₂O')
mneed=0.30*0.2743/0.36
q('Berapa gram batu kapur (sekitar 36 % Ca) yang harus ditimbang untuk memperoleh sekitar 0,30 g CaC₂O₄·H₂O?', f'{f(0.30*A["Ca"]/CaC2O4H2O/0.36,3)} g')
# indirect AgCl+AgBr
mt=0.6000; mN=0.3000/0.6;
xN=0.2400; xB=0.6000-xN
mAg=xN*AgCl/NaCl+xB*AgBr/NaBr
fN=AgCl/NaCl; fB=AgBr/NaBr; xs=(mAg-fB*mt)/(fN-fB)
q(f'Campuran NaCl dan NaBr bermassa 0,6000 g menghasilkan {f(mAg,4)} g campuran AgCl dan AgBr. Hitung kadar NaCl.', f'{f(xs,4)} g NaCl, {f(xs/mt*100,2)} %')
# P indirect with sensitivity: Ca and Mg oxide mixture weighed? Use CaO+MgO from carbonates
mt=0.4000; ox=0.2140
fC=CaO/CaCO3; fM=MgO/MgCO3
x=(ox-fM*mt)/(fC-fM)
x2=(ox+0.0002-fM*mt)/(fC-fM)
q('Campuran CaCO₃ dan MgCO₃ bermassa 0,4000 g dipijarkan menjadi campuran CaO dan MgO bermassa 0,2140 g. (a) Hitung kadar CaCO₃. (b) Berapa perubahan hasil (dalam % mutlak) bila massa oksida 0,2 mg lebih besar? (c) Apa yang membuat metode ini kurang peka?', f'(a) {f(x,4)} g, {f(x/mt*100,2)} %; (b) faktor penguat 1/({f(fC,4)} − {f(fM,4)}) = {f(1/(fC-fM),2)}; hasil berubah {f((x2-x)/mt*100,2)} % mutlak (menjadi {f(x2/mt*100,2)} %); (c) kedua karbonat menyisakan fraksi massa oksida yang berbeda tidak terlalu jauh (0,560 dan 0,478), sehingga penyebutnya kecil dan galat diperbesar', key='taklangsung')
print('7.7 taklangsung',x,x/mt,x2/mt,1/(fC-fM))

# ---------------- 7.8
sub('Pengendap anorganik dan organik (DMG, 8-hidroksikuinolin)')
q('Baja 0,8000 g memberi 0,1854 g Ni(DMG)₂. Hitung kadar nikel.', f'{f(0.1854*A["Ni"]/NiDMG/0.8*100,3)} %')
nNi=0.030/A['Ni']*1000
q('Berapa mL larutan DMG 1 % (b/v) diperlukan secara stoikiometri untuk mengendapkan 30,0 mg nikel?', f'{f(2*nNi*116.12/10,1)} mL')
q('Magnesium 12,0 mg diendapkan sebagai Mg(C₉H₆NO)₂ dan, pada percobaan lain, sebagai Mg₂P₂O₇. Hitung massa kedua endapan dan galat relatif akibat galat penimbangan 0,2 mg.', f'oksinat {f(12*MgOx2/Mg,1)} mg ({f(0.2/(12*MgOx2/Mg)*100,3)} %); Mg₂P₂O₇ {f(12*Mg2P2O7/(2*Mg),1)} mg ({f(0.2/(12*Mg2P2O7/(2*Mg))*100,2)} %)')
q('Larutan berisi Al³⁺ dan Mg²⁺. Rancang pemisahan dan penentuan keduanya dengan 8-hidroksikuinolin.', 'endapkan Al(Q)₃ dari penyangga asetat (pH sekitar 5), saring; naikkan pH filtrat dengan amonia (pH ≥ 9), endapkan Mg(Q)₂; keringkan dan timbang masing-masing')
q('Sebutkan dua perbedaan pengendap pembentuk kelat dan pengendap pembentuk garam, dengan satu contoh masing-masing.', 'kelat: mengikat logam membentuk cincin dan melepas proton, endapan netral (DMG, oksin); pembentuk garam: ion besar berpasangan dengan ion lawan tanpa cincin (tetrafenilborat untuk K⁺)')
q('Mengapa besi(III) ditopengi dengan tartrat sebelum nikel diendapkan dengan DMG dari larutan amonia?', 'tanpa tartrat Fe(OH)₃ mengendap dalam amonia dan ikut tertimbang; kompleks tartrat menahan besi dalam larutan')
# P: KBPh4 pupuk + NH4 interference
mK2O_true=0.600*0.30  # sample 0.6000 g, 30 % K2O
nK=2*mK2O_true/K2O
NH4=0.10e-3 # mol? NH4+ 0.50 mmol
nN=0.50e-3; mNH4B=nN*M('NH4BC24H20')
mtrue=nK*KBPh4; mobs=mtrue+mNH4B; rep=mobs*K2O/(2*KBPh4)/0.6*100
q('Pupuk 0,6000 g mengandung 30,00 % K₂O dan juga 0,50 mmol NH₄⁺ yang tidak disingkirkan. Natrium tetrafenilborat mengendapkan kalium dan amonium sebagai KB(C₆H₅)₄ dan NH₄B(C₆H₅)₄. (a) Berapa massa endapan seharusnya dan yang sebenarnya? (b) Berapa % K₂O yang akan dilaporkan? (c) Bagaimana amonium disingkirkan atau ditopengi?', f'(a) {f(mtrue,4)} g seharusnya; {f(mobs,4)} g sebenarnya; (b) {f(rep,2)} % K₂O; (c) diuapkan dengan pemanasan dalam basa (lepas sebagai NH₃), atau ditopengi dengan formaldehida (membentuk heksametilenatetramina) sebelum pengendapan', key='kalium')
print('7.8 kalium',mtrue,mobs,rep)

# ---------------- 7.9
sub('Gravimetri penguapan: air, CO₂, analisis pembakaran CHN')
q('Cawan kosong 12,4501 g; cawan dan biji kopi 17,5025 g; setelah dikeringkan 17,0832 g. Hitung kadar air.', f'{f((17.5025-17.0832)/(17.5025-12.4501)*100,2)} %')
q('Kristal BaCl₂·*x*H₂O 1,2215 g kehilangan 0,1801 g ketika dipanaskan. Hitung *x*.', f'{f((0.1801/H2O)/((1.2215-0.1801)/M("BaCl2")),2)}, jadi *x* = 2')
q('Antasida 1,0000 g diolah dengan asam; CO₂ yang diserap askarit 0,3980 g. Bila karbonatnya NaHCO₃, berapa persen NaHCO₃ dalam tablet?', f'{f(0.3980*NaHCO3/CO2*100,2)} %')
C=0.0102*A['C']/CO2; Hh=0.00365  # placeholder
# CHN: ibuprofen C13H18O2
Mi=M('C13H18O2'); ms=5.000; mco2=ms*13*CO2/Mi; mh2o=ms*9*H2O/Mi
mco2r=round(mco2,3); mh2or=round(mh2o,3)
c=mco2r*A['C']/CO2; hh=mh2or*2*A['H']/H2O; o=ms-c-hh
nc=c/A['C']; nh=hh/A['H']; no=o/A['O']; mn=min(nc,nh,no)
q(f'Pembakaran 5,000 mg ibuprofen (C, H, O) menghasilkan {f(mco2r,3)} mg CO₂ dan {f(mh2or,3)} mg H₂O. Tentukan rumus empirisnya.', f'C {f(c/ms*100,2)} %, H {f(hh/ms*100,2)} %, O {f(o/ms*100,2)} %; perbandingan C : H : O = {f(nc/mn,2)} : {f(nh/mn,2)} : 1 = 6,5 : 9 : 1, sehingga C₁₃H₁₈O₂')
print('7.9 ibu',mco2,mh2o,nc/mn,nh/mn)
q('Mengapa dalam analisis pembakaran penyerap air diletakkan sebelum penyerap CO₂?', 'askarit juga menyerap air dan menghasilkan air dari reaksinya; bila air belum ditahan, massa CO₂ terlalu besar dan massa H₂O terlalu kecil')
q('Endapan silika kotor 0,5120 g; setelah diolah HF dan dipijarkan, sisa 0,0158 g. Sampel 1,5000 g. Hitung % SiO₂ dan galat bila langkah HF dilewati.', f'{f((0.5120-0.0158)/1.5*100,2)} % SiO₂; tanpa HF {f(0.5120/1.5*100,2)} %, galat +{f(0.0158/1.5*100,2)} % mutlak')
# P: dolomit CO2
ms=0.5000; xc=0.60; mCaCO3=xc*ms; mMgCO3=(1-xc)*ms
mco2=mCaCO3*CO2/CaCO3+mMgCO3*CO2/MgCO3
apparent=mco2*CaCO3/CO2/ms*100
q(f'Batu dolomitik 0,5000 g melepas {f(mco2,4)} g CO₂. (a) Hitung kadar "CaCO₃" bila semua karbonat dianggap CaCO₃. (b) Bila batu hanya mengandung CaCO₃ dan MgCO₃, hitung kadar masing-masing. (c) Apa pelajarannya?', f'(a) {f(apparent,2)} % (lebih dari 100 %, mustahil); (b) dari *x* + *y* = 0,5000 dan {f(CO2/CaCO3,4)}*x* + {f(CO2/MgCO3,4)}*y* = {f(mco2,4)}: CaCO₃ {f(mCaCO3,4)} g (60,00 %), MgCO₃ {f(mMgCO3,4)} g (40,00 %); (c) hasil lebih dari 100 % membuktikan anggapan keliru; satu ukuran (CO₂) dengan anggapan komposisi yang salah memberi angka yang tampak teliti tetapi tidak bermakna', key='dolomit')
print('7.9 dolomit',mco2,apparent)

# ---------------- 7.10
sub('Penerapan dan batas gravimetri')
q('Sebutkan dua alasan gravimetri disebut metode absolut dan satu syarat yang harus dipenuhi agar sebutan itu sah.', 'hasil hanya bergantung pada massa terukur dan massa molar; tidak ada kalibrasi dengan zat acuan analit; syarat: endapan murni, lengkap, dan komposisi pasti')
q('Berapa volume air yang diperlukan untuk memperoleh 150 mg BaSO₄ bila sulfat 400 mg/L?', f'{f(150/(400*BaSO4/SO4)*1000,0)} mL')
q('Bandingkan waktu dan ketelitian penentuan klorida dengan gravimetri AgCl dan dengan titrasi perak nitrat. Kapan kamu memilih gravimetri?', 'gravimetri: beberapa jam, galat ≤ 0,1 %; titrasi: beberapa menit, galat 0,1–0,3 %; gravimetri untuk penentuan acuan atau sertifikasi, sedikit sampel bernilai tinggi, atau untuk memeriksa metode lain')
q('Sebuah tepung mengandung air 12,0 %, abu 0,6 %, lemak 1,4 %, dan protein 10,5 %. Hitung karbohidrat "secara selisih". Bila galat setiap komponen ±0,2 % mutlak (acak, bebas), berapa galat karbohidrat?', f'{f(100-12-0.6-1.4-10.5,1)} %; ±{f(math.sqrt(4*0.2**2),1)} % mutlak')
q('Analit kelumit 5 µg/g akan ditentukan gravimetri dengan bentuk timbang yang FG-nya 0,5. Berapa gram sampel diperlukan untuk memperoleh 50 mg endapan? Apa kesimpulanmu?', '20 kg sampel; gravimetri tidak praktis untuk analit kelumit')
# P: bahan acuan / metode primer
mt=0.5000; truepct=40.00
q('Analis memvalidasi metode turbidimetri sulfat dengan membandingkannya terhadap gravimetri BaSO₄ pada lima sampel air (sulfat sekitar 300 mg/L). Gravimetri memakai 200 mL sampel. (a) Berapa massa BaSO₄ yang diharapkan? (b) Bila galat penimbangan gabungan 0,2 mg dan kehilangan karena kelarutan di bawah 0,05 mg, berapa galat relatif terbesar gravimetri? (c) Mengapa gravimetri layak dijadikan acuan di sini, tetapi tidak untuk sulfat 10 mg/L?', f'(a) {f(0.2*300*BaSO4/SO4,1)} mg; (b) sekitar {f(0.25/(0.2*300*BaSO4/SO4)*100,2)} %; (c) pada 300 mg/L endapan cukup besar sehingga galat penimbangan dan kelarutan kecil dibanding hasil; pada 10 mg/L, 200 mL hanya memberi {f(0.2*10*BaSO4/SO4,1)} mg BaSO₄ sehingga galatnya beberapa persen', key='acuan')

# ---- tulis
NOTE='> Data: massa atom dari Lampiran A; *K*sp dari Lampiran B dan p*K*a dari Lampiran C, semua pada 25 °C. Abaikan aktivitas kecuali disebut. Soal bertanda **[P]** dibahas di akhir bab.'
lines=[]
for i,(t,qs) in enumerate(S):
    lines.append(f'## Subbab 7.{i+1}: {t}\n')
    if i==0: lines.append(NOTE+'\n')
    lines += qs
    lines.append('')
out=os.path.join(os.path.dirname(__file__),'..','bab07','_soal.txt')
open(out,'w').write('\n'.join(lines))
print('jumlah soal',sum(len(qs) for _,qs in S))
