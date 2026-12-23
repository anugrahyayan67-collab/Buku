"""Gambar Bab 3. Data dan geometri tersedia di sini. Jalankan dengan python -B alat/gambar/bab03.py."""
import matplotlib as mpl
mpl.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, Rectangle, FancyArrowPatch
from matplotlib.ticker import FuncFormatter
from PIL import Image
from pathlib import Path
import numpy as np
import io
out=Path(__file__).resolve().parents[2]/'bab03'/'fig';out.mkdir(exist_ok=True)
k='#3d1418';r='#b4442b';t='#13675d';o='#e9b949';g='#f4a261';bg='#fcf1e3'
plt.rcParams.update({'font.family':['Liberation Sans','DejaVu Sans'],'font.size':10.5,'text.color':k,'axes.labelcolor':k,'axes.edgecolor':k,'xtick.color':k,'ytick.color':k,'axes.spines.right':False,'axes.spines.top':False,'legend.frameon':False})
def start(n=1,h=2.65,blank=False):
 global fig,ax
 fig,axs=plt.subplots(1,n,figsize=(7.3,h),squeeze=False,layout='constrained')
 for a in axs[0]:
  for axis in (a.xaxis,a.yaxis):axis.set_major_formatter(FuncFormatter(lambda x,i:('%g'%x).replace('.',',')))
  if blank:a.axis('off')
  else:a.grid(axis='y',color='#eae1da',lw=.6);a.set_axisbelow(True)
 ax=axs[0,0]
 return axs[0]
def save(s):
 b=io.BytesIO();fig.savefig(b,dpi=220,pad_inches=.05,bbox_inches='tight')
 img=Image.open(b).convert('RGB').quantize(colors=64);img.save(out/(s+'.png'),optimize=True,bits=8);plt.close(fig)
def arrow(a,x,y,u,v,c=k,sty='-|>',lw=2,ls='solid'):
 a.add_patch(FancyArrowPatch((x,y),(u,v),arrowstyle=sty,color=c,lw=lw,linestyle=ls,mutation_scale=13,shrinkA=0,shrinkB=0))
def label(a,x,y,s,c=k,sz=11,ha='center'):
 a.text(x,y,s,color=c,ha=ha,va='center',size=sz,weight='bold')
def box(a,x,y,w,h,fc=bg):a.add_patch(Rectangle((x,y),w,h,fc=fc,ec=k,lw=1.1))
start(h=3,blank=True);ax.set(xlim=(0,12),ylim=(0,6));ax.set_aspect('equal')
box(ax,7.5,.35,.27,5.3);label(ax,9.65,5.1,'Dinding kanan')
for y,z,u,v,c in [(.68,3,5.74,7.48,r),(3,5.32,7.48,5.74,t)]:
 arrow(ax,u,y,v,z,c,lw=2.7)
 arrow(ax,u,y,v,y,c,lw=1.3,ls='dashed');arrow(ax,v,y,v,z,c,lw=1.3,ls='dashed')
label(ax,6.61,.33,'+300',r);label(ax,6.60,2.63,'−300',t)
label(ax,8.4,1.86,'+400',r);label(ax,4.87,4.19,'+400',t)
label(ax,3.52,1.43,'Datang   500',r);label(ax,4.13,5.57,'Pergi   500',t)
arrow(ax,7.8,3,10.6,3);label(ax,9.63,3.41,'Impuls dinding')
arrow(ax,.7,2.6,2.25,2.6);arrow(ax,.7,2.6,.7,4.4);label(ax,2.53,2.6,'+x');label(ax,.7,4.73,'+y')
save('pantul')
start();ax.bar([.15,.46,.81],[2,3,1],width=.1,color=[r,t,g],edgecolor=k)
ax.axhline(.6,ls='--',lw=1.5,c=k);label(ax,.63,.89,'Rata-rata 0,60',k,10)
ax.set(xlim=(0,1),ylim=(0,3.35),xlabel='Waktu (µs)',ylabel='Gaya (10⁻¹⁶ N)')
save('pulsa')
a,b=start(2,2.85);a.axis('off');a.set(xlim=(0,6),ylim=(0,5))
box(a,.5,.85,5,3.78)
arrow(a,5.48,1.25,.52,2.69,r);arrow(a,.52,2.69,5.48,4.13,t)
for x,y,l in [(5.5,1.25,'A'),(.5,2.69,'B'),(5.5,4.13,'C')]:
 a.plot(x,y,'o',color=k);label(a,x+(.29 if x>2 else -.29),y,l)
