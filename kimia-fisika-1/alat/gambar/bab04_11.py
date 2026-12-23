"""Jalankan setelah bab04.py. Memuat gambar tambahan Astra 11 dan optimasi palet."""
from pathlib import Path
import matplotlib as mpl
mpl.use('Agg')
from matplotlib import pyplot as plt
from matplotlib.ticker import FuncFormatter
from matplotlib.patches import Circle, Rectangle
import numpy as np
from CoolProp.CoolProp import PropsSI as P
from PIL import Image
folder=Path(__file__).resolve().parents[2]/'bab04/fig'
ink,green,red,gold,light='#401d22','#126761','#b3432b','#e9a244','#daece6'
plt.rcParams.update({'font.family':'Liberation Sans','font.size':11.5,'text.color':ink,'axes.spines.top':False,'axes.spines.right':False,'axes.labelcolor':ink,'axes.edgecolor':ink})
def setup(x='',y='',h=3.45):
 global fig,ax
 fig,ax=plt.subplots(figsize=(7.35,h),layout='constrained')
 ax.set_xlabel(x);ax.set_ylabel(y)
 for axis in [ax.xaxis,ax.yaxis]:axis.set_major_formatter(FuncFormatter(lambda x,_:f'{x:g}'.replace('.',',')))
def save(n):
 fig.savefig(folder/(n+'.png'),dpi=210,facecolor='white');plt.close(fig)
def txt(x,y,s,col=ink,**kw): ax.text(x,y,s,ha='center',va='center',color=col,**kw)
setup('','Volume satu mol (mL)')
for x,y,col,t in [(0,298.84,green,'298,8 mL'),(1,192.35,red,'192,3 mL')]:
 ax.add_patch(Rectangle((x-.28,0),.56,y,fc=col,alpha=.20))
 ax.plot([x-.28,x-.28,x+.28,x+.28],[340,0,0,340],color=ink,lw=2)
 ax.plot([x,x],[y+5,340],color=ink,lw=6)
 ax.plot([x-.265,x+.265],[y+4]*2,color=ink,lw=5)
 txt(x,y-32,t,col,weight='bold')
ax.axhline(291,color=red,ls='--',lw=1.3)
txt(.5,316,'Ideal 291,0 mL',red,weight='bold')
ax.set(xlim=(-.46,1.46),ylim=(0,351),xticks=[0,1],xticklabels=['Nitrogen','Karbon dioksida'])
save('piston')
setup('Volume molar (L/mol)','Tekanan (bar)')
v=np.linspace(.342,.619,120);p=40*(.5/v)
ax.plot(v,p,lw=2.5,color=green)
x=.5*40/49.9
ax.hlines(49.9,.34,.62,ls='--',color=ink)
ax.vlines(.5,32,49.9,color=ink,ls=':')
ax.plot([x,.5],[49.9,40],'o',color=green,ms=8)
ax.plot(.5,49.9,'x',color=red,mew=2,ms=9)
txt(.51,38.6,'A',green,weight='bold');txt(x-.01,48,'B',green,weight='bold')
txt(.542,52.1,'Beban 49,9 bar',red)
for xy,xy2 in [((.5,40.5),(.5,49.3)),((x+.004,50.9),(.497,50.9))]:
 ax.annotate('',xy,xy2,arrowprops={'arrowstyle':'<->','color':red,'lw':1.5})
ax.annotate('',(.43,40*.5/.43),(.47,40*.5/.47),arrowprops={'arrowstyle':'->','color':green,'lw':2})
ax.set(xlim=(.34,.62),ylim=(32,60),xticks=[.35,.4,.45,.5,.55,.6]);save('beban')
setup(h=3.12);ax.set_aspect('equal');ax.axis('off')
for x,r,col in [(0,2,'#fae5d5'),(0,1,green),(2,1,'#efb157')]:
 ax.add_patch(Circle((x,0),r,facecolor=col,edgecolor=ink,lw=1.25,ls='--' if r==2 else '-'))
for x in [0,2]:ax.plot(x,0,'o',mec=ink,mfc='white')
ax.plot([0,2],[0,0],color=ink,ls=':')
for x in [0,1,2]:ax.plot([x,x],[0,1.83],color=ink,lw=.8,ls=':')
for x,y,u,t in [(0,1.25,1,'s'),(1,1.25,2,'s'),(0,1.85,2,'2s')]:
 ax.annotate('',(x,y),(u,y),arrowprops=dict(arrowstyle='<->',color=ink));txt((x+u)/2,y+.17,t,bbox=dict(facecolor='#fbe6d3' if y<2 else 'white',edgecolor='none',pad=.8,alpha=.9))
