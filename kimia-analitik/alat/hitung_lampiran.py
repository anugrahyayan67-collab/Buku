#!/usr/bin/env python3
# Massa molar senyawa di Lampiran A (dari massa atom Tabel A.1).
M=dict(H=1.008,B=10.81,C=12.011,N=14.007,O=15.999,Na=22.990,Mg=24.305,S=32.06,Cl=35.45,K=39.098,Ca=40.078,Cr=51.996,
       Mn=54.938,Fe=55.845,As=74.922,Ag=107.87,I=126.90,Ba=137.33,Ce=140.12)
S=[('HCl',dict(H=1,Cl=1)),('NaOH',dict(Na=1,O=1,H=1)),('NH₃',dict(N=1,H=3)),('CH₃COOH',dict(C=2,H=4,O=2)),('H₂SO₄',dict(H=2,S=1,O=4)),
 ('HNO₃',dict(H=1,N=1,O=3)),('NaCl',dict(Na=1,Cl=1)),('KCl',dict(K=1,Cl=1)),('Na₂CO₃',dict(Na=2,C=1,O=3)),('CaCO₃',dict(Ca=1,C=1,O=3)),
 ('KHC₈H₄O₄ (KHP)',dict(K=1,H=5,C=8,O=4)),('Na₂B₄O₇·10H₂O (boraks)',dict(Na=2,B=4,O=17,H=20)),('C₆H₅COOH (asam benzoat)',dict(C=7,H=6,O=2)),
 ('(HOCH₂)₃CNH₂ (TRIS)',dict(C=4,H=11,N=1,O=3)),('H₂C₂O₄·2H₂O',dict(H=6,C=2,O=6)),('Na₂C₂O₄',dict(Na=2,C=2,O=4)),
 ('KMnO₄',dict(K=1,Mn=1,O=4)),('K₂Cr₂O₇',dict(K=2,Cr=2,O=7)),('KIO₃',dict(K=1,I=1,O=3)),('Na₂S₂O₃·5H₂O',dict(Na=2,S=2,O=8,H=10)),
 ('As₂O₃',dict(As=2,O=3)),('Fe(NH₄)₂(SO₄)₂·6H₂O (garam Mohr)',dict(Fe=1,N=2,H=20,S=2,O=14)),('AgNO₃',dict(Ag=1,N=1,O=3)),('AgCl',dict(Ag=1,Cl=1)),
 ('BaSO₄',dict(Ba=1,S=1,O=4)),('Fe₂O₃',dict(Fe=2,O=3)),('CaC₂O₄·H₂O',dict(Ca=1,C=2,O=5,H=2)),
 ('Na₂H₂EDTA·2H₂O',dict(Na=2,C=10,H=18,N=2,O=10)),('MgSO₄·7H₂O',dict(Mg=1,S=1,O=11,H=14))]
for n,d in S: print(f'| {n} | {sum(M[k]*v for k,v in d.items()):.2f} |'.replace('.',','))
