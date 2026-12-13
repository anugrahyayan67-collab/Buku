#!/usr/bin/env python3
"""Soal Bab 12 Sel Elektrokimia dan Potensial Elektrode: menghitung jawaban dan menulis bab12/_soal.txt."""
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

F=96485.33; R=8.314462; T=298.15; k=0.05916
def L(x): return math.log10(x)
S=[]
def sub(t): S.append((t,[]))
def q(text,ans,key=None): S[-1][1].append((f'@{key} [P] ' if key else '')+text+' ||| '+ans)

sub('Reaksi redoks dan setengah reaksi')
q('Setarakan reaksi permanganat dengan asam oksalat dalam larutan asam. Berapa elektron dipindahkan per ion MnO₄⁻ dan per molekul H₂C₂O₄?', '2MnO₄⁻ + 5H₂C₂O₄ + 6H⁺ → 2Mn²⁺ + 10CO₂ + 8H₂O; 5 elektron per MnO₄⁻, 2 per H₂C₂O₄')
q('Setarakan reaksi dikromat dengan iodida dalam asam, lalu tentukan oksidator dan reduktornya.', 'Cr₂O₇²⁻ + 6I⁻ + 14H⁺ → 2Cr³⁺ + 3I₂ + 7H₂O; oksidator Cr₂O₇²⁻, reduktor I⁻')
q('Setarakan reaksi iodat dengan iodida dalam asam. Zat apa yang menjadi oksidator dan reduktor, dan apa yang khas dari reaksi ini?', 'IO₃⁻ + 5I⁻ + 6H⁺ → 3I₂ + 3H₂O; iodium dalam IO₃⁻ (+5) dioksidator, I⁻ (−1) reduktor; keduanya menghasilkan zat yang sama, I₂ (komproporsionasi)')
q('Hidrogen peroksida dapat bertindak sebagai oksidator dan reduktor. Tuliskan kedua setengah reaksinya dan reaksi H₂O₂ dengan MnO₄⁻ dalam asam.', 'H₂O₂ + 2H⁺ + 2e⁻ → 2H₂O (oksidator); H₂O₂ → O₂ + 2H⁺ + 2e⁻ (reduktor); 2MnO₄⁻ + 5H₂O₂ + 6H⁺ → 2Mn²⁺ + 5O₂ + 8H₂O')


q('Setarakan reaksi berikut dengan cara setengah reaksi: (a) MnO₄⁻ + SO₃²⁻ → MnO₂ + SO₄²⁻ dalam basa; (b) H₂O₂ + Cr(OH)₄⁻ → CrO₄²⁻ dalam basa. Periksa neraca muatannya.', '(a) 2MnO₄⁻ + 3SO₃²⁻ + H₂O → 2MnO₂ + 3SO₄²⁻ + 2OH⁻ (muatan −8 = −8); (b) 3H₂O₂ + 2Cr(OH)₄⁻ + 2OH⁻ → 2CrO₄²⁻ + 8H₂O (muatan −4 = −4)', key='basa')
nD=25.00*0.02000; nS=27.50*0.1000/6; nE=(nD-nS)*1.5; mE=nE*M('C2H6O')
q('Sebanyak 1,000 mL darah didistilasi; seluruh etanol distilat dioksidasi dengan 25,00 mL K₂Cr₂O₇ 0,02000 M dalam asam, lalu sisa dikromat dititrasi dengan Fe²⁺ 0,1000 M sampai 27,50 mL. Hitung kadar etanol dalam g per 100 mL darah.', f'dikromat total {f(nD,4)} mmol, sisa {f(nS,4)} mmol, etanol {f(nE,4)} mmol = {f(mE,2)} mg; {f(mE/1000*100,3)} g/100 mL', key='etanol')
q('Dalam titrasi yang sama, seorang mahasiswa menghitung dengan anggapan permanganat menerima lima elektron, padahal titrasi dikerjakan dalam larutan hampir netral sehingga MnO₄⁻ berhenti di MnO₂. Berapa faktor galat hasilnya?', 'yang benar 3 elektron; hasil terlalu besar 5/3 = 1,67 kali')
sub('Sel galvani dan sel elektrolisis')
E1=0.7996+0.762
q('Untuk sel Zn | Zn²⁺ (1 M) ‖ Ag⁺ (1 M) | Ag, tuliskan reaksi sel, hitung *E*°sel dan Δ*G*°, dan tentukan anode serta katode.', f'Zn + 2Ag⁺ → Zn²⁺ + 2Ag; {f(E1,3)} V; Δ*G*° = {f(-2*F*E1/1000,0)} kJ; anode Zn, katode Ag')
E2=1.72-0.771
q('Sel Pt | Fe²⁺, Fe³⁺ ‖ Ce⁴⁺, Ce³⁺ | Pt (semua 1 M, *E*° Ce⁴⁺/Ce³⁺ 1,72 V). Hitung *E*°sel dan tulis reaksi spontannya.', f'{f(E2,3)} V; Ce⁴⁺ + Fe²⁺ → Ce³⁺ + Fe³⁺')
E3=0.3419+0.126
q('Sebatang timbal dicelupkan ke dalam larutan Cu²⁺ 1 M. Apakah reaksi terjadi? Hitung *E*°sel dan Δ*G*° untuk reaksinya.', f'ya, Pb + Cu²⁺ → Pb²⁺ + Cu; {f(E3,3)} V; {f(-2*F*E3/1000,1)} kJ')
q('Pada sel elektrolisis larutan CuSO₄ dengan elektrode platina, di mana oksidasi terjadi dan apa tanda elektrode itu? Bandingkan dengan sel galvani.', 'oksidasi di anode (O₂ dari air), yang dihubungkan ke kutub positif sumber; pada sel galvani anode juga tempat oksidasi tetapi bertanda negatif. Definisi anode/katode mengikuti reaksi, bukan tanda')


