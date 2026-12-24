"""Pemeriksaan mandiri Bab 14. SI kecuali dinyatakan di catatan."""
from math import log10,log,exp,ceil,pi
def out(i,*args): print(i,*[f'{x:.9g}' for x in args])
def mass(a,i,b,j,k):
 return b/a,j/i,(j/i)/(b/a),100*((b+k*j)-a)/a
def st(d,rho,L,gain):
 a=d/2; m=4*pi*a**3*(rho-997)/3
 v=m*9.81/(6*pi*.00089*a)
 return v,L/v,L/v/gain,1.380649e-23*298.15/(m*9.81)
def limits(c):
 def f(p):return 3e-34*10**(3*(14-p))+.3*10**(p-14)
 def root(l,h,y):
  for _ in range(80):
   mid=(l+h)/2
   if (f(mid)>y)==(f(l)>y):l=mid
   else:h=mid
  return mid
 return root(0,6,c/1000),root(6,14,c/1000),root(6,14,c),100*f(10)/c
def extraction(A,B,n):
 a,b=[1-(1+x)**(-n) for x in (A,B)]
 return 100*a,100*b,100*a/(a+b)
def stage(x,y):return log(y)/log(x),ceil(log(y)/log(x))
def hom(f,D):return D*f/(D*f+1-f)
def wash(v,w,n):return (v/(v+w/n))**n
k=1.118e-5
out(1,1.5*20);out(2,1.5*.5);out(5,14.6/5,14.6-12)
out(6,*mass(10,250,9.85,.4,.01));out(7,(13.52-4.1)*10,4.1*10/(13.52-4.1))
out(8,.005/(.02*100));out(11,*mass(1,50,.96*.95*.99,50*.05*.1*.2,1))
out(16,k*15*4000**2,(5000/(k*12))**.5)
out(17,*st(2e-6,5560,.04,2000));out(18,10**2)
out(21,wash(.5,20,1),wash(.5,20,4),wash(.5,20,1)/wash(.5,20,4))
v,t,_,H=st(2e-7,5560,.05,1);out(22,v,t/86400,t/600,H,st(2e-8,5560,.05,1)[3])
def ph(K,n,c):return 14+log10((K/c)**(1/n))
out(23,ph(2e-39,3,1e-6),ph(6e-16,2,.01));out(24,2e-39/1e-27)
out(25,7.1e-12/1e-10,7.1e-12/1e-6,ph(7.1e-12,2,.01))
out(28,.04**2*100,.04**3*100);out(29,*limits(.005))
s=lambda p:1.24e-22*10**(2*p)
out(31,log10(2.5e-22/.02/s(0))/2);out(32,s(.3),8e-28/s(.3),.01*s(.3)/3.2e-19)
out(35,.01*s(.5)/2.5e-22)
out(37,21.3374-20.8771,(21.3374-20.8771)*100/.75)
out(38,100*(1-2.4312/2.5));out(39,100*.0418/3.125);out(41,100*(31.224-31.2011)/(36.2318-31.2011))
out(42,*[v*log(100)/.27 for v in (25,5)],*[v*log(100)/.27/40 for v in (25,5)])
out(44,.92*500/5,.2/92);out(45,10/.02/.95,ceil(10/.02/.95));out(46,.05*500/5)
out(48,3*1.2/92,2/92)
q=1/(1+5*.5);out(49,q,q**5,q**6,ceil(log(.001)/log(q)))
out(50,*extraction(20,.5,1),*extraction(20,.5,3));out(51,100*(1-1/5),100*(1-1/16))
out(54,*stage(1.05,1e4),*stage(1.2,1e4));out(55,1-.01**(1/3),99/102)
out('C1',.002*500,.001/(.002*500))
for a,b in ((.99,.001),(.98,.0001),(.995,.05)):out('C2',*mass(1,500,a,500*b,.002))
out('C2b-3',(7.12-2.35)/5,3.8/.954)
out('C5',k*10*3000**2,*st(1e-6,4500,.05,k*10*3000**2))
for d in (10,100,450):out('C6',d,*st(d*1e-9,3800,.03,1e4))
for n in (1,3,6):out('C7',wash(1,30,n),.1*wash(1,30,n))
for a,b in zip('Fe3 Al Cr Cu Zn Fe2 Mn Mg'.split(),[2e-39,3e-34,6.3e-31,4.8e-20,3e-16,7.9e-16,1.6e-13,7.1e-12]):
 out('OH'+a,*[ph(b,3 if a in ('Fe3','Al','Cr') else 2,c) for c in (.01,1e-6)])
out('C8',9.24+log10(.1),9.24+log10(10))
x=(3e-33)**.25;out('C9',14+log10(x),3e-34/x**3+.3*x,*limits(.01),2e-39*10**34.4*.1/.01*100)
for a,b in zip('Cu Pb Cd Zn Co Ni Fe Mn'.split(),[6.3e-36,8e-28,8e-27,2.5e-22,4e-21,3.2e-19,6.3e-18,2.5e-10]):
 out('S'+a,*[log10(b/c/s(0))/2 for c in (.01,1e-6)])
for p in (.5,1):out('C10',p,s(p),6.3e-36/s(p),8e-27/s(p),.01*s(p)/2.5e-22)
for h in (.23,.15,.024,.00098,.009,.001):out('C11',h,exp(-88*h),100*(1-exp(-88*h)))
out('C11b',5*log(100)/.024/40)
out('C12',100*(20.4562-19.9986));out('C13',100*(25.4583-25.4312)/(30.4318-25.4312))
out('C14-15',.95*1000/10,5/95,10*95,9/95,4/95)
for n in (1,2,3,5):out('C16',n,*extraction(10,.1,n))
for a in (1.1,1.5,2):out('C17',a,*stage(a,1e3),*stage(a,1e6))
for f in (.5,.9,1-.001**.2,1-.001**.05):out('C18',f,hom(f,5),1-(1-f)**5)
out('K4-9',k*8*12000**2,100**2,5*2/.09,1-1/3,1-1/27)
out('O3',1/11,1/3**5,exp(-10))
