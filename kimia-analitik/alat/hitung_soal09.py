#!/usr/bin/env python3
"""Soal Bab 9 Titrasi Asam–Basa: menghitung jawaban dan menulis bab09/_soal.txt."""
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
Kw=1.0e-14
from scipy.optimize import brentq
def alphas(h,Ks):
    t=[1.0];p=1.0
    for K in Ks: p*=K; t.append(p)
    den=[h**(len(Ks)-i)*t[i] for i in range(len(Ks)+1)]; s=sum(den); return [d/s for d in den]
def nbar(h,Ks): a=alphas(h,Ks); return sum(i*a[i] for i in range(len(a)))
def V_from_pH(pH,Ca,Va,Ks,Cb,Chcl=0.0):
    h=10**-pH; d=h-Kw/h; return Va*(Ca*nbar(h,Ks)+Chcl-d)/(Cb+d)
def pH_at(V,Ca,Va,Ks,Cb,Chcl=0.0):
    return brentq(lambda p: V_from_pH(p,Ca,Va,Ks,Cb,Chcl)-V,0,14+math.log10(Cb)-1e-6)
def V_base(pH,Cbase,Vb,KaBH,Ca):
    h=10**-pH; oh=Kw/h; aBH=h/(h+KaBH); return Vb*(Cbase*aBH+h-oh)/(Ca+oh-h)
def pH_base(V,Cbase,Vb,KaBH,Ca): return brentq(lambda p: V_base(p,Cbase,Vb,KaBH,Ca)-V,-math.log10(Ca)+1e-6,14)
K1c,K2c=10**-6.351,10**-10.329
def V_co3(pH,Cc,Vb,Ca,Coh=0.0,Chc=0.0):
    # Na2CO3 Cc + NaOH Coh + NaHCO3 Chc dititrasi HCl Ca
    h=10**-pH; oh=Kw/h; a=alphas(h,[K1c,K2c])
    return Vb*(Cc*(2-a[1]-2*a[2])+Chc*(1-a[1]-2*a[2])+Coh+h-oh)/(Ca-h+oh)
def pH_co3(V,Cc,Vb,Ca,Coh=0.0,Chc=0.0): return brentq(lambda p: V_co3(p,Cc,Vb,Ca,Coh,Chc)-V,1.0,13.5)
pk=lambda x:10**-x
KHP=M('KC8H5O4'); Ncit=M('C6H8O7'); Ntar=M('C4H6O6'); Nlak=M('C3H6O3'); Nmel=M('C3H6N6'); N_=A['N']

S=[]
def sub(t): S.append((t,[]))
def q(text,ans,key=None): S[-1][1].append((f'@{key} [P] ' if key else '')+text+' ||| '+ans)

# ---------------- 9.1
sub('Indikator asam–basa')
fr=[1/(1+10**(7.1-p)) for p in (6.1,6.6,7.1,7.6,8.1)]
q('Biru bromtimol mempunyai p*K*In 7,1 (kuning → biru). Hitung fraksi bentuk biru pada pH 6,1; 6,6; 7,1; 7,6; dan 8,1.', '; '.join(f(x,3) for x in fr))
q('Mata membedakan warna campuran bila satu bentuk mencapai sekitar 10 % lalu 90 %. Hitung lebar rentang pH yang diperlukan untuk perubahan itu, dan bandingkan dengan aturan p*K*In ± 1.', f'pH berubah dari p*K*In − log 9 ke p*K*In + log 9, lebar {f(2*math.log10(9),2)} satuan, mendekati 2 satuan pada aturan ± 1')
nI=0.15*1.0/M('C20H14O4')*2
q('Tiga tetes (0,15 mL) larutan fenolftalein 1,0 mg/mL (C₂₀H₁₄O₄) ditambahkan pada titrasi 2,50 mmol asam. Anggap setiap molekul indikator mengonsumsi dua OH⁻ saat berubah warna. Berapa persen titran yang dipakai indikator?', f'{e(nI,3)} mmol, {f(nI/2.5*100,3)} %')
q('Mengapa titik akhir indikator satu warna seperti fenolftalein bergantung pada jumlah indikator yang ditambahkan, sedangkan indikator dua warna tidak?', 'pada indikator satu warna yang terlihat adalah konsentrasi bentuk berwarna saja; dengan lebih banyak indikator, ambang warna tercapai pada fraksi (dan pH) yang lebih rendah; pada indikator dua warna yang dilihat adalah perbandingan kedua bentuk, yang hanya bergantung pada pH')
q('Indikator HIn mempunyai p*K*In 5,0. Bentuk asam merah, bentuk basa kuning. Pada pH berapa larutan tampak jingga paling "seimbang", dan pada rentang pH berapa warnanya berubah?', 'sekitar pH 5,0 ([HIn] = [In⁻]); rentang sekitar 4,0–6,0')
pH30=4.7+math.log10(0.7/0.3); h=10**-pH30; ce=2.5/50; aB=pk(9.244)/(h+pk(9.244))
g=((h-Kw/h)/ce-aB)*100
q('Sebanyak 25,00 mL NH₃ 0,1000 M dititrasi dengan HCl 0,1000 M memakai hijau bromkresol (p*K*In 4,7; biru → kuning). Analis berhenti ketika 30 % indikator telah berubah ke bentuk kuning. (a) Pada pH berapa titrasi dihentikan? (b) Hitung galat titrasinya. (c) Bila ia menunggu sampai 90 % kuning, berapa galatnya?', f'(a) pH = 4,7 + log(0,7/0,3) = {f(pH30,2)}; (b) {"+" if g>0 else ""}{f(g,3)} %; (c) pH {f(4.7-math.log10(9),2)}, galat +{f(((10**-(4.7-math.log10(9)))/ce)*100,2)} %', key='indik')
print('9.1',fr,nI,pH30,g)

