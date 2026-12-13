#!/usr/bin/env python3
"""Soal Bab 10 Titrasi Pengendapan: menghitung jawaban dan menulis bab10/_soal.txt."""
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
K=dict(AgCl=1.8e-10,AgBr=5.0e-13,AgI=8.3e-17,AgSCN=1.1e-12,Ag2CrO4=1.2e-12)
def Vp(pAg,Ca,Va,Cb,k):
    ag=10**-pAg; d=ag-k/ag; return Va*(Ca+d)/(Cb-d)
def pA(V,Ca,Va,Cb,k): return brentq(lambda p: Vp(p,Ca,Va,Cb,k)-V,-math.log10(Cb)+1e-6,30)
Ag=A['Ag']; Cl=A['Cl']; Br=A['Br']; NaCl=M('NaCl'); KCl=M('KCl'); KBr=M('KBr'); AgNO3=M('AgNO3')
S=[]
def sub(t): S.append((t,[]))
def q(text,ans,key=None): S[-1][1].append((f'@{key} [P] ' if key else '')+text+' ||| '+ans)

# 10.1
sub('Argentometri dan syarat reaksi pengendapan')
q('Sebanyak 4,2468 g AgNO₃ baku primer dilarutkan menjadi 250,0 mL. Hitung konsentrasinya.', f'{f(4.2468/AgNO3*1000/250,5)} M')
c=0.2104/NaCl*1000/35.62
q('Sebanyak 0,2104 g NaCl memerlukan 35,62 mL AgNO₃. Hitung konsentrasi AgNO₃.', f'{f(c,4)} M')
q('Hitung fraksi analit yang belum mengendap di titik ekuivalen bila konsentrasi analit di titik ekuivalen 0,0100 M, untuk AgCl, AgBr, dan AgI.', '; '.join(f'{k} {e(math.sqrt(K[k])/0.01*100,2)} %' for k in ('AgCl','AgBr','AgI')))
q('Mengapa larutan AgNO₃ disimpan dalam botol cokelat, dan mengapa larutan KSCN harus dibakukan?', 'Ag⁺ tereduksi oleh cahaya menjadi perak logam; KSCN higroskopis dan tidak cukup murni untuk ditimbang sebagai baku primer, sehingga dibakukan terhadap AgNO₃')
q('Berapa gram AgNO₃ harus ditimbang untuk membuat 500,0 mL larutan yang 1,00 mL-nya setara dengan 1,00 mg Cl⁻?', f'{f(1/Cl*AgNO3*0.5,4)} g ({f(1/Cl,5)} M)')
nmin=0.028/0.001
q('Sampel klorida akan dititrasi dengan AgNO₃ 0,1000 M memakai buret 50 mL. Supaya galat baca buret (±0,028 mL) tidak lebih dari 0,1 %, berapa massa NaCl minimum dalam sampel? Bila sampel adalah garam dengan sekitar 98 % NaCl, berapa massa yang kamu timbang supaya volume titran sekitar 35 mL?', f'minimal 28 mL titran, {f(28*0.1*NaCl,0)} mg NaCl; untuk 35 mL: {f(35*0.1*NaCl/0.98,0)} mg garam', key='rencana')
print('10.1',c)

# 10.2