dEdT=(0.2160-0.2223)/10; dS=F*dEdT; dG=-F*0.2223; dH=dG+T*dS
q('Sel Pt | H₂ (1 bar) | HCl (*a* = 1) | AgCl | Ag mempunyai *E*° = 0,2223 V pada 25 °C dan 0,2160 V pada 35 °C. Untuk reaksi ½H₂ + AgCl → Ag + H⁺ + Cl⁻, hitung Δ*G*°, Δ*S*°, dan Δ*H*° pada 25 °C. Mengapa Δ*S*° negatif?', f'Δ*G*° = {f(dG/1000,2)} kJ/mol; (∂*E*°/∂*T*) = −{e(-dEdT,2)} V/K; Δ*S*° = {f(dS,1)} J/(mol K); Δ*H*° = {f(dH/1000,1)} kJ/mol; gas H₂ hilang dan ion terhidrasi menata molekul air di sekitarnya', key='suhusel')
q('Sebuah sel galvani mempunyai (∂*E*/∂*T*) positif. Apakah sel itu menyerap atau melepas kalor ketika bekerja secara reversibel? Apa artinya bagi baterai yang dipakai di daerah dingin?', 'Δ*S* > 0, sel menyerap kalor *T*Δ*S* dari lingkungan (kerja listrik lebih besar dari −Δ*H*); potensialnya sedikit turun ketika dingin. Pada baterai nyata, penurunan unjuk kerja di suhu dingin lebih banyak berasal dari kinetika dan hambatan dalam yang naik')
sub('Potensial elektrode baku dan SHE')
E4=(0.771+2*(-0.447))/3
q('Hitung *E*° Fe³⁺/Fe dari *E*° Fe³⁺/Fe²⁺ (0,771 V) dan Fe²⁺/Fe (−0,447 V).', f'({f(0.771,3)} + 2 × (−0,447))/3 = {f(E4,3)} V')
q('Apakah Fe³⁺ dapat mengoksidasi I⁻ menjadi I₃⁻ dalam keadaan baku? Hitung *E*°sel.', f'ya; {f(0.771-0.536,3)} V')
E5=0.521-0.153; lk=E5/k
q('Hitung *E*° dan *K* untuk disproporsionasi 2Cu⁺ ⇌ Cu²⁺ + Cu. Apa artinya bagi kestabilan Cu⁺ dalam air?', f'{f(E5,3)} V; log *K* = {f(lk,2)}, *K* = {e(10**lk)}; Cu⁺ tidak stabil dalam air kecuali distabilkan endapan atau kompleks')
q('Logam mana di antara Zn, Fe, Pb, Cu, dan Ag yang larut dalam HCl 1 M dengan membebaskan H₂ (keadaan baku)? Jelaskan dengan *E*°.', 'Zn (−0,762), Fe (−0,447), dan Pb (−0,126) karena *E*° negatif; Cu dan Ag tidak (*E*° positif). Pb larut sangat lambat karena PbCl₂ sukar larut dan lewat-tegangan H₂')