arrow(a,.5,.52,5.5,.52,k,'<->',1);label(a,3,.22,'L')
b.plot([0,1,2],[1,0,1],'-o',color=t,lw=2)
b.set(xlim=(-.12,2.12),ylim=(-.19,1.26),ylabel='Posisi x',xlabel='Waktu sejak A')
b.set_xticks([0,1,2],['0','L / |vₓ|','2L / |vₓ|']);b.set_yticks([0,1],['0','L'])
for x,y,l in [(0,1.14,'A'),(1,.15,'B'),(2,1.14,'C')]:label(b,x,y,l)
save('kembali')
start(h=2.8)
ratio=np.sqrt(28.02/4.003)
for j,vals in enumerate([[1/ratio,ratio,1],[1,1,1]]):
 x=np.arange(3)+(j-.5)*.33
 ax.bar(x,vals,width=.31,color=[t,g][j],ec=k,label=['He','N₂'][j],hatch=['','//'][j])
 for u,v in zip(x,vals):label(ax,u,v+.15,('%.2f'%v).replace('.',','),sz=10)
ax.set_xticks(range(3),['Impuls khas','Kunjungan per detik','Gaya rata-rata']);ax.set(ylim=(0,3.2),ylabel='Rasio terhadap N₂');ax.legend(ncol=2)
save('imbang')
a,b=start(2,2.83)
a.bar(range(4),[20,30,40,10],color=[g,t,r,g],ec=k)
a.set_xticks(range(4),['I','II','III','IV']);a.set(ylabel='Jumlah partikel',xlabel='Kelas kelajuan',ylim=(0,45))
b.bar([0,200,300,600],[1,3,4/3,.5],width=[200,100,300,200],align='edge',ec=k,color=[g,t,r,g])
for x,y,l in [(100,.5,'I'),(250,1.5,'II'),(450,.65,'III'),(700,.25,'IV')]:label(b,x,y,l,'white' if l in ['II','III'] else k)
b.set(xlim=(0,800),ylim=(0,3.3),ylabel='Kerapatan (10⁻³ s m⁻¹)',xlabel='Kelajuan (m s⁻¹)');b.set_xticks([0,200,300,600,800]);save('kelas')
def mb(v,M,T):
 a=M/1000/(2*8.314*T);return 4000*a**1.5/np.sqrt(np.pi)*v**2*np.exp(-a*v*v)
def base(a,m=1600,h=2.3):
 a.set(xlim=(0,m),ylim=(0,h),xlabel='Kelajuan (m s⁻¹)',ylabel='Kerapatan (10⁻³ s m⁻¹)')
v=np.arange(0,3001,2)
for a,T,c in zip(start(2,2.9),[300,600],[t,r]):
 f=mb(v,28,T);a.plot(v,f,color=c,lw=2)
 a.fill_between(v,0,f,where=(v>=400)&(v<=500),color=g,hatch='///',ec=k,lw=.5)
 base(a);a.set_xticks([0,400,800,1200,1600]);label(a,1120,1.92,str(T)+' K',c)
 label(a,1110,1.55,'19,33%' if T==300 else '12,11%')
save('arsir')
start(h=2.88);base(ax,1300,2.47);ax.plot(v,mb(v,32,300),color=k,lw=2)
for s,y,c,ls,txt in [(394.826,2.24,r,'--','Puncak    395'),(445.513,1.9,t,':','Rata-rata    446'),(483.561,1.56,k,'-.','Akar rata-rata kuadrat    484')]:
 ax.vlines(s,0,y,color=c,ls=ls,lw=1.7);ax.plot([s,692],[y,y],color=c,ls=ls,lw=1)
 label(ax,707,y,txt,c,10,'left')
save('tiga')
a,b=start(2,2.95)
for ax1,labels,Ms,Ts in [(a,['100 K','300 K','1 000 K'],[28]*3,[100,300,1000]),(b,['CO₂','N₂','Ne','He'],[44,28,20.18,4],[298]*4)]:
 for lbl,M,T,c,ls in zip(labels,Ms,Ts,[k,r,t,'#bc7600'],['-','--','-.',':']):
  ax1.plot(v,mb(v,M,T),ls,color=c,label=lbl,lw=1.9)
 base(ax1,2800,3.65 if ax1==a else 2.72);ax1.legend(fontsize=9)
 ax1.set_xticks([0,800,1600,2400])
save('pergeseran')
a,b=start(2,2.65,True)
for ax1 in [a,b]:ax1.set_aspect('equal');ax1.set(xlim=(0,6.4),ylim=(0,4.7))
for x,c in [(2.1,g),(4.1,'#bae0d5')]:
 a.add_patch(Circle((x,2.1),1,ec=k,fc=c));a.plot(x,2.1,'o',c=k,ms=4)
 a.plot([x,x],[2.1,3.6],':',c=k)
