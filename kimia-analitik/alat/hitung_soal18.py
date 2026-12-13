#!/usr/bin/env python3
"""Soal Bab 18 Dasar Kromatografi: menghitung jawaban dan menulis bab18/_soal.txt."""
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
sq=math.sqrt

sub('Dari pita warna Tswett ke kromatografi modern')
q('Suatu zat keluar pada 8,0 menit, sedangkan fase gerak melintasi kolom dalam 2,0 menit. Berapa persen waktu zat berada di fase diam?', pc(6/8,0))
q('Jelaskan dengan bahasa tabung Craig mengapa kolom kromatografi dapat memisahkan dua zat yang koefisien distribusinya hanya berbeda 10 %.', 'kolom setara ribuan tahap kesetimbangan; jarak antarpita tumbuh sebanding jumlah tahap, lebar hanya sebanding akarnya, sehingga selisih kecil akhirnya melebihi lebar pita')
q('Apa yang membuat penemuan Tswett hampir terlupakan selama dua puluh lima tahun, dan apa yang menghidupkannya kembali?', 'diterbitkan di jurnal botani dan ditentang sebagian kimiawan; dihidupkan kembali oleh Kuhn dan Lederer (sekitar 1931) yang memisahkan karotenoid dengan kolom penjerap')

VM_=math.pi*0.15**2*10.0*0.60
q('Kolom KCKT 100 mm × 3,0 mm (diameter dalam) dengan porositas 0,60 dialiri 0,50 mL/menit. Hitung *V*M, *t*M, dan *u* (mm/s). Pada kecepatan berapa pita zat dengan *k* = 4 bergerak?', f'*V*M = {f(VM_,3)} mL; *t*M = {f(VM_/0.5,2)} menit; *u* = {f(100/(VM_/0.5*60),2)} mm/s; pita {f(100/(VM_/0.5*60)/5,3)} mm/s', key='tm')
q('Mengapa laju alir yang sama memberi kecepatan linear yang jauh lebih besar pada kolom berdiameter 2,1 mm daripada 4,6 mm?', 'kecepatan linear = laju alir volume dibagi luas penampang terbuka; luas sebanding dengan kuadrat diameter, (4,6/2,1)² ≈ 4,8 kali')

sub('Menggolongkan kromatografi')
q('Tentukan mekanisme utama: (a) KLT silika; (b) KCKT C18; (c) kolom resin sulfonat untuk asam amino; (d) kolom gel untuk protein; (e) KG kolom polidimetilsiloksan.', '(a) adsorpsi; (b) partisi (fase terbalik); (c) pertukaran ion; (d) eksklusi ukuran; (e) partisi gas–cair')
q('Urutkan keluarnya heksanol, fenol, dan toluena pada KCKT fase terbalik dan pada kolom silika fase normal.', 'fase terbalik: fenol dan heksanol (lebih polar) lebih dulu, toluena terakhir; fase normal: toluena lebih dulu, fenol dan heksanol lebih tertahan (urutan keduanya bergantung pada kondisi)')
q('Mengapa kromatografi afinitas dapat memurnikan satu protein dari ribuan protein lain dalam satu langkah?', 'ligan mengikat protein sasaran secara sangat spesifik (α sangat besar); protein lain lewat, lalu sasaran dilepas dengan mengubah pH, kekuatan ion, atau dengan zat pesaing')

q('Pilih teknik kromatografi untuk: (a) asam amino dalam hidrolisat protein tanpa derivatisasi; (b) benzena, toluena, dan xilena dalam bensin; (c) memurnikan antibodi dari serum; (d) memisahkan *R*- dan *S*-limonena.', '(a) pertukaran ion atau HILIC; (b) KG (atsiri, tahan panas); (c) kromatografi afinitas (protein A atau antigen); (d) KG atau KCKT dengan fase diam kiral')
q('Mengapa HILIC menahan zat yang sangat polar, sedangkan fase terbalik tidak?', 'fase diam polar dengan lapisan air di permukaannya; zat polar berpartisi ke lapisan air itu dari fase gerak kaya asetonitril, kebalikan dari partisi ke C18')

