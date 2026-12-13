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

print('\n######## Pendalaman (remake)')
import math
L=math.log10
# 18.1 tM dari dimensi kolom
r=0.46/2; Lc=15.0; eps=0.65; VM=math.pi*r*r*Lc*eps; F=1.0
print('VM mL',VM,'tM min',VM/F,'u mm/s',150/(VM/F*60))
for k in (0.5,2,5): print('k',k,'kec zona/u',1/(1+k))
# 18.3 suhu: k 30 dan 50 C
k1,T1,k2,T2=6.0,303.15,3.8,323.15
dH=-8.314*math.log(k2/k1)/(1/T2-1/T1); print('dH kJ/mol',dH/1000)
T3=313.15; print('k 40C',k1*math.exp(-dH/8.314*(1/T3-1/T1)))
# 18.4 system suitability: tailing
tR=7.50; W12=0.165; a,b=0.115,0.184
print('N',5.54*(tR/W12)**2,'As',b/a)
# Foley-Dorsey
W01=a+b; Bf=b/a
NFD=41.7*(tR/W01)**2/(Bf+1.25); print('N FD',NFD,'W0.1',W01)
# 18.5 butiran kecil
Dm=1e-5 # cm2/s
for dp,Lcol in ((5e-4,15.0),(1.7e-4,5.0)):
    h=2.0; H=h*dp; N=Lcol/H; nu=3.0; u=nu*Dm/dp
    print('dp um',dp*1e4,'H um',H*1e4,'N',N,'u mm/s',u*10,'tM s',Lcol/u)
print('rasio tekanan', (5/15)*(5/1.7)*(5/1.7)**2)
print('rasio waktu', (15/(3*1e-5/5e-4))/(5/(3*1e-5/1.7e-4)))
# 18.6 waktu untuk resolusi
al=1.05; k=3.0; Rs=1.5
N=16*Rs**2*(al/(al-1))**2*((1+k)/k)**2; H=10e-4; Lc=N*H; print('N',N,'L cm',Lc)
u=0.15 # cm/s
print('tR menit',Lc/u*(1+k)/60)
for k in (1,3,10): 
    Nk=16*Rs**2*(al/(al-1))**2*((1+k)/k)**2; print('k',k,'N',Nk,'tR rel', Nk*(1+k))
# kapasitas puncak
for N,r in ((10000,10),(10000,20),(40000,10)):
    print('nc',N,r,1+math.sqrt(N)/4*math.log(r))
# Davis-Giddings: m komponen acak, nc -> expected singlet fraction
m=20; nc=59; alpha=m/nc; print('alpha',alpha,'singlets',m*math.exp(-2*alpha),'peaks obs',m*math.exp(-alpha))
# 18.7 Soczewinski: Rm = a - n log X
X1,Rf1,X2,Rf2=0.10,0.15,0.20,0.35
Rm=lambda R: L((1-R)/R)
n=(Rm(Rf1)-Rm(Rf2))/(L(X2)-L(X1)); a=Rm(Rf1)+n*L(X1); print('n',n,'a',a)
Xt=10**((a-Rm(0.30))/n); print('X utk Rf 0,30',Xt)
# 18.9 split
c=1000; V=1.0; split=50; print('ng di kolom',c*V/(split+1)*1e3, 'atau split 1:50', c*V/50*1e3)
# 18.10 pH asam benzoat RP
pKa=4.20; kHA=8.0; kA=0.30
for pH in (2.5,3.2,4.2,5.2,6.5):
    fHA=1/(1+10**(pH-pKa)); print('pH',pH,'fHA',fHA,'k',kHA*fHA+kA*(1-fHA))
# kepekaan: dk/dpH di pH=pKa
# 18.11 EOF
Lt,Ld,Vv=60,50,25000
teo=4.0*60; mueo=Ld*Lt/(teo*Vv); ta=6.0*60; muapp=Ld*Lt/(ta*Vv); print('mueo',mueo,'muapp anion',muapp,'muep',muapp-mueo)
tc=3.0*60; mua=Ld*Lt/(tc*Vv); print('kation muapp',mua,'muep',mua-mueo)
# 18.12 normalisasi dengan faktor respons
A1,A2,F1,F2=90.0,10.0,1.0,0.40
m1,m2=A1/F1,A2/F2; print('persen benar',m1/(m1+m2)*100,m2/(m1+m2)*100)
# LOD S/N
h_noise=0.12; sig=6.0; c=0.50; print('S/N',sig/h_noise,'LOD (S/N 3)',3*h_noise/sig*c,'LOQ',10*h_noise/sig*c)
