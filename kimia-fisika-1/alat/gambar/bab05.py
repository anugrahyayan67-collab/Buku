"""Sketsa dan hitungan asli Bab 5. Jalankan dari lokasi mana pun."""
from pathlib import Path
import numpy as np, matplotlib as mpl
mpl.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle,Circle
from matplotlib.ticker import FuncFormatter
from PIL import Image
import io
folder=Path(__file__).resolve().parents[2]/'bab05'/'fig';folder.mkdir(exist_ok=True,parents=True)
D,R,S,G,L,P='#3d1418','#b4442b','#f4a261','#e9b949','#faead7','#fff9ef'
plt.rcParams.update({'font.family':'Liberation Sans','font.size':11,'text.color':D,'axes.labelcolor':D,'axes.edgecolor':D,'xtick.color':D,'ytick.color':D,'axes.spines.top':False,'axes.spines.right':False,'mathtext.fontset':'dejavusans','axes.titleweight':'bold','axes.titlecolor':R})
def save(k):
 b=io.BytesIO();plt.savefig(b,format='png',dpi=220,bbox_inches='tight',pad_inches=.07)
 Image.open(b).convert('RGB').quantize(30,dither=Image.Dither.NONE).save(folder/(k+'.png'),optimize=True,dpi=(220,220));plt.close()
def canvas(h):
 global a
 fig,a=plt.subplots(figsize=(8,h*.8));fig.subplots_adjust(0,0,1,1);a.set(xlim=(0,10),ylim=(0,h),aspect='equal');a.axis('off')
def txt(x,y,s,c=D,z=11,b=False):
 a.text(x,y,s,color=c,weight='bold' if b else 'normal',size=z,va='center',ha='center')
def ln(x,y,X,Y,c=D,w=1.6,ls='-'):a.plot([x,X],[y,Y],c=c,lw=w,ls=ls)
def arr(x,y,X,Y,c=R,w=1.8,k='-|>'):
 a.annotate('',(X,Y),(x,y),arrowprops={'arrowstyle':k,'color':c,'lw':w,'mutation_scale':13,'shrinkA':0,'shrinkB':0})
def rec(x,y,w,h,c=L,e=D,ls='-',lw=1.3,ht=None):a.add_patch(Rectangle((x,y),w,h,fc=c,ec=e,ls=ls,lw=lw,hatch=ht))
def ball(x,y,r=.07,c=R):a.add_patch(Circle((x,y),r,fc=c,ec=D,lw=.6,zorder=4))
def cyl(x,y,w,h,H):
 rec(x-w/2,y,w,h,L,'none');ln(x-w/2,y,x+w/2,y);rec(x-w/2,y+h,w,.10,D,D)
 for i in [-1,1]:ln(x+i*w/2,y,x+i*w/2,y+H)
canvas(5.3)
for x,t in zip([3.3,5.9,8.5],['Awal  ·  10 L','Saat 12 L','Akhir  ·  20 L']):txt(x,5.01,t,R,12,True)
for y,lab,row in [(2.65,'Sekaligus',[6,3,3]),(.26,'Dua tahap',[6,4,3])]:
 txt(.99,y+.84,lab,D,12,True)
 for x,h,n in zip([3.3,5.9,8.5],[.75,.90,1.50],row):
  cyl(x,y,1.78,h,1.72)
  for j in range(n):rec(x-n*.129+j*.258,y+h+.11,.238,.28,G)
  for u in range(1,5):ln(x-.89,y+.375*u,x-.79,y+.375*u)
  txt(x,y+h/2,'Beban '+str(n),D,10)
ln(.2,2.45,9.75,2.45,S,.9,':')
save('foto')
canvas(3.6)
for i,x in enumerate([1,3.55,6.38,8.92]):
 y=1.28 if i==1 else .46
 rec(x-.86,y,1.72,1.38)
 for u,v,dx,dy in [(-.38,.37,.44,.26),(.43,.37,-.12,.46),(-.18,1.03,-.41,-.22)]:
  f=1 if i<3 else 1.4;ball(x+u,y+v);arr(x+u,y+v,x+u+f*dx,y+v+f*dy,R,1.2)
 ball(x,y+.69,.065,D);txt(x,.17,['Meja','Rak','Sebelum','Sesudah'][i],D,10)
arr(1.97,1.15,2.61,1.97,D);arr(7.36,1.15,7.94,1.15,D)
txt(2.27,3.21,'Seluruh wadah diangkat',R,12,True);txt(7.6,3.21,'Gas dihangatkan',R,12,True)
save('gerak')
canvas(3.6)
for x,h in [(2.1,1.07),(6.66,1.98)]:
 cyl(x,.21,2.66,h,2.67);rec(x-.42,h+.34,.84,.47,G);txt(x,h+.57,'M',D,11,True)
 for d in [-1,1]:arr(x+d*.94,h+1,x+d*.94,h+.39)
 txt(x,.68,'Gas',D,12,True)