sub('Retensi: faktor retensi dan selektivitas')
tM=1.5; t1,t2=7.2,8.1; k1=(t1-tM)/tM; k2=(t2-tM)/tM
q('Pada KCKT, *t*M = 1,50 menit; dua zat keluar pada 7,20 dan 8,10 menit. Hitung *k*₁, *k*₂, α, dan *K* masing-masing bila *V*M/*V*S = 6,0.', f'*k*₁ = {f(k1,2)}; *k*₂ = {f(k2,2)}; α = {f(k2/k1,3)}; *K* = {f(k1*6,1)} dan {f(k2*6,1)}', key='retensi')
q('Zat dengan *k* = 5,0 pada kolom dengan *t*M = 2,0 menit keluar pada menit ke berapa? Bila panjang kolom dinaikkan 1,5 kali?', f'{f(2*6,1)} menit; {f(3*6,1)} menit (*k* tetap)')
q('Hitung *t*R zat dengan *K* = 50 pada kolom dengan *V*S/*V*M = 0,10 dan *t*M = 1,20 menit.', f'*k* = 5,0; *t*R = {f(1.2*6,2)} menit')
q('Mengapa α = 1 berarti dua zat tidak dapat dipisahkan dengan kolom sepanjang apa pun?', 'kedua zat bergerak dengan kecepatan rata-rata yang sama; jarak antarpuncak nol, sehingga menambah pelat hanya mempersempit puncak yang tetap bertumpuk')

dH_=8.314*math.log(9.5/5.2)/(1/298.15-1/318.15)
q('Suatu zat memiliki *k* = 9,5 pada 25 °C dan 5,2 pada 45 °C. Hitung Δ*H*° perpindahan ke fase diam dan *k* pada 35 °C.', f'Δ*H*° = {f(-dH_/1000,1)} kJ/mol; *k*(35 °C) = {f(9.5*math.exp(dH_/8.314*(1/308.15-1/298.15)),1)}', key='suhu')
q('Mengapa suhu lebih kuat mengatur retensi pada KG daripada pada KCKT fase terbalik?', 'pada KG perpindahan gas → cairan mirip pengembunan dengan Δ*H*° besar (30–60 kJ/mol); pada KCKT Δ*H*° biasanya hanya 5–30 kJ/mol')

sub('Teori pelat')
N1=16*(9.80/0.42)**2; H1=25000/N1
q('Pada kolom KG 25 m, puncak dengan *t*R = 9,80 menit memiliki lebar alas 0,42 menit. Hitung *N* dan *H* (mm).', f'*N* = {f(N1,0)}; *H* = {f(H1,2)} mm', key='pelat')
N2=5.54*(4.25/0.080)**2
q('Puncak KCKT dengan *t*R = 4,25 menit memiliki *W*½ = 0,080 menit pada kolom 10 cm. Hitung *N* dan *H* (µm).', f'*N* = {f(N2,0)}; *H* = {f(100000/N2,1)} µm')
q('Kolom dengan *N* = 12 000 memisahkan zat dengan *t*R = 15,0 menit. Berapa lebar alas puncaknya?', f'{f(4*15/sq(12000),3)} menit')
q('Tunjukkan bahwa 16(*t*R/*W*)² dan 5,54(*t*R/*W*½)² memberi *N* yang sama untuk puncak Gauss.', '*W* = 4σ dan *W*½ = 2,355σ; 16/4² = 1 dan 5,54/2,355² = 1, keduanya memberi *N* = (*t*R/σ)²')

