#!/usr/bin/env python3
"""Soal Bab 16 Ekstraksi: menghitung jawaban dan menulis bab16/_soal.txt."""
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

sub('Partisi di antara dua pelarut: koefisien distribusi')
# data: 25,0 mL zat 0,0500 M di air dikocok 10,0 mL oktanol; air sisa 0,00320 M
ca=0.00320; mo=0.0500*25.0-ca*25.0; co=mo/10.0; KD=co/ca
q('Sebanyak 25,0 mL larutan zat netral 0,0500 M dalam air dikocok dengan 10,0 mL oktanol. Setelah setimbang, konsentrasi di air 0,00320 M. Hitung *K*D (oktanol/air) dan log *P*.', f'[A]org = {f(co,4)} M; *K*D = {f(KD,1)}; log *P* = {f(L(KD),2)}', key='kd')
q('Untuk I₂ (*K*D CCl₄/air = 85), berapa persen terekstraksi bila 100 mL larutan air dikocok sekali dengan 5,0 mL CCl₄? Berapa faktor pemekatannya?', f'{pc(1-qn(85,100,5))}; konsentrasi di CCl₄ {f((1-qn(85,100,5))*100/5,1)} kali konsentrasi awal')
dG=-8.314*298.15*math.log(85)/1000
q('Hitung Δ*G*°pindah I₂ dari air ke CCl₄ pada 25 °C dari *K*D = 85.', f'{f(dG,1)} kJ/mol')
q('Mengapa log *P* oktanol–air dipakai untuk meramalkan apakah suatu pestisida akan menumpuk dalam lemak ikan?', 'oktanol meniru lingkungan lipid; zat dengan log *P* besar lebih suka fase lemak, sehingga terakumulasi dalam jaringan berlemak (bioakumulasi)')

sub('Perbandingan distribusi dan pengaruh reaksi samping')
Ka=10**-4.76; KD=0.4
D=[KD*10**-pH/(10**-pH+Ka) for pH in (3,4.76,6)]
q('Asam asetat (p*K*a 4,76) terdistribusi antara kloroform dan air dengan *K*D ≈ 0,4 (anggap tanpa dimerisasi). Hitung *D* pada pH 3,00; 4,76; dan 6,00.', '; '.join(f(x,3) for x in D))
D2=85/(1+710*0.50)
q('Hitung *D* iodin (CCl₄/air, *K*D = 85) bila fase air mengandung KI 0,50 M (*K* I₃⁻ = 710).', f'*D* = {f(D2,3)}')
q('Bila bentuk A⁻ juga sedikit terekstraksi sebagai pasangan ion, apakah *D* pada pH tinggi tetap turun tanpa batas? Jelaskan.', 'tidak; *D* turun sampai mendekati sumbangan pasangan ion (mendatar), karena bentuk A⁻ memberi jalur distribusi kedua')
q('Mengapa *K*D dapat ditentukan dari pengukuran *D* pada pH rendah?', 'pada pH jauh di bawah p*K*a, α_HA ≈ 1 sehingga *D* ≈ *K*D')

sub('Ekstraksi tunggal dan berulang')
D=5.0; Va=100; tot=60
r=[1-qn(D,Va,tot/n,n) for n in (1,2,3,6)]
q('Analit dengan *D* = 5,0 diekstraksi dari 100 mL air dengan total 60 mL pelarut. Hitung persen terekstraksi untuk 1 × 60, 2 × 30, 3 × 20, dan 6 × 10 mL, serta batasnya.', '; '.join(pc(x) for x in r)+f'; batas {pc(1-math.exp(-D*tot/Va))}', key='ulang')
n=math.ceil(math.log(0.001)/math.log(qn(2.0,50,20)))
q('Analit dengan *D* = 2,0 diekstraksi dari 50 mL dengan bagian-bagian 20 mL. Berapa kali ekstraksi agar tertinggal < 0,1 %?', f'*q* = {f(qn(2.0,50,20),4)}; {n} kali')
Dneed=(1/0.01-1)*Va/50
q('Berapa *D* minimum agar 99 % analit terekstraksi dari 100 mL air dalam satu kali dengan 50 mL pelarut?', f'*D* ≥ {f(Dneed,0)}')
q('Jelaskan bagaimana penggaraman menaikkan *D* zat organik netral.', 'garam mengikat banyak air untuk hidrasi ion, sehingga air bebas untuk melarutkan zat organik berkurang; koefisien keaktifan zat organik di air naik dan zat terdorong ke fase organik')

