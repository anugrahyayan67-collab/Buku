"""Reproduksi angka Bab 3. R dibulatkan sesuai kesepakatan, M masukan dalam g/mol."""
from math import pi,sqrt,erf,exp
R=8.314
k=1.380649e-23
def check(i,x,y,tol=1e-10):
 print(i,format(x,'.11g'), 'acuan',y)
 assert abs(x-y)<=tol+abs(y)*1.e-12,(i,x,y,tol)
def v(m,T):return tuple(sqrt(j*R*T/(m/1000)) for j in [2,8/pi,3])
def cdf(w,m,T):
 x=w/v(m,T)[0]
 return erf(x)-2*x*exp(-x*x)/sqrt(pi)
def trap(lo,hi,step,m,T,j=0):
 a=m/1000/(2*R*T)
 def f(x):return 4*a**1.5/sqrt(pi)*x**(2+j)*exp(-a*x*x)
 return step*(.5*(f(lo)+f(hi))+sum(f(lo+i*step) for i in range(1,round((hi-lo)/step))))
def path(d,T,p):return k*T/(sqrt(2)*pi*(d*1e-9)**2*p)
if __name__=='__main__':
 check(1,2*5e-26*300,3e-23,1e-32);check(1,sqrt(300**2+400**2),500)
 check(2,5e-26*300,1.5e-23,1e-32)
 check(3,(2+3+1)*1e-23/1e-6,6e-17,1e-28)
 check(4,5e-26*300**2/.15,3e-20,1e-31)
 check(4,5e-26*600**2/.15,1.2e-19,1e-31)
 for F,A,p in [(12,.02,600),(24,.02,1200),(12,.01,1200)]:check(5,F/A,p)
 for c,p in [(120,144),(75,90),(45,54),(240/3,96)]:check(6,1.2*c,p)
 check(7,1.5*k*300,6.21e-21,5e-24)
 for n,q in [(.5,1.87),(1.5,5.61)]:check(7,1.5*n*R*300/1000,q,.005)
 for m,speed in [(4.003,1363),(28.02,515)]:check(8,v(m,298.15)[2],speed,.5)
 check(8,1.5*R*298.15,3720,5)
 check(9,82.8/(2e22*k),300,.5)
 heights=[a/b for a,b in zip([.2,.3,.4,.1],[200,100,300,200])]
 check(10,sum(x*y for x,y in zip(heights,[200,100,300,200])),1)
 check(11,.30+150*heights[2],.50)
 for T,y in [(300,.19334),(600,.12112)]:
  val=cdf(500,28,T)-cdf(400,28,T)
  check(12,val,y,.000005);check('12-trapesium',trap(400,500,1,28,T),val,1e-6)
 check(12,100*(.2/(cdf(500,28,300)-cdf(400,28,300))-1),3.4,.05)
 data=[100,200,200,500];m=sum(data)/4;q=sum(x*x for x in data)/4
 check(13,m,250);check(13,sqrt(q),292,.5);check(13,100*(1-m*m/q),26.5,.05)
 for x,y in zip(v(32,300),[395,446,484]):check(14,x,y,.5)
 check(15,28/4*300,2100)
 for T,y in [(300,1.06),(1000,33.8)]:check('15-ekor',100*(1-cdf(1000,28,T)),y,.005 if T==300 else .05)
 check(16,pi*(.15+.25)**2,.5,.005);check(16,(.4/.3)**2,1.78,.005)
 l=path(.370,298.15,101325);z=v(28.02,298.15)[1]/l
 check(17,l*1e9,66.8,.05);check(17,z/1e9,7.11,.005);check(17,1e9/z,.141,.0005)
 check(18,path(.37,298.15,202650)*1e9,33.4,.05)
 check(18,z*sqrt(2)/1e10,1.00,.005);check(18,z*2/1e10,1.42,.005)
 check('hampa',l*760e6,51,.5)
 for j,y in [(100,20),(400,40)]:check(19,2*sqrt(j),y)
 D=1.06e-5
 check(20,.01**2/(2*D),4.7,.05);check(20,25/(2*D),1.18e6,5000)
 check(20,sqrt(2*D*50)*100,3.3,.05);check('aroma',v(100,300)[1],252,.5)
 check(21,-1e-5*(.01-.03)/.05*.02*100*1e6,8)
 check('lebar awal',(3**2-2**2)/(2*5),.5)
 check(22,60/6000,.01);check(22,60*1e4/6000,100)
 check(23,32*(40/60)**2,14.2,.05);check(24,sqrt(40/4),3.16,.005);check(24,sqrt(4/40),.316,.0005)
 print('24 contoh diuji.')