a_,b_=0.10,0.25; W01=a_+b_
q('Puncak dengan *t*R = 12,0 menit memiliki *W*½ = 0,200 menit; pada 10 % tinggi, *a* = 0,10 dan *b* = 0,25 menit. Hitung *N* dari *W*½, faktor asimetri, dan *N* Foley–Dorsey. Apakah memenuhi syarat *A*s ≤ 2,0?', f'*N* = {f(5.54*(12/0.2)**2,0)}; *A*s = {f(b_/a_,2)}; *N*FD = {f(41.7*(12/W01)**2/(b_/a_+1.25),0)}; tidak memenuhi', key='ekor')
q('Sebutkan tiga cara mengurangi ekor puncak basa pada KCKT fase terbalik dan jelaskan mekanismenya.', 'pH rendah (silanol tidak terion); kolom *end-capped* atau silika murni (lebih sedikit silanol aktif); tambahan amina bersaing (menduduki silanol); juga kurangi beban sampel')

sub('Pelebaran pita: persamaan van Deemter')
A,B,C=0.10,0.25,0.010
uo=sq(B/C); Hm=A+2*sq(B*C)
q('Kolom KG terkemas memiliki *A* = 0,10 cm, *B* = 0,25 cm² s⁻¹, *C* = 0,010 s. Hitung *u*opt, *H*min, dan *H* pada 10 cm/s dan 2,5 cm/s.', f'*u*opt = {f(uo,1)} cm/s; *H*min = {f(Hm,2)} cm; *H*(10) = {f(A+B/10+C*10,3)} cm; *H*(2,5) = {f(A+B/2.5+C*2.5,3)} cm', key='vandeemter')
q('Dari tiga data (*u*, *H*) = (1,0; 0,355), (4,0; 0,1625), (10; 0,225) dalam cm/s dan cm, tentukan *A*, *B*, dan *C*.', '*A* = 0,10 cm; *B* = 0,25 cm² s⁻¹; *C* = 0,0050 s (menyelesaikan tiga persamaan linear)')
import numpy as np
M=np.array([[1,1/1.0,1.0],[1,1/4.0,4.0],[1,1/10,10]]); y=np.array([0.10+0.25+0.005,0.10+0.0625+0.02,0.10+0.025+0.05]); sol=np.linalg.solve(M,y)
assert abs(sol[0]-0.10)<1e-9 and abs(sol[2]-0.005)<1e-9
S[-1][1][-1]=S[-1][1][-1].replace('0,355',f(y[0],3)).replace('0,1625',f(y[1],4)).replace('0,225',f(y[2],3))
q('Mengapa kolom kapiler terbuka pada KG tidak memiliki suku *A*?', 'tidak ada butiran yang menciptakan lintasan berbeda; semua molekul mengalir melalui satu saluran terbuka')
q('Mengapa hidrogen sebagai gas pembawa KG memungkinkan analisis lebih cepat daripada nitrogen tanpa banyak kehilangan efisiensi?', 'koefisien difusi zat dalam H₂ lebih besar sehingga suku *C* kecil; *u*opt lebih tinggi dan kurva lebih datar di sisi laju tinggi')

q('Kolom 100 mm berbutiran 3,0 µm dibandingkan kolom 150 mm berbutiran 5,0 µm (keduanya *h* = 2, ν = 3, *D*m = 1,0 × 10⁻⁵ cm²/s). Hitung *N* masing-masing dan perbandingan *t*M serta tekanan (kolom 3 µm terhadap 5 µm) pada *u*opt.', f'*N* = {f(100/0.006,0)} dan {f(150/0.010,0)}; *t*M berbanding {f((100/(3*1e-5/3e-4*10))/(150/(3*1e-5/5e-4*10)),2)}; tekanan berbanding {f((100/150)*(5/3)*(5/3)**2,2)}', key='butir')
q('Mengapa pipa penghubung yang terlalu lebar lebih merusak kolom butiran 1,7 µm daripada kolom 5 µm?', 'volume puncak kolom kecil hanya beberapa mikroliter; varians dari luar kolom dijumlahkan dan menjadi bagian besar dari varians total, sedangkan pada kolom besar bagiannya kecil')

