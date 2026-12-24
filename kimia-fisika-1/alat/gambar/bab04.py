"""Jalankan dari folder proyek. Kurva model satu fase pada 350 K."""
from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter
plt.rcParams.update({'font.family':'Liberation Sans','font.size':11,'axes.spines.top':False,'axes.spines.right':False})
ink,red,orange,gold='#3d1418','#b4442b','#f4a261','#e9b949'
R,T=0.08314,350
def z(p,a,b):
    if p==0:return 1.
    roots=np.roots([p,-(p*b+R*T),a,-a*b])
    v=max(x.real for x in roots if abs(x.imag)<1e-8 and x.real>b)
    return p*v/(R*T)
fig,ax=plt.subplots(figsize=(7.4,3.85),layout='constrained')
p=np.linspace(0,600,601)
ax.axhline(1,color=ink,lw=1,ls=(0,(3,3)))
for name,a,b,col,ls in [('He',.0346,.0238,ink,'-.'),('H₂',.2476,.02661,gold,(0,(1,1))),('N₂',1.37,.0387,ink,(0,(6,3))),('CH₄',2.283,.04278,orange,(0,(4,1,1,1))),('CO₂',3.64,.04267,red,'-')]:
    ax.plot(p,[z(x,a,b) for x in p],color=col,ls=ls,lw=2,label=name)
for x,dx,dy in [(400,3,-23),(450,-30,12),(500,15,-9)]:
    y=z(x,3.64,.04267)
    ax.plot(x,y,'o',mec=ink,mfc='white',ms=6)
    ax.annotate(str(x),(x,y),xytext=(dx,dy),textcoords='offset points',color=ink,arrowprops=dict(arrowstyle='-',color=ink,lw=.7))
ax.text(252,1.025,'Z = 1',color=ink)
ax.set(xlim=(0,600),ylim=(.4,1.6),xlabel='Tekanan, p (bar)',ylabel='Faktor kompresi, Z')
ax.yaxis.set_major_formatter(FuncFormatter(lambda x,_:f'{x:.1f}'.replace('.',',')))
ax.legend(loc='lower right',ncol=3,frameon=False,fontsize=10)
dest=Path(__file__).resolve().parents[2]/'bab04/fig/kompresi.png'
dest.parent.mkdir(exist_ok=True,parents=True)
ax.scatter([100,100,450],[1.02697439,.66100851,.79028872],s=62,marker="x",lw=2,color=ink,zorder=6)
ax.annotate("Acuan CO₂",(450,.7903),(485,.735),arrowprops=dict(arrowstyle="-",color=ink),color=ink,fontsize=10)
fig.savefig(dest,dpi=220)
plt.close(fig)
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from hitung_bab04 import red as reduced_z
from matplotlib.ticker import FixedLocator
fmt=FuncFormatter(lambda x,_:f'{x:g}'.replace('.',','))
def start(x,y):
 global fig,ax
 fig,ax=plt.subplots(figsize=(7.4,3.9),layout='constrained')
 ax.set_xlabel(x); ax.set_ylabel(y)
 for axis in [ax.xaxis,ax.yaxis]:axis.set_major_formatter(fmt)
def finish(name):
 fig.savefig(dest.parent/(name+'.png'),dpi=220)
 plt.close(fig)
start('Jarak pusat kedua atom, r (nm)','Energi per mol pasangan (kJ/mol)')
x=np.linspace(.30,.8,900)
u=(.3405/x)**6
e=.9960172
xm=2**(1/6)*.3405
ax.axhline(0,color=ink,lw=.9)
ax.plot(x,4*e*(u*u-u),lw=2.3,color=red)
ax.set(xlim=(.3,.8),ylim=(-1.32,1.5))
ax.plot([.3405,xm],[0,-e],'o',color=ink)
ax.annotate('Energi nol',(.3405,0),(.39,.75),arrowprops=dict(arrowstyle='->'))
ax.annotate('Gaya nol',(xm,-e),(.49,-1.21),arrowprops=dict(arrowstyle='->'))
ax.text(.57,.15,'Tarikan',color=ink)
ax.text(.348,1.2,'Tolakan',color=ink)
ax.annotate('',(.68,0),(.68,-e),arrowprops=dict(arrowstyle='<->',color=ink))
ax.hlines(-e,xm,.68,linestyle=':',color=ink)
ax.text(.69,-.56,'0,996',color=ink)
finish('lj')
colors=[red,ink,'#3d1418',orange,'#b4442b',ink]
styles=['-','--','-.',(0,(5,1,1,1)),':',(0,(7,2))]
start('Volume molar relatif, $V_m / V_c$','Tekanan relatif, p / pc')
x=np.linspace(.35,5,1600)
def iso(x,t):return 8*t/(3*x-1)-3/x**2
for j,t in enumerate([.85,.95,1,1.1,1.25]):
 ax.plot(x,iso(x,t),color=colors[j],ls=styles[j],lw=1.9,label=fmt(t))