sub('Persamaan Nernst')
q('Hitung potensial kawat platina dalam larutan Fe³⁺ 0,0200 M dan Fe²⁺ 0,0050 M (abaikan koefisien aktivitas).', f'{f(0.771+k*L(4),3)} V')
En=1.104+k/2*L(0.2/0.01)
q('Hitung potensial sel Zn | Zn²⁺ (0,0100 M) ‖ Cu²⁺ (0,200 M) | Cu. Berapa perbandingan [Cu²⁺]/[Zn²⁺] yang membuat sel berhenti bekerja?', f'{f(En,4)} V; {e(10**(-1.104/(k/2)))}', key='nernst')
q('Sel konsentrasi Ag | Ag⁺ (0,00100 M) ‖ Ag⁺ (0,100 M) | Ag. Hitung *E*sel dan tentukan elektrode mana yang menjadi katode.', f'{f(k*2,4)} V; elektrode dalam Ag⁺ 0,100 M')
q('Hitung potensial elektrode hidrogen (*p*H₂ = 1 bar) pada pH 4,00 dan pH 10,00.', f'{f(-k*4,3)} V; {f(-k*10,3)} V')
Ecr=1.33-(k/6)*L(0.0050**2/(0.0100*(1e-2)**14))
q('Hitung potensial Pt dalam larutan Cr₂O₇²⁻ 0,0100 M dan Cr³⁺ 0,0050 M pada pH 2,00.', f'{f(Ecr,3)} V')
print('12.4',En,Ecr)


q('Hitung potensial O₂/H₂O dan H⁺/H₂ pada pH 4,0 dan 10,0. Lalu hitung log *K* oksidasi air oleh Cl₂ (*E*° = 1,358 V) pada pH 0 dan pH 7, dan jelaskan mengapa air klorin tetap dapat disimpan beberapa hari.', f'pH 4: {f(1.229-k*4,3)} dan {f(-k*4,3)} V; pH 10: {f(1.229-k*10,3)} dan {f(-k*10,3)} V; log *K* = {f(4*(1.358-1.229)/k,1)} (pH 0) dan {f(4*(1.358-1.229+7*k)/k,1)} (pH 7); oksidasi air sangat lambat tanpa katalis atau cahaya', key='jendela')
q('Hitung log *K* untuk Zn + 2H⁺ → Zn²⁺ + H₂ pada pH 7 (*E*° Zn²⁺/Zn = −0,762 V). Mengapa seng di air netral hanya bereaksi sangat pelan?', f'*E*(H⁺/H₂) pada pH 7 = {f(-7*k,3)} V; log *K* = {f(2*(-7*k+0.762)/k,1)}; lapisan oksida/hidroksida seng dan lewat-tegangan H₂ yang besar pada seng membuat reaksinya lambat')
sub('Potensial formal')
Ef=0.70+k*L(0.010/0.090)
q('Dalam HCl 1 M (*E*°′ Fe³⁺/Fe²⁺ = 0,70 V), larutan mengandung besi(III) total 0,010 M dan besi(II) total 0,090 M. Hitung potensial Pt, lalu bandingkan dengan hasil memakai *E*° 0,771 V.', f'{f(Ef,3)} V; dengan *E*°: {f(0.771+k*L(1/9),3)} V, selisih {f((0.771-0.70)*1000,0)} mV', key='formal')
q('Hitung *E*° AgSCN/Ag dari *K*sp AgSCN 1,1 × 10⁻¹².', f'{f(0.7996+k*L(1.1e-12),3)} V')
q('Hitung *E*° untuk Ag(NH₃)₂⁺ + e⁻ ⇌ Ag + 2NH₃ bila log β₂ = 7,23.', f'{f(0.7996-k*7.23,3)} V')
q('Mengapa *E*°′ Fe³⁺/Fe²⁺ turun dari 0,771 V menjadi 0,44 V dalam H₃PO₄, sedangkan dalam o-fenantrolina naik menjadi 1,06 V?', 'fosfat mengikat Fe³⁺ jauh lebih kuat dari Fe²⁺ sehingga Fe³⁺ bebas berkurang dan potensial turun; fenantrolina mengikat Fe²⁺ lebih kuat sehingga potensial naik')