# ---------------- 9.2
sub('Titrasi asam kuat dan basa kuat')
vs=(0,10,24,25,26,30)
r=[pH_at(v,0.02,50,[],0.04,0) for v in vs]
# asam kuat: gunakan Chcl
r=[pH_at(v,0,50,[],0.04,0.02) for v in vs]
q('Sebanyak 50,00 mL HCl 0,0200 M dititrasi dengan NaOH 0,0400 M. Hitung pH pada 0; 10,00; 24,00; 25,00; 26,00; dan 30,00 mL.', '; '.join(f(x,2) for x in r))
jj=[]
for C in (0.1,0.01,0.001):
    a=pH_at(0.999*50,0,50,[],C,C); b=pH_at(1.001*50,0,50,[],C,C); jj.append((a,b))
q('Sebanyak 50,00 mL HCl dititrasi dengan NaOH yang konsentrasinya sama. Hitung pH pada 99,9 % dan 100,1 % titik ekuivalen untuk konsentrasi 0,1; 0,01; dan 0,001 M. Bagaimana perubahan lompatannya?', '; '.join(f'{C} M: {f(a,2)} → {f(b,2)}' for C,(a,b) in zip(('0,1','0,01','0,001'),jj))+'; lompatan berkurang 2 satuan setiap pengenceran sepuluh kali')
q('Pada 50 °C, p*K*w = 13,26. Berapa pH titik ekuivalen titrasi HCl dengan NaOH pada suhu ini? Apakah larutan itu asam?', f'pH {f(13.26/2,2)}; netral, karena [H⁺] = [OH⁻]')
v4=V_from_pH(4.0,0,25,[],0.1,0.1); v10=V_from_pH(10.0,0,25,[],0.1,0.1)
q('Sebanyak 25,00 mL HCl 0,1000 M dititrasi dengan NaOH 0,1000 M. Hitung galat bila titik akhir pada pH 4,0 (jingga metil) dan pada pH 10,0 (timolftalein).', f'{f((v4-25)/25*100,3)} % dan +{f((v10-25)/25*100,3)} %')
r2=[pH_base(v,0.1,25,1e-20,0.05) for v in (0,25,50,60)]
q('Sebanyak 25,00 mL KOH 0,1000 M dititrasi dengan HCl 0,0500 M. Hitung pH pada 0; 25,00; 50,00; dan 60,00 mL.', '; '.join(f(x,2) for x in r2))
q('Mengapa bagian kurva sesudah titik ekuivalen sama untuk titrasi HCl dan titrasi asam asetat dengan NaOH yang sama?', 'sesudah titik ekuivalen pH ditentukan oleh NaOH berlebih; A⁻ adalah basa yang jauh lebih lemah sehingga sumbangan OH⁻-nya dapat diabaikan')
print('9.2',r,jj,v4,v10,r2)

