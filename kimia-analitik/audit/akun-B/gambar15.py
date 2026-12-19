"""Grafik saja. Jalankan dari akar buku dengan python3 -B audit/akun-B/gambar15.py."""
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
from matplotlib import pyplot as plt
from matplotlib.ticker import FuncFormatter
from hitung15 import bubble, batch
base=Path(__file__).resolve().parents[2]/'bab15'/'fig'
ink='#102B50';blue='#0976C9';red='#BF4C00'
plt.rcParams.update({'font.family':'Liberation Sans','font.size':11,'text.color':ink,'axes.labelcolor':ink,'axes.edgecolor':ink,'xtick.color':ink,'ytick.color':ink,'axes.spines.top':False,'axes.spines.right':False})
def plot(size):
 f,a=plt.subplots(figsize=size);a.grid(axis='y',lw=.6,color='#e4eaee');a.set_axisbelow(True)
 return f,a
f,a=plot((7.5,5.1));X=[i/300 for i in range(301)]
T,_,_,Y=zip(*(bubble(x) for x in X))
assert all(j<i for i,j in zip(T,T[1:])) and all(x<=y+1e-9 for x,y in zip(X,Y))
a.plot(X,T,c=blue,lw=2.6,label='Titik gelembung (cairan)')
a.plot(Y,T,c=red,lw=2.6,label='Titik embun (uap)')
t,_,_,y=bubble(.5);u,_,_,v=bubble(y)
a.plot([.5,y,y,v],[t,t,u,u],c=ink,lw=1,ls='--')
for x,h,c in [(.5,t,blue),(y,t,red),(y,u,blue),(v,u,red)]:a.scatter(x,h,c=c,s=36,zorder=5)
for x,h,label in [(.5,t,'0,500'),(y,u,'0,714'),(v,u,'0,864')]:
 a.vlines(x,77,h,color=ink,ls=':',lw=.9);a.text(x,77.8,label,ha='center',fontsize=10,bbox=dict(fc='white',ec='none',pad=.5))
for x,h,label in [(.5,t,'92,1 °C'),(y,u,'86,4 °C')]:
 a.annotate(label,(x-.01,h),bbox=dict(fc='white',ec='none',pad=.5),xytext=(x-.16,h),ha='right',va='center',arrowprops=dict(arrowstyle='->',color=ink,lw=.8))
a.text(.58,102,'Uap');a.text(.25,84,'Cairan');a.text(.325,98.5,'Cairan + uap',fontsize=10)
a.set(xlabel='Fraksi mol benzena dalam cairan (x) atau uap (y)',ylabel='Suhu (°C)',xlim=(0,1),ylim=(77,112))
a.xaxis.set_major_formatter(FuncFormatter(lambda x,pos:f'{x:g}'.replace('.',',')))
a.legend(frameon=False,loc='upper right',fontsize=10)
f.tight_layout();f.savefig(base/'txy.png',dpi=230);plt.close(f)
f,a=plot((7.6,4.3))
xx=[i/10 for i in range(1,1000)]
data=[batch(.5,2.5,k/100) for k in xx]
a.plot(xx,[100*d[1] for d in data],lw=2.5,c=blue,label='Kadar benzena dalam distilat gabungan')
a.plot(xx,[d[2] for d in data],lw=2.5,ls='--',c=red,label='Perolehan kembali benzena')
assert all(p[1]>q[1] and p[2]<q[2] for p,q in zip(data,data[1:]))
for k in (50,80):
 d=batch(.5,2.5,k/100)
 a.vlines(k,0,d[2],ls=':',lw=1,color=ink)
 for val,c in [(d[1]*100,blue),(d[2],red)]:a.scatter(k,val,color=c,s=32,zorder=5)
for x,y,l,dx,dy,c in [(50,65.4045,'65,4 %',-9,13,ink),(80,58.439,'58,4 %',6,6,blue),(80,93.503,'93,5 %',-8,6,red)]:
 a.annotate(l,(x,y),xytext=(dx,dy),textcoords='offset points',ha='right' if dx<0 else 'left',color=c,fontsize=10)
a.set(xlim=(0,100),ylim=(0,104),xticks=[0,20,40,50,60,80,100],xlabel='Bagian campuran awal yang tertampung (% mol)',ylabel='Persen (%)')
a.legend(frameon=True,framealpha=1,edgecolor='white',loc='lower right',fontsize=10)
f.tight_layout();f.savefig(base/'fraksi.png',dpi=230);plt.close(f)