sub('Resolusi dan cara memperbaikinya')
N=8000; a=1.08; k=3.0
Rs=sq(N)/4*(a-1)/a*k/(1+k); Nreq=16*1.5**2*(a/(a-1))**2*((1+k)/k)**2
q('Dua zat dengan α = 1,08 dan *k*₂ = 3,0 dipisahkan pada kolom dengan *N* = 8000. Hitung *R*s dan *N* yang diperlukan untuk *R*s = 1,5. Berapa panjang kolom bila kolom semula 15 cm?', f'*R*s = {f(Rs,2)}; *N* = {f(Nreq,0)}; panjang ≈ {f(15*Nreq/N,0)} cm', key='resolusi')
Rs2=2*(10.4-9.8)/(0.38+0.42)
q('Dua puncak keluar pada 9,80 dan 10,40 menit dengan lebar alas 0,38 dan 0,42 menit. Hitung *R*s.', f'{f(Rs2,2)}')
q('Bila *k* dinaikkan dari 1,0 menjadi 4,0 (α dan *N* tetap), berapa kali *R*s berubah?', f'{f((4/5)/(1/2),2)} kali')
q('Untuk α = 1,02 dan *k* = 5, berapa pelat yang diperlukan untuk *R*s = 1,5? Apa kesimpulanmu?', f'*N* = {f(16*2.25*(1.02/0.02)**2*(6/5)**2,0)}; terlalu besar untuk kolom biasa, sehingga α harus diperbaiki')

N_=16*1.5**2*(1.03/0.03)**2*(5/4)**2
q('Dua zat memiliki α = 1,03 dan *k*₂ = 4. Berapa *N* untuk *R*s = 1,5? Berapa panjang kolom bila *H* = 8 µm? Apa sarannya?', f'*N* = {f(N_,0)}; *L* = {f(N_*8e-4,0)} cm; tidak praktis, ubah kimia sistem untuk menaikkan α', key='mahal')
nc_=1+math.sqrt(25000)/4*math.log(15)
q('Hitung kapasitas puncak kolom *N* = 25 000 untuk elusi dari *t*M sampai 15*t*M. Bila sampel berisi 30 komponen acak, berapa puncak tunggal dan puncak tampak yang diharapkan (Davis–Giddings)?', f'*n*c = {f(nc_,0)}; tunggal ≈ {f(30*math.exp(-60/nc_),0)}; tampak ≈ {f(30*math.exp(-30/nc_),0)}', key='kapasitas')
q('Mengapa waktu analisis untuk resolusi tertentu minimum pada *k* sekitar 2?', 'waktu sebanding dengan *N*(1 + *k*) dan *N* sebanding dengan [(1 + *k*)/*k*]²; fungsi (1 + *k*)³/*k*² minimum pada *k* = 2')

sub('Kromatografi kertas dan lapis tipis; nilai Rf')
q('Pada KLT, garis depan pelarut 7,5 cm dari garis awal. Bercak A pada 2,1 cm dan bercak B pada 3,6 cm. Hitung *R*f, *k*, dan α.', f'*R*f: A {f(2.1/7.5,2)}, B {f(3.6/7.5,2)}; *k*: A {f((7.5-2.1)/2.1,2)}, B {f((7.5-3.6)/3.6,2)}; α = {f(((7.5-2.1)/2.1)/((7.5-3.6)/3.6),2)}', key='rf')
q('Seorang mahasiswa mengukur jarak dari tepi bawah pelat (garis awal 1,0 cm di atas tepi): bercak 4,0 cm, garis depan 9,0 cm. Berapa *R*f yang dilaporkannya dan berapa yang benar?', f'dilaporkan {f(4/9,2)}; benar {f(3/8,3)}')
q('Mengapa bejana KLT harus dijenuhkan uap pelarut sebelum pelat dimasukkan?', 'tanpa kejenuhan, pelarut menguap dari permukaan pelat selama naik, sehingga komposisinya berubah dan *R*f tidak terulang serta garis depan melengkung')
q('Apa guna totolan campuran (sampel + baku di titik yang sama)?', 'bila zatnya sama, terbentuk satu bercak bulat; bila berbeda, terbentuk dua bercak atau bercak memanjang, sehingga perbedaan kecil *R*f terlihat langsung')