arrow(a,2.1,3.55,4.1,3.55,k,'<->',1.2);label(a,3.1,4.04,'r + r = d')
arrow(a,2.1,2.1,3.1,2.1);label(a,2.56,1.73,'r');label(a,3.1,.36,'Dua bola')
b.add_patch(Circle((4.32,2.6),1.32,ec=t,fc=bg,ls='--',lw=1.5))
arrow(b,.26,3.1,3.1,3.1,r);arrow(b,.26,.91,5.99,.91,t)
arrow(b,4.32,2.6,5.64,2.6,k,'<->',1.4);label(b,5,3.0,'d')
b.plot(4.32,2.6,'o',color=k);label(b,1.51,3.58,'Mengenai',r,10);label(b,1.51,1.38,'Lolos',t,10)
label(b,3.2,.36,'Sasaran efektif');save('sasaran')
start(h=2.48,blank=True);ax.set(xlim=(0,12),ylim=(-.2,4.4))
box(ax,1.75,1.08,8.64,2.18);ax.plot([1.75,10.39],[2.17]*2,ls='--',color=k)
arrow(ax,1.75,2.17,3.26,2.17,r)
for x,y in [(3.67,1.6),(5,2.85),(6.92,2.1),(9,1.35),(3.3,.54),(7.4,3.83),(5.81,.61)]:
 ax.plot(x,y,'o',mfc=t if 1.08<y<3.26 else 'white',mec=t,ms=8)
arrow(ax,1.1,1.08,1.1,3.26,k,'<->',1.4);label(ax,.6,2.17,'2d')
arrow(ax,1.75,3.64,10.39,3.64,k,'<->',1.4);label(ax,5.1,4.05,'Jarak relatif ℓ')
label(ax,9,.48,'Luas ujung  πd²',k,10);save('sapuan')
rng=np.random.default_rng(17)
ang=rng.uniform(0,2*np.pi,70);path=np.vstack([[0,0],np.cumsum(np.c_[np.cos(ang),np.sin(ang)],axis=0)])
ar=start(2,3.05);p2=path+np.c_[np.linspace(0,12,71),np.zeros(71)]
xmin=min(path[:,0].min(),p2[:,0].min())-1;xmax=max(path[:,0].max(),p2[:,0].max())+1
for a,X,nam in zip(ar,[path,p2],['Udara diam','Aliran ke kanan']):
 a.plot(*X.T,color=t,lw=1.24);a.plot(0,0,'o',mfc='white',mec=k,ms=8,zorder=5)
 arrow(a,0,0,*X[-1],r,lw=1.8);a.plot(*X[-1],'s',color=k,ms=5)
 a.set(xlim=(xmin,xmax),ylim=(path[:,1].min()-1,path[:,1].max()+1),xlabel='x (satuan langkah)',ylabel='y',title=nam);a.set_aspect('equal',adjustable='box')
save('jejak')
x=np.linspace(-8,12,800)
for a,u,title in zip(start(2,3),[0,1.5],['Tanpa aliran','Dengan aliran']):
 for n,c in [(1,t),(4,r)]:
  den=np.exp(-(x-u*n)**2/(2*n))/np.sqrt(2*np.pi*n)
  a.plot(x,den,color=c,lw=2,label='t' if n==1 else '4t');a.vlines(u*n,0,den.max(),colors=c,ls='--')
 a.set(ylim=(0,.46),xlim=(-7,12),xlabel='Posisi (cm)',ylabel='Kerapatan (cm⁻¹)',title=title);a.legend(fontsize=9)
save('sebar')
for j,a in enumerate(start(2,2.7,True)):
 a.set(xlim=(0,10),ylim=(0,7));h=[.36,2.7][j]
 for y in [0,3+h/2]:box(a,5.3,y,.25,3-h/2,fc=g)
 label(a,5.2,6.53,['Bukaan jauh di bawah λ','Bukaan lebar terhadap λ'][j],sz=10)
 if not j:
  for y,z in [(1.8,4),(3.2,2.83),(4.68,1.6)]:
   arrow(a,.75,y,5.41,3,t,lw=1.5);arrow(a,5.41,3,9.4,3+(3-y)*3.99/4.66,r,lw=1.5)
 else:
  for dy in [-.75,0,.71]:
   xx=np.linspace(.55,9.4,22);yy=3+dy+rng.normal(0,.27,len(xx))
   a.plot(xx,yy,'-o',c=t if dy else r,lw=1.1,ms=2.6)
save('bukaan')
