"""Gambar tambahan 6.6. Enam diagram lain dipertahankan dari naskah asal."""
from pathlib import Path
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.ticker import FuncFormatter
plt.rcParams.update({'font.family':'Liberation Sans','font.size':10,'axes.spines.top':False,'axes.spines.right':False,'axes.labelcolor':'#102d4a'})
p=np.linspace(3,8,501);a=1/(1+10**(6.51-p))
f,ax=plt.subplots(1,2,figsize=(8.6,3.85))
for i,(x,c,ls,name) in enumerate([(.01*a,'#1464a5','-','A   Kromat terlarut tetap'),(np.sqrt(2.1e-10*a),'#b35315','--','B   Jumlah awal setara')]):
 for k,y in enumerate([2.1e-10/x,x*.01/2.2e-5]):
  z=ax[k];z.semilogy(p,y,ls,color=c,lw=2.3,label=name)
  for h in [4.7,7.0]:
   j=np.argmin(abs(p-h));z.plot(h,y[j],'o',color=c,ms=5)
for k,z in enumerate(ax):
 z.set_xlim(3,8);z.set_xlabel('pH');z.set_xticks([3,4,4.7,6,7,8]);z.xaxis.set_major_formatter(FuncFormatter(lambda x,i:f'{x:g}'.replace('.',',')))
 z.grid(alpha=.21);z.set_title(['Barium yang tersisa','Kejenuhan terhadap SrCrO₄'][k],color='#102d4a',weight='bold')
ax[0].set_ylabel('Ba$^{2+}$ bebas (mol/L)');ax[1].set_ylabel('Q / Ksp sebelum Sr mengendap')
ax[1].axhspan(1,13,color='#fbeedc');ax[1].axhline(1,color='#753609',lw=1);ax[1].set_ylim(1e-5,13)
ax[1].text(3.15,2.35,'Lewat jenuh',color='#753609',fontsize=9)
f.legend(*ax[0].get_legend_handles_labels(),loc='lower center',ncol=2,frameon=False)
f.tight_layout(rect=[0,.09,1,1]);f.savefig(Path(__file__).resolve().parents[2]/'bab06/fig/kromat.png',dpi=230)