# ---------------- 9.3
sub('Titrasi asam lemah dengan basa kuat')
Kf=pk(3.745)
vs=(0,5,12.5,20,24.9,25,25.1,30)
r=[pH_at(v,0.1,25,[Kf],0.1) for v in vs]
q('Sebanyak 25,00 mL asam format 0,1000 M (p*K*a 3,745) dititrasi dengan NaOH 0,1000 M. Hitung pH pada 0; 5,00; 12,50; 20,00; 24,90; 25,00; 25,10; dan 30,00 mL.', '; '.join(f(x,2) for x in r))
hh=pH_at(12.5,0.1,25,[Kf],0.1)
q('Pada soal sebelumnya, pH di setengah titik ekuivalen berbeda dari p*K*a. Hitung selisihnya dan jelaskan penyebabnya.', f'pH {f(hh,3)}, lebih tinggi {f(hh-3.745,3)}; asam format cukup kuat sehingga penguraiannya sendiri mengubah [HA] dan [A⁻] dari nilai stoikiometri')
Kl=pk(3.86); ek=pH_at(25,0.08,25,[Kl],0.08)
q('Asam laktat 0,0800 M (p*K*a 3,86) dititrasi dengan NaOH 0,0800 M. Hitung pH titik ekuivalen dan pilih indikator.', f'pH {f(ek,2)}; fenolftalein atau biru timol (bentuk basa)')
Kb_=pk(9.24); jb=(pH_at(24.9,0.1,25,[Kb_],0.1),pH_at(25.1,0.1,25,[Kb_],0.1))
q('Asam borat 0,1000 M (p*K*a 9,24) dititrasi dengan NaOH 0,1000 M. Hitung pH pada 99,6 % dan 100,4 % titik ekuivalen. Apakah titrasi ini layak dengan indikator?', f'{f(jb[0],2)} → {f(jb[1],2)}, lompatan {f(jb[1]-jb[0],2)}; tidak layak (dalam praktik asam borat dititrasi setelah ditambah manitol yang membentuk kompleks yang lebih asam)')
q('Mengapa pH di daerah penyangga titrasi asam asetat hampir tidak bergantung pada konsentrasi, sedangkan pH awal dan pH titik ekuivalen bergantung?', 'di daerah penyangga pH ditentukan perbandingan [A⁻]/[HA], yang tidak berubah oleh pengenceran; pH awal (√(*K*a*C*)) dan titik ekuivalen (√(*K*b*C*)) bergantung pada konsentrasi')
pre=[]
for C in (0.1,0.01,0.001):
    Ve=25; a=pH_at(24.95,C,25,[pk(4.756)],C); b=pH_at(25.05,C,25,[pk(4.756)],C); pre.append((a,b,pH_at(25,C,25,[pk(4.756)],C)))
q('Asam asetat dititrasi dengan NaOH dengan konsentrasi yang sama: 0,1; 0,01; dan 0,001 M (25,00 mL). Hitung pH titik ekuivalen dan lompatan pH dari 99,8 % ke 100,2 %. Pada konsentrasi berapa titrasi dengan indikator tidak lagi teliti sampai 0,2 %?', '; '.join(f'{c} M: ek {f(ekv,2)}, lompatan {f(b-a,2)}' for c,(a,b,ekv) in zip(('0,1','0,01','0,001'),pre))+'; pada 0,001 M lompatan terlalu kecil untuk indikator', key='lemah')
print('9.3',r,hh,ek,jb,pre)

# ---------------- 9.4
sub('Titrasi basa lemah dengan asam kuat')
Kpy=pk(5.23); Kan=pk(4.60); Ktris=pk(8.07); Kma=pk(10.64)
r=[pH_base(v,0.1,25,Ktris,0.1) for v in (0,12.5,24.9,25,25.1,30)]
q('Sebanyak 25,00 mL Tris 0,1000 M (p*K*a Tris-H⁺ 8,07) dititrasi dengan HCl 0,1000 M. Hitung pH pada 0; 12,50; 24,90; 25,00; 25,10; dan 30,00 mL.', '; '.join(f(x,2) for x in r))
ekt=pH_base(25,0.1,25,Ktris,0.1)
q('Tris adalah baku primer untuk HCl. Indikator apa yang cocok, dan mengapa fenolftalein tidak cocok?', f'titik ekuivalen pH {f(ekt,2)}: merah metil atau hijau bromkresol; fenolftalein berubah di pH 8–10, di daerah penyangga Tris (p*K*a 8,07), jauh sebelum titik ekuivalen')
ma=pH_base(0,0.1,25,Kma,0.1); mh=pH_base(12.5,0.1,25,Kma,0.1)
q('Hitung pH awal dan pH setengah titik ekuivalen untuk titrasi 25,00 mL metilamina 0,1000 M dengan HCl 0,1000 M (p*K*a CH₃NH₃⁺ 10,64). Mengapa pH di setengah titik ekuivalen tidak tepat 10,64?', f'{f(ma,2)} dan {f(mh,2)}; metilamina cukup kuat sebagai basa sehingga reaksinya dengan air mengubah perbandingan [B]/[BH⁺] (cerminan asam kloroasetat)')
an=(pH_base(24.5,0.05,25,Kan,0.05),pH_base(25,0.05,25,Kan,0.05),pH_base(25.5,0.05,25,Kan,0.05))
q('Anilin 0,0500 M (p*K*a anilinium 4,60) dititrasi dengan HCl 0,0500 M. Hitung pH pada 98 %, 100 %, dan 102 % titik ekuivalen. Apakah titrasi ini layak dalam air?', f'{f(an[0],2)}; {f(an[1],2)}; {f(an[2],2)}; tidak, lompatan hanya {f(an[0]-an[2],2)} satuan (dititrasi dalam asam asetat glasial, subbab 9.11)')
q('Kurva titrasi NH₃ dengan HCl adalah cerminan kurva asam asetat dengan NaOH terhadap pH 7. Mengapa?', 'p*K*b NH₃ (4,756) kebetulan sama dengan p*K*a asam asetat; setiap pH pada satu kurva berpasangan dengan 14 − pH pada kurva lain')
q('Mengapa titrasi basa lemah selalu memakai asam kuat sebagai titran, tidak asam lemah?', '*K* reaksi basa lemah dengan asam lemah kecil sehingga reaksi tidak lengkap dan tidak ada lompatan pH yang jelas; asam kuat memberi *K* terbesar yang mungkin (1/*K*a BH⁺)')
print('9.4',r,ekt,ma,mh,an)

