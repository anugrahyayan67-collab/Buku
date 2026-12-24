"""Adaptasi kurva alat/gambar/bab13.py. Gambarkan v(E) dari dua neraca jumlah.
Skrip hanya menghasilkan ce-fe.png. Jalankan dari audit/akun-B atau akar buku."""
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter
import numpy as np
dest=Path(__file__).resolve().parents[2]/'bab13/fig/ce-fe.png'
navy,blue,rust='#0e2748','#1b75bc','#b5541c'
plt.rcParams.update({'font.family':'Liberation Sans','font.size':10,'axes.edgecolor':navy,'axes.labelcolor':navy,'xtick.color':navy,'ytick.color':navy,'axes.spines.top':False,'axes.spines.right':False,'mathtext.default':'regular'})
s=.05916
def volume(e):
 fe3=1/(1+10**((.68-e)/s))
 ce3=1/(1+10**((e-1.44)/s))
 return 25*fe3/ce3
e=np.linspace(.54,1.44,6000)
v=volume(e)
assert np.all(np.diff(v)>0) and np.allclose(volume(np.array([.68,1.06,1.44])),[12.5,25,50])
f,ax=plt.subplots(figsize=(7,4.15),layout='constrained')
ax.axhspan(1.06-s,1.06+s,color='#dcedfa',lw=0)
ax.axvline(25,ls=':',color=rust,lw=1)
ax.text(1,1.06,'Feroin     merah → biru pucat',va='center',color=blue,fontsize=9)
ax.plot(v,e,color=navy,lw=2)
for x,y,tx,ty,label in [(12.5,.68,1,.835,'12,50 mL    0,680 V'),(25,1.06,28,.895,'Ekuivalen pada 25,00 mL\n1,060 V'),(50,1.44,30,1.53,'50,00 mL    1,440 V')]:
 ax.annotate(label,xy=(x,y),xytext=(tx,ty),color=rust,fontsize=9,arrowprops=dict(arrowstyle='-',lw=.85,color=rust,shrinkB=5))
 ax.scatter(x,y,color=rust,s=38,zorder=5)
ax.set(xlim=(0,52),ylim=(.5,1.61),xlabel='Volume larutan Ce$^{4+}$ 0,1000 M (mL)',ylabel='Potensial terhadap SHE (V)')
ax.yaxis.set_major_formatter(FuncFormatter(lambda val,pos:f'{val:.1f}'.replace('.',',')))
f.savefig(dest,dpi=220,bbox_inches='tight')
