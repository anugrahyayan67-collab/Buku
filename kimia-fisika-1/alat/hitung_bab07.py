"""Hitungan Bab 7. python3 -B alat/hitung_bab07.py"""
from math import log, exp, sqrt, comb, factorial, lgamma
R=8.314; k=1.380649e-23; NA=6.02214e23; T0=273.15
def c(nama,*v): print(f'{nama:46s}',*[f'{x:.5g}' if isinstance(x,float) else x for x in v])
def h(n): print(f'\n== {n} '+'='*50)
C=500.
h('7.1'); c('dua balok: C tembaga 1,30 kg',1300*.385,'q sampai setara',C*50)
for G in (2.0,.010): c(f'G={G} tau s',C/(2*G),'jam',C/(2*G)/3600,'beda 100->1 K (s)',C/(2*G)*log(100),'jam',C/(2*G)*log(100)/3600)
h('7.2'); c('kolam 1000 t, 100 J',100/(1e6*4184)); c('kolam 25 kJ',25000/(1e6*4184)); c('isoterm 300 K 2x',R*300*log(2)); c('PLTU qh,qc',1000/.4,1500.,'t air/s',1.5e9/4184/10/1000)
h('7.3'); c('kesetaraan: 400 J; COP4',400*4,400*5)
h('7.4')
for nama,cv in (('mono',1.5),('dia',2.5)):
    r=(5/3)**cv; c(nama,'VC,VD',20*r,10*r,'w2',cv*R*-200,'dH2',(cv+1)*R*-200)
c('q1,q3,w',R*500*log(2),-R*300*log(2),R*200*log(2),'S',R*log(2))
pA=.08314*500/10; c('p A,B,C,D',pA,pA/2,.08314*300/(20*(5/3)**1.5),.08314*300/(10*(5/3)**1.5))
c('celah 480/320: q1=2882',1-320/480,2882*(1-320/480),2882*320/480)
h('7.5')
c('klaim 50% vs 40%: w 1000: qh A,B',1000/.5,1000/.4)
for n,th,tc,eta in (('West Thurrock',565,25,.36),('CANDU',300,25,.30),('Larderello',250,80,.16)): e=1-(tc+T0)/(th+T0); c(n,e,'rasio',eta/e)
c('laut 28/5',1-278.15/301.15); c('uap 700',1-298.15/973.15)
a=4184*(70-293.15*log(363.15/293.15)); c('air 90->20',4184*70/1000,a/1000,a/(4184*70)); c('Otto 8,10',1-8**-.4,1-10**-.4)
c('Th+10,Tc-10 (600/300)',1-300/610,1-290/600); 
c('AC 24/34 COP',297.15/10,'daya 3,5 kW',3.5/(297.15/10),'nyata COP 3,2',3.5/3.2); c('AC koil 10/48',283.15/38,3.5/(283.15/38))
c('pompa kalor 0/40',313.15/40,'10 kWh nyata 3,5',10/3.5); c('kulkas -5/25',268.15/30,'dapur',298.15/30)
q=1000/18.015*6.01; c('es 1 kg q kJ',q,'COP -10/25',263.15/35,q/(263.15/35),'COP 0/25',273.15/25,q/(273.15/25))
h('7.6'); c('A->B->C, A->D->C q',R*500*log(2),R*300*log(2)); c('es 100 g',100/18.015*6010,100/18.015*6010/T0,'mol',100/18.015)
s1,s2=C*log(350/300),C*log(350/400); c('balok dingin, panas, total',s1,s2,s1+s2); c('langkah kasar 5x10K',sum(5000/(305+10*i) for i in range(5))); c('T-S 500/300: luas',500*R*log(2),300*R*log(2))
h('7.7'); c('100 J 400->300',-100/400,100/300,-.25+100/300); 
for T1 in (400,380,360,350,340,320,300): c(f'T1={T1}',C*log(T1*(700-T1)/120000))
c('kompres NH4NO3',-25700/298.15,108.7-25700/298.15,'suhu nol',25700/108.7)
for n,qh,w,Th,Tc in (('A',1000,300,500,300),('B',1000,400,500,300),('C',1000,450,500,300)): c('mesin '+n,qh/Th-(qh-w)/Tc)
h('7.8'); c('batang 100 W',100/300-100/400); c('rem 1000 kg 20 m/s',.5*1000*400,.5*1000*400/300)
Tf=sqrt(120000.); c('dua balok rev Tf',Tf,'kerja',C*(700-2*Tf),'naik ke 350',1000*log(350/Tf)); 
S1=2882*(1/480-1/500); S2=2882*320/480*(1/300-1/320); c('celah: Sprod',S1,S2,S1+S2,'x300',300*(S1+S2),'hilang',1153-2882/3)
c('pemanas 1000 J listrik 295 K',1000/295); c('pompa kalor dgn T 273/295 kerja min',1000*(1-273/295))
c('campur air 100g 80+20',418.4*log(323.15/353.15),418.4*log(323.15/293.15),418.4*log(323.15**2/353.15/293.15))
h('7.9'); W=lambda q,n=3: comb(q+n-1,n-1)
c('W(q)',*[W(q) for q in range(7)]); P=[W(q)*W(6-q) for q in range(7)]; c('W hasil',*P,'jumlah',sum(P)); c('peluang 3|3',P[3]/sum(P),'A 4+',sum(P[4:])/sum(P),'A 5+',sum(P[5:])/sum(P))
c('rasio W tambah 1',*[W(q+1)/W(q) for q in range(6)])
c('2^-100',2.**-100,'th',2.**100/1e10/3.156e7); c('ln2^NA/ln10',NA*log(2)/log(10)); 
c('film: dS/k',(s1+s2)/k,'pangkat 10',(s1+s2)/k/log(10)); c('Rln2',k*NA*log(2))
c('kartu',k*lgamma(53),'pangkat',lgamma(53)); c('kartu panas 100 J/K',100*log(299.15/298.15)); c('1716',comb(13,6),'0001123',factorial(7)//(6*2),420/1716,'7/1716',7/1716)
for N in (10,100,1000): c(f'N={N} fraksi .4-.6',sum(comb(N,i) for i in range(round(.4*N),round(.6*N)+1))/2**N)
c('selisih relatif 1 mol',1/sqrt(NA)); c('fluktuasi 1e-20 J/K',exp(-1e-21/k))

# Contoh 7.8 (dua hentakan), 7.27 (pembeku COP 3), 7.35 (suhu dari butir)
from math import log as _l
_R=8.314
print('7.8',_R*300*_l(2),_R*300/2,_R*300)
_q=1000/18.015*6010
print('7.27',_q,-_q/273.15,_q*4/3,_q*4/3/298.15,_q*4/3/298.15-_q/273.15,_q/298.15)
print('7.35',_l(28/21),_l(3),_l(3)/_l(28/21))
