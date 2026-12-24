"""Hitungan Bab 12. python3 -B alat/hitung_bab12.py  Setiap bagian memakai nama contoh di naskah."""
from math import log,exp,sqrt
import numpy as np
import CoolProp.CoolProp as CP
R=8.314;T0=298.15;RT=R*T0;Mw=.018015;nw=1/Mw;pw=3.169;Vw=18.07e-6
def brentq(f,a,b):
    fa=f(a)
    for _ in range(80):
        m=(a+b)/2
        if (f(m)>0)==(fa>0): a=m
        else: b=m
    return (a+b)/2
def P(n,*a): print(f'{n:10s}',*[f'{x:.5g}' if isinstance(x,(int,float,np.floating)) else x for x in a])
if __name__=='__main__':
    print('RT',RT,'nw',nw)
    print('--- 12.1')
    # tukar: z=10 tetangga, energi pasangan AA -3,00 BB -3,40 AB -3,20 / -3,15 kJ/mol
    for ab in (-3.20,-3.15,-3.10): P('tukar',ab,ab-(-3-3.4)/2,10*(ab+3.2),10*(ab+3.2)*.25, 10*(ab+3.2)*1000/RT)
    P('aduk',2*RT*log(.5)/1e3,2*R*log(2))
    g=lambda a,b:RT*(a*log(a/(a+b))+b*log(b/(a+b)))
    P('turunan',g(1,3)/1e3,g(1.01,3)/1e3,(g(1.01,3)-g(1,3))/.01/1e3,RT*log(.25)/1e3,RT*log(.75)/1e3,(RT*log(.25)+3*RT*log(.75))/1e3)
    P('tahap',g(1,1)/1e3,(g(1,3)-g(1,1))/1e3,g(1,3)/1e3)
    P('pisah murni',-g(1,1)/1e3,'99%:',(-g(1,1)+2*g(.99,.01))/1e3, 'jejak 1e-3 per mol campuran',-g(.999,.001),'per mol pengotor',-g(.999,.001)/.001/1e3)
    P('setetes', *[ (RT*log(x/(1-x))/1e3) for x in (1e-2,1e-4,1e-6)])
    for b in (1,2,3):
        f=lambda x:x*log(x)+(1-x)*log(1-x)+b*x*(1-x); P('beta',b,f(.5),f(.5)*RT/1e3,f(.1))
    xb=brentq(lambda x:log(x/(1-x))+3*(1-2*x),1e-4,.4);P('beta3 min',xb, xb*log(xb)+(1-xb)*log(1-xb)+3*xb*(1-xb))
    P('kritis w',2*RT/1e3)
    print('--- 12.2')
    a,t=12.7,3.80
    x=.4;p=x*a+(1-x)*t;y=x*a/p;P('dua',x*a,(1-x)*t,p,y); x2=y;p2=x2*a+(1-x2)*t;y2=x2*a/p2;y3=y2*a/(y2*a+(1-y2)*t);P('suling',p2,y2,y3)
    P('mu',RT*log(5.08/12.7),RT*log(.4)); P('jendela uji',RT*log(3.09/3.169))
    A,B=136.2,54.3;x=(101.325-B)/(A-B);P('didih90',x,x*A/101.325); 
    r=sqrt(t/a);x=r/(1+r);P('separuh',x,1-x,x*a+(1-x)*t,'awal',.5*(a+t),'embun',1/(.5/a+.5/t))
    P('raoult1887',1/101,.0105)
    P('alpha',a/t,A/B)
    # suhu didih benzena-toluena pada 1 atm vs x (CoolProp murni, Raoult)
    ps=lambda f,T:CP.PropsSI('P','T',T,'Q',0,f)
    for x in (.98,.5): P('Tdidih',x,brentq(lambda T:x*ps('Benzene',T)+(1-x)*ps('Toluene',T)-101325,350,390)-273.15)
    Tb=353.216;P('toluena tak menguap',brentq(lambda T:.98*ps('Benzene',T)-101325,350,390)-Tb,brentq(lambda T:.98*ps('Benzene',T)+.02*ps('Toluene',T)-101325,350,390)-Tb)
    # uap air di udara
    print('--- 12.3')
    D=np.array([[0,0,293],[.2003,.1434,262],[.4188,.4368,248],[.5061,.5625,255],[.6034,.6868,267],[.8147,.8961,307],[1,1,344.5]]);tk=.133322
    for x,y,p in D: 
        pa,pc=y*p*tk,(1-y)*p*tk; P('aseton',x,pa,pc,p*tk, pa/x if x else 0, pc/(1-x) if x<1 else 0)
    P('Raoult .2003',.2003*344.5*tk,.7997*293*tk)
    q=np.polyfit(D[1:4,0],[D[i,0+1]*D[i,2]*tk/D[i,0] for i in (1,2,3)],1);P('K aseton ekstrap',q[1])
    q=np.polyfit(1-D[3:6,0],[(1-D[i,1])*D[i,2]*tk/(1-D[i,0]) for i in (3,4,5)],1);P('K kloroform ekstrap',q[1])
    KO,KN,KC,KAr=4.34e4,8.68e4,1.67e3,4.0e4*1.01325
    f=lambda p,K:p/K*nw
    P('ikan',.21/KO,f(.21,KO),f(.21,KO)*32e3, f(.2095*(1-.0317)*1.01325,KO)*32e3)
    n=[f(.7808,KN),f(.2095,KO),f(.0093,KAr)];P('udara',*n,*[v/sum(n) for v in n],n[0]/n[1])
    P('soda',4/KC,f(4,KC),f(4,KC)*44.01,f(4.2e-4,KC)*44.01e3,'gas L 25C 1 bar',f(4,KC)*RT/1e5*1e3)
    # kepala: botol 0,500 L cairan, ruang 0,030 L; nCO2 tetap; dituang separuh -> ruang 0,280 L cairan 0,250
    H=nw/KC;Vg=.030;Vl=.5;ntot=4*(H*Vl+Vg*1e-3*1e5/RT);P('kepala',H,4*H*Vl,4*Vg*100/RT, )
    c=4*H;p2=(c*.25)/(H*.25+.28*100/RT);P('dituang',p2,p2*H*44.01, 'bagian tersisa',p2/4)
    for th in (0,10,20,25,35,60): P('oksigenT',th,KO*exp(1500*(1/298.15-1/(273.15+th))),.21/(KO*exp(1500*(1/298.15-1/(273.15+th))))*nw*32e3)
    P('dHsol',-1500*R/1e3)
    P('satuan',KO/nw,nw/KO, KO/nw*1/1.01325)
    P('hipotetik O2',RT*log(KO/1)/1e3,'aseton',RT*log(q[1]/39.06)/1e3)
    P('selam',.78,3.2,f(3.2-.78,KN),f(3.2-.78,KN)*R*310.15/1e5*1e6)
    P('helium', [8*.5**k for k in range(6)])
    # Gibbs-Duhem: xB .01->.02 Henry
    P('gd',RT*log(2),RT*log(.98/.99),-(.015/.985)*RT*log(2))
    print('--- 12.4')
    b=.5;x=b/(b+nw);P('acuan',nw,x,x*pw*1e3,(1-x)*pw,RT*log(1-x),-RT*x)
    for i in (1,2,3): x=.1*i/(.1*i+nw);P('partikel',i,x,x*pw*1e3)
    bs=1.1606;x=bs/(bs+nw);P('laut',x,RT*log(1-x),'terukur',RT*log(.98130),'beff',nw*(1/.98130-1),(1-.98130)*pw*1e3)
    P('kartu',.9*pw,.9*12.7,.9*12.7+.1*3.8)
    # cawan: A: 0,10 mol urea dlm 100 g ; B: 0,10 mol NaCl dlm 100 g ; total 200 g dibagi 1:2
    P('cawan',200/3,400/3,.1/.0667)
    P('RH90',nw/9,nw/9*62.07, nw*.05/.95)
    P('madu',(18/18.015)/(18/18.015+82/180.16))
    print('--- 12.5')
    Lv,Lf=40660,6010;Tb,Tf=373.15,273.15
    Kb=R*Tb**2*Mw/Lv;Kf=R*Tf**2*Mw/Lf;P('K',Kb,Kf,Lv/Tb,Lf/Tf,Kf/Kb)
    P('acuan',.513*.5,1.86*.5, 'lewat entropi',R*Tb*.00893/(Lv/Tb),R*Tf*.00893/(Lf/Tf))
    for x in (.99,.95,.9,.8):
        Te=1/(1/Tb+R*log(x)/Lv);Tm=1/(1/Tf-R*log(x)/Lf);b=(1-x)/x*nw;P('tepat',x,b,Te-Tb,Kb*b,Tf-Tm,Kf*b,'x linear',R*Tb**2/Lv*(1-x),R*Tf**2/Lf*(1-x))
    P('pasta',17/58.44/2,2*17/58.44/2*.513,'2 K',2/.513/2*58.44)
    Tg=CP.PropsSI('T','P',90000,'Q',0,'Water')-273.15;P('gunung',Tg,100-Tg,(100-Tg+0)/.513,(99.97-Tg)/.513/2*58.44, CP.PropsSI('T','P',101325,'Q',0,'Water')-273.15)
    xw=CP.PropsSI('P','T',373.12,'Q',0,'Water')/CP.PropsSI('P','T',376.12,'Q',0,'Water');P('sirup',xw,(1-xw)/xw*nw,(1-xw)/xw*nw*342.3, (1-xw)/xw*nw*342.3/((1-xw)/xw*nw*342.3+1000), 3/.513*342.3)
    for n,Tb_,M,L in (('benzena',353.25,.07811,30720),('kloroform',334.3,.11938,29240),('CCl4',349.9,.15382,29820),('etanol',351.4,.04607,38560)): P('trouton',n,R*Tb_*M/87,R*Tb_**2*M/L)
    P('etanol Trouton pakai 85',R*351.4*.04607/85)
    print('--- 12.6')
    P('laut beku',1.1606*1.86,1.919,1.919/1.86,'x tepat',1/(1/Tf-R*log(.98130)/Lf)-Tf)
    P('garam -5',5/1.86,5/1.86/2*58.44,'-10',10/1.86/2*58.44)
    P('es laut',1.919/5,1-1.919/5,'-3',1.919/3,'S',35/(1.919/5), '-10',1.919/10)
    bg=300/62.07/.7;xg=nw/(nw+bg);P('glikol',bg,bg*1.86,xg,Tf-1/(1/Tf-R*log(xg)/Lf))
    for n,Tm,M,L in (('benzena',278.68,.07811,9870),('asetat',289.8,.06005,11720),('sikloheksana',279.7,.08416,2680),('kamper',451.95,.15224,6840),('air',273.15,.018015,6010)): P('Kf',n,R*Tm**2*M/L,'1/100',R*Tm**2*M/L*.01/M, L/Tm)
    xs=lambda T,L,Tm:exp(-L/R*(1/T-1/Tm))
    P('naftalena',xs(298.15,19010,353.4),xs(313.15,19010,353.4),'g/100g benz',xs(298.15,19010,353.4)/(1-xs(298.15,19010,353.4))*128.17/78.11*100,'antrasena',xs(298.15,29370,489.0),'fenantrena',xs(298.15,16460,372.4))
    Tn=353.4;P('murni 1%',Tn-1/(1/Tn-R*log(.99)/19010),'separuh cair',Tn-1/(1/Tn-R*log(.98)/19010),'10% cair',Tn-1/(1/Tn-R*log(1-.01/.109)/19010), .01/.109)
    P('larutan padat',R*Tf**2/Lf, 'xl .02 xs .005',R*Tf**2/Lf*(.02-.005),R*Tf**2/Lf*.02)
    print('--- 12.7')
    x=.5/(.5+nw);c=.5/(1/.997+.5*.2135);P('acuan osm',-RT*log(1-x)/Vw/1e5,c,c*1e3*RT/1e5,-RT*log(1-x)/Vw/9.81/997)
    P('laut',46.78/18.07e-6/1e5,1.1606*.997*1e3*RT/1e5*.98, 'c',35.165e-3)
    P('infus',9/58.44,2*9/58.44,2*9/58.44*1e3*R*310.15/1e5, 'gluk',50/180.16*1e3*R*310.15/1e5)
    P('separuh',25.9*log(2)/.5,25.9e5/3.6e6,25.9e5*2*log(2)/3.6e6,'4 bagian .4',25.9*-log(.6)/.4)
    P('MJ',25.9e5/1e6)
    P('pohon',30*1000*9.81/1e5, 30*1000*9.81/RT)
    P('pipa',25.9e5/(1025*9.81),25.9e5/(25*9.81)/1e3, 'y500',(25.9e5/9.81-25*500)/1000)
    P('sel urea',.3*1e3*R*310.15/1e5)
    P('tepat 2 mol/kg',-RT*log(nw/(nw+2))/Vw/1e5,RT*2/nw/Vw/1e5, 2*1e3*.997*RT/1e5/(1+2*.2135))
    print('--- 12.8')
    for M in (180.16,64500):
        b=10/M;P('sinyal',M,b,b/nw*pw*1e3,b*.513,b*1.86,b*.997*1e3*RT,b*.997*1e3*RT/9.81/997)
    x=.3/12.7;nb=100/78.11;n=x*nb/(1-x);P('uapM',x,n,10/n, 'batas',10/((.29/12.7)*nb/(1-.29/12.7)),10/((.31/12.7)*nb/(1-.31/12.7)))
    b=5/37.7;P('rast',b,b*.005,.1/(b*.005))
    b=.43/5.12;b0=1/60.05/.1;P('asetat',b,1/(b*.1),b0,b/b0,2*(1-b/b0))
    c=384/RT;P('hb',c,10/c*1e3,384/9.81/997*100,c*1e-3*1.86)
    cc=np.array([2,4,6,8.]);M,B=70e3,5e-4
    pi=np.array([75.,162,262,374]);z=pi/cc;q=np.polyfit(cc,z,1);P('virial',*z,q[1],q[0],RT*1e0/q[1],'tanpa',RT/z[-1], q[0]/RT)
    P('campur',2/(1/20+1/100),(20+100)/2,'pengotor',10/(9.9/50e3+.1/200)/1e3)
    P('CaCl2',.0500,.269/1.86,.269/1.86/.05,'NaCl .1', .348/1.86/.1)
    P('galat',.01/.93,.01/.3)