sub('Tetapan kesetimbangan dari potensial baku')
lK=2*(0.771-0.536)/k
q('Hitung log *K* untuk 2Fe³⁺ + 3I⁻ ⇌ 2Fe²⁺ + I₃⁻.', f'{f(lK,2)}; *K* = {e(10**lK)}', key='logk')
q('Dari *E*° AgI/Ag (−0,152 V) dan Ag⁺/Ag (0,7996 V), hitung *K*sp AgI.', f'{e(10**((-0.152-0.7996)/k))}')
lb=(0.7996-0.373)/k
q('*E*° Ag(NH₃)₂⁺/Ag adalah 0,373 V. Hitung log β₂ kompleks itu.', f'{f(lb,2)}')
lK2=2*(0.7996-0.3419)/k; ag=math.sqrt(0.005/10**lK2)
q('Kawat tembaga berlebih dicelupkan ke dalam AgNO₃ 0,0100 M. Hitung [Ag⁺] pada kesetimbangan.', f'log *K* = {f(lK2,2)}; [Cu²⁺] = 0,0050 M; [Ag⁺] = {e(ag)} M')
print('12.6',lK,lb,ag)

sub('Elektrode pembanding dan indikator')
Ep=0.771+k
q('Kawat platina dalam larutan dengan [Fe³⁺]/[Fe²⁺] = 10. Hitung potensialnya terhadap SHE, SCE, dan Ag/AgCl (KCl jenuh).', f'{f(Ep,3)} V; {f(Ep-0.241,3)} V; {f(Ep-0.197,3)} V', key='pembanding')
Eag=0.405+0.241; cag=10**((Eag-0.7996)/k)
q('Kawat perak dalam larutan sampel memberi 0,405 V terhadap SCE. Hitung [Ag⁺].', f'{f(Eag,3)} V terhadap SHE; {e(cag)} M')
Ecl=0.087+0.241; ccl=10**((0.2223-Ecl)/k)
q('Elektrode Ag/AgCl dalam larutan sampel memberi 0,087 V terhadap SCE. Hitung [Cl⁻].', f'{e(ccl,3)} M')
q('Berikan satu contoh elektrode indikator jenis pertama, jenis kedua, dan inert, beserta ion yang dapat diukur dengannya.', 'jenis pertama: Ag dalam Ag⁺ (Cu dalam Cu²⁺); jenis kedua: Ag/AgCl untuk Cl⁻; inert: Pt untuk pasangan Fe³⁺/Fe²⁺ atau Ce⁴⁺/Ce³⁺')
print('12.7',cag,ccl)