def gD(I): sI=math.sqrt(I); return 10**(-0.51*(sI/(1+sI)-0.3*I))
q('Hitung kelarutan AgBr (*K*sp 5,0 × 10⁻¹³) dalam air murni dan dalam HNO₃ 0,10 M (μ = 0,10), memakai persamaan Davies. Berapa persen kenaikannya?', f'air: {e(math.sqrt(5e-13),3)} M; μ 0,10: γ = {f(gD(0.1),3)}, *s* = {e(math.sqrt(5e-13)/gD(0.1),3)} M; naik {f((1/gD(0.1)-1)*100,0)} %', key='aktivitas')
b1_,b2_,b3_=10**3.31,10**5.31,10**5.35
sT=lambda c: K['AgCl']*(1/c+b1_+b2_*c+b3_*c*c)
q('Dengan tetapan kompleks perak–klorida subbab 10.1 (log β₁ 3,31; log β₂ 5,31; log β₃ 5,35), hitung kelarutan total AgCl bila [Cl⁻] = 0,050 M dan 0,50 M. Spesies apa yang dominan pada masing-masing? Berapa kali kelarutan pada 0,50 M dibanding kelarutan minimum?', f'0,050 M: {e(sT(0.05),2)} M (AgCl₂⁻ dominan, AgCl(aq) masih berarti); 0,50 M: {e(sT(0.5),2)} M (AgCl₂⁻ dan AgCl₃²⁻); {f(sT(0.5)/sT(1/math.sqrt(b2_)),0)} kali minimum ({e(sT(1/math.sqrt(b2_)),2)} M)', key='kompleks')
q('Pada gravimetri perak sebagai AgCl, seorang praktikan menambahkan HCl pekat sangat berlebih "supaya pasti semua mengendap". Apa yang terjadi dan mengapa?', 'kelarutan AgCl justru naik karena terbentuk AgCl₂⁻ dan AgCl₃²⁻ (di atas sekitar 10⁻² M Cl⁻); hasil terlalu rendah. Kelebihan secukupnya, [Cl⁻] sekitar 10⁻³–10⁻² M')
sub('Kurva titrasi pengendapan')
vs=(0,10,20,24.5,25,25.5,30,40)
r=[pA(v,0.1,25,0.1,K['AgBr']) if v>0 else None for v in vs]
q('Sebanyak 25,00 mL NaBr 0,1000 M dititrasi dengan AgNO₃ 0,1000 M. Hitung pAg dan pBr pada 10,00; 20,00; 24,50; 25,00; 25,50; 30,00; dan 40,00 mL.', '; '.join(f'{v} mL: pAg {f(p,2)}, pBr {f(12.30-p,2)}' for v,p in zip(vs[1:],r[1:])))
q('Untuk titrasi soal sebelumnya, hitung dengan persamaan (10.3) volume yang memberi pAg 9,00; 7,00; dan 5,00.', '; '.join(f(Vp(p,0.1,25,0.1,K['AgBr']),3)+' mL' for p in (9,7,5)))
r2=[pA(v,0.05,40,0.08,K['AgSCN']) for v in (10,24.9,25,25.1)]
q('Sebanyak 40,00 mL KSCN 0,0500 M dititrasi dengan AgNO₃ 0,0800 M. Hitung pAg pada 10,00; 24,90; 25,00; dan 25,10 mL.', '; '.join(f(x,2) for x in r2))
r3=[pA(v,0.02,50,0.02,K['AgCl']) for v in (49.5,49.9,50,50.1,50.5)]
q('Sebanyak 50,00 mL NaCl 0,0200 M dititrasi dengan AgNO₃ 0,0200 M. Hitung pAg pada 49,50; 49,90; 50,00; 50,10; dan 50,50 mL. Bandingkan pAg pada 49,90 mL dengan hasil pendekatan stoikiometri, dan jelaskan selisihnya.', '; '.join(f(x,2) for x in r3)+f'; pendekatan memberi [Cl⁻] = 0,002 mmol/99,9 mL = 2,0 × 10⁻⁵, pAg {f(9.745-(-math.log10(0.002/99.9)),2)}; neraca massa lengkap memperhitungkan AgCl yang larut kembali (√*K*sp sebanding dengan sisa Cl⁻)', key='kurva')
q('Mengapa pAg + pCl = p*K*sp berlaku di setiap titik kurva setelah tetes pertama titran, tetapi tidak sebelum titrasi dimulai?', 'hubungan *K*sp hanya berlaku bila larutan setimbang dengan endapan AgCl; sebelum ada endapan, [Ag⁺][Cl⁻] < *K*sp')
q('Turunkan persamaan (10.3) dari neraca massa perak dan klorida.', 'Ag total = [Ag⁺](V+V_X) + n(AgCl); Cl total = [Cl⁻](V+V_X) + n(AgCl); dikurangkan: C_Ag V − C_X V_X = ([Ag⁺] − [Cl⁻])(V + V_X); disusun untuk V')
print('10.2',r,r2,r3)

# 10.3

gk=[]
for V in (33.0,34.0,35.0,36.0):
    E=round((558-59.16*pA(V,0.05*31.40/40,40,0.05,K['AgCl'])),1); gk.append((V,E,(40+V)*10**((E-400)/59.16)))