RM=lambda R: L((1-R)/R)
n_=(RM(0.12)-RM(0.40))/(L(0.30)-L(0.15)); a2=RM(0.12)+n_*L(0.15); X_=10**((a2-RM(0.25))/n_)
q('Zat memiliki *R*f 0,12 dengan diklorometana yang mengandung metanol fraksi mol 0,15, dan *R*f 0,40 dengan fraksi 0,30. Dengan persamaan Snyder–Soczewiński, tentukan *n* dan fraksi metanol untuk *R*f 0,25.', f'*n* = {f(n_,2)}; *X* = {f(X_,3)}', key='soczewinski')
q('Mengapa KLT dua dimensi dengan dua pelarut yang mekanismenya berbeda dapat memisahkan jauh lebih banyak zat daripada satu dimensi?', 'zat yang bertumpuk pada arah pertama tersebar pada arah kedua; kapasitas puncak kira-kira hasil kali kedua dimensi')

sub('Kromatografi kolom dan kilat')
q('Produk ber-*R*f 0,30 dan pengotor 0,45 pada KLT. Perkirakan CV keduanya dan selisihnya. Apakah pemisahan di kolom kilat mudah?', f'produk {f(1/0.30,1)} CV, pengotor {f(1/0.45,1)} CV; selisih {f(1/0.30-1/0.45,1)} CV, cukup (≥ 1)')
q('Dengan fase gerak lebih lemah, *R*f menjadi 0,18 dan 0,28. Hitung selisih CV dan bandingkan dengan soal sebelumnya.', f'{f(1/0.18,2)} dan {f(1/0.28,2)} CV; selisih {f(1/0.18-1/0.28,2)} CV, lebih besar, tetapi perlu lebih banyak pelarut')
q('Mengapa elusi bergradien dipakai pada kromatografi kilat untuk campuran yang *R*f-nya tersebar dari 0,05 sampai 0,8?', 'fase gerak lemah di awal memisahkan zat yang mudah bergerak; fase gerak dikuatkan bertahap agar zat yang tertahan kuat keluar dengan pita sempit dalam waktu wajar')

q('Mengapa beban sampel yang berlebihan membuat puncak berbentuk segitiga dengan waktu retensi yang maju?', 'isoterm menjadi taklinear (Langmuir): *K* efektif lebih kecil di pusat pita yang pekat, sehingga pusat bergerak lebih cepat dari tepi; muka depan tajam, belakang landai')

sub('Perkenalan kromatografi gas')
tm=1.0; tx,t10,t11=11.5,9.2,14.6
I=100*(10+(math.log10(tx-tm)-math.log10(t10-tm))/(math.log10(t11-tm)-math.log10(t10-tm)))
q('Pada KG isotermal, *t*M = 1,00 menit, dekana keluar pada 9,20 menit, undekana pada 14,60 menit, dan zat X pada 11,50 menit. Hitung indeks retensi Kovats X.', f'*I* = {f(I,0)}', key='kovats')
q('Sebutkan dua syarat zat agar dapat dianalisis dengan KG, dan satu cara bila syarat itu tidak dipenuhi.', 'atsiri pada suhu kolom dan stabil terhadap panas; derivatisasi (misalnya sililasi gugus –OH) atau beralih ke KCKT')
q('Detektor apa yang paling cocok untuk: (a) hidrokarbon dalam bensin; (b) pestisida organoklorin renik; (c) komposisi gas alam (CH₄, CO₂, N₂)?', '(a) FID; (b) ECD; (c) TCD')
q('Mengapa mode split dipakai untuk sampel pekat dan mode splitless untuk analisis renik?', 'split membuang sebagian besar uap agar kolom kapiler tidak kelebihan beban; splitless memasukkan hampir seluruh sampel agar kepekaan maksimum')

