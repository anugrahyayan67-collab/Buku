"""Angka Bab 18 Dasar Kromatografi."""
import math
L=math.log10
print("18.3"); tM,t1,t2=1.20,5.40,6.00
k1=(t1-tM)/tM; k2=(t2-tM)/tM; print(" k",k1,k2," alpha",k2/k1)
print(" K = k Vm/Vs, Vm/Vs=8:",k1*8,k2*8, " fraksi waktu di fase gerak 1/(1+k)",1/(1+k1))
print("18.4"); N=5.54*(6.00/0.120)**2; print(" N",N," H um",150000/N/1000*1000/1000, 150/N*1000)
W=6.00*4/math.sqrt(N); print(" W alas",W)
print("18.5 LC: A5 B4 C3"); A,B,C=5,4,3; u=math.sqrt(B/C); print(" uopt",u," Hmin",A+2*math.sqrt(B*C))
for uu in (0.3,1.155,2,4): print("  u",uu,"H",A+B/uu+C*uu)
print(" GC: A0.10 B0.25 C0.010 -> uopt",math.sqrt(0.25/0.010)," Hmin",0.10+2*math.sqrt(0.25*0.010))
print("18.6");
W1=4*t1/math.sqrt(N); W2=4*t2/math.sqrt(N); Rs=2*(t2-t1)/(W1+W2); print(" W1 W2",W1,W2," Rs def",Rs)
Rp=math.sqrt(N)/4*(k2/k1-1)/(k2/k1)*k2/(1+k2); print(" Rs Purnell",Rp)
a=k2/k1; Nreq=16*1.5**2*(a/(a-1))**2*((1+k2)/k2)**2; print(" N untuk 1,5",Nreq)
# otak-atik: alpha 1.05 vs 1.10
f1=(0.05/1.05); f2=(0.10/1.10); print(" alpha faktor",f2/f1," setara N x",(f2/f1)**2)
print(" panjang x2 -> Rs x", math.sqrt(2))
for k in (0.5,1,2,5,10,20): print("  k",k,"k/(1+k)",k/(1+k))
print("18.7 Rf",3.2/8.0," k",(1-0.4)/0.4, " Rf 0.55 sampel vs baku 0.54")
print("18.8 CV",1/0.35,1/0.20," dCV",1/0.20-1/0.35)
print("18.9 Kovats"); tm=0.80; tx,t8,t9=6.40,5.00,8.60
I=100*(8+(L(tx-tm)-L(t8-tm))/(L(t9-tm)-L(t8-tm))); print(" t'",tx-tm,t8-tm,t9-tm," I",I)
print("18.10 log k = log kw - S phi, S=4"); print(" dphi",L(12/3)/4)
print(" k pada 50%:",12*10**(-4*0.10))
print("18.11 CE"); mu=4.0e-4; V=25000; Lt,Ld=60,50
t=Ld*Lt/(mu*V); print(" t s",t," N",mu*V*Ld/(2*1e-5*Lt))
print(" N GC/LC compare 13850")
print("18.12 standar internal")
F=(4520/10.0)/(3810/8.0); print(" F",F); X=2980/3950*8.0/F; print(" [X]",X)
# kalibrasi luas puncak normalisasi
areas=[1250,3400,560]; tot=sum(areas); print(" normalisasi",[a/tot*100 for a in areas])
print("kuis 18.4a W",4*10/math.sqrt(13850))
# random walk: sigma^2 = L*H ; H for LC Hmin 11.93 um, L 150 mm -> sigma_L
print(" sigma_L um", math.sqrt(150000*11.93))
# 18.6 Rs Contoh: N 13850 alpha 1.143 k2 4 -> 2.94 ; jika N 3600 -> 1.5
# otak: lama analisis: L x2 -> waktu x2
# flash TLC Rf 0.35 & 0.20 -> k
for rf in (0.35,0.20): print(" Rf",rf,"k",(1-rf)/rf)
print(" alpha TLC",((1-0.20)/0.20)/((1-0.35)/0.35))