n_=len(gk); sx=sum(g[0] for g in gk); sy=sum(g[2] for g in gk); sxx=sum(g[0]**2 for g in gk); sxy=sum(g[0]*g[2] for g in gk)
mg=(n_*sxy-sx*sy)/(n_*sxx-sx*sx); cg=(sy-mg*sx)/n_
q('Sebanyak 40,00 mL larutan klorida dititrasi dengan AgNO₃ 0,0500 M memakai elektrode perak. Sesudah titik ekuivalen terbaca: '+'; '.join(f'{f(V,2)} mL, {f(E,1)} mV' for V,E,_ in gk)+'. Dengan $G = (40{,}00 + V)\\cdot 10^{(E - 400)/59{,}16}$ (*E* dalam mV), tentukan *V*e dan [Cl⁻].', 'G = '+'; '.join(f(g[2],2) for g in gk)+f'; *V*e = {f(-cg/mg,2)} mL; [Cl⁻] = {f(-cg/mg*0.05/40,5)} M', key='gran')
q('Elektrode perak dengan *E*°′ = 0,558 V (terhadap kalomel jenuh). Hitung *E* di titik ekuivalen titrasi klorida dan titrasi iodida (pAg 4,87 dan 8,04). Mengapa nilai *E*°′ yang tepat tidak diperlukan untuk menemukan titik ekuivalen?', f'{f(558-59.16*4.87,0)} mV dan {f(558-59.16*8.04,0)} mV; titik ekuivalen ditentukan dari bentuk kurva (titik belok) atau perpotongan garis Gran, dan *E*°′ hanya menggeser kurva atau mengubah kemiringan garis')
sub('Faktor yang menentukan ketajaman titik akhir')
jj=[(C,pA(24.95,C/2,50,C,K['AgCl'])-pA(25.05,C/2,50,C,K['AgCl'])) for C in (0.2,0.1,0.05)]
q('Hitung lompatan pAg antara 99,8 % dan 100,2 % titik ekuivalen untuk titrasi 50,00 mL klorida *C*/2 dengan AgNO₃ *C*, untuk *C* = 0,2; 0,1; dan 0,05 M.', '; '.join(f'{f(C,2)} M: {f(j,2)}' for C,j in jj))
q('Dalam campuran etanol–air, *K*sp AgCl turun menjadi sekitar 1/10 nilai dalam air. Bagaimana pengaruhnya terhadap pAg di titik ekuivalen dan terhadap lompatan pAg?', 'p*K*sp naik 1 satuan: pAg di titik ekuivalen naik 0,5 satuan, pAg sebelum titik ekuivalen naik sekitar 1 satuan, sesudah titik ekuivalen tidak berubah, sehingga lompatan membesar sekitar 1 satuan')
q('Mengapa titik akhir titrasi klorida dapat muncul terlalu dini bila titran ditambahkan cepat tanpa pengocokan?', 'AgCl menyerap Cl⁻ berlebih di permukaannya; Ag⁺ yang masuk bertemu larutan yang tampak sudah kehabisan Cl⁻ bebas sebelum Cl⁻ teradsorpsi sempat bereaksi, dan konsentrasi Ag⁺ setempat tinggi memicu indikator')
jb=[(k,pA(24.95,0.0025,50,0.005,K[k])-pA(25.05,0.0025,50,0.005,K[k])) for k in ('AgCl','AgBr','AgI')]
q('Titran AgNO₃ 0,00500 M dipakai untuk 50,00 mL halida 0,00250 M. Hitung lompatan pAg dari 99,8 % ke 100,2 % untuk Cl⁻, Br⁻, dan I⁻. Halida mana yang masih dapat dititrasi dengan indikator?', '; '.join(f'{k} {f(j,2)}' for k,j in jb)+'; Br⁻ dan I⁻', key='encer')
print('10.3',jj,jb)

# 10.4

rows=[]
for p in (7.0,6.0,5.0,4.0):
    ag=10**-p; x=K['AgBr']/ag; rows.append(f'pAg {f(p,1)}: {f((ag-x)*75/2.5*100,3)} %')
