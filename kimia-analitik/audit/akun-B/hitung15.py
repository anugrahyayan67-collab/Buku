"""Audit Bab 15. Python 3 tanpa paket tambahan. Suhu masukan °C, tekanan mmHg."""
from math import log, exp, ceil
R=8.314
K=273.15
def out(i,*v): print(i,*[f'{x:.9g}' for x in v])
def bp(t,p,h=None):
 h=h or 88*(t+K)
 return 1/(1/(t+K)-R/h*log(p/760))-K
def pv(t,b,h):return 760*exp(h/R*(1/(b+K)-1/(t+K)))
def dh(p,q,t,u):return R*log(q/p)*(t+K)*(u+K)/(u-t)
def vp(t,i):
 a,b,c=[(8.07131,1730.63,233.426),(8.20417,1642.89,230.300),(6.90565,1211.033,220.790),(6.95464,1344.8,219.482)][i]
 return 10**(a-b/(t+c))
def root(f,l,h):
 assert f(l)*f(h)<=0
 for _ in range(68):
  m=(l+h)/2
  if f(l)*f(m)<=0:h=m
  else:l=m
 return (l+h)/2
def bubble(x):
 t=root(lambda t:x*vp(t,2)+(1-x)*vp(t,3)-760,79,112)
 return t,vp(t,2),vp(t,3),x*vp(t,2)/760
def dew(y):
 t=root(lambda t:760*(y/vp(t,2)+(1-y)/vp(t,3))-1,79,112)
 return t,vp(t,2),vp(t,3),y*760/vp(t,2)
def lever(z,a,b):
 x=(760-b)/(a-b);y=x*a/760
 return x,y,(z-x)/(y-x)
def y(x,a):return a*x/(1-x+a*x)
def alpha(x,y):return y*(1-x)/(x*(1-y))
def batch(z,a,d):
 # Sisa relatif B = u. Dari dnA/dnB = a nA/nB, sisa relatif A = u**a.
 u=root(lambda u:z*u**a+(1-z)*u-(1-d),0,1)
 rem=z*u**a;x=rem/(1-d);avg=(z-rem)/d
 assert abs((1-d)*x+d*avg-z)<1e-10
 return x,avg,100*(1-u**a)
def plates(t,a,r):
 v=t;xx=[]
 while len(xx)<100:
  x=v/(a*(1-v)+v);xx.append(x)
  if x<.5:return xx
  v=x if r is None else (r*x+t)/(r+1)
 raise ValueError('batas')
def fen(t,b,a):return log(alpha(b,t))/log(a)
def refl(t,f,a):return (t-y(f,a))/(y(f,a)-f)
def gill(n,r,k):
 x=(k*r-r)/(k*r+1);w=.75*(1-x**.5668)
 return (n+w)/(1-w)
def nit(n,m,f):
 p=n*14.007/m*100
 return n,n*14.007,p,p*f
def milk(t,b):return t*6.38,(t-b)*6.38,100*b/t
def steam(b,m):
 t=root(lambda t:vp(t,0)+pv(t,b,88*(b+K))-760,60,100)
 w=vp(t,0)
 return t,w,760-w,(760-w)*m/(w*18.015)