txt(-3.27,.62,'Batas bagi pusat\nbola kedua',red);ax.annotate('',(-1.88,.64),(-2.33,.64),arrowprops=dict(arrowstyle='->',color=red))
txt(3.88,-.32,'Pusat bola\nkedua',green);ax.annotate('',(2.08,-.04),(3.2,-.27),arrowprops=dict(arrowstyle='->',color=green))
txt(0,-.47,'1','white',weight='bold');txt(2,-.47,'2',ink,weight='bold')
ax.set(xlim=(-4.6,5.1),ylim=(-2.15,2.25));save('ruang')
setup(h=2.4)
for y,v in [(1,40),(0,100*.02/1.22)]:
 ax.barh(y,v,color=red,height=.52);ax.barh(y,100-v,left=v,color=green,height=.52)
 txt((100+v)/2,y,['Uap  98,36%','Uap  60%'][y],'white',weight='bold')
txt(20,1,'Cair  40%','white',weight='bold')
ax.annotate('Cair  1,64%',(.82,.05),(6,.37),color=red,arrowprops=dict(arrowstyle='->',color=red))
ax.set(xlim=(0,100),ylim=(-.48,1.5),yticks=[0,1],yticklabels=['Volume','Jumlah zat'],xlabel='Bagian dari keseluruhan (%)');save('fraksi')
setup('Volume molar (L/mol)','Suhu (K)')
for j,t in enumerate([280,290,300,303,304]):
 a,b=[1000/P('Dmolar','T',t,'Q',q,'CO2') for q in (0,1)]
 ax.plot([a,b],[t]*2,color=ink,lw=1.1)
 for v,c,s in [(a,green,'Cair'),(b,red,'Uap')]:ax.plot(v,t,'o',color=c,label=s if j==0 else None)
ax.set(ylim=(278,306),yticks=[280,290,300,304],xlim=(.025,.38));ax.legend(frameon=False,ncol=2,loc='upper right')
ax.annotate('303 K',(.13,303),(.18,302.5),arrowprops=dict(arrowstyle='-',color=ink))
save('jenuh')
setup('Suhu (K)','Galat tekanan (%)')
ref=np.array([38.738,49.254,59.318])
ax.axhspan(-1,1,facecolor=light);ax.axhline(0,lw=1,color=ink)
for vals,c,marker,s,off in [([38.956,48.839,58.520],green,'o','Redlich–Kwong',-1.6),([38.203,48.561,58.729],red,'s','Peng–Robinson',1.6)]:
 ys=100*(np.array(vals)/ref-1)
 for t,y in zip([300,350,400],ys):
  ax.vlines(t,0,y,color=c,lw=1,ls=':')
  ax.text(t+3,y,f'{y:+.3f}'.replace('.',',').replace('-','−'),color=c,ha='left',va='center')
 ax.plot([300,350,400],ys,ls='none',marker=marker,color=c,label=s,ms=7)
ax.set(xticks=[300,350,400],xlim=(282,426),ylim=(-1.86,1.2));ax.legend(loc='upper right',frameon=False,fontsize=10)
save('residu')
setup('Tekanan (bar)','Massa jenis (g/L)')
p=np.linspace(80,120,161);rho=P('D','T',313.15,'P',p*1e5,'CO2')
ax.plot(p,rho,color=green,lw=2.4,label='Acuan')
ax.plot(p,p*44.01/.08314/313.15,ls='--',color=ink,label='Ideal')
for x,y in zip(p[::40],rho[::40]):
 ax.plot(x,y,'o',color=red);txt(x,y+45,('%.1f'%y).replace('.',','),red)
ax.set(xlim=(77,123),ylim=(90,830),xticks=p[::40]);ax.legend(loc='center right',frameon=False)
save('rapat')
for p in folder.glob('*.png'):
 img=Image.open(p)
 if img.mode=='P' and p.name=='energi-gaya.png':continue
 im=img.convert('RGBA')
 bg=Image.new('RGB',im.size,'white');bg.paste(im,mask=im.getchannel('A'))
 bg.quantize(96).save(p,optimize=True)