q('Sebanyak 50,00 mL NaBr 0,0500 M dititrasi dengan AgNO₃ 0,1000 M (volume di titik akhir sekitar 75 mL). Hitung galat titik akhir bila titrasi dihentikan pada pAg 7,0; 6,0; 5,0; dan 4,0. Bandingkan jendela pAg untuk ±0,1 % dengan jendela klorida pada Contoh 10.9.', '; '.join(rows)+f'; jendela ±0,1 %: pAg {f(brentq(lambda p:(10**-p-K["AgBr"]/10**-p)*75/2.5*100-0.1,2,10),2)}–{f(brentq(lambda p:(10**-p-K["AgBr"]/10**-p)*75/2.5*100+0.1,2,12),2)}, jauh lebih lebar dari klorida (4,42–5,33) karena *K*sp AgBr lebih kecil', key='galatpag')
q('Mengapa titik akhir yang terlalu dini dan terlalu lambat sebesar satu satuan pAg dari titik ekuivalen tidak memberi galat yang sama besar?', 'sebelum titik ekuivalen galat ditentukan oleh [X⁻] = *K*sp/[Ag⁺], sesudahnya oleh [Ag⁺]; kurva tidak simetris dalam galat kecuali di sekitar pAg = ½p*K*sp, dan pada pAg jauh dari titik ekuivalen suku yang satu tumbuh sepuluh kali per satuan pAg')
sub('Titrasi campuran halida')
ag=K['AgCl']/0.1; i=K['AgI']/ag
q('Larutan berisi I⁻ 0,0100 M dan Cl⁻ 0,1000 M. Abaikan perubahan volume. Berapa [Ag⁺] saat AgCl mulai mengendap, dan berapa persen I⁻ yang belum mengendap?', f'[Ag⁺] = {e(ag,2)} M; [I⁻] = {e(i,2)} M, {e(i/0.01*100,2)} %')
ag2=K['AgCl']/0.05; b2=K['AgBr']/ag2
q('Larutan berisi Br⁻ 0,0500 M dan Cl⁻ 0,0500 M. Abaikan perubahan volume dan kristal campuran. Berapa persen Br⁻ tersisa saat AgCl mulai mengendap? Bila dalam praktik 1,5 % klorida ikut mengendap bersama AgBr, berapa galat penentuan bromida dan klorida?', f'{f(b2/0.05*100,2)} %; bromida terlalu tinggi +1,5 %, klorida terlalu rendah −1,5 % (jumlah keduanya tetap benar)')
v1,v2=18.30,42.65
q(f'Sebanyak 25,00 mL campuran KI dan KCl dititrasi secara potensiometri dengan AgNO₃ 0,1000 M. Titik ekuivalen pertama {f(v1,2)} mL dan kedua {f(v2,2)} mL. Hitung konsentrasi I⁻ dan Cl⁻ dalam g/L sebagai KI dan KCl.', f'I⁻ {f(v1*0.1/25,5)} M = {f(v1*0.1/25*M("KI"),3)} g/L KI; Cl⁻ {f((v2-v1)*0.1/25,5)} M = {f((v2-v1)*0.1/25*KCl,3)} g/L KCl', key='campuran')
nCl=None
# NaCl+KBr total halida gravimetri+titrasi
m=0.5000; vt=58.40
# x NaCl + y KBr = 0.5 g ; x/NaCl + y/KBr = 5.840 mmol
import numpy as np
x,y=np.linalg.solve([[1,1],[1/NaCl,1/KBr]],[0.5,0.005840])
q(f'Sebanyak 0,5000 g campuran NaCl dan KBr dilarutkan dan dititrasi dengan AgNO₃ 0,1000 M (metode Mohr) sampai {f(vt,2)} mL. Hitung % NaCl dan % KBr, dengan anggapan sampel hanya berisi kedua garam itu.', f'NaCl {f(x/0.5*100,1)} %; KBr {f(y/0.5*100,1)} %')
q('Mengapa titik ekuivalen kedua pada titrasi campuran iodida dan klorida tidak dapat dideteksi dengan baik oleh metode Mohr, tetapi dapat dengan potensiometri?', 'kromat teradsorpsi kuat pada AgI sehingga warna kabur, dan indikator hanya memberi satu titik akhir; elektrode perak mengikuti pAg di seluruh kurva dan memperlihatkan kedua lompatan')
print('10.4',ag,i,b2,x,y)

# 10.5

