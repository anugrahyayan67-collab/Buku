"""Hitungan Bab 8. python3 -B alat/hitung_bab08.py  (acuan memakai CoolProp bila tersedia)"""
from math import log, exp, sqrt
R=8.314; T0=273.15; Ts=298.15
def c(nama,*v): print(f'{nama:44s}',*[f'{x:.5g}' if isinstance(x,float) else x for x in v])
def h(n,d=60): print(f'\n== {n} '+'='*d)
h('8.1')
c('ekspansi bebas R ln2',R*log(2)); c('q rev 300 K',R*300*log(2)); c('q tekanan tetap',R*300*.5)
pA=0.08314*300/12.5; c('p awal/akhir (12,5->25 L)',pA,pA/2)
c('aduk air 1 kg 20->22',4184*log(295.15/293.15),4184*2.0)
T2=300*2**(-2/3); c('Ar adiabat rev ke 2V: T2',T2,'pemanasan V tetap dS',1.5*R*log(300/T2),'kerja',1.5*R*(T2-300)); 
h('8.2')
a=2.5*R*log(2);b=R*log(3); c('N2 300->600, 10->30 L',a,b,a+b)
c('urutan 1 q: panas dulu',2.5*R*300,R*600*log(3),2.5*R*300+R*600*log(3)); c('urutan 2 q: muai dulu',R*300*log(3),2.5*R*300,2.5*R*300+R*300*log(3))
c('He 300->600 V',1.5*R*log(2)); c('Ar 298->500, 1->10',2.5*R*log(500/Ts),-R*log(10),2.5*R*log(500/Ts)-R*log(10))
c('monoatomik 298->1000 V,p',1.5*R*log(1000/Ts),2.5*R*log(1000/Ts))
c('selam 200 bar',-R*log(200),R*log(200)*Ts/1000)
c('air 1 kg 25->0',4184*log(T0/Ts),'udara 0C',4184*25/T0, 4184*log(T0/Ts)+4184*25/T0)
T2=(2.5*300+5*300)/3.5; c('pampat mendadak N2 1->5 bar',T2,3.5*R*log(T2/300),-R*log(5),3.5*R*log(T2/300)-R*log(5),'rev T',300*5**(2/7))
c('vdW CO2 0,5->1 L',R*log((1-.04267)/(.5-.04267)),R*log(2))
h('8.3')
c('Ar+He 1:1',2*R*log(2)); c('He V, Ar 3V',R*log(4),R*log(4/3),R*log(4)+R*log(4/3))
c('identik 2 mol|1 mol',2*R*log(2/1.5),R*log(1/1.5),2*R*log(2/1.5)+R*log(1/1.5)); c('berbeda 2|1',3*R*log(2)); c('selisih',3*R*log(2)-(2*R*log(2/1.5)+R*log(1/1.5)), -3*R*(2/3*log(2/3)+1/3*log(1/3)))
x=[.7808,.2095,.0093]; s=-R*sum(i*log(i) for i in x); c('udara (jumlah x)',sum(x),s,s*Ts/1000); c('x=.1',-R*(.1*log(.1)+.9*log(.9))); c('x=.01',-R*(.01*log(.01)+.99*log(.99)))
c('He300+Ar400',1.5*R*log(350/300),1.5*R*log(350/400),1.5*R*(log(350/300)+log(350/400)),1.5*R*(log(350/300)+log(350/400))+2*R*log(2))
h('8.4')
c('100 J pada 50,300 K (C=20)', 20*log(55/50),20*log(305/300),100/52.5,100/302.5)
A,B,C=44.22,8.79e-3,-8.62e5
f=[A*log(1000/Ts),B*(1000-Ts),-C/2*(1/1000**2-1/Ts**2)]; c('CO2 298->1000',*f,sum(f),'tetap',37.11*log(1000/Ts),'JANAF',269.299-213.795)
c('CO2 entalpi', A*(1000-Ts)+B/2*(1000**2-Ts**2)-C*(1/1000-1/Ts),37.11*(1000-Ts)); c('Cp 1000',A+B*1000+C/1e6)
data=[(100,12.770),(200,19.368),(250,21.297),(298.15,22.698),(350,23.870),(368.3,24.246)]
tr=[(data[i+1][0]-data[i][0])*(data[i][1]/data[i][0]+data[i+1][1]/data[i+1][0])/2 for i in range(5)]
tl=[log(data[i+1][0]/data[i][0])*(data[i][1]+data[i+1][1])/2 for i in range(5)]
c('S trapesium Cp/T',*tr,sum(tr)); c('S trapesium lnT',*tl,sum(tl)); c('JANAF',23.637-12.522,28.179-23.637,32.056-28.179,35.789-32.056,37.015-35.789,37.015-12.522)
c('satu Cp 298',22.698*log(368.3/100))
h('8.5')
c('belerang: a,tr,b,lebur',37.015-32.056,401/368.3,39.427-38.103,1721/388.36,43.859-32.056)
ta=(350-298.15)*(22.698/298.15+23.870/350)/2+(368.3-350)*(23.870/350+24.246/368.3)/2; tb=(388.36-368.3)*(24.773/368.3+25.167/388.36)/2; c('trapesium a,b',ta,tb,ta+401/368.3+tb+1721/388.36)
c('satu Cp 22,698 298->388',22.698*log(388.36/298.15))
L=[37.7*log(273.15/253.15),6010/273.15,75.3*log(373.15/273.15),40660/373.15,33.6*log(393.15/373.15)]; c('es-20 -> uap120',*L,sum(L))
for t in (10,5,1):
    T=T0-t; s=75.3*log(T0/T)-6010/T0+37.7*log(T/T0); H=75.3*t-6010-37.7*t; c(f'beku -{t}',75.3*log(T0/T),-6010/T0,37.7*log(T/T0),s,H,-H/T,s-H/T)