lH,lLi,lK,lCl=349.8,38.7,73.5,76.3
RTF=R*T/F*1000
EjL=RTF*math.log((lH+lCl)/(lLi+lCl)); EjK=RTF*math.log((lH+lCl)/(lK+lCl))
q('Dengan persamaan Lewis–Sargent, hitung potensial sambungan HCl 0,01 M | LiCl 0,01 M dan HCl 0,01 M | KCl 0,01 M (λ: H⁺ 349,8; Li⁺ 38,7; K⁺ 73,5; Cl⁻ 76,3 S cm² mol⁻¹). Nyatakan selisih keduanya dalam satuan pH. Mengapa jembatan LiCl tidak dipakai untuk elektrode pembanding?', f'{f(EjL,1)} mV dan {f(EjK,1)} mV; selisih {f(EjL-EjK,1)} mV = {f((EjL-EjK)/59.16,3)} satuan pH; Li⁺ jauh lebih lambat dari Cl⁻ sehingga sambungannya sendiri menimbulkan potensial besar', key='sambungan')
q('Mengapa potensial sambungan cair tidak dapat diukur secara terpisah, sedangkan potensial sel dapat?', 'setiap pengukuran memerlukan dua elektrode, sehingga potensial sambungan selalu muncul bersama potensial elektrode lain dan tidak dapat dipisahkan tanpa anggapan termodinamika tambahan (aktivitas ion tunggal tidak terukur)')
sub('Elektrode kaca dan pengukuran pH')
s=(4.6-172.8)/(6.865-4.005); pH=6.865+(-40.2-4.6)/s
q('Elektrode kaca memberi +172,8 mV dalam bufer pH 4,005 dan +4,6 mV dalam bufer pH 6,865. Sampel memberi −40,2 mV. Hitung kemiringan, efisiensi, dan pH sampel.', f'{f(s,2)} mV/pH; {f(-s/59.16*100,1)} %; pH {f(pH,3)}', key='kalibrasi')
q('Hitung kemiringan teoretis elektrode pH pada 15 °C dan 50 °C.', f'{f(R*288.15*math.log(10)/F*1000,2)} mV; {f(R*323.15*math.log(10)/F*1000,2)} mV')
ap=1e-12+1e-11*0.5
q('Elektrode kaca dengan *k*H,Na = 1 × 10⁻¹¹ dipakai dalam larutan pH 12,00 yang mengandung Na⁺ 0,50 M. pH berapa yang terbaca?', f'{f(-L(ap),2)}')
q('Mengapa kalibrasi elektrode pH harus memakai dua bufer yang mengapit pH sampel, dan mengapa elektrode kaca harus disimpan basah?', 'dua bufer menentukan konstanta dan kemiringan; mengapit sampel agar tidak ekstrapolasi; lapisan kaca terhidrasi (gel) diperlukan agar pertukaran H⁺ di permukaan berlangsung')
print('12.8',s,pH,-L(ap))


s10=59.16*283.15/298.15
q('pH meter tanpa kompensasi suhu dikalibrasi pada 25 °C (titik isopotensial pH 7,00). Sampel air sungai bersuhu 10 °C dengan pH sebenarnya 11,00 dan 2,00 diukur tanpa menunggu suhunya sama. Berapa pH yang terbaca?', f'kemiringan 10 °C = {f(s10,2)} mV/pH; terbaca {f(7+4*s10/59.16,2)} dan {f(7-5*s10/59.16,2)}', key='suhuph')
q('Pengukur pH dengan kompensasi suhu otomatis menunjukkan pH bufer amonia 9,25 pada 25 °C dan 8,9 pada 40 °C. Apakah meternya rusak?', 'tidak; kompensasi suhu hanya memperbaiki kemiringan elektrode, sedangkan pH bufer amonia memang turun karena p*K*a NH₄⁺ (dan p*K*w) mengecil saat suhu naik')
sub('Elektrode selektif ion dan potensiometri langsung')
lc=-3+(-3.8-12.5)/28.6; cc=10**lc
q('ESI kalsium (kemiringan 28,6 mV/dekade) memberi +12,5 mV dalam baku Ca²⁺ 1,00 × 10⁻³ M dan −3,8 mV dalam sampel (keduanya dengan pengatur kekuatan ion yang sama). Hitung Ca²⁺ dalam mg/L.', f'{e(cc,3)} M; {f(cc*40.078*1000,1)} mg/L')
cs=1.00*0.0500/26.00; cx=cs/(10**(15.4/59.16)-25/26)
q('ESI natrium dalam 25,00 mL sampel; setelah ditambahkan 1,00 mL NaCl 0,0500 M potensial naik 15,4 mV (kemiringan 59,16 mV). Hitung [Na⁺] sampel.', f'{e(cx,3)} M ({f(cx*22.990*1000,1)} mg/L)', key='adisi')
q('ESI Ca²⁺ dengan *k*Ca,Mg = 0,010 dan *k*Ca,Na = 1,0 × 10⁻³. Hitung galat untuk sampel dengan *a*Ca 1,0 × 10⁻³, *a*Mg 5,0 × 10⁻⁴, dan *a*Na 0,14.', f'Mg {f(0.01*5e-4/1e-3*100,1)} %; Na {f(1e-3*0.14**2/1e-3*100,1)} %; total {f((0.01*5e-4+1e-3*0.14**2)/1e-3*100,1)} %')
q('Berapa galat relatif konsentrasi bila potensial ESI fluorida meleset 0,3 mV? Bagaimana bila elektrodenya untuk Ca²⁺?', f'{f((10**(0.3/59.16)-1)*100,2)} %; {f((10**(0.3/29.58)-1)*100,2)} %')
q('Sebutkan tiga fungsi TISAB pada penentuan fluorida.', 'menetapkan kekuatan ion (koefisien aktivitas sama), menahan pH sekitar 5–5,5 (mencegah HF dan gangguan OH⁻), dan membebaskan F⁻ dari kompleks Al³⁺/Fe³⁺ (CDTA)')
print('12.9',cc,cx)