fK=AgCl/KCl; fB=AgBr/KBr
import numpy as _np
a_,b_=_np.linalg.solve([[1,1],[fK,fB]],[0.3000,0.5200])
q('Sebanyak 0,3000 g campuran yang hanya berisi KCl dan KBr menghasilkan 0,5200 g endapan AgCl + AgBr. Hitung % KCl dan % KBr. Berapa faktor pembesar galat penimbangan endapan terhadap massa KBr?', f'KCl {f(a_/0.3*100,1)} %; KBr {f(b_/0.3*100,1)} %; faktor gravimetri {f(fK,4)} dan {f(fB,4)}, pembesar 1/({f(fK,4)} − {f(fB,4)}) = {f(1/(fK-fB),2)}', key='taklangsung')
q('Mengapa analisis tidak langsung Cl⁻/Br⁻ dari mol dan massa tetap memberi hasil yang benar walaupun bromida dan klorida membentuk kristal campuran?', 'kedua pengukuran (mol Ag⁺ total dan massa endapan total) tidak bergantung pada bagaimana Cl dan Br tersusun dalam endapan; kristal campuran hanya mengganggu pemisahan dua titik ekuivalen')
sub('Metode Mohr')
for cr in (0.0050,0.0010):
    pass
ag5=math.sqrt(K['Ag2CrO4']/0.0010); cl5=K['AgCl']/ag5
q('Hitung [Ag⁺] saat Ag₂CrO₄ mulai mengendap bila [CrO₄²⁻] = 0,0010 M, dan galat (%) untuk 2,00 mmol Cl⁻ dalam 80 mL.', f'[Ag⁺] = {e(ag5,2)} M; [Cl⁻] = {e(cl5,2)} M; galat +{f((ag5-cl5)*80/2.0*100,3)} %')
q('Titrasi 0,2500 g sampel memerlukan 32,15 mL AgNO₃ 0,1012 M dengan kromat; blanko indikator 0,10 mL. Hitung % Cl.', f'{f((32.15-0.10)*0.1012*Cl/250*100,2)} %')
a=10**-6.51/(10**-5.5+10**-6.51); ag=math.sqrt(K['Ag2CrO4']/(0.0025*a)); cl=K['AgCl']/ag
q('Pada pH 5,5, berapa fraksi kromat yang berbentuk CrO₄²⁻ (p*K*a HCrO₄⁻ 6,51)? Hitung galat titik akhir untuk kromat total 0,0025 M dan 2,50 mmol Cl⁻ dalam 100 mL.', f'α = {f(a,3)}; [Ag⁺] = {e(ag,2)} M; galat +{f((ag-cl)*100/2.5*100,2)} %', key='mohrph')
q('Mengapa metode Mohr tidak dapat dipakai dalam larutan beramonia?', 'Ag⁺ membentuk Ag(NH₃)₂⁺ sehingga [Ag⁺] bebas kecil; AgCl larut sebagian dan Ag₂CrO₄ baru mengendap jauh sesudah titik ekuivalen')
q('Bagaimana blanko indikator metode Mohr dibuat, dan mengapa ditambahkan CaCO₃?', 'air bebas klorida dengan jumlah kromat dan volume yang sama, dititrasi sampai warna yang sama; CaCO₃ (bebas klorida) meniru endapan putih AgCl sebagai latar sehingga warna yang dibandingkan sama')
q('Mengapa Ag⁺ tidak dapat dititrasi langsung dengan NaCl memakai indikator kromat? Usulkan cara agar metode Mohr tetap dapat dipakai untuk perak.', 'Ag₂CrO₄ langsung mengendap pada awal titrasi karena Ag⁺ berlebih, dan berubah lambat menjadi AgCl; tambahkan NaCl baku berlebih lalu titrasi balik sisa Cl⁻ dengan AgNO₃ memakai kromat')
print('10.5',ag5,a)

# 10.6

agE=math.sqrt(K['Ag2CrO4']/0.0025); rr=[]
for pH in (7.0,7.5,8.0):
    nh=0.050*10**-9.25/(10**-pH+10**-9.25); al=1/(1+10**3.31*nh+10**7.22*nh*nh); rr.append((pH,nh,al,(agE/al-K['AgCl']/agE)*100/2.5*100))