v=[75.29*log(373.15/Ts),40660/373.15,33.58*log(Ts/373.15)]; c('uap 25C',*v,sum(v),'tabel',188.835-69.95)
c('uap 25C H',75.29*75+40660-33.58*75)
f_=753/6010; c('adiabatik beku',f_,75.3*log(T0/(T0-10)),-f_*6010/T0,75.3*log(T0/(T0-10))-f_*6010/T0)
h('8.6')
N=[1.92,25.25,6.43,23.38,11.42,11.41,72.13,39.20]; c('N2',sum(N),sum(N)+.92)
c('N2: transisi 3',6.43+11.42+72.13,(72.13)/192.06); c('Debye .43/3',.43/3); c('Ar Debye theta 92, 10 K',1943.8*(10/92)**3,1943.8*(10/92)**3/3); c('Debye tetapan 12pi^4R/5',12*3.14159265**4*R/5)
c('belerang uji hk 3',38.103-37.015,401/368.3)
g,al=6.95e-4,4.8e-5; c('Cu 4 K',g*4,al*64,g*4+al*64,g*4+al*64/3)
c('CO, es residu',47.30*4.184-46.2*4.184,R*log(2),.82*4.184,R*log(1.5),45.101*4.184,44.28*4.184)
h('8.7')
S=dict(NH3=192.77,N2=191.609,H2=130.680,CaO=38.1,CO2=213.785,CaCO3=92.9,H2Ol=69.95,H2Og=188.835,O2=205.152,Na=58.45,Cl=56.60,Mg=-137,NaCl=72.13,MgCl2=89.62,CO=197.660,Fe=27.28,Fe2O3=87.40,Cgr=5.74,Cint=2.377,CH4=186.264,I2s=116.14,I2g=260.687,HCl=186.902,Cl2=223.081)
S['Agaq']=73.45;S['AgCl']=96.25
N3=2*S['NH3']-S['N2']-3*S['H2'];c('NH3',N3); c('kapur',S['CaO']+S['CO2']-S['CaCO3']); c('air l',S['H2Ol']-S['H2']-S['O2']/2); c('air g',S['H2Og']-S['H2']-S['O2']/2)
c('NaCl, MgCl2 larut',S['Na']+S['Cl']-S['NaCl'],S['Mg']+2*S['Cl']-S['MgCl2']); c('AgCl endap',S['AgCl']-S['Agaq']-S['Cl'])
dC=2*35.652-29.124-3*28.836; c('dCp NH3',dC,'S 700 Cp tetap',N3+dC*log(700/Ts),'JANAF',2*227.829-216.866-3*155.606); dCm=((2*48.354-30.754-3*29.441)+dC)/2; c('dCp 700, rata',2*48.354-30.754-3*29.441,dCm,N3+dCm*log(700/Ts))
c('C+O2',S['CO2']-S['Cgr']-S['O2']); c('CH4 bakar',S['CO2']+2*S['H2Ol']-S['CH4']-2*S['O2']); c('HCl',2*S['HCl']-S['H2']-S['Cl2']); c('intan',S['Cint']-S['Cgr']); c('I2 sub',S['I2g']-S['I2s'],62420/(S['I2g']-S['I2s']))
h('8.8')
H=-91880.; c('NH3 298: ling,total',-H/Ts,N3-H/Ts,'suhu balik',H/N3); 
Hk=-634920-393510+1206900.; Sk=S['CaO']+S['CO2']-S['CaCO3']; c('kapur H',Hk,-Hk/Ts,Sk-Hk/Ts,Hk/Sk)
Hv=285830-241826.; Sv=S['H2Og']-S['H2Ol']; c('air uap',Hv,Sv,-Hv/Ts,Sv-Hv/Ts,Hv/Sv); 
for p in (1,.0317,.0158): c(f'  p={p}',Sv-R*log(p),Sv-R*log(p)-Hv/Ts)
Hw=-285830.; Sw=S['H2Ol']-S['H2']-S['O2']/2; c('sel: S,TS,q ling bakar',Sw,Ts*Sw/1000,-Hw/Ts,Sw-Hw/Ts,'kerja maks',(Hw-Ts*Sw)/1000)
q=Hw+200000; c('sel 200 kJ: q',q,-q/Ts,Sw-q/Ts)
c('es +10',6010/T0,-6010/283.15,6010/T0-6010/283.15)
Ht=3*-110530+824200.; St=2*S['Fe']+3*S['CO']-S['Fe2O3']-3*S['Cgr']; c('tanur',Ht,St,Ht/St)
try:
    from CoolProp.CoolProp import PropsSI as P
    h('acuan CoolProp')
    def Smol(f,T,p): return P('SMOLAR','T',T,'P',p,f)
    c('Ar ideal 25C 1bar->500K 10bar',Smol('Argon',500,1e6)-Smol('Argon',Ts,1e5))
    c('Udara 1->200 bar 298 K',Smol('Air',Ts,200e5)-Smol('Air',Ts,1e5))
    M=.0440098; s=lambda V,T: P('SMOLAR','T',T,'D',M/(V*1e-3),'CO2'); c('CO2 0,5->1 L/mol 350 K',s(1,350)-s(.5,350))
    for f in ('Argon','Methane','HydrogenSulfide','Ammonia','Benzene','CycloHexane','Toluene','n-Hexane','Ethanol','Methanol','Water','Nitrogen','Hydrogen'):
        T=P('T','P',101325,'Q',0,f); Hh=P('HMOLAR','P',101325,'Q',1,f)-P('HMOLAR','P',101325,'Q',0,f); vg=P('DMOLAR','P',101325,'Q',1,f); c('Trouton '+f,T,Hh/1000,Hh/T,'Vg L',1e3/vg)
    # argon: mundur dari gas ke padatan
    Tt,Tb=P('T_triple','Argon'),P('T','P',101325,'Q',0,'Argon'); pt=P('P','T',Tt,'Q',0,'Argon')
    sg=Smol('Argon',Ts,1e5); sb=P('SMOLAR','P',101325,'Q',1,'Argon'); sl=P('SMOLAR','P',101325,'Q',0,'Argon'); st=P('SMOLAR','T',Tt,'Q',0,'Argon')
    c('Ar Tt,Tb',Tt,Tb,'gas',sg-sb,'uap',sb-sl,'cair',sl-st,'CpG ideal',2.5*R*log(Ts/Tb)); c('Ar lebur 1188/Tt',1188/Tt,'padat = ',154.846-(sg-sb)-(sb-sl)-(sl-st)-1188/Tt)
    c('air: Cp cair 0..100',P('CPMOLAR','T',273.16,'P',1e5,'Water'),P('CPMOLAR','T',298.15,'P',1e5,'Water'),P('CPMOLAR','T',372,'P',1.2e5,'Water'))