# ---------------- 9.5
sub('Memilih indikator dan galat indikator')
Ka=pk(4.756)
def galA(pH,ce,K): h=10**-pH; return ((Kw/h-h)/ce-h/(h+K))*100
q('Asam asetat 0,0500 M dititrasi dengan NaOH 0,0500 M (konsentrasi garam di titik ekuivalen 0,0250 M). Hitung galat bila titik akhir pada pH 7,0; 8,0; 9,0; dan 10,0.', '; '.join(f(galA(p,0.025,Ka),3)+' %' for p in (7,8,9,10)))
q('Asam format 0,1000 M dititrasi dengan NaOH 0,1000 M memakai merah metil (titik akhir pH 5,5). Hitung galatnya.', f'{f(galA(5.5,0.05,Kf),2)} %')
gl=[galA(p,0.05,Kb_) for p in (10.5,11.0)]
q('Seorang analis menitrasi asam borat 0,1000 M dengan NaOH 0,1000 M sampai pH 10,5 dan pH 11,0. Hitung galatnya dan jelaskan mengapa tidak ada pH titik akhir yang memuaskan.', f'{f(gl[0],2)} % dan +{f(gl[1],2)} %' if gl[1]>0 else f'{f(gl[0],2)} % dan {f(gl[1],2)} %')
def galB(pH,ce,K): h=10**-pH; return ((h-Kw/h)/ce-K/(h+K))*100
q('NH₃ 0,0500 M dititrasi dengan HCl 0,0500 M (garam 0,0250 M di titik ekuivalen). Hitung galat dengan titik akhir pH 4,0; 5,0; dan 6,0.', '; '.join(f(galB(p,0.025,pk(9.244)),3)+' %' for p in (4,5,6)))
# pilih indikator rentang galat 0,1%
def pH_err(target,ce,K):
    return brentq(lambda p: galA(p,ce,K)-target,6,12)
lo=pH_err(-0.1,0.05,Ka); hi=pH_err(0.1,0.05,Ka)
q('Untuk titrasi asam asetat 0,1000 M dengan NaOH 0,1000 M, tentukan rentang pH titik akhir yang memberi galat tidak lebih dari ±0,1 %. Indikator mana dari tabel subbab 9.1 yang memenuhi?', f'pH {f(lo,2)} sampai {f(hi,2)}; fenolftalein (8,0–9,6) memenuhi bila titik akhir diambil pada warna merah muda pertama', key='pilih')
q('Mengapa indikator campuran (misalnya merah metil + hijau bromkresol) memberi perubahan warna yang lebih tajam daripada masing-masing indikator?', 'warna kedua indikator saling melengkapi sehingga pada pH tertentu campurannya tampak abu-abu netral; sedikit perubahan pH di sekitar titik itu menggeser warna dengan jelas ke dua warna yang kontras')
print('9.5',lo,hi,gl)