q('Air limbah mengandung amonium total 0,050 M. Titrasi Mohr: kromat 0,0025 M, 2,50 mmol Cl⁻, 100 mL di titik akhir. Hitung galat titik akhir pada pH 7,0; 7,5; dan 8,0 (p*K*a NH₄⁺ 9,25; log β₁ 3,31; log β₂ 7,22). Sampai pH berapa titrasi masih dapat diterima?', '; '.join(f'pH {f(p,1)}: [NH₃] {e(n,2)} M, α_Ag {f(a,3)}, galat +{f(g,2)} %' for p,n,a,g in rr)+'; hanya sekitar pH 7 atau lebih rendah (atau pakai Volhard)', key='amonium')
q('Dengan kromat 0,0050 M, pada pH berapa Ag₂O mulai mengendap ketika [Ag⁺] mencapai nilai titik akhir ([Ag⁺][OH⁻] = 2,0 × 10⁻⁸)?', f'[Ag⁺] = {e(math.sqrt(K["Ag2CrO4"]/0.005),2)} M; pH {f(14+math.log10(2e-8/math.sqrt(K["Ag2CrO4"]/0.005)),2)}')
sub('Metode Volhard')
q('Sebanyak 25,00 mL larutan AgNO₃ dititrasi dengan KSCN 0,0950 M sampai 26,30 mL. Hitung konsentrasi AgNO₃.', f'{f(26.30*0.095/25,5)} M')
q('Sebanyak 0,3500 g sampel bromida dilarutkan, diasamkan, ditambah 40,00 mL AgNO₃ 0,1000 M, lalu dititrasi balik dengan KSCN 0,1000 M sampai 11,25 mL. Hitung % Br. Mengapa AgBr tidak perlu disaring?', f'{f((4.0-1.125)*Br/350*100,2)} %; AgBr tidak lebih larut dari AgSCN, sehingga tidak bereaksi dengan SCN⁻')
fescn=6.4e-6
res=[]
for fe in (0.010,0.10):
    scn=fescn/(10**3.03*fe); ag=K['AgSCN']/scn; cl=K['AgCl']/ag; res.append((fe,scn,cl))
q('Ulangi Contoh 10.16 dengan [Fe³⁺] = 0,10 M (bukan 0,010 M). Berapa [Cl⁻] yang dilepaskan AgCl, dan berapa galatnya untuk 3,832 mmol Cl⁻ dalam 100 mL? Apa kesimpulanmu?', f'[SCN⁻] = {e(res[1][1],2)} M; [Cl⁻] = {e(res[1][2],2)} M; galat {f(-res[1][2]*100/3.832*100,3)} %; menaikkan Fe³⁺ sepuluh kali mengecilkan galat sepuluh kali', key='volhard')
q('Sebanyak 10,00 mL larutan yang mengandung I⁻ ditambah 25,00 mL AgNO₃ 0,0500 M, lalu tawas besi(III) dan dititrasi dengan KSCN 0,0400 M sampai 8,60 mL. Hitung [I⁻]. Mengapa tawas besi baru ditambahkan setelah AgNO₃?', f'{f((1.25-8.60*0.04)/10,5)} M; Fe³⁺ mengoksidasi I⁻ menjadi I₂, tetapi setelah semua I⁻ terikat sebagai AgI tidak ada lagi I⁻ bebas')
q('Sebutkan dua anion yang mengganggu metode Mohr tetapi tidak mengganggu metode Volhard, dan jelaskan mengapa.', 'misalnya karbonat, oksalat, fosfat, arsenat: dalam larutan netral membentuk garam perak yang sukar larut, dalam HNO₃ terprotonkan dan tidak mengendap')
q('Mengapa oksida nitrogen harus diusir dari larutan paduan perak dalam HNO₃ sebelum titrasi Volhard?', 'HNO₂ bereaksi dengan SCN⁻ membentuk senyawa merah yang meniru warna FeSCN²⁺, sehingga titik akhir muncul terlalu dini')
print('10.6',res)

# 10.7

def ub_(VAg,nCl):
    nAg=VAg*0.1; nS=nAg-nCl; u=math.sqrt((0.03*0.1)**2+(nAg*0.001)**2+(0.02*0.1)**2+(nS*0.001)**2); return nS/0.1,u/nCl*100
