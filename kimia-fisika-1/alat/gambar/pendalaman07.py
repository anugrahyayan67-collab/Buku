"""Buat ulang grafik 1.11 (dahulu 1.5), 2.3, 4.3, 10.12, 11.14 dari model di dalam naskah."""
from pathlib import Path
import matplotlib as mpl
mpl.use("Agg")
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter
root=Path(__file__).resolve().parents[2]
ink,red,teal,gold,gray='#3d1418','#b4442b','#176461','#efb45a','#785e58'
mpl.rcParams.update({'font.family':'Liberation Sans','font.size':11,'text.color':ink,
 'axes.spines.top':False,'axes.spines.right':False,'axes.edgecolor':gray,'axes.labelcolor':ink,
 'xtick.color':ink,'ytick.color':ink,'axes.axisbelow':True,'axes.titleweight':'bold','axes.titlelocation':'left',
 'axes.titlesize':12,'lines.linewidth':2.4,'axes.labelpad':6})
def template(size,rows=1,cols=1):
 f,a=plt.subplots(rows,cols,figsize=size,layout='constrained',sharex=rows>1)
 for ax in np.atleast_1d(a):
  ax.grid(axis='y',lw=.6,color='#eadfda')
  for axis in (ax.xaxis,ax.yaxis):
   axis.set_major_formatter(FuncFormatter(lambda x,_:f'{x:g}'.replace('.',',').replace('-','−')))
 return f,a
def finish(f,n,name):
 f.savefig(root/f'bab{n:02}/fig/{name}.png',dpi=220,facecolor='white',pil_kwargs=dict(optimize=True))
 plt.close(f)
f,a=template((6.3,2.8))
x=np.arange(1,4)
a.plot(x,.05*x,'s-',color=red,ms=6)
a.plot(x,[.05]*3,'o--',color=teal,mfc='white',ms=6)
a.set(xlabel='Tekanan acuan (bar)',ylabel='Residu (bar)',xlim=(.9,3.18),xticks=x,ylim=(0,.17),yticks=np.arange(4)*.05)
a.text(2.1,.059,'A   Selisih tetap',color=teal,weight='bold')
a.text(1.49,.122,'B   Selisih bertambah',color=red,weight='bold')
finish(f,1,'residu')
f,axes=template((7.3,2.9),cols=2)
t=np.arange(300,391)
for a,y,labels,title,unit,c,yt in zip(axes,[np.minimum(t/300,1.2),np.maximum(1,t/360)],['1,20 L','1,083'],['Volume (L)','Tekanan relatif'],['Suhu (K)','Suhu (K)'],[red,teal],[[1,1.1,1.2],[1,1.04,1.08]]):
 a.axvline(360,ls='--',c=gray,lw=1.3)
 a.plot(t,y,c=c)
 a.scatter([360],[y[60]],c=c,zorder=4)
 a.set(title=title,xticks=[300,330,360,390],xlabel=unit,yticks=yt,xlim=(298,392),ylim=(1-.15*(yt[-1]-1),1+1.30*(yt[-1]-1)))
 a.text(389,y[-1]+.06*(yt[-1]-1),labels,color=c,ha='right',weight='bold')
 a.text(305,1+.89*(yt[-1]-1),'Piston bebas' if a==axes[1] else ' ',color=gray)
finish(f,2,'penahan')
f,axes=template((6.7,4.1),rows=2)
x=np.linspace(.99,1.8,1201)
r=2**(1/6)
for a,y,yl,ylab,c in zip(axes,[4*(x**-12-x**-6),24*(2*x**-13-x**-7)],[(-1.19,.5),(-4.5,30)],['Energi  V/ε','Gaya  Fσ/ε'],[red,teal]):
 a.axhline(0,color=ink,lw=.95)
 a.axvline(1,ls=':',color=gray,lw=1.2)
 a.axvline(r,ls='--',color=gray,lw=1.2)
 a.plot(x,y,c=c)
 a.set(xlim=(.98,1.8),ylim=yl,ylabel=ylab,xticks=[1,1.2,1.4,1.6,1.8])
axes[0].scatter([1,r],[0,-1],color=red,zorder=4)
axes[0].text(1.27,-1.04,'Energi minimum',weight='bold',color=red)
axes[0].text(1.02,.17,'Energi nol',color=red)
axes[1].set(xlabel='Jarak relatif  r/σ',yticks=[0,10,20,30])
axes[1].scatter([1,r],[24,0],color=teal,zorder=4)
axes[1].annotate('Gaya nol',xy=(r,0),xytext=(1.23,12),arrowprops={'arrowstyle':'->','color':teal},color=teal,weight='bold')
axes[1].text(1.03,21,'Tolakan',color=teal)
axes[1].text(1.54,3,'Tarikan',color=teal)
finish(f,4,'energi-gaya')
f,axes=template((7.2,2.7),cols=2)
for i,(a,c,h,w) in enumerate(zip(axes,[red,teal],[4,2],[30,60])):
 x=[0,w/2,w,60]
 y=[0,h,0,0]
 a.fill_between(x,y,0,color=c,alpha=.17)
 a.plot(x,y,c=c)
 a.set(xlabel='Waktu (s)',ylabel='Daya berlebih (W)' if i==0 else '',title=['A    Puncak sempit','B    Puncak lebar'][i],ylim=(-.1,4.4),xlim=(0,61),xticks=[0,15,30,45,60],yticks=[0,1,2,3,4])
 a.text(w/2,.6,'60 J',ha='center',weight='bold',color=c)
finish(f,10,'luas-daya')
f,a=template((6.7,3))
x=np.array([-100,-80,-40,-20])
y=(8.314*298*np.log(10)+96.485*x)/1000
a.axhline(0,c=ink,lw=1)
a.plot(x,y,c=red)
a.scatter(x[1:3],y[1:3],s=42,c=red,zorder=5)
a.scatter([-59.12],[0],color=teal,s=53,zorder=6)
a.annotate('Setimbang di −59 mV',xy=(-59.12,0),xytext=(-97,1.65),arrowprops={'arrowstyle':'->','color':teal},color=teal,weight='bold')
a.text(-96,-1.42,'Masuk',color=red,weight='bold')
a.text(-36,1.28,'Keluar',color=red,weight='bold')
a.set(xlabel='Potensial di dalam dikurangi potensial di luar (mV)',ylabel='Δμ̃ masuk (kJ/mol)',xlim=(-100,-20),ylim=(-4.45,4.45),yticks=[-4,-2,0,2,4],xticks=x.tolist()+[-60])
finish(f,11,'arah-ion')