txt(2.1,3.26,'Tekanan udara dan berat',R,12,True)
rec(5.33,1.28,2.66,.91,P,R,'-',1,'///');txt(6.66,1.73,'ΔV = A Δh',D,12,True);a.texts[-1].set_bbox(dict(fc=P,ec='none',pad=1.8))
ln(3.43,1.28,8.69,1.28,D,.9,'--');ln(7.99,2.19,8.69,2.19,D,.9,'--');arr(8.52,1.29,8.52,2.18,R,1.6,'<->');txt(9.12,1.76,'Δh')
arr(.77,.1,3.43,.1,D,1,'<->');txt(2.1,.35,'Luas muka A',D,10)
save('gaya')
canvas(2.65);rec(3.61,.24,2.77,2.12,P,D,'--',2)
txt(5,1.59,'Gas',D,15,True);txt(5,1.04,'ΔU = −25 J',D,12)
for x,s,t in [(1.6,'Dinding hangat','q = +15 J'),(8.4,'Beban naik','w = −40 J')]:
 txt(x,2.05,s,D,12,True);txt(x,.66,t,R,13,True)
arr(.75,1.34,4.05,1.34,R,3);arr(5.95,1.34,9.25,1.34,D,3)
save('tanda')
def axes(n=1,h=3.25):
 fig,axs=plt.subplots(1,n,figsize=(7.65,h),layout='constrained',squeeze=False)
 for ax in axs[0]:
  for axis in (ax.xaxis,ax.yaxis):axis.set_major_formatter(FuncFormatter(lambda x,pos:(f'{x:,.0f}'.replace(',',' ') if abs(x)>=1000 else f'{x:g}'.replace('.',','))))
  ax.grid(axis='y',color='#e6dacf',lw=.7);ax.set_axisbelow(True)
 return axs[0]
for k,pair in [('tangga',(1,2)),('pasir',(4,12))]:
 for a,n in zip(axes(2,3.15),pair):
  x=np.linspace(10,20,301);xx=np.linspace(10,20,n+1);y=24.942/xx
  a.stairs(y[1:],xx,edgecolor=R,lw=1.6,fill=True,facecolor=L)
  a.plot(x,24.942/x,'--',c=D,lw=1.7);a.scatter(xx,y,s=16,color=D,zorder=5)
  a.set(xlim=(9.72,20.28),ylim=(0,2.8),xticks=[10,12,15,18,20],yticks=[0,.5,1,1.5,2,2.5],xlabel='Volume (L)',title=str(n)+' tahap')
  if n==pair[0]:a.set_ylabel('Tekanan (bar)')
  txt(15,.54,f'{sum(y[1:]*np.diff(xx)*100):,.2f} J'.replace(',',' ').replace('.',','),D,12,True)
 save(k)
a,=axes();x=np.array([0,2]);a.set(xlim=(0,2.12),ylim=(0,1800),xlabel='Kenaikan suhu (K)',ylabel='Kalor masuk (J)',xticks=[0,.5,1,1.5,2])
for m,c,ls,mk in [(100,D,'-','o'),(200,R,'--','s')]:
 a.plot(x,m*4.184*x,c=c,ls=ls,lw=2.5,label=f'{m} g air');a.scatter([1,100/m],[m*4.184,418.4],marker=mk,color=c,zorder=4)
ln(1,0,1,836.8,D,1,':');ln(0,418.4,1,418.4,D,1,':');a.legend(frameon=False,loc='upper left')
save('kapasitas')
canvas(3.9)
for x,lab in [(2.48,'Kalibrasi'),(7.53,'Saat reaksi')]:
 txt(x,3.65,lab,R,12,True);rec(x-2.13,.18,4.26,2.29,L,D,'--',1.8);txt(x,.56,'Penerima energi',D,11,True)
rec(1.66,2.83,1.64,.46,G);txt(2.48,3.06,'Sumber listrik',D,10)
for x in [2.07,2.89]:ln(x,2.83,x,1.78)
rec(1.70,1.15,1.56,.63,S);txt(2.48,1.46,'Hambatan',D,10,True)
arr(1.56,2.75,1.56,1.97);txt(1.04,2.18,'Kerja',R,10,True)
rec(6.59,1.02,1.88,1.12,'white',D,'--',1.8);rec(6.73,1.15,1.60,.86,P);txt(7.53,1.57,'Kapsul',D,11,True)
for i in [-1,1]:arr(7.53+i*.85,1.58,7.53+i*1.73,1.58)
txt(7.53,2.99,'Kalor melalui dinding',D,11)
save('batas')
a,=axes(1,2.8)
for y,v in enumerate([1728.85,1454.95,1247.10]):
 a.barh(y,-v,color=D,height=.49);a.barh(y,v,color=G,edgecolor=D,height=.49)
 for i in [-1,1]:txt(i*v/2,y,('−' if i<0 else '+')+f'{v:,.2f}'.replace(',',' ').replace('.',','),'white' if i<0 else D,11,True)