except ImportError: print('CoolProp tidak tersedia')
h('tambahan')
# es 50 g 0C + air 200 g 30C
n=50/18.015;lat=n*6010;Tf=(200*4.184*303.15+50*4.184*273.15-lat)/(250*4.184);c('es+air: laten, Tf',lat,Tf,Tf-273.15)
s1=lat/273.15;s2=50*4.184*log(Tf/273.15);s3=200*4.184*log(Tf/303.15);c('dS lebur, air es, air hangat',s1,s2,s3,s1+s2+s3)
# pulsa kalor kalorimeter: 0,100 mol, wadah 0,60 J/K
for q,dT,T,cw in ((.500,.40,15.,.45),(1.000,.40,30.,.90)): C=q/dT; c(f'pulsa {T}',C,C-cw,(C-cw)/.1,(C-cw)/.1/T)
c('luas 15-30',15*((.80/.1)/15+(1.60/.1)/30)/2)
# reaksi melewati titik didih 400 K
O2_400=213.871;J=198.788-139.216-O2_400/2
Sl=69.95+75.3*log(373.15/298.15)+40660/373.15+33.6*log(400/373.15);p=(28.84+29.38/2)*log(400/298.15)+130.68+205.152/2
c('S H2O 400 K',Sl,'pereaksi',p,'dS',Sl-p,'JANAF',J);c('tanpa transisi',-163.31+(75.3-28.84-14.69)*log(400/298.15))
c('tubuh 100 W',100/298.15,100*86400/298.15/1000)
cp=[5.,15.,24.];T=[15,30,45];w=[.45,.90,1.30];q=[(.1*c_+w_)*.5 for c_,w_ in zip(cp,w)];c('pulsa q',*q)
S=cp[0]/3+sum(15*(cp[i]/T[i]+cp[i+1]/T[i+1])/2 for i in (0,1));ck=[(.1*c_+w_)/.1 for c_,w_ in zip(cp,w)];Sk=ck[0]/3+sum(15*(ck[i]/T[i]+ck[i+1]/T[i+1])/2 for i in (0,1));c('S 45 K',cp[0]/3,S,'wadah lupa',*ck,Sk,Sk/S-1)
h('pendalaman: contoh tambahan')
def c4(n,*v): print(f'  {n}:',*[x if isinstance(x,str) else f'{x:.5g}' for x in v])
from math import exp,comb,lgamma
import numpy as np
# langkah: gas memuai isotermal 2x dalam n langkah tekanan luar tetap, nisbah tekanan sama
for n in (1,2,4,10,100): qn=n*(1-2**(-1/n)); c4(f'langkah n={n}: q/T, total',R*qn,R*log(2)-R*qn, 'q J',300*R*qn)
# piston: 1 mol kiri 20 L, 3 mol kanan 20 L, 300 K
Sp=lambda v:R*log(v/20)+3*R*log((40-v)/20); c4('piston: S(10), p awal, p akhir',Sp(10),R*log(.5),3*R*log(1.5),.083145*300/20,3*.083145*300/20,.083145*300/10)
for v in (8,9,10,11,12): c4(f'  V={v}',Sp(v))
# katup pelambat N2 10->1 bar, dan 200 -> 1
c4('pelambat 10->1',R*log(10),'nyata CoolProp 19.13; T 296.2')
# suhu potensial: 5 C 850 hPa ; 
th=lambda T,p:T*(1000/p)**(2/7); c4('theta 850hPa 12C',th(285.15,850),th(285.15,850)-273.15,'700hPa 5C',th(278.15,700),th(278.15,700)-273.15,'beda S per mol',3.5*R*log(th(278.15,700)/th(285.15,850)),'cek (8.3)',3.5*R*log(278.15/285.15)-R*log(700/850)); c4(' parsel naik 850->700',285.15*(700/850)**(2/7),285.15*(700/850)**(2/7)-273.15)
# menghitung susunan: N kiri + N kanan
for N in (2,4,10,100,1000,10000): lw=(lgamma(2*N+1)-2*lgamma(N+1)); c4(f'N={N} per jenis: lnW, 2N ln2, nisbah',lw,2*N*log(2),lw/(2*N*log(2)))
c('W 2,4',comb(4,2),comb(8,4))
# neon isotop
x=(.9048,.0027,.0925); s=-R*sum(i*log(i) for i in x); c4('neon isotop',s,s*Ts/1000)
# pengotor: kerja minimum per mol campuran & per mol pengotor
for xx in (1e-2,1e-4,1e-6): c4(f'pengotor x={xx}: J/K/mol camp, kJ/mol pengotor batas -RTlnx',-R*(xx*log(xx)+(1-xx)*log(1-xx)),-R*(xx*log(xx)+(1-xx)*log(1-xx))/xx*Ts/1000,-R*Ts*log(xx)/1000)
# taksiran cepat dH/T tengah
a,b,cc=44.22,8.79e-3,-8.62e5; dH=lambda t1,t2:a*(t2-t1)+b/2*(t2**2-t1**2)-cc*(1/t2-1/t1); dS=lambda t1,t2:a*log(t2/t1)+b*(t2-t1)-cc/2*(1/t2**2-1/t1**2)
c4('CO2 dH, dH/Ttengah, dS',dH(Ts,1000),dH(Ts,1000)/((Ts+1000)/2),dS(Ts,1000)); 
for t1,t2 in ((Ts,350),(Ts,500)): c4(f' {t1}-{t2}',dH(t1,t2),dH(t1,t2)/((t1+t2)/2),dS(t1,t2),dH(t1,t2)/((t1+t2)/2)/dS(t1,t2)-1)
c4('tungku 1000 K: S tungku, total',-dH(Ts,1000)/1000,dS(Ts,1000)-dH(Ts,1000)/1000); c4('tungku 650 lalu 1000',-dH(Ts,650)/650,-dH(650,1000)/1000,dS(Ts,1000)-dH(Ts,650)/650-dH(650,1000)/1000, 'H bagian',dH(Ts,650),dH(650,1000))
# pulsa berulang 100 J, C=20, mulai 50 K
Tq=[50+5*i for i in range(60)]; c4('pulsa 1,2,10,50',*[20*log((50+5*i)/(50+5*(i-1))) for i in (1,2,10,50)]); c4('10 pulsa pertama',20*log(100/50),'10 berikut',20*log(150/100),20*log(200/150))
# puncak dua tingkat e/k=10 K
Cs=lambda T,e=10.:R*(e/T)**2*exp(e/T)/(1+exp(e/T))**2
TT=[1,2,3,4,5,6,8,10,15,20,30,40]; c4('Cs',*[Cs(t) for t in TT]); c4('Cs/T',*[Cs(t)/t for t in TT]); f=[Cs(t)/t for t in TT]; tr=sum((TT[i+1]-TT[i])*(f[i]+f[i+1])/2 for i in range(len(TT)-1)); Sx=lambda T,e=10.:R*(log(1+exp(-e/T))+(e/T)/(1+exp(e/T))); c4('trapesium 1-40',tr,'eksak 40',Sx(40),'S(1)',Sx(1),'ekor >40: C40*40^2*/2/40^2',Cs(40)/2,'jumlah',tr+Cs(40)/2,'Rln2',R*log(2))
# es kering di meja
q1=25200.;q2=35.*(Ts-194.7); c4('es kering: sub',q1/194.7,'hangat',35*log(Ts/194.7),'meja',-(q1+q2)/Ts,'q',q1+q2,'total',q1/194.7+35*log(Ts/194.7)-(q1+q2)/Ts,'massa 44 g')
# Trouton volume sama 28.7 L
for n,sv,v in (('argon',73.7,6.9),('metana',73.4,8.8),('benzena',87.1,27.9),('N2',72.1,6.1)): c4(n,sv+R*log(28/v))
# lebur
for n,H,T in (('Na',2600,370.9),('Cu',13260,1357.8),('Al',10710,933.5),('Pb',4770,600.6),('Ar',1188,83.81),('CH4',940,90.7),('air',6010,273.15),('benzena',9870,278.6),('heksana',13080,177.8),('dekana',28720,243.5),('NaCl',28160,1073.8)): c4('lebur '+n,H/T)
# T3 uji
for T,C in ((4,.0275),(8,.220),(12,.742),(20,3.2),(30,8.6)): c4(f'C/T3 {T}',C/T**3*1000)
# logam: C/T terhadap T^2
g_,a_=.695,.048
for T in (1,2,3,4): c4(f'logam {T}',g_*T+a_*T**3,g_+a_*T*T); 
c4('Cu dari T=2 dan 4', 'a',((5.852/4)-(1.774/2))/12, )
# Debye S
def SD(T,th,n=4000):
    from math import expm1
    x=th/T; u=np.linspace(1e-9,x,n); D=3/x**3*np.trapezoid(u**3/np.expm1(u),u); return 3*R*(4/3*D-log(1-exp(-x)))