# ---------------- 9.6
sub('Persamaan induk kurva titrasi')
q('Dengan persamaan induk, hitung volume NaOH 0,1000 M yang membawa 25,00 mL asam benzoat 0,0500 M ke pH 3,50; 4,20; 5,00; dan 9,00.', '; '.join(f(V_from_pH(p,0.05,25,[pk(4.202)],0.1),2)+' mL' for p in (3.5,4.2,5.0,9.0)))
q('Hitung volume HCl 0,1000 M yang membawa 25,00 mL NH₃ 0,1000 M ke pH 10,0; 9,244; 7,0; dan 4,0.', '; '.join(f(V_base(p,0.1,25,pk(9.244),0.1),3)+' mL' for p in (10,9.244,7,4)))
q('Tuliskan neraca muatan untuk titrasi H₂A dengan NaOH dan tunjukkan bagaimana ia menghasilkan persamaan induk dengan *n̄* = α₁ + 2α₂.', '[Na⁺] + [H⁺] = [OH⁻] + [HA⁻] + 2[A²⁻]; dengan [Na⁺] = *C*b*V*/(*V* + *V*a), [HA⁻] + 2[A²⁻] = *C*a*V*a(α₁ + 2α₂)/(*V* + *V*a), lalu disusun untuk *V*')
vmix=[V_from_pH(p,0.05,25,[pk(4.756)],0.1,0.05) for p in (2.0,3.0,4.756,8.7)]
q('Campuran 25,00 mL berisi HCl 0,0500 M dan asam asetat 0,0500 M dititrasi dengan NaOH 0,1000 M. Dengan persamaan induk, hitung volume pada pH 2,0; 3,0; 4,756; dan 8,7. Di mana titik ekuivalen pertama dan kedua?', '; '.join(f(v,2)+' mL' for v in vmix)+'; ekuivalen pertama 12,50 mL (HCl, tetapi tidak tajam karena asam asetat mulai bereaksi), kedua 25,00 mL', key='induk')
q('Mengapa persamaan induk tidak memerlukan pemilihan "daerah" kurva?', 'neraca muatan berlaku eksak di setiap titik; semua spesies (H⁺, OH⁻, fraksi α) dihitung dari pH yang sama sehingga tidak ada suku yang diabaikan')
dv=V_from_pH(8.73,0.1,50,[Ka],0.1)-V_from_pH(8.72,0.1,50,[Ka],0.1)
q('Hitung dengan persamaan induk perubahan volume ketika pH berubah dari 8,72 ke 8,73 pada titrasi Contoh 9.4. Apa artinya bagi kemiringan kurva di titik ekuivalen?', f'{e(dv,2)} mL untuk 0,01 satuan pH, kemiringan sekitar {f(0.01/dv,0)} satuan pH per mL; kemiringan maksimum, kapasitas penyangga minimum')
print('9.6',vmix,dv)

# ---------------- 9.7
sub('Asam poliprotik dan campuran')
Kp=[pk(2.148),pk(7.199),pk(12.35)]
r=[pH_at(v,0.05,25,Kp,0.1) for v in (0,6.25,12.5,18.75,25,37.5)]
q('Sebanyak 25,00 mL H₃PO₄ 0,0500 M dititrasi dengan NaOH 0,1000 M. Hitung pH pada 0; 6,25; 12,50; 18,75; 25,00; dan 37,50 mL.', '; '.join(f(x,2) for x in r))
Kft=[pk(2.950),pk(5.408)]
ft=(pH_at(25,0.1,25,Kft,0.1),pH_at(50,0.1,25,Kft,0.1),pH_at(24,0.1,25,Kft,0.1),pH_at(26,0.1,25,Kft,0.1))
q('Asam ftalat 0,1000 M (p*K*a 2,950 dan 5,408), 25,00 mL, dititrasi dengan NaOH 0,1000 M. Hitung pH pada titik ekuivalen pertama dan kedua, dan pH pada 24 dan 26 mL. Titik ekuivalen mana yang dapat dipakai?', f'ek1 {f(ft[0],2)}, ek2 {f(ft[1],2)}; 24 → 26 mL: {f(ft[2],2)} → {f(ft[3],2)}; hanya ekuivalen kedua (fenolftalein)')
Kt=[pk(3.036),pk(4.366)]
q('Hitung massa asam tartrat (H₂C₄H₄O₆) dalam 25,00 mL anggur yang memerlukan 14,60 mL NaOH 0,1000 M sampai fenolftalein, dengan anggapan seluruh keasaman berasal dari asam tartrat. Nyatakan dalam g/L.', f'{f(14.60*0.1/2*Ntar,1)} mg; {f(14.60*0.1/2*Ntar/25,2)} g/L')
h2=V_from_pH(4.70,0.04,25,Kp,0.1,0.02); h3=V_from_pH(9.66,0.04,25,Kp,0.1,0.02)
v1,v2=21.40,30.65
q(f'Sebanyak 25,00 mL campuran HCl dan H₃PO₄ dititrasi dengan NaOH 0,1000 M. Titik akhir hijau bromkresol {f(v1,2)} mL, timolftalein {f(v2,2)} mL (dari awal). Hitung konsentrasi kedua asam.', f'H₃PO₄ {f((v2-v1)*0.1/25,5)} M; HCl {f((v1-2*(v2-v1)+(v2-v1))*0.1/25,5)} M')
nP=(v2-v1)*0.1; nH=v1*0.1-nP
v1b,v2b=12.00,30.00
q(f'Sebanyak 25,00 mL campuran H₃PO₄ dan NaH₂PO₄ dititrasi dengan NaOH 0,1000 M: titik akhir pertama (pH 4,7) {f(v1b,2)} mL dan kedua (pH 9,7) {f(v2b,2)} mL dari awal. Hitung mmol masing-masing.', f'H₃PO₄ {f(v1b*0.1,3)} mmol; NaH₂PO₄ {f((v2b-2*v1b)*0.1,3)} mmol', key='fosfat')
q('Mengapa titik ekuivalen pertama asam oksalat tidak tampak, padahal selisih p*K*a-nya sekitar 3?', 'p*K*a₁ 1,25 sangat kecil sehingga di sekitar titik ekuivalen pertama larutan masih sangat asam dan tahap kedua (p*K*a 4,27) sudah mulai; perubahan pH dari 24 ke 26 mL hanya sekitar 0,4')
print('9.7',r,ft,nP,nH,h2,h3)

