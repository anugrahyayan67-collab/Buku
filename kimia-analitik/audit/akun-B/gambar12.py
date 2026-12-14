"""Visual tambahan edisi telaah, diagram kuantitatif dan konseptual."""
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
def kotak(a,x,y,w,h,tx,col=N,bg='#f4f9fd',sz=10):
 a.add_patch(FancyBboxPatch((x,y),w,h,boxstyle='round,pad=.015,rounding_size=.08',edgecolor=col,zorder=2.5,facecolor=bg,lw=1.2))
 a.text(x+w/2,y+h/2,tx,ha='center',va='center',color=col,fontsize=sz)
def panah(a,x,y,i,j,c=N):
 a.annotate('',(i,j),(x,y),arrowprops=dict(arrowstyle='-|>',color=c,mutation_scale=12,lw=1.4))
f,a=panel(7,3.4);a.axis('off');a.set(xlim=(0,9),ylim=(0,4.5))
for x,z,c,t,u in [(0.45,'Zn',N,'Zn → Zn$^{2+}$ + 2e$^-$','Anode (−)  ·  oksidasi'),(5.45,'Cu',R,'Cu$^{2+}$ + 2e$^-$ → Cu','Katode (+)  ·  reduksi')]:
 a.add_patch(Rectangle((x,.85),3.1,1.55,fc='#e6f4fd',ec='none'));a.plot([x,x,x+3.1,x+3.1],[2.78,.85,.85,2.78],color=B)
 xm=.99 if x<2 else 8.01
 a.add_patch(Rectangle((xm-.14,1.54),.28,1.97,fc=c));a.text(xm+(.29 if x<2 else -.6),3.05,z,color=c,weight='bold')
 a.text(x+1.55,1.13,t,ha='center',color=c);a.text(x+1.55,.38,u,ha='center',weight='bold',color=c)
a.plot([.99,.99,8.01,8.01],[3.51,3.81,3.81,3.51],color=N);panah(a,1.6,3.81,3.2,3.81);panah(a,5.8,3.81,7.4,3.81)
kotak(a,3.75,3.62,1.5,.38,'Beban',N,'#fff6ed')
a.text(4.5,4.12,'Aliran elektron',ha='center')
a.plot([2.73,2.73,6.27,6.27],[1.77,2.95,2.95,1.77],color='#bde4d8',lw=13,solid_capstyle='butt');a.text(4.5,3.22,'Jembatan KNO₃',ha='center',color=G)
panah(a,4.43,2.95,2.77,2.95,G);panah(a,4.57,2.95,6.23,2.95,G)
a.text(3.26,2.58,'NO$_3^-$ ',ha='center',color=G);a.text(5.74,2.58,'K$^+$',ha='center',color=G)
a.text(1.88,1.9,'ZnSO₄',ha='center');a.text(7.1,1.9,'CuSO₄',ha='center')
end(f,12,'daniell')
