import matplotlib.pyplot as plt
from pathlib import Path
from matplotlib.patches import Rectangle
plt.rcParams.update({'font.family':'Liberation Sans','font.size':12})
fig,axs=plt.subplots(1,3,figsize=(10,3.8))
ink='#3d1418';red='#b4442b'
for ax,h,title,s in zip(axs,[2,3,1],['Sama tinggi','Di dalam lebih tinggi','Di dalam lebih rendah'],['=','−','+']):
 ax.set(xlim=(0,6),ylim=(-.8,5.6));ax.axis('off')
 ax.text(3,5.25,title,ha='center',weight='bold',color=ink)
 for x,w,y in [(0.4,1.5,2),(1.9,2.2,h),(4.1,1.5,2)]:
  ax.add_patch(Rectangle((x,0),w,y,fc='#f4a261',alpha=.45));ax.plot([x,x+w],[y,y],c=red,lw=2)
 ax.plot([.4,.4,5.6,5.6],[3.5,0,0,3.5],c=ink,lw=2)
 ax.plot([1.9,1.9,4.1,4.1],[.5,4.7,4.7,.5],c=ink,lw=2)
 ax.text(3,4,'gas + uap',ha='center',color=ink)
 ax.annotate('udara',(1.12,2.15),(1.12,3.77),ha='center',color=ink,arrowprops=dict(arrowstyle='->',color=ink))
 if h!=2:
  ax.plot([3.6,5.55],[h,h],ls='--',c=ink,lw=1)
  ax.annotate('',(4.8,h),(4.8,2),arrowprops=dict(arrowstyle='<->',color=ink))
  ax.text(5.05,(2+h)/2,'h',va='center',color=ink)
 ax.text(3,-.52,'p total = p luar'+('' if h==2 else ' '+s+' ρgh'),color=ink,ha='center',weight='bold')
fig.tight_layout();fig.savefig(Path(__file__).resolve().parents[2]/'bab02/fig/gas-basah.png',dpi=220,bbox_inches='tight')
