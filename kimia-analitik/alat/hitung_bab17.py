"""Angka Bab 17 Pertukaran Ion dan Membran."""
import math
R=0.083145  # L bar/(mol K)
F=96485.
print("17.1 kapasitas teoretis PS-DVB 8 %")
nS=92/104.15; m=100+nS*80.06
print(" mmol/g", 1000*nS/m)
print(" titrasi: 48,60 mL x 0,1000 / 1,000 g =", 48.60*0.1000/1.000)
print(" resin basah 1,9 meq/mL? volume untuk 1 meq",1/1.9)
print("17.2 tetapan relatif (Dowex 50X8 tipikal): H 1.27 Na 2.0 K 2.9 Ca 5.2")
KNaH=2.0/1.27; KKH=2.9/1.27
print(" K_H^Na",KNaH," K_H^K",KKH," alpha K/Na", KKH/KNaH)
Q=1.8
for c in (0.10,0.50,1.0):
    print(" [H+]",c," Dv Na",KNaH*Q/c," Dv K",KKH*Q/c)
# divalen: Dv proportional (Q/[E])^2 ; given Dv=500 at 0.10 M
for c in (0.10,0.20,1.0):
    print(" Ca Dv (500 at 0.1)", 500*(0.10/c)**2)
print("17.3 pemisahan Na/K 0,10 M HCl, Vb 5,0 mL")
for c in (0.10,0.20):
    print(" [H]",c," VR Na",5.0*KNaH*Q/c," VR K",5.0*KKH*Q/c)
# total garam: 10,00 mL sampel, NaOH 0,0500 M 24,30 mL
meq=0.0500*24.30
print(" total kation meq",meq," meq/L",meq/10.00*1000, " sbg NaCl mg/L", meq/10.00*1000*58.44)
print("17.4 pelunak")
hard=250/50.04; print(" meq/L",hard)
Vt=20*1.9*1000/hard; print(" volume air L",Vt)
print(" garam stoikiometri g",20*1.9*58.44, " x3",3*20*1.9*58.44)
# air murni
Kw=1.008e-14; c=math.sqrt(Kw); k=c*(349.8+198.6)*1e-3
print(" air murni S/cm",k," MOhm cm",1/k/1e6)
# electroselectivity ratio
print(" rasio (Q/[Na])^2 0,005 vs 1,7:", (1.7/0.005)**2)
print("17.5 dialisis")
c=0.50*(5.0/505)**3; print(" NaCl akhir M",c, " faktor",(5/505)**3)
c1=0.50*(5.0/1505); print(" sekali 1500 mL",c1)
V0,Vi=8.0,12.0
for K in (0,0.25,1.0): print(" K",K," Ve",V0+K*Vi)
print("17.6 fluks")
J=1.2/(50e-4)/0.5; print(" LMH",J)
print(" rejeksi 1-12/200",1-12/200)
print("17.7 UF")
c0,V0,V,Rr=0.50,100,5.0,0.98
print(" cr",c0*(V0/V)**Rr," perolehan",(V/V0)**(1-Rr))
print(" R=0,90: cr",c0*(V0/V)**0.90," perolehan",(V/V0)**0.10)
print("17.8 RO")
cs=35/58.44; pi=2*cs*R*298.15; print(" NaCl M",cs," pi bar",pi)
r=0.5; W=pi*math.log(1/(1-r))/r; print(" bar ~ kJ/L?",W, " kWh/m3", W*1e5/3.6e6)
print(" brine 50%",2*pi)
pH=-math.log10(math.sqrt(4.45e-7*0.034*4.2e-4)); print(" pH air+CO2",pH)
print(" air payau 2000 mg/L NaCl pi", 2*2.0/58.44*R*298.15)
print("17.9 elektrodialisis")
Qs=1000/3600; dc=0.045
I=F*Qs*dc/(100*0.9); print(" I A",I, " mol/s",Qs*dc)
print("17.10 supresor")
k0=8.0*50.1+3.5*138.6+1.0*44.5; print(" latar sebelum",k0)
h=math.sqrt(4.45e-7*4.5e-3); k1=h*1e3*(349.8+44.5); print(" H+",h," latar sesudah",k1," faktor",k0/k1)
print(" NaCl 0,10 mM",0.1*(50.1+76.3)," HCl",0.1*(349.8+76.3)," rasio",(349.8+76.3)/(50.1+76.3))
print("Donnan X=2,0 M")
for c in (0.01,0.10,0.50):
    cl=(-2.0+math.sqrt(4.0+4*c*c))/2; print(" c",c," Cl_m",cl," rasio c/Cl_m",c/cl," t_Na mem", (cl+2.0)/(2*cl+2.0))
print(" kuis 17.7b", 0.01**0.02, " kuis17.8: pi 0,10 M NaCl", 2*0.10*R*298.15, " 3000 mg/L", 2*3.0/58.44*R*298.15)
print(" kuis RO 0,20 M glukosa", 0.20*R*298.15)