def CD(T,th,n=4000):
    x=th/T; u=np.linspace(1e-9,x,n); return 9*R/x**3*np.trapezoid(u**4*np.exp(u)/np.expm1(u)**2,u)
for n,th_,s in (('Pb',105,64.8),('Cu',343,33.15),('Al',428,28.3),('intan',2230,2.38)): c4('Debye '+n,SD(Ts,th_),CD(Ts,th_),s, 'suhu tinggi',3*R*(4/3+log(Ts/th_)))
# isotop Cl2
x=.7576; c4('klorin isotop per atom',-R*(x*log(x)+(1-x)*log(1-x)),2*-R*(x*log(x)+(1-x)*log(1-x)))
# Kauzmann
c4('TK',300*exp(-60/80),'sisa di 200',60-80*log(300/200),'sisa di 180',60-80*log(300/180))
# gadolinium
c4('R ln 8',R*log(8),'B/T',.05)
# gas mulia
M={'He':4.0026,'Ne':20.180,'Ar':39.948,'Kr':83.798,'Xe':131.293}; Sm={'He':126.153,'Ne':146.328,'Ar':154.846,'Kr':164.085,'Xe':169.685}
for n in M: c4(n,Sm['He']+1.5*R*log(M[n]/M['He']),Sm[n])
c4('Rn',Sm['He']+1.5*R*log(222/M['He'])); c4('N2 vs monoatomik M=28',Sm['He']+1.5*R*log(28.014/M['He']),191.609-Sm['He']-1.5*R*log(28.014/M['He'])); c4('CO2',Sm['He']+1.5*R*log(44.01/M['He']))
# alkana
A=[186.26,229.6,269.9,310.2]; c4('selisih alkana',*[A[i+1]-A[i] for i in range(3)],'pentana',310.2+(310.2-186.26)/3, 'heksana',310.2+2*(310.2-186.26)/3)
# PbSO4
c4('PbSO4 S,H,total',148.50-18.5-18.5,-919.97-.92+909.34,111.5+11550/Ts)
c4('ion',*[]); c4('CO dari grafit',197.66-5.74-205.152/2,'CO+1/2O2',213.785-197.66-205.152/2,'jumlah',213.785-5.74-205.152)
# amonia 100 bar
s=N3+2*R*log(100); c4('amonia 100 bar: dS',s,'T balik',91880/-s,'perkiraan 700 K data JANAF? dH700')
for p in (1,10,100,300): c4(f' p={p}',N3+2*R*log(p),-91880/(N3+2*R*log(p)))
# termos penetralan 1 kg air: 1 mol
Hn=-55815.; Snt=69.95+10.90; dT=-Hn/4184; c4('netral',Snt,dT,4184*log((Ts+dT)/Ts),Snt+4184*log((Ts+dT)/Ts),'bak',-Hn/Ts,Snt-Hn/Ts)
# ozon
c4('ozon',238.9-1.5*205.152,-142700/Ts,238.9-1.5*205.152-142700/Ts)
h('pendalaman: soal tambahan dan cek')
T_=[1,2,3,4,6,10,20,40]; f=[Cs(t)/t for t in T_]; tr=sum((T_[i+1]-T_[i])*(f[i]+f[i+1])/2 for i in range(len(T_)-1)); c4('puncak 8 titik',*[Cs(t) for t in T_]); c4(' C/T',*f); c4(' luas',*[(T_[i+1]-T_[i])*(f[i]+f[i+1])/2 for i in range(7)],'jumlah',tr,'+ekor',tr+Cs(40)/2,'awal',Sx(1))
L=np.diff(np.log(T_)); CC=np.array([Cs(t) for t in T_]); c4(' lnT',float((L*(CC[1:]+CC[:-1])/2).sum()))
c4('T3 30 K',.742/3,(.742/12+3.2/20)/2*8,(3.2/20+8.6/30)/2*10,.742/3+(.742/12+3.2/20)/2*8+(3.2/20+8.6/30)/2*10,8.6/3)
c4('logam S(4)',.695*4,.048*64/3,.695*4+.048*64/3,5.852/3)
c4('s langkah 3x',3*R/2,R*log(8),R*log(8)-1.5*R,'1 langkah',R*7/8,R*log(8)-R*7/8, 'q 300K',300*1.5*R,300*R*7/8); c4('n utk 0,01',R*log(2)**2/2/.01)
c4('pistondua',1.5*R*(log(.75)+2*log(1.2)),R*log(2/3),2*R*log(4/3),1.5*R*(log(.75)+2*log(1.2))+R*log(2/3)+2*R*log(4/3),'p awal',.083145*400/10,2*.083145*250/10,'akhir',3*.083145*300/20)
c4('150 bar',R*log(150),'kerja hilang 10 bar',R*Ts*log(10)/1000); c4('theta 500 hPa -20',th(253.15,500),th(253.15,500)-273.15,'beda S',3.5*R*log(th(253.15,500)/th(285.15,850)))
c4('W 3+3',comb(6,3),log(20),log(20)/(6*log(2)),'boron',-R*(.199*log(.199)+.801*log(.801)))
c4('air 20-30',4184*log(303.15/293.15),41840/298.15); c4('tungku2',500*log(2),500*(log(2)-.5),300*2**.5,500*(log(2)-2*(1-1/2**.5)),'kalor',150000,150000/600)
c4('puncak 9,1',exp(9.13/R)); c4('perak',9.5*1234.9,'data 11280',11280/1234.9,'dekana-heksana per CH2',(117.95-73.57)/4,R*log(3))
from CoolProp.CoolProp import PropsSI as P
for f in ('Krypton','Nitrogen','Argon','Methane','Benzene'):
    T=P('T','P',101325,'Q',0,f); H=P('HMOLAR','P',101325,'Q',1,f)-P('HMOLAR','P',101325,'Q',0,f); v=1e3/P('DMOLAR','P',101325,'Q',1,f); c4(f,T,H,H/T,v,H/T+R*log(28/v))
