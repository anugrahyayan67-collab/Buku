"""Gambar asli Bab 2. Data ilustratif sesuai bab02. Jalankan dengan python -B alat/gambar/bab02_09.py."""
from pathlib import Path
import matplotlib as mpl
mpl.use('Agg')
from matplotlib import pyplot as plt
from matplotlib.patches import Rectangle
from matplotlib.ticker import FuncFormatter
from PIL import Image
from io import BytesIO
import numpy as np
out=Path(__file__).resolve().parents[2]/'bab02'/'fig'
ink='#3d1418';clay='#b4442b';teal='#17675f';gold='#f4a261';light='#fff6e9'
plt.rcParams.update({'font.family':'Liberation Sans','font.size':11,'text.color':ink,'axes.labelcolor':ink,'axes.edgecolor':ink,'xtick.color':ink,'ytick.color':ink,'axes.spines.right':False,'axes.spines.top':False})
def chart(size,y=False):
 global fig,ax
 fig,ax=plt.subplots(figsize=size)
 for t in [ax.xaxis,ax.yaxis]: t.set_major_formatter(FuncFormatter(lambda v,pos:('%g'%v).replace('.',',')))
 ax.set_axisbelow(True)
 if y:ax.grid(axis='y',color='#e9e2d9')
def save(name):
 b=BytesIO();fig.savefig(b,dpi=220,bbox_inches='tight',pad_inches=.12)
 im=Image.open(b).convert('RGB').quantize(colors=120)
 im.save(out/(name+'.png'),optimize=True);plt.close(fig)
def txt(x,y,s,c=ink,ha='center',sz=11):
 ax.text(x,y,s,color=c,ha=ha,va='center',size=sz,weight='bold')
chart((7,2.55));ax.set_xlim(3.65,4.3);ax.set_ylim(-.47,3.55)
ax.set_yticks([3,2,1,0],['1,60 L   Prediksi','Bacaan','1,50 L   Prediksi','Bacaan'])
for j,(a,b) in enumerate([(4.17,4.23),(3.96,4.04),(3.74,3.8),(3.7125,3.7875)]):
 k=teal if j%2 else clay
 ax.errorbar((a+b)/2,j,xerr=(b-a)/2,color=k,fmt='o' if j%2 else 's',capsize=7,lw=2.5)
ax.axhline(1.5,color='#ddd2c1',lw=1)
ax.axvspan(3.74,3.7875,ymin=.62,ymax=1,color=gold,alpha=.19)
ax.annotate('',xy=(4.17,.46),xytext=(4.04,.46),arrowprops={'arrowstyle':'<->','color':ink})
txt(4.105,.91,'0,13 bar',sz=10);ax.set_xlabel('Tekanan absolut (bar)')
ax.grid(axis='x',color='#e9e2d9');save('selang-boyle')
chart((7.1,2.52));ax.set_xlim(0,12);ax.set_ylim(-.6,3.9);ax.set_aspect('equal');ax.axis('off')
for j in range(2):
 x=6.2*j+.22
 ax.add_patch(Rectangle((x,0),5.38,2.75,fc=light,ec=ink,lw=1.5))
 txt(x+2.69,3.34,['Helium  ·  He','Nitrogen  ·  N₂'][j],sz=13)
 for i,(u,v) in enumerate([(.67,.73),(1.95,.51),(3.36,1.02),(4.61,.51),(.96,1.95),(2.32,1.66),(3.6,2.15),(4.77,1.84)]):
  if not j:ax.plot(x+u,v,'o',color=teal,ms=12)
  else:
   angle=i*1.12;du=.17*np.cos(angle);dv=.17*np.sin(angle)
   ax.plot([x+u-du,x+u+du],[v-dv,v+dv],'-o',color=clay,ms=9,lw=2)
 txt(x+2.69,-.45,['8 partikel  ·  8 atom','8 partikel  ·  16 atom'][j])