# ---------------- 9.8
sub('Campuran karbonat: metode dua indikator')
cases=[(15.20,15.20),(12.00,24.00),(0,18.40),(16.10,22.60),(6.40,21.80)]
for vf,vj in cases[:1]: pass
def warder(vf,vj,c=0.1):
    if abs(vf-vj)<1e-9: return f'hanya OH⁻: {f(vf*c,3)} mmol'
    if abs(vf-vj/2)<1e-9: return f'hanya CO₃²⁻: {f(vf*c,3)} mmol'
    if vf==0: return f'hanya HCO₃⁻: {f(vj*c,3)} mmol'
    if vf>vj/2: return f'OH⁻ {f((2*vf-vj)*c,3)} mmol, CO₃²⁻ {f((vj-vf)*c,3)} mmol'
    return f'CO₃²⁻ {f(vf*c,3)} mmol, HCO₃⁻ {f((vj-2*vf)*c,3)} mmol'
q('Lima sampel 25,00 mL dititrasi dengan HCl 0,1000 M dengan fenolftalein (*V*F) lalu jingga metil (*V*J, dari awal): (a) 15,20 dan 15,20 mL; (b) 12,00 dan 24,00 mL; (c) 0 dan 18,40 mL; (d) 16,10 dan 22,60 mL; (e) 6,40 dan 21,80 mL. Tentukan komposisi masing-masing.', '; '.join(f'({k}) '+warder(a,b) for k,(a,b) in zip('abcde',cases)))
vf,vj=22.96,23.44; m=1.000
q(f'Sebanyak 1,000 g soda kaustik teknis dilarutkan menjadi 250,0 mL. Alikuot 25,00 mL memerlukan {f(vf,2)} mL HCl 0,1000 M sampai fenolftalein dan {f(vj,2)} mL sampai jingga metil (dari awal). Hitung % NaOH dan % Na₂CO₃.', f'NaOH {f((2*vf-vj)*0.1*10*M("NaOH")/1000*100,2)} %; Na₂CO₃ {f((vj-vf)*0.1*10*M("Na2CO3")/1000*100,2)} %', key='warder')
q('Mengapa larutan dengan *V*F > ½*V*J tidak mungkin mengandung HCO₃⁻?', '*V*F > ½*V*J berarti ada OH⁻; OH⁻ bereaksi dengan HCO₃⁻ menjadi CO₃²⁻ sampai salah satu habis, sehingga keduanya tidak dapat ada bersama')
w1=25.0*0.0+0  # winkler
q('Metode Winkler: alikuot pertama 25,00 mL memerlukan 30,40 mL HCl 0,1000 M sampai jingga metil. Alikuot kedua ditambah BaCl₂ berlebih, lalu memerlukan 6,00 mL sampai fenolftalein. Hitung mmol OH⁻ dan CO₃²⁻. Bandingkan dengan sampel A Contoh 9.13.', f'OH⁻ {f(6.00*0.1,3)} mmol; CO₃²⁻ {f((30.40-6.00)*0.1/2,3)} mmol; sama dengan hasil metode dua indikator')
rc=[pH_co3(v,0.0,25,0.1,0,0.08) for v in (0,10,19,20,21)]
q('Sebanyak 25,00 mL NaHCO₃ 0,0800 M dititrasi dengan HCl 0,1000 M (sistem tertutup). Hitung pH pada 0; 10,00; 19,00; 20,00; dan 21,00 mL.', '; '.join(f(x,2) for x in rc))
q('Mengapa larutan dididihkan sebentar menjelang titik akhir jingga metil pada titrasi karbonat?', 'mendidihkan mengusir CO₂ sehingga penyangga H₂CO₃/HCO₃⁻ hilang; pH lalu ditentukan oleh HCO₃⁻ sisa dan HCl berlebih saja sehingga perubahan pH di titik ekuivalen menjadi tajam')
print('9.8',rc)

