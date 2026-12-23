"""Ilustrasi Bab 1. Jalankan dari direktori mana saja dengan Python, NumPy, Matplotlib, Pillow."""
from pathlib import Path
import matplotlib as mpl
mpl.use('Agg')
from matplotlib import pyplot as plt
from matplotlib.patches import Rectangle, FancyBboxPatch, Circle, Polygon
from matplotlib.ticker import FuncFormatter
from PIL import Image
import numpy as np
root=Path(__file__).resolve().parents[2]/'bab01'/'fig'
ink='#401921'; sea='#12665f';brick='#b54024'; sand='#f7cd93'; pale='#fdf3e5'; water='#c6e6dd'; gray='#715b58'
mpl.rcParams.update({'font.family':'Liberation Sans','axes.spines.top':False,'axes.spines.right':False,'axes.labelcolor':ink,'xtick.color':ink,'ytick.color':ink,'axes.edgecolor':ink,'text.color':ink,'font.size':11,'axes.titleweight':'bold','axes.titlesize':11.5,'axes.titlelocation':'left','axes.labelpad':5,'axes.axisbelow':True})
def save(f,n):
 dst=root/(n+'.png')
 f.savefig(dst,dpi=245,bbox_inches='tight',pad_inches=.075,facecolor='white')
 with Image.open(dst) as im:
  pic=im.convert('RGB').quantize(colors=96,method=0,dither=Image.Dither.NONE)
 pic.save(dst,optimize=True)
 plt.close(f)
def graph(w,h,cols=1):
 f,ax=plt.subplots(1,cols,figsize=(w,h),layout='constrained')
 for a in np.atleast_1d(ax):
  a.grid(axis='y',color='#e4d8d3',lw=.6)
  for z in (a.xaxis,a.yaxis):
   z.set_major_formatter(FuncFormatter(lambda t,_:f'{t:g}'.replace('-', '−').replace('.',',')))
 return f,ax
def canvas(h):
 f,a=plt.subplots(figsize=(7.4,h*.74));a.set(xlim=(0,10),ylim=(0,h),aspect='equal');a.axis('off');return f,a
def label(x,y,s,c=ink,size=11,bold=False,ha='center'):
 a.text(x,y,s,c=c,va='center',ha=ha,fontsize=size,fontweight='bold' if bold else 'normal')
def arrow(p,q,col,r=0):
 a.annotate('',xy=q,xytext=p,arrowprops={'arrowstyle':'-|>','lw':1.45,'color':col,'connectionstyle':f'arc3,rad={r}'})
f,a=canvas(4.25)
for n in [0,1]:
 x=2.45+5.1*n
 label(x,4.06,['Sistem A    Air cair dalam gelas','Sistem B    Seluruh isi bejana'][n],ink,11.5,True)
 a.add_patch(FancyBboxPatch((x-2,.61),4,2.93,boxstyle='round,pad=0,rounding_size=.16',lw=1.6,fc='#fcfaf7',ec=ink))
 a.add_patch(Rectangle((x-2.1,3.49),4.2,.2,ec=ink,fc='#e4d7c9'))
 a.add_patch(Rectangle((x-1.63,.85),1.82,1.12,fc=water))
 a.plot([x-1.63,x-1.63,x+.19,x+.19],[2.49,.85,.85,2.49],c=ink,lw=1.7)
 a.plot([x-1.63,x+.19],[1.97,1.97],c=sea,lw=1.2)
 label(x-.71,1.35,'air cair',sea,10,True)
 for u in [x+.63,x+1.18,x+1.52]:
  a.add_patch(Polygon([[u-.10,3.39],[u+.10,3.39],[u+.08,3.29],[u,3.22],[u-.08,3.29]],fc=sea))
 label(x+1.06,2.99,'tetes',sea,9.5)
 label(x+1.03,1.91,'udara\ndan uap',gray,10)
 arrow((x-1.10,1.67),(x-1.18,2.94),sea,.15)
 arrow((x-.48,1.68),(x+.82,3.30),sea,-.36)
 rect=(x-1.86,.73,3.72,2.745) if n else (x-1.59,.9,1.74,1.05)
 a.add_patch(Rectangle(rect[:2],*rect[2:],lw=1.8,ec=brick,fc='none',ls=(0,(4,2))))
 label(x,.25,['Uap melewati batas.','Uap tetap di dalam batas.'][n],brick,10.5,True)
save(f,'batas-air')
f,a=canvas(2.65)
label(2.53,2.38,'Massa gas',ink,12,True);label(7.14,2.38,'Banyaknya molekul',ink,12,True)
for i,(s,c,n) in enumerate([('N₂',sea,8),('O₂',brick,7)]):
 y=1.65-.98*i
 label(.33,y,s,c,13,True)
 a.add_patch(Rectangle((.75,y-.27),3.42,.54,fc=c))
 label(2.45,y,'2,80 g','white',11,True)
 for j in range(n):
  for dx in [-.095,.095]:
   a.add_patch(Circle((4.77+j*.515+dx,y),.12,fc=c,ec='white',lw=.7))
 label(9.36,y,f'{n} bagian',c,10,True)
