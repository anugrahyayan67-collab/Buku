"""Tiga grafik Bab 2, memakai data yang sama dengan uji hitungan."""
from pathlib import Path
import sys
sys.dont_write_bytecode=True
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from hitung_bab02 import V,p,u,Rb,T0
import matplotlib
matplotlib.use('Agg')
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter
out=Path(__file__).resolve().parents[2]/'bab02'/'fig'
out.mkdir(exist_ok=True,parents=True)
dark,red,orange,gold='#3d1418','#b4442b','#f4a261','#e9b949'
plt.rcParams.update({'font.family':'Liberation Sans','font.size':11,'axes.spines.top':False,'axes.spines.right':False,'text.color':dark,'axes.labelcolor':dark,'xtick.color':dark,'ytick.color':dark})
fmt=FuncFormatter(lambda v,pos:f'{v:g}'.replace('.',',').replace('-','−'))
def start(n=2):
    f,ax=plt.subplots(1,n,figsize=(8.4 if n==2 else 6.7,3.75),squeeze=False)
    for a in ax[0]:
        a.xaxis.set_major_formatter(fmt)
        a.yaxis.set_major_formatter(fmt)
        a.set_axisbelow(True)
        a.grid(color='#e6dfdc',lw=.65)
    f.subplots_adjust(left=.085 if n==2 else .11,right=.975,top=.93,bottom=.19,wspace=.26)
    return f,*ax[0]
def save(name):
    f.savefig(out/(name+'.png'),dpi=220,bbox_inches='tight',pad_inches=.08)
    plt.close(f)
f,a,b=start()
C=V[0]*p[0]
for ax,x,xx,label in [(a,np.array(V),np.linspace(.97,2.06,300),'Volume V (L)'),(b,1/np.array(V),np.linspace(.48,1.02,300),'Kebalikan volume 1/V (L$^{-1}$)')]:
    y=C/xx if ax==a else C*xx
    ax.plot(xx,y,color=red,lw=2)
    ax.set_xlabel(label)
    ax.set_ylim(2.65,6.35)
    ax.set_yticks([3,4,5,6])
    ax.set_xticks([1,1.25,1.5,1.75,2] if ax==a else [.5,.625,.75,.875,1])
    for i,(xi,yi) in enumerate(zip(x,p)):
        ax.errorbar(xi,yi,yerr=u,fmt='s' if i==2 else 'o',color=dark,mfc=gold if i==2 else 'white',ms=6 if i==2 else 4,capsize=4,lw=1.3)
    ax.annotate('4,20 bar',xy=(x[2],p[2]),xytext=((1.78 if ax==a else .55),5.35),ha='center',arrowprops=dict(arrowstyle='->',shrinkB=5,color=dark))
    ax.annotate("Prediksi",xy=((1.78 if ax==a else .84), (C/1.78 if ax==a else C*.84)),xytext=((1.54 if ax==a else .88),3.15),ha="center",color=red,arrowprops=dict(arrowstyle="->",color=red))
a.set_ylabel('Tekanan absolut (bar)')
save('uji-boyle')
f,a=start(1)
for n,col,mark in zip([.04,.08,.12],[orange,red,dark],['o','s','^']):
    for (lo,hi),ls in [((-T0,0),'--'),((0,300),'-')]:
        x=np.array([lo,hi])
        a.plot(x,n*Rb*(x+T0),ls=ls,c=col,lw=2)
    x=np.arange(0,301,75)
    a.plot(x,n*Rb*(x+T0),marker=mark,ms=5,color=col,ls='none')
    a.text(314,n*Rb*(300+T0),f'{n:.2f} mol'.replace('.',','),va='center')
a.set_xlim(-300,430);a.set_ylim(-.08,6.2)
a.set_xticks([-200,-100,0,100,200,300])
a.set_xlabel('Suhu Celsius θ (°C)');a.set_ylabel('Volume pada 1 bar (L)')
a.scatter([-T0],[0],s=30,color=dark,zorder=5)
a.annotate('−273,15 °C',xy=(-T0,0),xytext=(-265,2.35),arrowprops=dict(arrowstyle='->',color=dark,shrinkB=5))
save('charles')
f,a,b=start()
v=np.linspace(4,50,400)
for t,col,ls in zip([273,373,473],[orange,red,dark],[':','--','-']):
    a.plot(v,Rb*t/v,color=col,lw=2.3,ls=ls,label=f'{t} K')
    b.plot([0,.25],[0,.25*Rb*t],color=col,lw=2.3,ls=ls)
    b.text(.258,.25*Rb*t,f'{t} K',va='center')
a.legend(frameon=False);a.set_xlim(0,51);b.set_xlim(0,.32)
b.set_xticks([0,.05,.10,.15,.20,.25])
for ax in (a,b):ax.set_ylim(0,10.5)
a.set_xlabel('Volume V (L)');b.set_xlabel('Kebalikan volume 1/V (L$^{-1}$)')
a.set_ylabel('Tekanan absolut (bar)')
save('boyle')