sub('Ekstraksi asam dan basa lemah: pengaruh pH')
def Dacid(KD,pKa,pH): h=10**-pH; return KD*h/(h+10**-pKa)
def Dbase(KD,pKa,pH): h=10**-pH; return KD*10**-pKa/(h+10**-pKa)
dp=[Dacid(30,9.99,pH) for pH in (7,10,12)]
q('Fenol (*K*D eter/air ≈ 30, p*K*a 9,99). Hitung *D* pada pH 7,00; 10,00; dan 12,00, serta persen terekstraksi pada volume sama.', '; '.join(f'pH {p_}: *D* = {f(x,2)} ({pc(x/(1+x))})' for p_,x in zip((7,10,12),dp)), key='asam')
db=[Dbase(20,10.64,pH) for pH in (9,12.6)]
q('Suatu amina alifatik (p*K*a BH⁺ 10,64, *K*D = 20). Hitung *D* pada pH 9,00 dan pada pH 12,64.', f'pH 9: {f(db[0],3)}; pH 12,64: {f(db[1],2)}')
pH1=9.99+L(29)
q('Pada pH berapa *D* fenol (*K*D = 30) turun menjadi 1?', f'pH = 9,99 + log 29 = {f(pH1,2)}')
q('Rancang urutan ekstraksi untuk memisahkan campuran asam benzoat, fenol, dan naftalena dalam eter dengan larutan NaHCO₃ dan NaOH.', 'kocok dengan NaHCO₃ (pH ≈ 8,3): asam benzoat pindah ke air sebagai benzoat; lalu kocok eter dengan NaOH (pH ≈ 13): fenol pindah sebagai fenolat; naftalena (netral) tetap di eter; setiap lapisan air diasamkan untuk mengembalikan asamnya')
q('Mengapa ekstraksi pada pH = p*K*a jarang dipilih untuk analisis kuantitatif?', '*D* = *K*D/2 berubah paling tajam terhadap pH di daerah ini (kemiringan besar); sedikit perubahan pH atau kapasitas penyangga mengubah perolehan kembali, sehingga hasil kurang dapat diulang')

sub('Ekstraksi ion logam dengan pengkelat')
lk=-1.0; n=3; HL=0.05
ph12=-lk/n-L(HL)
q('Suatu ion M³⁺ diekstraksi dengan HL 0,050 M dalam kloroform (volume sama), log *K*ex = −1,0. Hitung pH½ dan rentang pH untuk 1 % sampai 99 % terekstraksi.', f'pH½ = {f(ph12,2)}; 1 %: pH {f(ph12-2/3,2)}; 99 %: pH {f(ph12+2/3,2)}', key='kelat')
D=10**1.8*0.1**2/10**-2
q('Dengan log *K*ex = 1,8 untuk Cu²⁺ dan oksin 0,10 M, hitung *D* dan persen terekstraksi pada pH 2,00 (volume sama).', f'*D* = {f(D,1)}; {pc(D/(1+D),2)}')
q('Tunjukkan bahwa log *D* naik *n* satuan untuk setiap kenaikan satu satuan pH pada ekstraksi kelat.', 'log *D* = log *K*ex + *n* log [HL]org + *n* pH; turunan terhadap pH = *n*')
q('Bagaimana EDTA dapat dipakai untuk mencegah Ni ikut terekstraksi bersama Cu dengan oksin?', 'EDTA mengikat Ni dalam kompleks yang sangat stabil di fase air, menurunkan fraksi Ni²⁺ bebas (α) sehingga *D*Ni turun; pH dipilih sehingga Cu–oksin masih menang atas Cu–EDTA atau dipakai penopeng yang lebih selektif')
q('Mengapa APDC/MIBK sering dipakai sebelum spektrometri serapan atom nyala?', 'memekatkan logam renik dari volume besar air ke volume kecil MIBK, memisahkannya dari garam matriks, dan MIBK memperbaiki pengabutan dan efisiensi nyala sehingga kepekaan naik')