# ---------------- 9.9
sub('Larutan baku asam dan basa; gangguan CO₂')
q('Larutan NaOH 0,1000 M menyerap CO₂ sebanyak 0,00200 mol per liter. Hitung kapasitas basanya terhadap fenolftalein dan terhadap jingga metil.', f'NaOH sisa {f(0.1-0.004,4)} M + Na₂CO₃ 0,0020 M; fenolftalein {f(0.1-0.004+0.002,4)} M; jingga metil 0,1000 M')
pp=0.1-0.004+0.002
q('Larutan pada soal sebelumnya dibakukan dengan KHP (fenolftalein), lalu dipakai untuk menitrasi HCl dengan jingga metil. Berapa galatnya? Bagaimana bila dipakai untuk asam asetat (fenolftalein)?', f'{f((pp/0.1-1)*100,1)} % untuk HCl; 0 % untuk asam asetat')
nk=0.8234/KHP*1000
q(f'Sebanyak 0,8234 g KHP memerlukan 38,62 mL NaOH. Hitung konsentrasi NaOH. Mengapa KHP lebih disukai daripada asam oksalat dihidrat untuk pembakuan NaOH?', f'{f(nk/38.62,4)} M; KHP tidak higroskopis, tidak kehilangan air hidrat, dan massa molarnya besar sehingga galat penimbangan relatif kecil')
tris=0.4123/M('C4H11NO3')*1000
q('Sebanyak 0,4123 g Tris memerlukan 33,85 mL HCl dengan merah metil. Hitung konsentrasi HCl.', f'{f(tris/33.85,4)} M')
q('HCl didih tetap yang dikumpulkan pada tekanan 760 mmHg mengandung 20,222 % b/b HCl. Berapa gram larutan ini yang ditimbang dan diencerkan menjadi 1,000 L untuk membuat HCl 0,1000 M?', f'{f(0.1*A["H"]*0+0.1*(A["H"]+A["Cl"])/0.20222,3)} g', key='didih')
q('Sebutkan tiga langkah untuk membuat dan menyimpan larutan NaOH bebas karbonat, dan alasan setiap langkah.', 'buat dari NaOH 50 % b/b (Na₂CO₃ tidak larut dan mengendap), encerkan dengan air yang telah dididihkan (CO₂ terusir), simpan dalam botol polietilena tertutup dengan tabung soda lime (mencegah CO₂ masuk dan silikat dari kaca)')
print('9.9',nk/38.62,tris/33.85)

# ---------------- 9.10
sub('Penerapan: nitrogen, asam makanan, dan alkalinitas air')
nN=(21.35-0.12)*0.05
q('Sebanyak 0,2500 g pakan ternak dianalisis dengan Kjeldahl (penangkap asam borat) dan memerlukan 21,35 mL HCl 0,0500 M; blanko 0,12 mL. Hitung % N dan % protein kasar (faktor 6,25).', f'{f(nN*N_/250*100,3)} % N; {f(nN*N_/250*100*6.25,2)} % protein')
nN2=50*0.1-28.70*0.1
q('Amonia dari 0,8000 g sampel ditangkap dalam 50,00 mL HCl 0,1000 M; sisa asam memerlukan 28,70 mL NaOH 0,1000 M. Hitung % N.', f'{f(nN2*N_/800*100,3)} %')
urea=M('CH4N2O'); purea=2*N_/urea*6.25
q('Urea, CO(NH₂)₂, kadang ditambahkan ke pakan. Berapa protein kasar (faktor 6,25) yang terbaca dari 1,00 % urea? Bandingkan dengan melamin (faktor 6,25).', f'urea {f(2*N_/urea*100,2)} % N, {f(purea,2)} % protein per 1 % urea; melamin {f(6*N_/Nmel*6.25,2)} % protein per 1 %', key='kjeldahl')
q('Sebanyak 25,00 mL cuka diencerkan menjadi 250,0 mL. Alikuot 25,00 mL memerlukan 34,20 mL NaOH 0,1000 M. Hitung kadar asam asetat dalam % b/v.', f'{f(34.20*0.1*M("C2H4O2")/2.5/1000*100,2)} % b/v')
q('Sebanyak 20,00 g susu segar memerlukan 3,60 mL NaOH 0,1000 M sampai fenolftalein. Nyatakan keasaman sebagai % asam laktat (C₃H₆O₃).', f'{f(3.60*0.1*Nlak/20000*100,3)} %')
P,T=2.40,7.60
q(f'Sebanyak 100,0 mL air dititrasi dengan H₂SO₄ 0,0200 M: {f(P,2)} mL sampai pH 8,3 dan {f(T,2)} mL sampai pH 4,5 (dari awal). Hitung alkalinitas P dan T (mg CaCO₃/L) dan bentuk alkalinitasnya.', f'P = {f(P*0.02*M("CaCO3")/0.1,1)}, T = {f(T*0.02*M("CaCO3")/0.1,1)} mg/L; P < T/2: karbonat {f(2*P*0.02*M("CaCO3")/0.1,1)}, hidrogen karbonat {f((T-2*P)*0.02*M("CaCO3")/0.1,1)} mg CaCO₃/L')
q('Mengapa hasil Kjeldahl disebut "protein kasar"? Sebutkan dua jenis senyawa yang membuatnya terlalu tinggi dan satu jenis yang tidak terdeteksi.', 'yang diukur nitrogen total yang berubah menjadi NH₄⁺, dikalikan faktor anggapan; terlalu tinggi: urea, garam amonium, melamin, asam amino bebas; tidak terdeteksi tanpa perlakuan khusus: nitrat, nitrit, senyawa azo')
print('9.10',nN,nN2,purea)

