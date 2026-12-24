"""Gambar 17.2 dan 17.5. Jalankan dengan Python 3 dan Matplotlib."""
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
from matplotlib import pyplot as plt
from matplotlib.ticker import FuncFormatter
from math import exp,log10
root=Path(__file__).resolve().parents[2]/'bab17'/'fig'
ink='#102B50';blue='#0976C9';red='#BF4C00';green='#008369'
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':12,'text.color':ink,'axes.labelcolor':ink,'axes.edgecolor':ink,'xtick.color':ink,'ytick.color':ink,'axes.spines.top':False,'axes.spines.right':False})
f,(a,b)=plt.subplots(1,2,figsize=(9.6,4.15))
fmt=FuncFormatter(lambda x,pos:f'{x:g}'.replace('.',',').replace('-','−'))
for ax in a,b:
 ax.grid(axis='y',lw=.6,color='#e4eaee');ax.set_axisbelow(True)
 ax.xaxis.set_major_formatter(fmt);ax.yaxis.set_major_formatter(fmt)
for s,c,t,d in [(1.57,blue,'Na⁺','-'),(2.28,red,'K⁺','--')]:
 m=5*s*1.8/.1
 x=[v/10 for v in range(500,3001)]
 a.plot(x,[exp(-.5*((v-m)/14)**2) for v in x],color=c,lw=2.4,ls=d)
 a.text(m,1.065,t+'  '+str(round(m))+' mL',color=c,ha='center',weight='bold',fontsize=10)
a.set(xlim=(60,290),ylim=(0,1.23),xlabel='Volume eluen (mL)',ylabel='Respons relatif',xticks=[80,141,205,270])
x=[i/100 for i in range(-130,1)]
for v,z,c,t,d in [(28.26,1,blue,'Na⁺   kemiringan −1','-'),(500,2,green,'Ca²⁺   kemiringan −2','--')]:
 y=[log10(v)-z*(1+u) for u in x]
 b.plot(x,y,color=c,lw=2.4,label=t,ls=d)
 b.scatter([-1,0],[log10(v),log10(v)-z],c=c,zorder=5)
 assert abs((y[-1]-y[30])+z)<1e-8
b.set(xlim=(-1.35,.05),ylim=(0,3.6),xlabel='log ([H⁺] / mol L⁻¹)',ylabel='log Dᵥ',xticks=[-1.2,-1,-.8,-.6,-.4,-.2,0])
b.legend(loc='upper right',frameon=False,fontsize=10.8)
f.tight_layout();f.savefig(root/'retensi-ion.png',dpi=240);plt.close(f)
f,a=plt.subplots(figsize=(9.5,4.05));a.axis('off');a.set(xlim=(-.9,3.9),ylim=(-.65,3.8))
def txt(x,y,t,c=ink,fs=13):
 a.text(x,y,t,color=c,fontsize=fs,ha='center',va='center',weight='bold')
a.axvspan(1,2,ymin=.21,ymax=.84,color='#e6f6f4')
for i in range(4):
 k=i%2==0
 color=blue if k else red
 a.plot([i,i],[.27,3.09],lw=12,c=color,solid_capstyle='butt')
 txt(i,3.4,'K' if k else 'A',color)
 for y in [.5,1.57,2.85]:txt(i,y,'−' if k else '+','white',12)
 x=i+(.38 if k else -.38);y=2.25 if k else 1.
 a.annotate('',(x,y),(2*i-x,y),arrowprops={'arrowstyle':'-|>','lw':2.7,'color':color,'mutation_scale':17})
 txt(x,y+.26,'Na⁺' if k else 'Cl⁻',color)
for i,t in enumerate(['Konsentrat','Diluat','Konsentrat']):txt(i+.5,.035,t)
txt(-.48,1.6,'Anode (+)',fs=10);txt(3.48,1.6,'Katode (−)',fs=10)
txt(.5,-.43,'K   Penukar kation',blue,12);txt(2.5,-.43,'A   Penukar anion',red,12)
f.tight_layout(pad=.15);f.savefig(root/'elektrodialisis.png',dpi=240)

# Gambar 17.5 kini dibuat ulang dalam gaya buku:
import runpy; runpy.run_path(str(Path(__file__).resolve().parents[2]/'alat'/'gambar'/'elektrodialisis.py'))
