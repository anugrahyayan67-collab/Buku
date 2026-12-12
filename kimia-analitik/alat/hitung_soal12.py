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

sub('Sel galvani dan sel elektrolisis')
E1=0.7996+0.762
q('Untuk sel Zn | Zn²⁺ (1 M) ‖ Ag⁺ (1 M) | Ag, tuliskan reaksi sel, hitung *E*°sel dan Δ*G*°, dan tentukan anode serta katode.', f'Zn + 2Ag⁺ → Zn²⁺ + 2Ag; {f(E1,3)} V; Δ*G*° = {f(-2*F*E1/1000,0)} kJ; anode Zn, katode Ag')
E2=1.72-0.771
q('Sel Pt | Fe²⁺, Fe³⁺ ‖ Ce⁴⁺, Ce³⁺ | Pt (semua 1 M, *E*° Ce⁴⁺/Ce³⁺ 1,72 V). Hitung *E*°sel dan tulis reaksi spontannya.', f'{f(E2,3)} V; Ce⁴⁺ + Fe²⁺ → Ce³⁺ + Fe³⁺')
E3=0.3419+0.126
q('Sebatang timbal dicelupkan ke dalam larutan Cu²⁺ 1 M. Apakah reaksi terjadi? Hitung *E*°sel dan Δ*G*° untuk reaksinya.', f'ya, Pb + Cu²⁺ → Pb²⁺ + Cu; {f(E3,3)} V; {f(-2*F*E3/1000,1)} kJ')
q('Pada sel elektrolisis larutan CuSO₄ dengan elektrode platina, di mana oksidasi terjadi dan apa tanda elektrode itu? Bandingkan dengan sel galvani.', 'oksidasi di anode (O₂ dari air), yang dihubungkan ke kutub positif sumber; pada sel galvani anode juga tempat oksidasi tetapi bertanda negatif. Definisi anode/katode mengikuti reaksi, bukan tanda')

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

sub('Elektrode kaca dan pengukuran pH')
s=(4.6-172.8)/(6.865-4.005); pH=6.865+(-40.2-4.6)/s
q('Elektrode kaca memberi +172,8 mV dalam bufer pH 4,005 dan +4,6 mV dalam bufer pH 6,865. Sampel memberi −40,2 mV. Hitung kemiringan, efisiensi, dan pH sampel.', f'{f(s,2)} mV/pH; {f(-s/59.16*100,1)} %; pH {f(pH,3)}', key='kalibrasi')
q('Hitung kemiringan teoretis elektrode pH pada 15 °C dan 50 °C.', f'{f(R*288.15*math.log(10)/F*1000,2)} mV; {f(R*323.15*math.log(10)/F*1000,2)} mV')
ap=1e-12+1e-11*0.5
q('Elektrode kaca dengan *k*H,Na = 1 × 10⁻¹¹ dipakai dalam larutan pH 12,00 yang mengandung Na⁺ 0,50 M. pH berapa yang terbaca?', f'{f(-L(ap),2)}')
q('Mengapa kalibrasi elektrode pH harus memakai dua bufer yang mengapit pH sampel, dan mengapa elektrode kaca harus disimpan basah?', 'dua bufer menentukan konstanta dan kemiringan; mengapit sampel agar tidak ekstrapolasi; lapisan kaca terhidrasi (gel) diperlukan agar pertukaran H⁺ di permukaan berlangsung')
print('12.8',s,pH,-L(ap))

sub('Elektrode selektif ion dan potensiometri langsung')
lc=-3+(-3.8-12.5)/28.6; cc=10**lc
q('ESI kalsium (kemiringan 28,6 mV/dekade) memberi +12,5 mV dalam baku Ca²⁺ 1,00 × 10⁻³ M dan −3,8 mV dalam sampel (keduanya dengan pengatur kekuatan ion yang sama). Hitung Ca²⁺ dalam mg/L.', f'{e(cc,3)} M; {f(cc*40.078*1000,1)} mg/L')
cs=1.00*0.0500/26.00; cx=cs/(10**(15.4/59.16)-25/26)
q('ESI natrium dalam 25,00 mL sampel; setelah ditambahkan 1,00 mL NaCl 0,0500 M potensial naik 15,4 mV (kemiringan 59,16 mV). Hitung [Na⁺] sampel.', f'{e(cx,3)} M ({f(cx*22.990*1000,1)} mg/L)', key='adisi')
q('ESI Ca²⁺ dengan *k*Ca,Mg = 0,010 dan *k*Ca,Na = 1,0 × 10⁻³. Hitung galat untuk sampel dengan *a*Ca 1,0 × 10⁻³, *a*Mg 5,0 × 10⁻⁴, dan *a*Na 0,14.', f'Mg {f(0.01*5e-4/1e-3*100,1)} %; Na {f(1e-3*0.14**2/1e-3*100,1)} %; total {f((0.01*5e-4+1e-3*0.14**2)/1e-3*100,1)} %')
q('Berapa galat relatif konsentrasi bila potensial ESI fluorida meleset 0,3 mV? Bagaimana bila elektrodenya untuk Ca²⁺?', f'{f((10**(0.3/59.16)-1)*100,2)} %; {f((10**(0.3/29.58)-1)*100,2)} %')
q('Sebutkan tiga fungsi TISAB pada penentuan fluorida.', 'menetapkan kekuatan ion (koefisien aktivitas sama), menahan pH sekitar 5–5,5 (mencegah HF dan gangguan OH⁻), dan membebaskan F⁻ dari kompleks Al³⁺/Fe³⁺ (CDTA)')
print('12.9',cc,cx)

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

NOTE='> Data: massa atom dari Lampiran A; potensial baku dan formal dari Lampiran E (25 °C); *F* = 96 485 C/mol; 2,303*RT*/*F* = 0,05916 V pada 25 °C; SCE 0,241 V, Ag/AgCl (KCl jenuh) 0,197 V terhadap SHE. Kecuali disebut lain, aktivitas dianggap sama dengan konsentrasi. Soal bertanda **[P]** dibahas di akhir bab.'
lines=[]
for i,(t,qs) in enumerate(S):
    lines.append(f'## Subbab 12.{i+1}: {t}\n')
    if i==0: lines.append(NOTE+'\n')
    lines += qs; lines.append('')
open(os.path.join(os.path.dirname(__file__),'..','bab12','_soal.txt'),'w').write('\n'.join(lines))
print('jumlah soal',sum(len(qs) for _,qs in S))