# ---------------- 9.11
sub('Titrasi dalam pelarut bukan air')
q('Basa lemah B dengan p*K*a BH⁺ 4,00, konsentrasi 0,0500 M di titik ekuivalen, dititrasi dengan HCl dalam air. Hitung fraksi B yang belum bereaksi di titik ekuivalen. Apakah titrasi ini memenuhi syarat 0,1 %?', (lambda K: (lambda x: f'{f(x/0.05*100,2)} %; tidak memenuhi')((-K+math.sqrt(K*K+4*K*0.05))/2))(pk(4.0)))
nk=0.2856/KHP*1000; c20=nk/13.92
q('Sebanyak 0,2856 g KHP dititrasi dengan HClO₄ dalam asam asetat glasial sampai 13,92 mL (kristal violet) pada 22 °C. Hitung konsentrasinya, lalu konsentrasinya pada 27 °C (koefisien muai 0,0011 per °C).', f'{f(c20,5)} M; {f(c20/(1+0.0011*5),5)} M', key='nonair')
nb=0.3150/M('C13H17NO2')*1000*0
nr=9.77*0.1003
q('Sebanyak 0,3420 g garam basa obat (bermassa molar 347,4 g/mol, satu gugus basa) dititrasi dengan HClO₄ 0,1003 M dalam asam asetat glasial dan memerlukan 9,77 mL. Hitung kemurniannya.', f'{f(nr*347.4/342.0*100,2)} %')
q('Urutkan HClO₄, HCl, H₂SO₄, HBr, dan HNO₃ menurut kekuatan asam dalam asam asetat glasial. Mengapa urutan ini tidak terlihat dalam air?', 'HClO₄ > HBr > H₂SO₄ > HCl > HNO₃; dalam air semuanya terion sempurna menjadi H₃O⁺ (efek perataan)')
q('Mengapa air dari HClO₄ 70 % harus dihilangkan dengan anhidrida asetat, dan mengapa anhidrida berlebih dihindari bila sampel mengandung amina primer?', 'air adalah basa yang lebih kuat dari asam asetat sehingga bersaing dengan analit dan menumpulkan titik akhir; anhidrida berlebih mengasetilasi amina primer/sekunder menjadi amida yang tidak lagi basa')
q('Fenol (p*K*a 9,99 dalam air) tidak dapat dititrasi dengan NaOH dalam air dengan teliti. Jelaskan mengapa titrasinya dengan tetrabutilamonium hidroksida dalam dimetilformamida berhasil.', 'dalam air basa terkuat adalah OH⁻ dan *K* reaksi fenol + OH⁻ hanya 10⁴; DMF adalah pelarut yang sangat lemah sebagai asam sehingga tidak meratakan basa kuat, dan ion fenoksida tidak distabilkan oleh ikatan hidrogen air, sehingga reaksi menjadi lengkap')
print('9.11',c20,nr*347.4/342.0*100)

NOTE='> Data: massa atom dari Lampiran A; p*K*a dari Lampiran C (kecuali disebut), semua pada 25 °C; *K*w = 1,0 × 10⁻¹⁴. Abaikan aktivitas kecuali disebut. Soal bertanda **[P]** dibahas di akhir bab.'
lines=[]
for i,(t,qs) in enumerate(S):
    lines.append(f'## Subbab 9.{i+1}: {t}\n')
    if i==0: lines.append(NOTE+'\n')
    lines += qs
    lines.append('')
out=os.path.join(os.path.dirname(__file__),'..','bab09','_soal.txt')
open(out,'w').write('\n'.join(lines))
print('jumlah soal',sum(len(qs) for _,qs in S))