sub('Ekstraksi pasangan ion')
Kex=2.0e3
d1=Kex*1e-3; d2=Kex*5e-3
q('Untuk ekstraksi ClO₄⁻ sebagai pasangan ion dengan Bu₄N⁺, *K*ex = 2,0 × 10³ M⁻¹. Hitung *D* dan persen terekstraksi (volume sama) bila [Bu₄N⁺] di air 1,0 × 10⁻³ M dan 5,0 × 10⁻³ M.', f'*D* = {f(d1,1)} ({pc(d1/(1+d1))}); *D* = {f(d2,0)} ({pc(d2/(1+d2))})', key='pasangan')
q('Pada metode MBAS, mengapa warna biru di lapisan kloroform sebanding dengan surfaktan anionik, bukan dengan biru metilena?', 'biru metilena diberikan berlebih; hanya biru metilena yang berpasangan dengan surfaktan anionik yang dapat pindah ke kloroform, sehingga jumlahnya dibatasi oleh surfaktan')
q('Fe(III) diekstraksi dari HCl 6 M ke eter, tetapi hampir tidak dari HCl 1 M. Jelaskan.', 'pada [Cl⁻] tinggi Fe(III) membentuk FeCl₄⁻ yang dapat berpasangan dengan H⁺ tersolvasi eter; pada HCl encer besi berupa kation terhidrasi yang tidak terekstraksi')

sub('Distribusi lawan arus (Craig)')
p=0.75; nn=30
q('Zat dengan *D* = 3 (*R* = 1) menjalani 30 pemindahan Craig. Hitung *p*, tabung puncak, simpangan baku, dan fraksi di tabung puncak.', f'*p* = 0,75; puncak tabung {f(nn*p,1)}; σ = {f(math.sqrt(nn*p*(1-p)),2)}; T(30,22) = {f(comb(30,22)*p**22*(1-p)**8,3)}, T(30,23) = {f(comb(30,23)*p**23*(1-p)**7,3)}', key='craig')
p1,p2=0.5,0.6
nreq=(1.5*4*(math.sqrt(p1*(1-p1))+math.sqrt(p2*(1-p2)))/2/(p2-p1))**2
q('Dua zat dengan *p* = 0,50 dan 0,60. Berapa pemindahan diperlukan untuk *R*s = 1,5 (*R*s = jarak/(4 × lebar rata-rata))?', f'≈ {f(nreq,0)} pemindahan')
q('Mengapa distribusi lawan arus memisahkan dua zat yang *D*-nya berdekatan, sedangkan ekstraksi berulang biasa tidak?', 'pada distribusi lawan arus setiap zat bergerak dengan kecepatan *p* yang berbeda, sehingga jarak antarpuncak tumbuh sebanding *n* sementara lebar hanya √*n*; ekstraksi berulang biasa mengambil kedua zat ke fase organik yang sama')

sub('Ekstraksi padat–cair dan Soxhlet')
q('Sebanyak 10,000 g kacang tanah halus diekstraksi Soxhlet dengan heksana; lemak yang diperoleh 4,862 g. Hitung kadar lemak kasar. Bila kadar air bahan 6,2 %, berapa kadar lemak atas dasar kering?', f'{f(4.862/10*100,1)} %; atas dasar kering {f(4.862/(10*(1-0.062))*100,1)} %')
q('Mengapa Soxhlet disebut ekstraksi berulang "tanpa batas" dengan sedikit pelarut?', 'pelarut menguap dari labu dan mengembun kembali dalam keadaan murni setiap siklus; analit yang tidak atsiri tertinggal di labu, sehingga sampel selalu dicuci pelarut segar dengan volume pelarut yang sama')
q('Sebutkan dua keadaan ketika Soxhlet tidak cocok.', 'analit peka panas (lama di titik didih pelarut); analit atsiri (ikut menguap); atau bila waktu dan volume pelarut harus dihemat')

