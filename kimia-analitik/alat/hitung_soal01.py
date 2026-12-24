#!/usr/bin/env python3
"""Jawaban soal akhir Bab 1 (semua angka di _soal.txt dan _akhir.md)."""
import math
M=dict(H=1.008,C=12.011,N=14.007,O=15.999,Na=22.990,Mg=24.305,Cl=35.45,K=39.098,Ca=40.078,S=32.06,Fe=55.845,Mn=54.938,
       Ba=137.33,Ag=107.87,Cr=51.996,Pb=207.2,Cu=63.546,Hg=200.59,Li=6.94,Ni=58.693,Cd=112.41,Au=196.97,F=18.998)
def mm(**d): return sum(M[k]*v for k,v in d.items())
p=print
# 1.4
p('blangko', 0.20-0.05, 0.05/0.20)
# 1.5
p('serum Li: massa sampel g', 50e-3*1.03, ' ppm', 1e-3*M['Li']*1000/1.03)
p('tanah Cd ug', 10*0.3, ' rambut Hg ng', 20e-3*1*1e3, ' cat Pb mg', 2*0.20, ' laut Au ppb', 10e-9*1e9/1.025e3*1e3)
# 1.6
s,m=0.0021,0.0418; p('LOD',3*s/m,'LOQ',10*s/m,'c', (0.112-0.008)/m)
p('gamma',0.80/0.010,1.20/0.030)
k=0.012/0.30; r=1290/412; p('k',k,'ratio',r,'err',k*r,'k needed',0.01/r)
p('range dilute 12 ppm into <=5', 12/5)
# 1.7
p('CaCO3 mmol', 250.0/mm(Ca=1,C=1,O=3), ' K2Cr2O7 mg', 1.500*mm(K=2,Cr=2,O=7), ' glukosa mmol', 5.00/mm(C=6,H=12,O=6)*1e3)
p('Hg atoms', 1e-9/M['Hg']*6.02214076e23, ' Na2CO3 mg', 2.000*mm(Na=2,C=1,O=3))
p('M Fe2O3',mm(Fe=2,O=3),'BaSO4',mm(Ba=1,S=1,O=4))
# 1.8
p('NaOH', 4.000/mm(Na=1,O=1,H=1)/0.2500, ' Ca mg/L',2.50*M['Ca'], ' NaCl0.9',9.0/mm(Na=1,Cl=1))
p('Fe5ppm', 5.0e-3/M['Fe'], ' Pb10ppb', 10e-6/M['Pb'])
p('H2SO4',0.96*1.84*1000/mm(H=2,S=1,O=4),' NH3',0.25*0.91*1000/mm(N=1,H=3))
p('pAg',-math.log10(2.5e-4),' H from pH',10**-3.45,' pCl',-math.log10(0.0100+2*0.0250),' pMg', -math.log10(0.0250), ' pK', -math.log10(0.0100))
p('molal',10.0/mm(C=6,H=12,O=6)/0.2000,' K ppm',0.0100*M['K']*1000)
Ka=6.8e-4;c=0.050;x=(-Ka+math.sqrt(Ka*Ka+4*Ka*c))/2; p('HF',x,c-x,x/c)
p('laut Na M',10.77*1.025/M['Na'],' EtOH g/100',40*0.789,' M',40*0.789*10/mm(C=2,H=6,O=1))
# 1.9
p('AgNO3 g',0.0500*0.2500*mm(Ag=1,N=1,O=3))
cH=0.70*1.42*1000/mm(H=1,N=1,O=3); p('HNO3 M',cH,' mL',1.0*500/cH)
p('CuSO4.5H2O g',0.500*mm(Cu=1,S=1,O=9,H=10)/M['Cu'],' Pb(NO3)2 g',mm(Pb=1,N=2,O=6)/M['Pb'])
p('mix',(20.0*0.100+30.0*0.250)/50.0,' seri',1000*5/250*10/100,' NaCl mL',0.10*250/1.00)
p('deret langsung mL dari 100 ppm ke 50 mL',[c*50/100 for c in (0.5,1,2,4)],' dari 10 ppm',[c*50/10 for c in (0.5,1,2,4)])
# 1.10
n=0.2215/mm(Na=2,C=1,O=3); p('HCl',2*n/21.36e-3)
p('NaCl ikan %',0.1000*12.84*58.44*10/5000*100)
n=0.2100/mm(Na=2,C=2,O=4); p('KMnO4',n*2/5/31.25e-3)
nCa=0.001000*1.95*5/2; p('Ca serum mmol',nCa,' mg/dL',nCa*M['Ca']/2.00*100, ' mmol/L', nCa/2.00*1000)
NiD=mm(Ni=1,C=8,H=14,N=4,O=4); p('Ni %',0.1650*M['Ni']/NiD/0.5000*100, NiD)
p('CaCO3 %',(50.00*0.1000-6.20*0.1000)/2*mm(Ca=1,C=1,O=3)/250.0*100)
p('Cl mg/L',0.01410*8.25*M['Cl']/100.0*1000)
p('aspirin mg',0.1006*19.10*mm(C=9,H=8,O=4))
f=2*M['Fe']/mm(Fe=2,O=3); p('Fe %',0.4210*f/1.0000*100, f)
# 1.11
p('BE KMnO4',mm(K=1,Mn=1,O=4)/5,' netral',mm(K=1,Mn=1,O=4)/3,' H2C2O4.2H2O',mm(H=6,C=2,O=6)/2)
p('Fe mg',0.1000*22.50*M['Fe'],' g KMnO4',mm(K=1,Mn=1,O=4)/5*0.1000)
p('KMnO4 0.0200 M N asam',0.0200*5,' netral',0.0200*3)
# 1.12
da,dw=0.0012,8.0
kor=lambda ma,d: ma*(1+da*(1/d-1/dw))
p('CHCl3',kor(25.000,1.48),' AgCl',kor(0.4500,5.56)-0.45,' minyak %',(kor(1,0.92)-1)*100,' Al %',(kor(1,2.70)-1)*100)
p('kuningan untuk air %',da*(1/0.99705-1/8.4)*100)
p('selisih',15.3418-14.8296)
# 1.13
p('pipet 25',24.9156*(1+da*(1/.99705-1/8))/.99705,' labu',248.75*(1+da*(1/.99820-1/8))/.99820)
p('buret rel',0.03/15*100,0.03/40*100,' gabung',0.02/10*100+0.08/100*100)
p('suhu',0.1000*0.99565/0.99820)
cor=0.009+(27.62-20)/10*(-0.012-0.009); p('buret kor',cor,' V',27.62-0.05+cor)
# 1.14
w=(2.0153-1.9620)/2.0153; p('air %',w*100,' kering',12.4/(1-w))
p('diterima',25.0*(1-0.080),' urea N',2*M['N']/mm(C=1,O=1,N=2,H=4)*100)
