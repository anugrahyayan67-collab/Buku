"""Kunci soal Bab 7. python3 -B alat/hitung_soal07.py"""
from math import log,sqrt,comb,factorial,exp
R=8.314;k=1.380649e-23;K=273.15
def c(n,*v): print(f'{n:34s}',*[f'{x:.5g}' if isinstance(x,float) else x for x in v])
c('air 200g 90 & 300g 20',(200*90+300*20)/500,200*4.184*(90-48)/1000)
c('tau C=250,G=.5',250/1.0,250*log(100/5)); c('mesin 900/630',270,.3); c('mobil 25% 40kW',160,120); c('30% 300',1000,700)
c('PLTU 500MW 38%',500/.38,500/.38-500); c('kolam 5e5 kg +2K dari 1500... jam',5e5*4184*2/(20e6)/60)
c('otto 9',1-9**-.4); c('siklus 2 langkah: 1,00 mol 400/300 volume 2x',R*400*log(2),R*300*log(2),R*100*log(2))
v=2**2.5; c('diatomik 600/300 n2 5-15',15*v,5*v,2*R*600*log(3),2*R*300*log(3),2*2.5*R*-300)
c('mono 1mol 450/300 VA8 VB16',16*1.5**1.5,8*1.5**1.5,R*450*log(2),R*300*log(2),R*150*log(2),1-300/450)
c('w isoterm rasio 3, 500/300',R*200*log(3)); c('celah 580/320 dr 600/300: eta',1-320/580,.5)
c('eta 400/300,1000/300',.25,.7); c('uap 300/30',1-303.15/573.15); c('Th utk 50% Tc300',600)
c('60->20 air',4184*(40-293.15*log(333.15/293.15))/1000,4.184*40); c('dua tingkat 900/600/300',1/3,.5,1-(2/3)*.5)
c('klaim 1000 J 48% di 550/300',1-300/550); c('OTEC 26/4',1-277.15/299.15); c('COP kulkas 0/30',K/30); c('pompa -5/20',293.15/25)
c('AC 3.5 kW 22->34',3.5*12/295.15); c('beku -18/25',255.15/43,100*43/255.15); c('pompa 10kW 40/5',10*35/313.15,'COP 0/35',308.15/35)
c('Carnot jalankan kulkas 500/300 & 250/300: qc per qh',.4*250/50); c('surya 800K',1-300/800)
c('S lebur 1 mol Na',2600/371.0); c('100 g air 20->80',418.4*log(353.15/293.15)); c('iso 2 mol 10->50',2*R*log(5)); c('uap 1 mol 100C',40660/373.15)
c('kompres 1->10',-R*log(10)); c('Cu 1 kg 385 400->300',385*log(300/400)); c('T-S 10 J/K 600 300',6000,3000)
c('siklus tiga: S',R*log(2)*1,1.5*R*log(2)); c('500 J 400->300',500/300-500/400); c('1000',1000/300-1000/400); c('reaksi -100kJ',1e5/298.15)
c('air 80+20 100 g',418.4*log(323.15**2/353.15/293.15)); c('1 kg 100+0',4184*log(323.15**2/373.15/273.15))
c('mesin 800 K/300 K q1000 w500, 700',500/300-1000/800,300/300-1000/800); c('balok Cu 100 J/K 500K ke danau 300',100*log(300/500),100*200/300,100*log(300/500)+100*200/300)
c('dua kali lewat 400 K',100*log(400/500)+100*100/400,100*log(300/400)+100*100/300, 100*log(.6)+25+100/3)
c('beku -10',5634/263.15,-20.60+5634/263.15,'+10',5634/283.15); c('lebur 1 mol di 298',22.0-6010/298.15)
for C1,C2,T1,T2 in ((200,600,400,300),(100,100,500,250)):
    Tf=(C1*T1+C2*T2)/(C1+C2);Tr=exp((C1*log(T1)+C2*log(T2))/(C1+C2));c(f'balok {C1},{C2},{T1},{T2}',Tf,C1*log(Tf/T1)+C2*log(Tf/T2),Tr,C1*T1+C2*T2-(C1+C2)*Tr)
c('dinding 2 kW 295/275',2000/275-2000/295); c('hambatan 60 W 300',.2); c('rem 1500 kg 25',.5*1500*625,.5*1500*625/300); c('mesin 1000J 600/300 w=350: Sprod',650/300-1000/600,300*(650/300-1000/600))
c('jatuh 1 kg 10 m',98.1/300); c('kebocoran 500J 600->300 T0',500/300-500/600,300*(500/300-500/600)); c('kulkas Sprod: qc 300,w 100, 270/300',400/300-300/270); 
c('termos aduk 5 kJ/298',5000/298.0); c('C(6,3)',comb(6,3),20/64); c('2^-10',2.**-10); c('8 partikel',comb(8,4),comb(8,4)/256,comb(8,2)); c('W kali 1e6 -> dS',k*log(1e6)); c('tiga kali vol',R*log(3))
c('100!',sum(log(i) for i in range(1,101)),100*log(100)-100); c('10 kartu',k*log(factorial(10))); c('S=1 J/K -> log10W',1/k/log(10)); c('100 J 400->300 log10',(100/300-100/400)/k/log(10)); 
W=lambda q,n:comb(q+n-1,n-1)
c('4 butir 2+2 atom',*[W(q,2)*W(4-q,2) for q in range(5)],sum(W(q,2)*W(4-q,2) for q in range(5))); c('2 atom 4 butir W',W(4,2)); c('mix 1:3 mol4',-4*R*(.25*log(.25)+.75*log(.75)))
c('peluang dS=-1e-22',exp(-1e-22/k)); c('6 butir ke 1 atom',7)