save('jumlah-partikel')
chart((7.05,3.1),True)
p=np.array([4.2,4.13,4.06,4.02,4]);t=[0,15,30,60,120]
ax.plot(t,p,'o-',color=clay,label='Bacaan alat',lw=2)
ax.plot(t,p*300/[315,309,305,301,300],'s--',color=teal,mfc='none',ms=9,mew=1.7,label='Setara pada 300 K')
ax.set_xticks([0,15,30,60,90,120]);ax.set_ylim(3.962,4.23);ax.legend(frameon=False)
ax.set_ylabel('Tekanan absolut (bar)');ax.set_xlabel('Waktu sejak piston dikunci (s)');save('ulang')
chart((6.44,3.15),True)
ax.plot([.2,1],[125.112,125.561],color=teal,lw=2)
ax.plot([.2,1,1],[125.112,125.112,125.561],'--',color=clay)
ax.plot([.2,.6,1],[125.112,125.337,125.561],'o',color=ink,ms=7)
txt(.59,125.066,'0,800 bar',clay);txt(.855,125.30,'0,449 g',clay)
ax.set_ylim(125.02,125.61);ax.set_xlim(.12,1.08)
ax.set_xticks([.2,.4,.6,.8,1]);ax.set_xlabel('Tekanan absolut (bar)');ax.set_ylabel('Massa labu dan gas (g)')
save('dua-timbang')
chart((7.25,3.34));ax.set_xlim(-2.6,12);ax.set_ylim(-.32,6.49);ax.axis('off')
for j,(title,vol,num,pt,po) in enumerate([('Awal',1,10,'1,00','0,200'),('A   Terkunci',1,20,'2,00','0,200'),('B   Bebas',2,20,'1,00','0,100')]):
 y=4.4-j*2
 txt(-2.55,y+.64,title,ha='left')
 ax.add_patch(Rectangle((0,y),4*vol,1.36,fc=light,ec=ink))
 ax.plot([vol*4]*2,[y,y+1.36],lw=4,color=ink)
 for i in range(num):
  cols=5 if vol==1 else 10
  x=(i%cols+.5)*vol*4/cols;v=y+(i//cols+.5)*1.36/(num//cols)
  if i in (1,num-2):ax.plot(x,v,'o',color=teal,ms=6.4)
  else:ax.plot(x,v,'x',color=clay,ms=5.5,mew=1.3)
 txt(9,y+.64,pt);txt(11,y+.64,po,teal)
txt(9,6.25,'Total (bar)',sz=10);txt(11,6.25,'O₂ (bar)',teal,sz=10)
ax.plot(.15,6.25,'o',color=teal);txt(.48,6.25,'Oksigen',teal,'left')
ax.plot(3.25,6.25,'x',color=clay,mew=1.6);txt(3.55,6.25,'Nitrogen',clay,'left')
save('pengenceran')
chart((7.1,2.63));ax.set_xlim(99.1,103.6);ax.set_ylim(-.34,2.6)
ax.set_yticks([]);ax.spines['left'].set_visible(False);ax.set_xticks([99.5,100,100.5,101,101.5,102,102.5,103,103.5])
for i,(x,z) in enumerate([(100,102.934),(102.934,99.764)]):
 y=1.74-i*1.39;k=[teal,clay][i];ax.plot(x,y,'o',color=k)
 ax.annotate('',xy=(z,y),xytext=(x,y),arrowprops={'arrowstyle':'-|>','color':k,'lw':2.1})
 txt((z+x)/2,y+.26,['Kolom air   +2,934 kPa','Uap air   −3,17 kPa'][i],k)
ax.vlines([100,99.764,102.934],[-.32,-.32,.35],[1.74,.35,1.74],ls=':',colors=ink,lw=1)
txt(99.87,2.22,'Udara luar');txt(102.934,2.22,'Gas total');txt(99.68,.86,'Gas X')
ax.set_xlabel('Tekanan absolut (kPa)');save('dua-koreksi')