a.axvline(0,c=D,lw=1);a.set_yticks([0,1,2],['Reversibel','Dua tahap','Satu tahap']);a.set_xticks([]);a.set(xlabel='Energi (J)',title='Kerja pada gas                        Kalor ke gas');a.grid(False)
save('neraca')
canvas(3.65)
for x,lab,h in [(2.42,'Volume tetap',1.23),(7.55,'Tekanan tetap',2.14)]:
 txt(x,3.38,lab,R,12,True)
 for z,l in [(x-1.17,1.23),(x+1.17,h)]:
  cyl(z,.51,1.61,l,2.42);txt(z,.24,'Awal' if z<x else 'Akhir')
  if x<5:ln(z-.98,l+.69,z+.98,l+.69,R,3)
  else:rec(z-.4,l+.62,.80,.3,G)
  txt(z,1.12,'T₁' if z<x else 'T₂',D,13,True)
 arr(x-.27,1.2,x+.27,1.2);ln(x-2,1.74,x+2,1.74,D,.8,':')
save('panas')
a,=axes();a.set(xlim=(8,22),ylim=(.52,2.51),xlabel='Volume (L)',ylabel='Tekanan (bar)',xticks=[10,12,14,16,18,20],yticks=[.5,1,1.5,2,2.5])
rec(10,1,10,1,P,'#e8bd96','-',1,'//');a.plot([10,10,20],[1,2,2],c=R,lw=2.6);a.plot([10,20,20],[1,1,2],c=D,lw=2.5,ls='--');ln(10,1,20,2,D,1.9,':')
a.scatter([10,20],[1,2],s=42,c=D,zorder=5)
for x,y,l,c in [(9.58,.87,'1',D),(20.42,2.16,'2',D),(15,2.18,'A',R),(15,.82,'B',D),(14.6,1.63,'C',D)]:txt(x,y,l,c,13,True)
save('jalur')
canvas(2.94)
for x,t in [(2.3,'Sebelum sekat dibuka'),(7.7,'Setelah setimbang')]:
 txt(x,2.67,t,R,12,True);rec(x-2.08,.19,4.16,2.03,P,D,'-',2.5)
 for j in range(5):
  for k in range(4):ball(x-1.87+(.4 if x<4 else .83)*j+(.16 if x>4 else 0)+.04*(-1)**k,.45+.48*k+.07*np.sin(j+k),.079)
ln(2.3,.19,2.3,2.22,D,2.5);txt(3.31,1.25,'Vakum',D,12,True);arr(4.61,1.22,5.39,1.22,D)
save('bebas')
a,=axes();x=np.linspace(1,2,181)
for g,c,st,l in [(1,D,'-','Isoterm'),(1.4,R,'--','Adiabat  γ = 1,40'),(5/3,'#926418',':','Adiabat  γ = 5/3')]:
 a.plot(x,x**(-g),lw=2.4,ls=st,c=c,label=l);a.scatter([2],[2**(-g)],color=c);txt(2.1,2**(-g),f'{2**(-g):.3f}'.replace('.',','),c,10,True)
a.set(xlim=(1,2.20),ylim=(.25,1.03),xticks=np.arange(1,2.01,.2),ylabel='Tekanan relatif  p/p₁',xlabel='Volume relatif  V/V₁');a.legend(frameon=False)
save('adiabat')
canvas(2.85)
for x,l in [(1.6,'Translasi'),(5,'Rotasi'),(8.4,'Getaran')]:
 txt(x,2.54,l,R,12,True);ln(x-.63,1.23,x+.63,1.23,D,3)
 for i in [-1,1]:
  z=x+i*.63;ball(z,1.23,.235,G)
  if x<8:arr(z,1.23,z,1.23+(.86 if x<4 else i*.86),R)
  else:arr(z,1.23,z+i*.76,1.23,R)
 if x==5:ball(x,1.23,.065,D)
save('mode')
a,=axes();x=np.linspace(.001,14,400);f=lambda x:(x/(2*np.sinh(x/2)))**2
a.plot(x,f(x),c=D,lw=2.5);a.set(xlim=(0,14),ylim=(-.04,1.06),xlabel=r'Jarak tingkat relatif  $x = hν / (k_B T)$',ylabel='Sumbangan satu mode / R')
for v,m,l in [(560,'o','Cl₂'),(2359,'s','N₂')]:
 x=v*1.4388/298.15;a.scatter([x],[f(x)],marker=m,color=R,zorder=4);ln(x,0,x,f(x),R,1,':');txt(x+1.12,f(x)+.125,l,R,12,True)
save('getar')
