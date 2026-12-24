#!/usr/bin/env python3
# Menulis lampiran B (Ksp), C (Ka), D (pembentukan kompleks). Nilai pada 25 °C, kekuatan ion 0.
import math, os
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lampiran')
def f(x,d=3):
    m,e=f'{x:.{d-1}e}'.split('e'); e=int(e); return f'{m.replace(".",",")} × 10⁻{str(-e).translate(str.maketrans("0123456789","⁰¹²³⁴⁵⁶⁷⁸⁹"))}' if e<0 else m.replace('.',',')
def c(x,d=2): return f'{x:.{d}f}'.replace('.',',')
ksp=[('AgBr','5,0e-13'),('Ag₂CO₃','8,1e-12'),('AgCl','1,8e-10'),('Ag₂CrO₄','1,2e-12'),('AgI','8,3e-17'),('AgIO₃','3,1e-8'),('AgSCN','1,1e-12'),('Ag₂SO₄','1,5e-5'),
('Al(OH)₃','3e-34'),('BaCO₃','5,0e-9'),('BaCrO₄','2,1e-10'),('BaSO₄','1,1e-10'),('CaCO₃ (kalsit)','4,5e-9'),('CaC₂O₄·H₂O','1,7e-9'),('CaF₂','3,9e-11'),('Ca(OH)₂','6,5e-6'),('CaSO₄','2,4e-5'),
('Cu(OH)₂','4,8e-20'),('CuI','1e-12'),('Fe(OH)₂','7,9e-16'),('Fe(OH)₃','2e-39'),('Hg₂Cl₂','1,2e-18'),('Mg(OH)₂','7,1e-12'),('MgNH₄PO₄','3e-13'),('Mn(OH)₂','1,6e-13'),
('PbCl₂','1,7e-5'),('PbCrO₄','3e-13'),('PbI₂','7,9e-9'),('PbSO₄','1,6e-8'),('SrSO₄','3,2e-7'),('Zn(OH)₂','3,0e-16'),
('Ag₂S','6,3e-50'),('Bi₂S₃','1e-97'),('CdS','8,0e-27'),('CoS (α)','4,0e-21'),('Cr(OH)₃','6,3e-31'),('CuS','6,3e-36'),('FeS','6,3e-18'),('HgS (hitam)','1,6e-52'),
('MnS (merah muda)','2,5e-10'),('MnS (hijau)','2,5e-13'),('NiS (α)','3,2e-19'),('PbS','8,0e-28'),('SnS','1,0e-25'),('ZnS (sfalerit)','1,6e-24'),('ZnS (segar)','2,5e-22'),
('CaCrO₄','7,1e-4'),('SrCrO₄','2,2e-5'),('MgCO₃','3,5e-8')]
L=['# Lampiran B Hasil Kali Kelarutan','','Tabel B.1 Hasil kali kelarutan *K*sp pada 25 °C dan kekuatan ion nol, diurutkan menurut kation. Nilai untuk endapan yang sangat sukar larut (hidroksida, sulfida) bergantung pada umur dan bentuk kristal endapan, dan di berbagai sumber dapat berbeda sampai beberapa kali lipat; anggap angkanya tepat hanya sampai orde besarnya. Cara memakainya: subbab 4.4–4.5 dan 4.13. *K*sp sulfida memakai konvensi $K_\\text{a1}K_\\text{a2}$(H₂S) = 1,24 × 10⁻²¹ (p*K*a₂ ≈ 13,9) dan hanya bermakna bila dipakai dengan konvensi yang sama (subbab 6.3); yang dapat dipercaya adalah perbandingan antarlogam, bukan nilai mutlaknya.','','| Senyawa | *K*sp | p*K*sp | Senyawa | *K*sp | p*K*sp |','|---|---|---|---|---|---|']
rows=[]; ksp=sorted(ksp,key=lambda t:t[0].lower())
for n,v in ksp:
    x=float(v.replace(',','.')); d=len(v.split('e')[0].replace(',','').replace('.',''))
    rows.append((n,f(x,max(d,1)),c(-math.log10(x))))
h=(len(rows)+1)//2
for i in range(h):
    a=rows[i]; b=rows[i+h] if i+h<len(rows) else ('','','')
    L.append(f'| {a[0]} | {a[1]} | {a[2]} | {b[0]} | {b[1]} | {b[2]} |')