lod=10**((18.5-200.0)/29.1)
q('Kalibrasi ESI kalsium memberi garis Nernst *E* = 200,0 + 29,1 log *a*Ca (mV) untuk baku 10⁻⁵–10⁻² M, sedangkan pada aktivitas sangat rendah potensial mendatar di 18,5 mV. Hitung batas deteksi (mol/L dan mg/L Ca). Berapa *a*₀ dalam persamaan (12.12)?', f'log *a* = (18,5 − 200,0)/29,1 = {f((18.5-200)/29.1,3)}; batas deteksi {e(lod,2)} M = {f(lod*M("Ca")*1000,3)} mg/L; *a*₀ ≈ {e(lod,1)} M', key='batasdeteksi')
nh=[]
for pH_ in (9.25,12.0):
    fr=1/(1+10**(9.25-pH_)); c_=2.0e-4*fr; nh.append((pH_,fr,c_,9.25+L(c_/0.10)))
q('Elektrode amonia berisi lapisan NH₄Cl 0,10 M (p*K*a 9,25). Sampel berisi amonia total 2,0 × 10⁻⁴ M. Hitung pH lapisan bila sampel diukur pada pH 9,25 dan pada pH 12,0 (anggap [NH₃] lapisan sama dengan [NH₃] sampel). Berapa galat hasil bila kalibrasi dilakukan pada pH 12 tetapi sampel tidak dibasakan?', '; '.join(f'pH {f(p,2)}: fraksi NH₃ {f(fr_,3)}, [NH₃] {e(c_,2)} M, pH lapisan {f(ph,2)}' for p,fr_,c_,ph in nh)+f'; hasil terlalu rendah {f((1-nh[0][1]/nh[1][1])*100,0)} %', key='gas')
q('Mengapa ion amonium dalam sampel tidak terbaca oleh elektrode amonia, padahal ion H⁺ dalam lapisan tipis justru yang diukur?', 'membran hidrofobik hanya dilalui molekul netral yang mudah menguap (NH₃); ion NH₄⁺ tertahan. Elektrode kaca di dalam hanya melihat pH lapisan, yang berubah karena NH₃ yang masuk')
sub('Elektrogravimetri dan pemisahan elektrolitik')
ea=0.7996+k*L(1e-6); ec=0.3419+k/2*L(0.05)
q('Larutan mengandung Ag⁺ 0,050 M dan Cu²⁺ 0,050 M. Pada potensial katode berapa perak selesai terendapkan ([Ag⁺] = 1,0 × 10⁻⁶ M) dan tembaga mulai mengendap? Dapatkah keduanya dipisahkan?', f'Ag selesai {f(ea,3)} V; Cu mulai {f(ec,3)} V; ya, potensial katode antara keduanya (misalnya 0,37 V terhadap SHE)', key='elektrolisis')
q('Sebanyak 0,2000 g paduan dilarutkan, dan nikelnya diendapkan dari larutan amonia. Katode bertambah 0,1254 g. Hitung % Ni.', f'{f(0.1254/0.2*100,2)} %')
Eapp=ec-1.229-1.5*0.5-0.85
q('Hitung tegangan yang harus diberikan untuk mengendapkan Cu dari Cu²⁺ 0,050 M dengan O₂ terbentuk di anode (pH 0, *p*O₂ 1 bar) bila arus 1,5 A, hambatan sel 0,50 Ω, dan lewat-tegangan O₂ 0,85 V.', f'{f(Eapp,2)} V')
q('Mengapa seng tidak dapat ditentukan secara elektrogravimetri dari larutan asam kuat, padahal tembaga dapat?', '*E*° Zn²⁺/Zn (−0,762 V) jauh di bawah potensial pembentukan H₂; air direduksi lebih dahulu sehingga efisiensi arus rendah dan endapan tidak kuantitatif. Seng diendapkan dari larutan basa (sianida atau amonia)')
print('12.10',ea,ec,Eapp)