sub('Ekstraksi fase padat')
F=0.92*250/0.5
q('Sebanyak 250 mL air minum dilewatkan kartrid SPE; analit dielusi dan ekstraknya dijadikan 0,500 mL (perolehan kembali 92 %). Batas deteksi alat 2,0 µg/L. Hitung faktor pemekatan dan batas deteksi metode.', f'*F* = {f(F,0)}; {f(2.0/F*1000,1)} ng/L', key='spe')
q('Sebutkan empat langkah SPE dan fungsinya.', 'pengkondisian (membasahi sorben), pemuatan (menahan analit), pencucian (membuang matriks yang tertahan lemah), elusi (melepaskan analit dengan sedikit pelarut kuat)')
q('Sorben apa yang dipilih untuk (a) hidrokarbon aromatik polisiklik dari air; (b) asam organik bermuatan dari urine; (c) zat polar dari ekstrak heksana?', '(a) C18 atau polimer fase terbalik; (b) penukar anion (atau campuran fase terbalik–penukar anion); (c) silika atau alumina (fase normal)')

sub('Ekstraksi fluida superkritis dan teknik modern')
K=500; Vf=0.612e-3; Vs=20
fr=K*Vf/(K*Vf+Vs)
q('Serat SPME (*V*f = 0,612 µL, *K*fs = 500) dicelupkan ke 20,0 mL sampel berkadar 50 µg/L. Hitung fraksi dan massa analit terserap pada kesetimbangan.', f'{pc(fr,2)}; {f(fr*50*0.020*1000,1)} ng', key='spme')
q('Mengapa CO₂ superkritis memerlukan pengubah seperti metanol untuk mengekstraksi senyawa polar?', 'CO₂ nonpolar (momen dipol nol); pengubah polar menaikkan polaritas dan kemampuan berikatan hidrogen fluida sehingga zat polar larut')
q('Apa peran MgSO₄ dan NaCl dalam QuEChERS?', 'menarik air (MgSO₄ juga menghidrat dengan melepas panas) dan menggarami fase air sehingga asetonitril memisah membawa pestisida; NaCl mengatur polaritas dan mengurangi zat polar yang ikut')

sub('Memilih pelarut dan merancang ekstraksi')
q('Rancang ekstraksi analit dengan *D* = 4 dari 80 mL air: bandingkan 3 × 20 mL dengan 4 × 15 mL pelarut.', f'3 × 20: {pc(1-qn(4,80,20,3),1)}; 4 × 15: {pc(1-qn(4,80,15,4),1)}')
q('Mengapa etil asetat dan bukan dietil eter yang dianjurkan di laboratorium pengajaran, walaupun keduanya berada di lapisan atas?', 'eter sangat atsiri dan mudah terbakar (titik didih 35 °C) serta membentuk peroksida; etil asetat lebih aman walaupun lebih larut dalam air dan terhidrolisis dalam basa')
q('Sebutkan tiga cara memecah emulsi di corong pisah.', 'menambah NaCl (penggaraman), menyaring melalui wol kaca atau kertas berlapis Na₂SO₄, mensentrifus, atau membiarkan lebih lama/menghangatkan sedikit')

NOTE='> Data: p*K*a dari Lampiran C; *K*D dan *K*ex di soal bersifat ilustratif kecuali disebut lain. Volume fase sama bila tidak disebut. Soal bertanda **[P]** dibahas di akhir bab.'
lines=[]
for i,(t,qs) in enumerate(S):
    lines.append(f'## Subbab 16.{i+1}: {t}\n')
    if i==0: lines.append(NOTE+'\n')
    lines += qs; lines.append('')
open(os.path.join(os.path.dirname(__file__),'..','bab16','_soal.txt'),'w').write('\n'.join(lines))
print('jumlah soal',sum(len(qs) for _,qs in S))