open(f'{R}/b-ksp.md','w').write('\n'.join(L)+'\n')
# C: Ka (pKa sebagai data)
ka=[('asam asetat','CH₃COOH','4,756'),('asam benzoat','C₆H₅COOH','4,202'),('asam borat','B(OH)₃','9,24'),('asam fluorida','HF','3,17'),('asam format','HCOOH','3,745'),
('asam hidrosianat','HCN','9,21'),('asam hipoklorit','HOCl','7,53'),('asam kloroasetat','ClCH₂COOH','2,865'),('asam laktat','CH₃CH(OH)COOH','3,86'),('asam nitrit','HNO₂','3,15'),
('fenol','C₆H₅OH','9,99'),('ion hidrogen kromat','HCrO₄⁻','6,51'),('ion hidrogen sulfat','HSO₄⁻','1,99'),
('asam fosfat','H₃PO₄','2,148; 7,199; 12,35'),('asam karbonat','H₂CO₃ (CO₂ + H₂O)','6,351; 10,329'),('asam oksalat','H₂C₂O₄','1,250; 4,266'),('asam ftalat','C₆H₄(COOH)₂','2,950; 5,408'),
('asam sitrat','C₃H₅O(COOH)₃','3,128; 4,761; 6,396'),('asam sulfida','H₂S','7,02; sekitar 14 (tidak pasti)'),('asam sulfit','H₂SO₃','1,86; 7,17'),('asam tartrat','(CHOH)₂(COOH)₂','3,036; 4,366'),
('ion amonium','NH₄⁺','9,244'),('ion metilamonium','CH₃NH₃⁺','10,64'),('ion anilinium','C₆H₅NH₃⁺','4,60'),('ion piridinium','C₅H₅NH⁺','5,23'),('Tris-H⁺','(HOCH₂)₃CNH₃⁺','8,07'),('MES','C₆H₁₃NO₄S','6,27'),('MOPS','C₇H₁₅NO₄S','7,18'),('HEPES','C₈H₁₈N₂O₄S','7,56'),
('glisin','⁺H₃NCH₂COOH','2,35; 9,78'),('alanina','⁺H₃NCH(CH₃)COOH','2,34; 9,69'),
('ion etilendiamonium','H₃NCH₂CH₂NH₃²⁺','6,85; 9,93'),('ion besi(III) terhidrasi','Fe(H₂O)₆³⁺','2,19'),('ion aluminium terhidrasi','Al(H₂O)₆³⁺','sekitar 5,0')]
L=['# Lampiran C Tetapan Penguraian Asam','','Tabel C.1 Tetapan penguraian asam pada 25 °C dan kekuatan ion nol, dinyatakan sebagai p*K*a = −log *K*a. Untuk basa, tabel memuat p*K*a asam konjugatnya; *K*b dihitung dengan $K_\\text{b} = K_\\text{w}/K_\\text{a}$ (subbab 4.9), dengan $K_\\text{w} = 1{,}0 \\times 10^{-14}$ (lebih tepat 1,01 × 10⁻¹⁴, p*K*w = 13,995). Untuk asam poliprotik, p*K*a ditulis berurutan dari proton pertama. Nilai p*K*a₂ H₂S sangat tidak pasti (perkiraan berkisar 12–19).','','| Asam | Rumus | p*K*a | *K*a |','|---|---|---|---|']
for n,r,p in ka:
    vals=[]
    for t in p.split('; '):
        try: vals.append(f(10**-float(t.replace(',','.')),3))
        except ValueError: vals.append('—')
    L.append(f'| {n} | {r} | {p} | {"; ".join(vals)} |')
L+=['','Tabel C.2 p*K*w air pada beberapa suhu.','','| Suhu (°C) | 0 | 10 | 20 | 25 | 30 | 37 | 40 | 50 | 100 |','|---|---|---|---|---|---|---|---|---|---|','| p*K*w | 14,94 | 14,53 | 14,16 | 14,00 | 13,84 | 13,62 | 13,54 | 13,28 | 12,27 |']
open(f'{R}/c-ka.md','w').write('\n'.join(L)+'\n')
# D: kompleks
kx=[('Ag⁺','NH₃','3,31; 3,91','7,22'),('Ag⁺','S₂O₃²⁻','8,82; 4,64','13,46'),('Cu²⁺','NH₃','4,04; 3,43; 2,80; 1,48','11,75'),('Zn²⁺','NH₃','2,21; 2,29; 2,36; 2,03','8,89'),
('Ni²⁺','NH₃','2,72; 2,17; 1,66; 1,12; 0,67; 0,03','8,37'),('Cd²⁺','NH₃','2,55; 2,01; 1,34; 0,84','6,74'),('Hg²⁺','Cl⁻','6,74; 6,48; 0,85; 1,05','15,12'),('Fe³⁺','SCN⁻','3,03','3,03')]
L=['# Lampiran D Tetapan Pembentukan Kompleks','','Tabel D.1 Logaritma tetapan pembentukan bertahap (log *K*₁, log *K*₂, …) dan keseluruhan (log β*ₙ* untuk *n* terbesar) pada 25 °C, kekuatan ion nol atau rendah. Nilai dari kompilasi yang berbeda sering berbeda 0,1–0,3 satuan log. Cara memakainya: subbab 4.10–4.11.','','| Ion logam | Ligan | log *K*₁; log *K*₂; … | log β*ₙ* |','|---|---|---|---|']
for m,l,ks,b in kx:
    s=sum(float(t.replace(',','.')) for t in ks.split('; ')); assert abs(s-float(b.replace(',','.')))<0.006,(m,l,s)
    L.append(f'| {m} | {l} | {ks} | {b} |')
edta=[('Mg²⁺','8,79'),('Ca²⁺','10,65'),('Sr²⁺','8,72'),('Ba²⁺','7,88'),('Mn²⁺','13,89'),('Fe²⁺','14,30'),('Co²⁺','16,45'),('Ni²⁺','18,4'),('Cu²⁺','18,78'),('Zn²⁺','16,5'),('Cd²⁺','16,5'),('Hg²⁺','21,5'),('Pb²⁺','18,0'),('Al³⁺','16,4'),('Fe³⁺','25,1'),('Ag⁺','7,20')]
L+=['','Tabel D.2 log *K*f kompleks logam–EDTA (M + Y⁴⁻ ⇌ MY), 25 °C, kekuatan ion 0,1 M. Pemakaiannya dibahas di Bab 11.','','| Ion | log *K*f | Ion | log *K*f |','|---|---|---|---|']
h=(len(edta)+1)//2
for i in range(h):
    a=edta[i]; b=edta[i+h] if i+h<len(edta) else ('','')
    L.append(f'| {a[0]} | {a[1]} | {b[0]} | {b[1]} |')
open(f'{R}/d-kompleks.md','w').write('\n'.join(L)+'\n')
print('ok')