a.plot([4.39,4.39],[.13,2.55],color='#bbac9c',lw=.8)
save(f,'dua-gas')
f,a=canvas(3.02)
for i,(s,t,e,c) in enumerate([('Air','41 °C','turun 1 K',brick),('Sensor','20 °C','naik 20 K',sea)]):
 y=2.1-i*1.4
 label(.15,y,s,c,12,True,'left')
 a.add_patch(FancyBboxPatch((1.36,y-.33),1.69,.66,fc=pale,ec=c,boxstyle='round,pad=.03,rounding_size=.1'))
 label(2.205,y,t,c,12,True)
 arrow((3.12,y),(7.25,1.4+(.12 if i==0 else -.12)),c)
 label(5.17,y+.12*(-1)**i,e,c,11,True)
label(2.18,2.79,'Sebelum kontak',ink,11,True)
label(8.49,2.79,'Setelah setimbang',ink,11,True)
a.add_patch(FancyBboxPatch((7.38,.93),2.19,.95,fc=water,ec=sea,boxstyle='round,pad=.03,rounding_size=.12'))
label(8.47,1.41,'40 °C',ink,14,True)
label(5.2,.065,'Air melepas 40 J. Sensor menerima 40 J.',gray,10.5)
save(f,'sensor-kalor')
f,axes=graph(7.65,3.05,2);a=axes[0]
a.set(title='A   Isian gas tetap',xlabel='Suhu (K)',ylabel='Tekanan absolut (kPa)',xticks=[0,100,200,300],yticks=[0,10,20,30],xlim=(-9,370),ylim=(-1,39))
a.plot([0,250],[0,25],c=brick,ls='--');a.plot([250,300,350],[25,30,35],'-o',c=brick,lw=2.2)
a.annotate('0 K',xy=(0,0),xytext=(35,11),arrowprops=dict(arrowstyle='->',color=ink),weight='bold')
a=axes[1]
a.set(title='B   Suhu penangas tetap',xlabel='Tekanan acuan (kPa)',ylabel='Taksiran suhu (K)',xticks=[0,10,20,30],yticks=[370.50,370.54,370.58,370.62],xlim=(-1,32),ylim=(370.49,370.635))
a.yaxis.set_major_formatter(FuncFormatter(lambda x,_:f'{x:.2f}'.replace('.',',')))
a.plot([0,10],[370.50,370.54],c=sea,ls='--')
a.plot([10,20,30],[370.54,370.58,370.62],'-s',c=sea,lw=2.2)
a.annotate('370,50 K',xy=(0,370.50),xytext=(2,370.582),arrowprops=dict(arrowstyle='->',color=ink),weight='bold')
save(f,'dua-garis')
f,a=graph(6.75,2.85)
a.set(xlabel='Waktu (menit)',ylabel='Suhu (°C)',xticks=[0,2,4,6,8,10],yticks=[20,25,30,35,40],xlim=(-.25,10.25),ylim=(18.7,43))
a.axhline(35,c=gray,ls='--',lw=1.15)
a.fill_between([3,4,6],[35,40,35],35,color=sand,alpha=.7)
a.plot([0,10],[20,25],c=sea,lw=2.4,marker='o')
a.plot([0,4,10],[20,40,25],c=brick,lw=2.25,marker='s',ms=5)
a.text(7.7,36,'Ambang label',c=gray);a.text(2.0,21.9,'A',c=sea,weight='bold')
a.text(4.35,40,'B',c=brick,weight='bold')
save(f,'lintasan')
f,a=graph(6.35,2.3)
a.set(xlim=(2.963,3.037),ylim=(0,2.7),xticks=np.arange(297,304)/100,yticks=[],xlabel='Tekanan absolut (bar)')
a.spines.left.set_visible(False)
a.axvspan(3.01,3.03,color=sand,alpha=.52)
a.xaxis.set_major_formatter(FuncFormatter(lambda x,_:f'{x:.2f}'.replace('.',',')))
for y,lo,hi,c,t,mark in [(1.93,2.97,3.03,sea,'Manometer + barometer','o'),(.69,3.01,3.03,brick,'Alat absolut','s')]:
 a.plot([lo,hi],[y,y],lw=3.2,c=c,marker='|',ms=17,mew=1.9)
 a.scatter([(lo+hi)/2],[y],s=54,color=c,marker=mark)
 a.text(2.97,y+.24,t,c=c,fontweight='bold')
save(f,'selang')
