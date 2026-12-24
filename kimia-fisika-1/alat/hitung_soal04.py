# Label contoh mengikuti Astra 07. Lihat peta nomor di sumber/bab04.md. B telah diperbarui untuk Astra 11.
"""Uji ulang mandiri. Jalankan dari akar proyek. NumPy, SciPy, CoolProp 8.1.
S memakai nomor sumber, bukan nomor cetak. L, mol, bar, K, g."""
import numpy as np
from math import pi, sqrt
from scipy.optimize import brentq
from scipy.integrate import quad
from CoolProp.CoolProp import PropsSI
R=.08314
C=(3.64,.04267); N=(1.37,.0387); H=(.2476,.02661)
O=(1.382,.03186); M=(2.283,.04278); He=(.0346,.0238); Ar=(1.355,.03201)
def pressure(g,T,v):
 a,b=g
 return R*T/(v-b)-a/v**2
def solve(g,T,p,fun=pressure):
 b=g[1]
 grid=np.geomspace(b*1.000001,100,3000)
 f=lambda v:fun(g,T,v)-p
 y=f(grid)
 return np.array([brentq(f,grid[i],grid[i+1]) for i in np.where(y[1:]*y[:-1]<0)[0]])
def v(g,T,p):return solve(g,T,p)[-1]
def crit(g):
 a,b=g
 return 8*a/(27*b*R),a/(27*b*b),3000*b
def zr(t,p):return p*v((3,1/3),8*t/(3*R),p)*3/(8*t)
def area(p):
 l,m,h=solve(C,280,p)
 return quad(lambda x:pressure(C,280,x)-p,l,h)[0]
def rk(t,p):return .42748*R**2*t**2.5/p,.08664*R*t/p
def rp(g,T,v):
 a,b=g
 return R*T/(v-b)-a/sqrt(T)/v/(v+b)
def lj(r,s,e):
 x=(s/r)**6
 return 4*e*x*(x-1)
print('Contoh 1–3',40*.5/(R*300),R*300/.5,100*(R*600/40-1))
print([p*v(C,350,p)/(R*350) for p in [400,450,500]],.3405*2**(1/6),119.8*8.314,8.314*np.array([298,87.3]))
print('4–6',[pressure(g,300,.5) for g in [He,N,M,C]],.802/v(M,298.15,200),.802*200/R/298.15)
print(solve(C,280,50),44.01/solve(C,280,50),brentq(area,52,53))
print('7–9',crit(C),zr(250/190.6,2),.802*92/R/250/zr(250/190.6,2),zr(2,2),2*np.array([126.2,34,304.1,73.8]))
for B,T,p in [(-5.07,298.15,20),(-150.30,273.15,1),(-150.30,273.15,10)]:
 Z=1+B*p/1000/R/T
 print('10–11',Z,100*(1/Z-1))
tb=lambda g:g[0]/R/g[1]
print('12–14',tb(N),tb(He),rp(rk(304.1,73.8),300,.5),4401/R/313.15,44.01/v(C,313.15,100))
print('S1–8',23.5/R/300,1.10-1,.85*R*300/50,20/R/300,32.4*.1/R/300,324*.1/R/300)
print('S9–17',.363*2**(1/6),221*8.314,lj(.50,.3405,1),10.2*8.314,120*8.314,298.15*8.314)
for g,t,w in [(N,273,1),((4.225,.0371),400,2),(H,300,.1),(M,300,.5),(H,300,.05)]:
 print('S18–25',R*t/w,R*t/(w-g[1]),g[0]/w**2,pressure(g,t,w),pressure(g,t,w)*w/R/t)
vo=v(O,298.15,150)
print('S21',vo,50/vo,1.6/vo,1.6*150/R/298.15)
print('S26–28',1e9*(.03201e-3*6/(4*pi*6.02214076e23))**(1/3),[N[1]/v(N,298.15,p) for p in [1,300]],C[0]/(R*298.15)**2)
x=solve(C,290,60)
print('S31',x,44.01/x)
for T in [260,280,304,330]:
 grid=np.linspace(.05,.6,40001)
 print('S33',T,max(np.diff(pressure(C,T,grid)))>0)
print('S37–45',crit(N),27*(R*190.6)**2/64/46,R*190.6/8/46,94/3,crit(He),34*.089/R/126.2,73.8*.094/R/304.1)
print('S46–52',350/304.1,100/73.8,300*154.6/126.2,50*50.5/34,zr(1.5,1),300*304.1/150.7,100*73.8/48.6,zr(1.5,3))
for B,p in [(-.02124,50),(.01195,100),(-.15049,10)]:
 Z=1+B*p/R/273
 print('S54–62',Z,100*(1/Z-1),Z-1)
print(tb(O),tb(Ar),(N[1]-N[0]/R/273)*1000,N[0]/R/(N[1]-.010),27/8)
n=rk(126.2,34);m=rk(190.6,46)
print('S64–65',n,R*2000,pressure(N,200,.1),rp(n,200,.1))
for T,p in [(298.15,200),(250,92)]:
 w=solve(m,T,p,rp)[-1]
 print('S66/68',w,50/w,p*w/R/T)
print('S73',250*18.02/R/673.15,PropsSI('D','P',25e6,'T',673.15,'Water'))
tc,pc,omega=304.1,73.8,.225
k=.37464+1.54226*omega-.26992*omega**2
alpha=(1+k*(1-sqrt(313.15/tc)))**2
a=.45724*(R*tc)**2*alpha/pc;b=.07780*R*tc/pc
w=brentq(lambda x:R*313.15/(x-b)-a/(x*x+2*b*x-b*b)-100,b*1.0001,1)
print('S74',44.01/w,4401/R/313.15,100*(44.01/w/628.6-1))
print('Tambahan',1/.7903-1,100*(1/.913-1),lj(.3405,.3405,1),100*(1-485.5/628.6))
assert len(x)==3 and np.allclose(pressure(C,290,x),60)
print('Kontrol pembahasan',(.3405/.5)**6,10.2/4.2,10.2/298,50*150/(R*298.15),250*18.02/R/673.15/166.54)
print('S65 suku RK',R*200/(.1-n[1]),n[0]/sqrt(200)/.1/(.1+n[1]))