r25=ub_(25,2.0); r50=ub_(50,2.0)
q('Sampel diperkirakan mengandung 2,0 mmol Cl⁻ dan dianalisis dengan metode Volhard (AgNO₃ 0,1000 M dan KSCN 0,1000 M, masing-masing ±0,1 %; pipet ±0,03 mL; buret ±0,02 mL). Bandingkan ketidakpastian relatif hasil bila AgNO₃ yang ditambahkan 25,00 mL dan 50,00 mL. Mana yang kamu pilih?', f'25,00 mL: KSCN {f(r25[0],2)} mL, ±{f(r25[1],2)} %; 50,00 mL: KSCN {f(r50[0],2)} mL, ±{f(r50[1],2)} %; pilih 25,00 mL (25 % berlebih)', key='balik')
q('Pada titrasi langsung Ag⁺ dengan SCN⁻, warna merah muncul lalu hilang lagi ketika labu dikocok. Jelaskan dan sebutkan akibatnya bila analis berhenti pada warna pertama.', 'AgSCN menyerap Ag⁺ berlebih di permukaannya sebelum titik ekuivalen; SCN⁻ yang membentuk FeSCN²⁺ setempat kemudian bereaksi dengan Ag⁺ yang dilepaskan saat dikocok. Berhenti pada warna pertama memberi titik akhir terlalu dini (hasil perak terlalu rendah)')
sub('Metode Fajans')
q('Sebanyak 20,00 mL larutan KCl dititrasi dengan AgNO₃ 0,0500 M memakai diklorofluoresein sampai 18,75 mL. Hitung konsentrasi KCl dalam g/L.', f'{f(18.75*0.05/20*KCl,3)} g/L')
q('Jelaskan perubahan muatan permukaan AgCl selama titrasi klorida dengan Ag⁺ dan hubungannya dengan perubahan warna fluoresein.', 'sebelum titik ekuivalen permukaan menyerap Cl⁻ (negatif), zat warna anion tetap di larutan (kuning kehijauan); sesudahnya permukaan menyerap Ag⁺ (positif), anion zat warna teradsorpsi sebagai ion lawan dan berwarna merah muda')
q('Mengapa eosin cocok untuk titrasi bromida tetapi tidak untuk klorida?', 'eosin teradsorpsi lebih kuat dari Cl⁻ pada AgCl sehingga menggeser Cl⁻ dan berubah warna sebelum titik ekuivalen; pada AgBr, Br⁻ teradsorpsi lebih kuat dari eosin')
q('Indikator Fajans mana yang kamu pilih untuk titrasi klorida pada pH 5? Pada pH 8? Jelaskan.', 'pH 5: diklorofluoresein (bekerja pada pH sekitar 4–10; fluoresein belum cukup terion); pH 8: fluoresein atau diklorofluoresein')
nn=0.1532/M('KBr')*1000
q(f'Sebanyak 0,1532 g KBr murni dititrasi dengan AgNO₃ memakai eosin sampai 25,94 mL. Hitung konsentrasi AgNO₃, lalu jelaskan mengapa pembakuan ini cocok bila AgNO₃ akan dipakai untuk bromida dengan metode Fajans.', f'{f(nn/25.94,4)} M; galat titik akhir indikator yang sama saling meniadakan', key='fajans')
q('Mengapa dekstrin ditambahkan pada titrasi Fajans?', 'dekstrin melindungi koloid AgX dari penggumpalan sehingga luas permukaan tetap besar dan perubahan warna di permukaan terlihat jelas')
print('10.7',nn/25.94)

# 10.8

