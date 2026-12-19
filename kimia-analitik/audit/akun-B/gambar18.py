"""Bab 18 saja. Adaptasi alat/gambar/telaah.py. Hanya menulis gauss.png dan klt.png."""
from pathlib import Path
import numpy as np, matplotlib as mpl
mpl.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Rectangle
from matplotlib.ticker import FuncFormatter
root=Path(__file__).resolve().parents[2]
N,B,L,O,R,G='#0e2748','#1b75bc','#7fc0f0','#f0a060','#b5541c','#1a8a6a'
plt.rcParams.update({'font.family':'Liberation Sans','font.size':10,'text.color':N,'axes.edgecolor':N,'axes.labelcolor':N,'axes.spines.top':False,'axes.spines.right':False,'mathtext.default':'regular'})
def end(f,n,k):
 for a in f.axes:
    for axis in [a.xaxis,a.yaxis]:
        if not (k=='eksklusi' and axis==a.xaxis) and not isinstance(axis.get_major_formatter(),mpl.ticker.FixedFormatter) and a.axison and not (k=='selang-beda' and axis==a.yaxis):
            axis.set_major_formatter(FuncFormatter(lambda v,_:f'{v:g}'.replace('.',',').replace('-','−')))
 d=root/f'bab{n:02d}/fig';d.mkdir(exist_ok=True);f.savefig(d/(k+'.png'),dpi=220,bbox_inches='tight',pad_inches=.12);plt.close(f)
def panel(w=7,h=3):
 f,a=plt.subplots(figsize=(w,h),layout='constrained');a.grid(axis='y',lw=.5,alpha=.2);return f,a
def panah(a,x,y,i,j,c=N):
 a.annotate('',(i,j),(x,y),arrowprops=dict(arrowstyle='-|>',color=c,mutation_scale=12,lw=1.4))
f,a=panel(7,3.5);x=np.linspace(0,10,800)
a.plot(x,np.exp(-.5*(x-6)**2),lw=2.3,color=N)
a.plot(x,.18*np.exp(-.5*((x-1.20)/.14)**2),lw=1.4,color=G)
for d in [-1,1]:
 t=np.array([6+2*d,6+.55*d]);a.plot(t,np.exp(-.5)*(2-d*(t-6)),ls='--',color=R)
a.vlines([1.20,6],0,[.18,1],color=N,linestyles=':');a.axhline(0,color=N,lw=1)
a.text(1.20,.24,'$t_M$ = 1,20',ha='center');a.text(6,1.05,'$t_R$ = 6,00',ha='center')
for half,yy,lab in [(2,0,'W = 4σ'),(np.sqrt(2*np.log(2)),.5,'W$_{1/2}$ ≈ 2,355σ')]:
 a.annotate('',(6+half,yy),(6-half,yy),arrowprops=dict(arrowstyle='<->',color=B,lw=2))
 a.text(6,yy+.07,lab,color=B,ha='center',bbox=dict(fc='white',ec='none',pad=1))
a.set(ylim=(-.08,1.21),xlim=(0,10),xlabel='Waktu (menit)',ylabel='Respons relatif')
end(f,18,'gauss')
f,a=panel(7.4,4.1);a.axis('off');a.set(xlim=(0,12),ylim=(-1.26,9))
a.add_patch(Rectangle((.6,-.95),6,9.7,fc='#f5f8fa',ec=N))
for y,lab in [(0,'Awal'),(8,'Depan pelarut')]:
 a.plot([.78,6.42],[y,y],ls='--',color=N);a.text(.16,y,lab,ha='center',va='center',rotation=90,fontsize=9)
for x,lab,spots in [(1.7,'Baku',[3.2]),(3.55,'Sampel',[1.6,3.2]),(5.5,'Campuran',[1.6,3.2])]:
 a.text(x,-.55,lab,ha='center');a.plot(x,0,'+',color=N)
 for y in spots:a.scatter(x,y,s=127,c=R if y>2 else B,zorder=4)
for y,x,col in [(1.6,7,B),(3.2,8.7,R),(8,10.5,N),(0,10.5,N)]:
 a.plot([6.6 if y in [0,8] else 5.75,x],[y,y],color=col,ls=':',lw=1.1)
for x,y,lab in [(7.0,1.6,'1,6 cm'),(8.7,3.2,'3,2 cm'),(10.5,8,'8,0 cm')]:
 a.annotate('',(x,0),(x,y),arrowprops=dict(arrowstyle='<->',lw=1.5,color=N));a.text(x+.19,y*.5,lab,va='center')
a.text(3.62,5.75,'Arah rambat',ha='center',color=G);panah(a,3.62,6,3.62,7.37,G)
end(f,18,'klt')