sub('Kulometri')
q('Berapa gram perak mengendap oleh arus 0,500 A selama 10,0 menit?', f'{f(0.5*600/F*107.868,4)} g')
mc=4.825e-3*352.4/(2*F)*82.14*1000
q('Sikloheksena dalam sampel dititrasi dengan Br₂ yang dibangkitkan dengan arus 4,825 mA; titik akhir setelah 352,4 s. Hitung mg sikloheksena (82,14 g/mol).', f'{f(mc,4)} mg')
mw=3.482/(2*F/18.015/1000)
q('Tablet 0,2135 g dianalisis dengan Karl Fischer kulometri; muatan sampai titik akhir 3,482 C. Hitung mg air dan % air.', f'{f(mw,4)} mg; {f(mw/213.5*100,3)} %', key='kf')
ch=20.00e-3*425.0/F/10.00e-3
q('Asam dalam 10,00 mL larutan dititrasi dengan OH⁻ yang dibangkitkan di katode (20,00 mA, 425,0 s). Hitung konsentrasi H⁺.', f'{e(ch,4)} M')
q('Berapa detik arus 50,0 mA diperlukan untuk menitrasi 1,00 mg air secara Karl Fischer kulometri? Mengapa efisiensi arus harus 100 %?', f'{f(10.712/0.05,0)} s; muatan dipakai sebagai ukuran jumlah analit, sehingga setiap elektron yang dipakai reaksi samping langsung menjadi galat')
print('12.11',mc,mw,ch)

kk=math.log(85.0/21.3)/480; I0_=85.0*math.exp(kk*120); Qp=I0_/1000/kk
q('Perak dalam 100 mL larutan direduksi pada potensial terkendali. Arus 85,0 mA pada *t* = 120 s dan 21,3 mA pada *t* = 600 s. Hitung *k*, *I*₀, muatan total, massa perak, dan waktu sampai 99,99 % perak tereduksi.', f'*k* = {e(kk,3)} s⁻¹; *I*₀ = {f(I0_,1)} mA; *Q* = {f(Qp,2)} C; Ag = {f(Qp/F*M("Ag")*1000,1)} mg; {f(math.log(1e4)/kk,0)} s', key='potkendali')
q('Grafik ln *I* terhadap *t* pada kulometri potensial terkendali mula-mula lurus, lalu mendatar pada arus 0,4 mA yang tidak turun lagi. Apa artinya, dan bagaimana muatan analit dihitung dengan benar?', 'ada arus latar (reduksi O₂ terlarut, pengotor, atau pelarut); kurangkan arus latar dari setiap titik (atau kurangkan 0,4 mA × waktu dari muatan total) sebelum menghitung *Q*; lebih baik hilangkan O₂ dengan gas N₂ dan lakukan pra-elektrolisis blangko')

NOTE='> Data: massa atom dari Lampiran A; potensial baku dan formal dari Lampiran E (25 °C); *F* = 96 485 C/mol; 2,303*RT*/*F* = 0,05916 V pada 25 °C; SCE 0,241 V, Ag/AgCl (KCl jenuh) 0,197 V terhadap SHE. Kecuali disebut lain, aktivitas dianggap sama dengan konsentrasi. Soal bertanda **[P]** dibahas di akhir bab.'
lines=[]
for i,(t,qs) in enumerate(S):
    lines.append(f'## Subbab 12.{i+1}: {t}\n')
    if i==0: lines.append(NOTE+'\n')
    lines += qs; lines.append('')
open(os.path.join(os.path.dirname(__file__),'..','bab12','_soal.txt'),'w').write('\n'.join(lines))
print('jumlah soal',sum(len(qs) for _,qs in S))