q('Sebanyak 2,0 µL ekstrak berisi analit 250 µg/mL disuntikkan dengan perbandingan *split* 100 : 1. Berapa nanogram masuk kolom? Bila FID dapat melihat 0,5 ng, berapa konsentrasi terendah yang dapat diukur dengan *split* ini?', f'{f(2e-3*250/101*1000,2)} ng; {f(0.5e-3*101/2e-3,1)} µg/mL', key='split')
q('Apa fungsi derivatisasi silil pada KG asam lemak dan gula?', 'mengganti H aktif (–OH, –COOH) dengan gugus trimetilsilil sehingga ikatan hidrogen hilang, zat menjadi atsiri dan tidak terurai di injektor')

sub('Perkenalan kromatografi cair kinerja tinggi')
dphi=math.log10(15/4)/4.5
q('Suatu zat memiliki *k* = 15 dengan metanol–air 50 : 50. Dengan *S* = 4,5, berapa persen metanol untuk *k* = 4?', f'Δφ = {f(dphi,3)}; metanol ≈ {f(50+dphi*100,0)} %', key='gradien')
q('Mengapa kolom KCKT dengan butiran 1,7 µm memerlukan pompa bertekanan sangat tinggi?', 'tekanan untuk mendorong cairan melalui unggun terkemas berbanding terbalik dengan kuadrat diameter butiran; butiran 1,7 µm memerlukan sekitar 9 kali tekanan butiran 5 µm')
q('Mengapa fase gerak untuk asam karboksilat pada KCKT fase terbalik sering diasamkan dengan asam format atau fosfat?', 'agar asam berada dalam bentuk HA yang netral: retensi cukup, puncak tajam, dan waktu retensi tidak peka terhadap perubahan kecil pH')

rr=[]
for pH in (3.0,4.8,6.0):
    a=1/(1+10**(pH-4.8)); rr.append(f'pH {f(pH,1)}: *k* = {f(12*a+0.5*(1-a),2)}')
q('Asam lemah (p*K*a 4,8) memiliki *k*HA = 12 dan *k*A = 0,5 pada C18. Hitung *k* pada pH 3,0; 4,8; dan 6,0. Pada pH mana metode paling tahan?', '; '.join(rr)+'; pH 3,0 (jauh dari p*K*a)', key='ph')
q('Metode bergradien dipindahkan ke alat lain dan semua waktu retensi bergeser sekitar 0,8 menit. Apa penyebab yang paling mungkin?', 'volume tunda (dwell volume) alat berbeda: gradien tiba di kolom lebih awal atau lebih lambat')

sub('Elektroforesis')
mu=3.0e-4; V=20000; Lt,Ld=50,40
t=Ld*Lt/(mu*V); Nce=mu*V*Ld/(2*8e-6*Lt)
q('Kapiler EK panjang total 50 cm, panjang ke detektor 40 cm, tegangan 20 kV. Zat dengan μapp = 3,0 × 10⁻⁴ cm² V⁻¹ s⁻¹ dan *D* = 8,0 × 10⁻⁶ cm²/s. Hitung waktu migrasi dan *N*.', f'*t* = {f(t,0)} s; *N* = {e(Nce,2)}', key='ce')
q('Mengapa aliran elektroosmotik hampir tidak melebarkan pita, sedangkan aliran yang didorong tekanan di pipa melebarkannya?', 'aliran elektroosmotik digerakkan di dinding sehingga profilnya datar (sumbat); aliran tekanan berprofil parabola, cairan di tengah lebih cepat daripada di dinding')
q('Urutkan waktu migrasi kation, zat netral, dan anion pada EK dengan aliran elektroosmotik ke katode.', 'kation (paling cepat), zat netral (bersama aliran elektroosmotik), anion (paling lambat, asalkan aliran elektroosmotik lebih besar dari mobilitas anion)')