c4('Pb dingin',4770/600.6,4770/590,4770/590-4770/600.6); c4('T3 soal',*[1000*C/T**3 for T,C in ((2,.0150),(4,.120),(8,.930),(16,5.60))],.93/3)
a_=(6.70/2-1.87)/3; g_=1.87-a_; c4('Na',a_,g_,2*g_,a_*8/3,2*g_+a_*8/3)
c4('Br',-R*(.5069*log(.5069)+.4931*log(.4931))); c4('TK2',250*exp(-45/70)); c4('Fe3+',R*log(6),1.2*.03/3); c4('Hg g',126.153+1.5*R*log(200.59/4.0026)); c4('heptana',388.8+40.3)
c4('CaCO3 endap',92.9+56.2+50.0,-1206.9+543.0+675.23,199.1-11330/Ts); c4('gas air',197.66+130.68-5.74-188.84,-110.53+241.83,133.76-131300/Ts,131300/133.76); c4('NH3 50',N3+2*R*log(50),-91880/(N3+2*R*log(50)))
dT=5581.5/836.8; c4('termos kecil',dT,836.8*log((Ts+dT)/Ts),8.085+836.8*log((Ts+dT)/Ts),'mendingin',5581.5/Ts-836.8*log((Ts+dT)/Ts))
