"""Hitungan pembanding Bab 18. Jalankan dengan Python 3. C contoh, K kuis, nomor polos soal. Urutan dan satuan sesuai soal kecuali dinyatakan lain."""
from math import sqrt,log,exp,log10,pi,erfc
from statistics import linear_regression
def o(i,*a):print(i,*(format(x,'.9g') for x in a))
def geom(i,L,d,e,f,k):
 v=L*pi*(d/2)**2*e/1000
 t=v/f
 o(i,v,t,L/(60*t),L/(60*t*(1+k)))
def ret(i,m,x,y,r):
 a,b=x/m-1,y/m-1
 o(i,a,b,b/a,a*r,b*r)
def temp(i,t,a,b):
 x=t+273.15
 s=log(a/b)/(1/x-1/(x+20))
 o(i,-8.314*s/1000,a*exp(s*(1/(x+10)-1/x)))
def tail(i,t,w,a,b):o(i,5.54*(t/w)**2,b/a,41.7*t*t/((a+b)**2*(b/a+1.25)))
def vd(i,a,b,c,*u):o(i,sqrt(b/c),a+2*sqrt(b*c),*(a+b/v+c*v for v in u))
def cap(i,n,r,m):
 c=1+sqrt(n)*log(r)/4
 o(i,c,m*exp(-2*m/c),m*exp(-m/c))
def rf(i,x,y,l):
 a,b=l/x-1,l/y-1
 o(i,x/l,y/l,a,b,max(a,b)/min(a,b))
def solv(i,r,s,x,y,z):
 f=lambda v:log10(1/v-1)
 n=(f(r)-f(s))/log10(y/x)
 o(i,n,x*10**((f(r)-f(z))/n),f(r)+n*log10(x))
def idx(i,n,m,a,x,b):o(i,100*(n+log((x-m)/(a-m))/log((b-m)/(a-m))))
def ph(i,a,b,p,*xs):
 k=lambda x:b+(a-b)/(1+10**(x-p))
 o(i,*(k(x) for x in xs),*(k(x)-k(x+.01) for x in xs))
def ce(i,l,d,v,mu,D):
 t=d/(mu*v/l)
 o(i,t,d*d/(2*D*t))
def eo(i,l,d,v,t,x,y):
 u=lambda m:l*d/v/(60*m)
 o(i,u(t),u(x)-u(t),u(y)-u(t))
def std(i,c,s,x,y,a,b):
 f=(x/y)/(c/s)
 o(i,f,a*s/(b*f))
def pct(i,*a):o(i,*(100*x/sum(a) for x in a))
def sn(i,c,h,d):o(i,h/d,3*d*c/h,10*d*c/h)
def need(a,k):return (6*(1+k)/(k-k/a))**2
o('C1',1.2/5.4,4.2/5.4)
geom('C2',150,4.6,.65,1,3.5)
o('C3',*(1+k for k in (7,1.5,2.8)))
# C4 pemilihan metode kualitatif
ret('C5',1.2,5.4,6,8)
temp('C6',30,6,3.8)
n=5.54*(6/.12)**2
o('C7',n,150000/n,24/sqrt(n))
tail('C8',7.5,.165,.115,.184)
vd('C9',5,4,3,.3,2,4)
o('C10',150000/10,50000/3.4,150/.6,50*1.7/3,(5/1.7)**3/3)
o('C11',2*.6/(4*11.4/sqrt(n)),.6*sqrt(n)/24,need(8/7,4),(3*11.4/.6)**2)
for k in (3,1,10):o('C12k'+str(k),need(1.05,k),need(1.05,k)*.01*(1+k)/90)
o('C12b',need(1.1,3))
cap('C13',10000,10,20)
rf('C14',3.2,1.6,8)
solv('C15',.15,.35,.1,.2,.3)
o('C16',60/.35,60/.20)
idx('C17',8,.8,5,6.4,8.6)
o('C18',1000/51,50/51)
o('C19',.4+log10(4)/4,12/10**.4)
ph('C20',8,.3,4.2,2.5,3.2,4.2,5.2,6.5)
ce('C21',60,50,25000,.0004,1e-5)
eo('C22',60,50,25000,4,3,6)
std('C23',10,8,4520,3810,2980,3950)
pct('C24',90,10/.4)
sn('C25',.5,6,.12)
o('K4',40/sqrt(n))
vd('K5',.1,.25,.01)
o('K6',10*1.5**2,.48/1.48)
o('K8',1/.4-1/.5)
ce('K11',60,50,30000,.0004,1e-5)
o('ekorGauss',*(50*erfc(z/sqrt(2)) for z in (2,3)))
o(1,100*(1-2/8))
geom(4,100,3,.6,.5,4)
o(5,(4.6/2.1)**2)
ret(11,1.5,7.2,8.1,6)
o(12,2*6,3*6)
o(13,50*.1,1.2*(1+50*.1))
temp(15,25,9.5,5.2)
for i,t,w,f,l in [(17,9.8,.42,16,25000),(18,4.25,.08,5.54,100000)]:
 n=f*(t/w)**2
 o(i,n,l/n)
o(19,60/sqrt(12000))
o(20,16/16,5.54/(8*log(2)))
tail(21,12,.2,.1,.25)
vd(23,.1,.25,.01,10,2.5)
# uH = B + Au + Cu², perbedaan dua kemiringan memberi C
s=(4*.1825-.355)/3
c=((10*.175-4*.1825)/6-s)/9
a=s-5*c
o(24,a,.355-a-c,c)
o(27,1e5/6,15e4/10,100/250,(100/150)*(5/3)**3)
n=need(1.08,3)
o(29,1.5*sqrt(8000/n),n,15*n/8000)
o(30,2*(10.4-9.8)/(.38+.42))
o(31,.8/.5)
o(32,need(1.02,5))
o(33,need(1.03,4),need(1.03,4)*.0008,need(1.1,4))
cap(34,25000,15,30)
rf(36,2.1,3.6,7.5)
o(37,4/9,3/8)
solv(40,.12,.4,.15,.3,.25)
for i,x,y in [(42,.30,.45),(43,.18,.28)]:o(i,1/x,1/y,1/x-1/y)
idx(46,10,1,9.2,11.5,14.6)
o(50,250*2/101,.5*101/2)
o(52,log10(15/4)/4.5,100*(.5+log10(15/4)/4.5))
o(53,(5/1.7)**2)
ph(55,12,.5,4.8,3,4.8,6)
ce(57,50,40,20000,.0003,8e-6)
eo(60,50,40,20000,3.6,2.4,7.5)
std(62,5,10,3150,4020,2210,4100)
pct(63,1250,3400,560)
m,b=linear_regression([2,4,6,8],[1050,2080,3150,4180])
o(64,m,b,(2620-b)/m)
pct(66,60,30/1.8,10/.5)
sn(67,.2,2.4,.08)