if __name__=='__main__':
 out(1,bp(78.3,400,38600));out(2,dh(23.69,149,25,60)/1000)
 p=pv(121,100,40700);out(3,p,p/760);out(4,88*353.25/1000,100*(88*353.25/30700-1))
 h=dh(291,747,80,110);out(6,h/1000,h/383.75,vp(80,3),vp(110,3))
 p=.3*95.2+.7*28.4;out(9,p,.3*95.2/p);out(10,(50-28.4)/(95.2-28.4))
 out(11,*bubble(.7));out(14,*dew(.7));out(15,*lever(.6,1021,407))
 out(16,alpha(.6,.791));out(17,1187/526);out(18,*[y(x,2) for x in (.2,.5,.8)])
 for a in (1.5,1.1):
  n=log(100)/log(a);out('N19',a,n,ceil(n))
 out(19,*[log(100)/log(a) for a in (1.5,1.1)])
 out(22,*batch(.4,3,.4));out(23,*batch(.4,3,.9));x=batch(.4,3,.2)[1];out(26,x,2*batch(.4,3,.4)[1]-x)
 out(27,25/3,25/15);out(28,11*2.5);out(31,*plates(.98,2,4));out(32,4/5,.95/5)
 n=fen(.98,.02,2);r=refl(.98,.4,2);out(34,n,r,r*1.3)
 out(35,fen(.95,.05,1.1));out(36,361**(1/8))
 out(38,gill(n,r,1.3),gill(n,r,2),gill(11.2,2.38,1.3),gill(11.2,2.38,2))
 out(39,1/(1+4.4*46.07/(95.6*18.015)),100/(1+4.4*.789/(95.6*.997)))
 c=1098*.2022/36.46;out(40,c/10,c/10*20.55/25)
 out(43,500*.804*.044,500*.804*.044/.2)
 out(45,bp(300,1),bp(300,10));out(46,pv(130,200,88*473.15));out(48,vp(50,3),50+20,50-20)
 out(50,760-729,31*123.1/(729*18.015),*steam(211,123.1))
 out(52,1.2*2,1.2*.96*2);out(53,.42,.42/.15)
 out(55,*nit((25.6-.2)*.1,500,6.25));out(56,*nit(50*.1-18.4*.102,800,1))
 out(57,28.014/60.056*100,28.014/60.056*6.25)
 out(58,2*4.25*.01,2*4.25*.01*26.018,2*4.25*.01*26.018/.5)
 out(60,100/(1+10**1.25),9.25+log(999,10));out(61,*milk(.54,.031),*milk(.54,.148))
 out('C1',bp(100,600,40700),1730.63/(8.07131-log(600,10))-233.426)
 out('C2',dh(271,758,50,80),dh(149,634,60,95))
 for x in (0,.2,.4,.5,.6,.8,1,bubble(.5)[-1]):out('C3',x,*bubble(x))
 out('C4',*dew(.5),*lever(.5, vp(95,2),vp(95,3)),*lever(.5,vp(98,2),vp(98,3)))
 out('C5',*[y(x,2.5) for x in (.1,.5,.9)],*[log(k)/log(2.5) for k in (9,11)])
 for d in (.1,.2,.3,.5,.7,.8,.9):out('C6',d,*batch(.5,2.5,d))
 d=root(lambda d:batch(.5,2.5,d)[1]-.68,.3,.5)
 def mol(d):return batch(.5,2.5,d)[1]*100*d
 out('C7',d,mol(d)*2,mol(.2),mol(.5),(mol(.5)-mol(.2))/30,mol(.8),(mol(.8)-mol(.5))/30)
 out('C8',60/6,20*60/6)
 for rr in (None,3,1.5):out('C9',*plates(.95,2.5,rr))
 n=fen(.95,.05,2.5);r=refl(.95,.5,2.5);out('C10',n,r,*[fen(.99,.01,a) for a in (2.5,1.2,1.05)])
 out('C11',*[gill(n,r,k) for k in (1.1,1.3,1.5,2,3)])
 out('C12-13',c,804*.044/.2);out('C14',bp(250,10),bp(250,1))
 out('C15',vp(40,1),vp(40,0));out('C16',*steam(156,157),*steam(250,150))
 out('C17',1.35*2,1.35*.96*2,1.35*2/.88)
 out('C18',*[1/(1+10**(9.25-p)) for p in (7,9.25,11,13)],2*20*.96*1.84/98.08)
 out('C19',*nit(14.7*.1,500,6.38));out('C20',*nit((49.85-35.3)*.1,750,6.25))
 out('C21',3.20/1.3,3.20/6.38,3.20/6.38*(1-1/1.3),6*14.007/126.12)
 out('C22',*milk(.502,.026),*milk(.502,.136))
 out('K1-3',bp(100,380,40700),.2*95.2/(.2*95.2+.8*28.4),alpha(.2,.376),1.05**10)
 out('K4-8',batch(.5,2.5,.5)[2],50/100,fen(.999,.001,2.5),bp(180,10))
 out('K10',*nit(8.30*.05,250,6.25))