ps=.5044916497874875
r=np.sort(np.roots([3*ps,-ps-8*.85,9,-3]))
for i in [0,1]:
 xx=np.linspace(r[i],r[i+1],200)
 ax.fill_between(xx,iso(xx,.85),ps,facecolor='#f4a26155',edgecolor=ink,hatch=['///','...'][i],lw=.5)
ax.hlines(ps,.4,4.1,ls='--',color=ink)
ax.plot([r[0],r[2]],[ps,ps],'o',color=ink,ms=4)
ax.plot(1,1,'o',color=red)
ax.annotate('Titik kritis',(1,1),(1.9,1.7),arrowprops=dict(arrowstyle='->'))
ax.legend(title='T / Tc',frameon=False,loc='upper right')
ax.set(xlim=(.35,5),ylim=(0,2.05))
finish('isoterm')
start('Tekanan tereduksi, p / pc','Faktor kompresi, Z')
p=np.linspace(0,8,481)
for j,t in enumerate([1,1.2,1.5,2,3]):
 ax.plot(p,[reduced_z(t,u) for u in p],lw=2,ls=styles[j],color=colors[j],label=fmt(t))
ax.axhline(1,color=ink,ls=':',lw=1)
ax.vlines(2,0,.664,color=ink,ls=':')
ax.plot(2,.664,'o',color=ink)
ax.annotate('CH₄   0,664',(2,.664),(3.9,.28),arrowprops=dict(arrowstyle='->'))
ax.legend(title='T / Tc',loc='lower right',ncol=3,frameon=False,fontsize=10)
ax.set(xlim=(0,8),ylim=(0,1.42))
finish('zumum')
start('Suhu, T (K)','Koefisien virial kedua, B (cm³/mol)')
x=np.linspace(180,1000,800)
ax.axhline(0,color=ink,lw=.9)
for j,(s,y,tb) in enumerate([('CO₂',-150.49,714.8),('Ar',-21.24,411.5),('N₂',-10.33,327.2),('He',11.95,22.6),('O₂',-21.78,405.9)]):
 ax.plot(x,y*(1-tb/x)/(1-tb/273),color=colors[j],ls=styles[j],lw=2,label=s)
 if tb>180:ax.plot(tb,0,marker='os^vD'[j],ms=5,color=colors[j])
ax.set(xlim=(180,1000),ylim=(-260,80))
ax.legend(loc='lower right',frameon=False,ncol=3)
ax.annotate('CO₂   714,8 K',(714.8,0),(740,-74),arrowprops=dict(arrowstyle='->'))
ax.annotate('N₂   327,2 K',(327.2,0),(207,-98),arrowprops=dict(arrowstyle='->'))
finish('virialB')
start('Suhu, T (K)','Tekanan, p (bar, skala logaritmik)')
ax.set_yscale('log')
ax.set(xlim=(180,345),ylim=(.6,400),yticks=[1,5,10,50,100,300])
ax.yaxis.set_major_formatter(fmt)
ax.fill_between([304.128,345],73.773,400,color=gold,alpha=.36,hatch='//',edgecolor=red)
def curve(t,p,u,q):
 x=np.linspace(t,u,80);ax.plot(x,p*(q/p)**((1/t-1/x)/(1/t-1/u)),color=ink,lw=2)
curve(180,.27,194.7,1.01325);curve(194.7,1.01325,216.59,5.18)
curve(216.59,5.18,280,41.607);curve(280,41.607,304.128,73.773)
ax.plot([216.59,224],[5.18,400],color=ink,lw=2)
for x,y,w,h in [(280,30,50,75),(313.15,60,100,34)]:
 ax.annotate('',(x,w),(x,y),arrowprops=dict(arrowstyle='->',color=red,lw=2))
 ax.text(x,h,fmt(x)+' K',ha='center',fontsize=10)
ax.plot([216.59,304.128],[5.18,73.773],'o',color=red)
ax.annotate('Titik tripel',(216.59,5.18),(189,2.7),arrowprops=dict(arrowstyle='->'))
ax.annotate('Titik kritis',(304.128,73.773),(270,215),arrowprops=dict(arrowstyle='->'))
for x,y,s in [(198,30,'Padat'),(241,66,'Cair'),(266,3,'Gas'),(325,181,'Superkritis')]:
 ax.text(x,y,s,ha='center',color=ink,bbox=dict(facecolor='white',alpha=.9,edgecolor='none',pad=2))
finish('co2')