q('Hitung fraksi anion fluoresein (p*K*a ≈ 6,4) dan diklorofluoresein (p*K*a ≈ 4,0) pada pH 6,5. Indikator mana yang aman dipakai, dan mengapa fluoresein di sini berisiko memberi titik akhir yang kabur?', f'fluoresein {f(1/(1+10**(6.4-6.5)),2)}; diklorofluoresein {f(1/(1+10**(4.0-6.5)),3)}; diklorofluoresein; hanya sekitar separuh fluoresein berupa anion yang teradsorpsi, sehingga perubahan warna lemah dan bergeser', key='indikator')
q('Endapan AgBr (massa jenis 6,47 g/cm³) berupa butiran kubus 0,10 µm. Hitung luas permukaan per gram. Berapa kali lebih besar dibanding butiran 5 µm?', f'{f(6/(6.47e6*0.1e-6),1)} m²/g; {f(5/0.1,0)} kali')
q('Mengapa ion nitrat tidak teradsorpsi kuat pada AgCl yang bermuatan positif, sedangkan anion fluoresein teradsorpsi?', 'menurut kaidah Paneth–Fajans–Hahn, ion yang membentuk senyawa paling sukar larut dengan ion kisi teradsorpsi paling kuat; AgNO₃ sangat larut, sedangkan garam perak zat warna itu sukar larut')
sub('Penerapan: klorida dalam air, garam, dan makanan')
q('Sebanyak 50,00 mL air payau dititrasi dengan AgNO₃ 0,0282 M (metode Mohr) sampai 21,45 mL; blanko 0,15 mL. Hitung klorida dalam mg/L.', f'{f((21.45-0.15)*0.0282*Cl/0.05,0)} mg/L')
q('Sebanyak 2,000 g keju dihancurkan, dipanaskan dengan HNO₃ dan 25,00 mL AgNO₃ 0,1000 M, lalu sisa perak dititrasi dengan KSCN 0,1000 M sampai 13,30 mL. Hitung % NaCl.', f'{f((2.5-1.33)*NaCl/2000*100,2)} %')
q('Sebanyak 10,00 mL cairan infus KCl diencerkan menjadi 100,0 mL. Alikuot 25,00 mL memerlukan 20,10 mL AgNO₃ 0,1000 M (metode Fajans). Hitung kadar KCl dalam % b/v.', f'{f(20.10*0.1*4*KCl/10000*100,3)} %')
cl=19.35*1.0
q('Salinitas air laut dahulu dihitung dari klorinitas Cl (‰) dengan S = 1,80655 Cl. Bila klorinitas 19,35 ‰, berapa salinitasnya? Apa yang sebenarnya diukur dengan titrasi perak pada air laut?', f'{f(1.80655*19.35,2)} ‰; halida total (Cl⁻ + Br⁻ + I⁻), dinyatakan sebagai klorida')
q('Garam beryodium mengandung KIO₃ sekitar 30–80 mg/kg. Apakah iodat ikut terhitung pada penentuan NaCl dengan metode Mohr? Hitung galatnya bila garam mengandung 50 mg KIO₃/kg (anggap AgIO₃ ikut mengendap).', f'iodat dapat mengendap sebagai AgIO₃ (*K*sp 3,1 × 10⁻⁸), tetapi jumlahnya {f(50/M("KIO3")/(1e6/NaCl)*100,4)} % dari mol NaCl, dapat diabaikan', key='yodium')
q('Pilih metode argentometri untuk: (a) klorida dalam air sumur netral yang jernih; (b) klorida dalam sampel asam yang mengandung fosfat; (c) bromida dalam sediaan obat yang jernih; (d) klorida dalam limbah berwarna gelap. Jelaskan singkat.', '(a) Mohr; (b) Volhard (balik, AgCl disaring); (c) Fajans dengan eosin; (d) potensiometri dengan elektrode perak (atau Volhard setelah pengenceran bila warnanya cukup hilang)')
print('10.8')

mS=5.00*1.024; nX=18.10*0.1500
q('Sebanyak 5,00 mL air laut (massa jenis 1,024 g/mL) memerlukan 18,10 mL AgNO₃ 0,1500 M. Hitung klorinitas (g/kg) dan salinitas (*S* = 1,80655 Cl). Bila buret hanya teliti ±0,02 mL, berapa ketidakpastian salinitas dari buret saja? Apakah cukup untuk oseanografi?', f'Cl = {f(nX*Cl/mS,2)} g/kg; *S* = {f(1.80655*nX*Cl/mS,2)}; ±{f(1.80655*nX*Cl/mS*0.02/18.10,3)} dari buret saja, terlalu besar (diperlukan sekitar ±0,003)', key='salinitas')
q('Mengapa titrasi perak pada air laut disebut menentukan "klorinitas", bukan kadar klorida?', 'titrasi juga mengendapkan Br⁻ dan I⁻; hasilnya halida total yang dinyatakan sebagai klorida setara')

NOTE='> Data: massa atom dari Lampiran A; *K*sp dari Lampiran B dan p*K*a dari Lampiran C, semua pada 25 °C; *K*f FeSCN²⁺ = 10³·⁰³. Abaikan aktivitas kecuali disebut. Soal bertanda **[P]** dibahas di akhir bab.'
lines=[]
for i,(t,qs) in enumerate(S):
    lines.append(f'## Subbab 10.{i+1}: {t}\n')
    if i==0: lines.append(NOTE+'\n')
    lines += qs; lines.append('')
open(os.path.join(os.path.dirname(__file__),'..','bab10','_soal.txt'),'w').write('\n'.join(lines))
print('jumlah soal',sum(len(qs) for _,qs in S))
