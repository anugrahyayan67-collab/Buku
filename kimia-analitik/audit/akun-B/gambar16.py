"""Grafik saja. Jalankan dari akar buku dengan python3 -B audit/akun-B/gambar16.py."""
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
from matplotlib import pyplot as plt
from matplotlib.ticker import FuncFormatter
from hitung16 import dist, ha, base as amine
root=Path(__file__).resolve().parents[2]/'bab16'/'fig'
ink='#102B50';blue='#0976C9';red='#BF4C00'
plt.rcParams.update({'font.family':'Liberation Sans','font.size':11,'text.color':ink,'axes.labelcolor':ink,'axes.edgecolor':ink,'xtick.color':ink,'ytick.color':ink,'axes.spines.top':False,'axes.spines.right':False})
def plot(size):
 f,a=plt.subplots(figsize=size);a.grid(axis='y',lw=.6,color='#e4eaee');a.set_axisbelow(True)
 return f,a
from math import log10
from matplotlib.ticker import MultipleLocator
f,a=plot((8.4,4.65))
x=[i/100 for i in range(1401)]
y=[log10(ha(100,4.2,t)) for t in x]
z=[log10(amine(50,9.5,t)) for t in x]
assert all(a>b for a,b in zip(y,y[1:])) and all(a<b for a,b in zip(z,z[1:]))
a.axhline(0,c=ink,lw=1)
for k,c,t in [(4.2,blue,'4,20'),(9.5,red,'9,50')]:
 a.axvline(k,color=c,ls=':',lw=1.4)
 a.text(k,-7.8,'pKₐ = '+t,ha='center',color=c,bbox=dict(fc='white',ec='none'))
a.plot(x,y,color=blue,lw=2.5,label='Asam benzoat')
a.plot(x,z,color=red,ls='--',lw=2.5,label='Amina')
a.set(xlim=(0,14),ylim=(-8.2,2.5),xlabel='pH fase air',ylabel='log D',xticks=range(0,15,2),yticks=range(-8,3,2))
for v,c in [(y,blue),(z,red)]:
 for i in (200,700,1200):a.scatter(x[i],v[i],s=31,c=c,zorder=5)
a.annotate('Pada pH 7, keduanya\nmemiliki D ≈ 0,16',(7,-.8),xytext=(7,-4.8),ha='center',arrowprops=dict(arrowstyle='->',color=ink))
a.text(.25,.23,'D = 1',fontsize=10)
a.legend(loc='lower center',bbox_to_anchor=(.5,1),ncol=2,frameon=False)
f.tight_layout();f.savefig(root/'logd-ph.png',dpi=230);plt.close(f)
f,aa=plt.subplots(1,2,figsize=(9,4.3),gridspec_kw={'width_ratios':[1,1.55]})
for a,n in zip(aa,[20,100]):
 a.set_axisbelow(True);a.grid(axis='y',lw=.6,color='#e4eaee')
 for p,c,h,s,l in [(.5,blue,'',-.21,'Zat 1 (D = 1)'),(2/3,red,'//',.21,'Zat 2 (D = 2)')]:
  v=dist(n,p);a.bar([i+s for i in range(n+1)],v,width=.42,color=c,hatch=h,edgecolor=c,label=l)
 a.yaxis.set_major_formatter(FuncFormatter(lambda x,pos:f'{x:g}'.replace('.',',')))
 a.set(xlabel='Nomor tabung',title=f'{n} pemindahan',xlim=(-1,21) if n==20 else (29,91),ylim=(0,.20 if n==20 else .099))
 a.yaxis.set_major_locator(MultipleLocator(.04 if n==20 else .02))
aa[0].set_ylabel('Fraksi jumlah awal')
a.axvline(58.5,color=ink,ls='--',lw=1.25)
a.text(56.8,.088,'A',ha='right',weight='bold');a.text(60,.088,'B',weight='bold')
f.legend(*a.get_legend_handles_labels(),loc='upper center',ncol=2,frameon=False)
f.tight_layout(rect=[0,0,1,.90]);f.savefig(root/'craig.png',dpi=230);plt.close(f)