me=40*50/(3.6*60*20000); ma=40*50/(2.4*60*20000); mb=40*50/(7.5*60*20000)
q('Kapiler EK: *L*t 50 cm, *L*d 40 cm, 20 kV. Penanda netral keluar pada 3,6 menit, ion A pada 2,4 menit, ion B pada 7,5 menit. Hitung μeo dan μep kedua ion, dan tentukan tanda muatannya.', f'μeo = {e(me,3)}; A: μep = {e(ma-me,3)} (kation); B: μep = −{e(me-mb,3)} (anion), dalam cm² V⁻¹ s⁻¹', key='eof')
q('Bagaimana MEKC memisahkan zat netral yang tidak terpisah pada elektroforesis kapiler biasa?', 'surfaktan di atas konsentrasi misel kritis membentuk misel bermuatan yang bergerak dengan kecepatan sendiri; zat netral berpartisi ke misel sesuai hidrofobisitasnya, sehingga muncul fase diam semu')

sub('Analisis kualitatif dan kuantitatif dari kromatogram')
F=(3150/5.0)/(4020/10.0); X=(2210/4100)*10.0/F
q('Campuran baku: kafein 5,0 µg/mL dan baku internal 10,0 µg/mL memberi luas 3150 dan 4020. Sampel yang ditambah baku internal sampai 10,0 µg/mL memberi luas 2210 (kafein) dan 4100 (baku internal). Hitung *F* dan [kafein].', f'*F* = {f(F,3)}; [kafein] = {f(X,2)} µg/mL', key='bakuinternal')
areas=[1250,3400,560]; tot=sum(areas)
q('Kromatogram tiga komponen memberi luas 1250, 3400, dan 560. Hitung persen normalisasi luas. Kapan angka ini sama dengan persen massa?', ', '.join(pc(a/tot,1) for a in areas)+'; hanya bila respons detektor per satuan massa sama untuk ketiga zat')
cal=[(2.0,1050),(4.0,2080),(6.0,3150),(8.0,4180)]
import statistics as st
xs=[c for c,_ in cal]; ys=[a for _,a in cal]; mx=st.mean(xs); my=st.mean(ys)
b=sum((x-mx)*(y-my) for x,y in zip(xs,ys))/sum((x-mx)**2 for x in xs); a0=my-b*mx
q('Kurva baku eksternal: 2,0; 4,0; 6,0; 8,0 µg/mL memberi luas 1050, 2080, 3150, 4180. Sampel memberi luas 2620. Hitung konsentrasinya dengan regresi linear.', f'kemiringan {f(b,1)}; perpotongan {f(a0,1)}; [X] = {f((2620-a0)/b,2)} µg/mL')
q('Sebutkan tiga syarat baku internal yang baik.', 'mirip analit secara kimia (perilaku penyiapan dan respons), terpisah sempurna dari analit dan matriks, tidak ada dalam sampel asli, stabil, dan ditambahkan sedini mungkin')

mm=[60.0/1.0, 30.0/1.8, 10.0/0.5]; tot=sum(mm)
q('Kromatogram KG-FID minyak menunjukkan luas 60,0 %, 30,0 %, dan 10,0 % untuk tiga komponen dengan faktor respons relatif (per massa) 1,0; 1,8; dan 0,5. Hitung persen massa sebenarnya.', ', '.join(pc(x/tot,1) for x in mm), key='normal')
q('Puncak 2,4 mAU dari larutan 0,20 µg/mL; derau garis dasar 0,08 mAU. Hitung S/N, batas deteksi, dan batas kuantisasi.', f'S/N = {f(2.4/0.08,0)}; batas deteksi {f(0.20*3/30,3)} µg/mL; batas kuantisasi {f(0.20*10/30,3)} µg/mL')

NOTE='> Data: waktu dalam menit kecuali disebut lain; puncak dianggap Gauss. Soal bertanda **[P]** dibahas di akhir bab.'
lines=[]
for i,(t,qs) in enumerate(S):
    lines.append(f'## Subbab 18.{i+1}: {t}\n')
    if i==0: lines.append(NOTE+'\n')
    lines += qs; lines.append('')
open(os.path.join(os.path.dirname(__file__),'..','bab18','_soal.txt'),'w').write('\n'.join(lines))
print('jumlah soal',sum(len(qs) for _,qs in S))
