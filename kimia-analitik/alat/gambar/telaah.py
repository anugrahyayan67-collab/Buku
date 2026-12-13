"""Visual tambahan edisi telaah, diagram kuantitatif dan konseptual."""
from pathlib import Path
import numpy as np, matplotlib as mpl
mpl.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Rectangle
from matplotlib.ticker import FuncFormatter
root=Path(__file__).resolve().parents[2]
N,B,L,O,R,G='#0e2748','#1b75bc','#7fc0f0','#f0a060','#b5541c','#1a8a6a'
plt.rcParams.update({'font.family':'Liberation Sans','font.size':10,'text.color':N,'axes.edgecolor':N,'axes.labelcolor':N,'axes.spines.top':False,'axes.spines.right':False,'mathtext.default':'regular'})
def end(f,n,k):
 for a in f.axes:
    for axis in [a.xaxis,a.yaxis]:
        if not (k=='eksklusi' and axis==a.xaxis) and not isinstance(axis.get_major_formatter(),mpl.ticker.FixedFormatter) and a.axison and not (k=='selang-beda' and axis==a.yaxis):
            axis.set_major_formatter(FuncFormatter(lambda v,_:f'{v:g}'.replace('.',',').replace('-','−')))
 d=root/f'bab{n:02d}/fig';d.mkdir(exist_ok=True);f.savefig(d/(k+'.png'),dpi=220,bbox_inches='tight',pad_inches=.12);plt.close(f)
def panel(w=7,h=3):
 f,a=plt.subplots(figsize=(w,h),layout='constrained');a.grid(axis='y',lw=.5,alpha=.2);return f,a
def kotak(a,x,y,w,h,tx,col=N,bg='#f4f9fd',sz=10):
 a.add_patch(FancyBboxPatch((x,y),w,h,boxstyle='round,pad=.015,rounding_size=.08',edgecolor=col,facecolor=bg,lw=1.2))
 a.text(x+w/2,y+h/2,tx,ha='center',va='center',color=col,fontsize=sz)
def panah(a,x,y,i,j,c=N):
 a.annotate('',(i,j),(x,y),arrowprops=dict(arrowstyle='-|>',color=c,mutation_scale=12,lw=1.4))
f,axs=plt.subplots(2,1,figsize=(6.7,3.2),layout='constrained',height_ratios=[1.5,1])
for a,rows,lim in [(axs[0],[(10,1,.98,'Rerata A',B),(11.7,0,.98,'Rerata B',R)],(8.6,13.1)),(axs[1],[(1.7,0,1.96*np.hypot(.5,.5),'B − A',G)],(-.35,3.5))]:
 a.set_xlim(*lim);a.set_ylim(-.55,len(rows)-.35);a.spines['left'].set_visible(False);a.set_yticks([r[1] for r in rows],[r[3] for r in rows]);a.tick_params(axis='y',length=0)
 for x,y,err,l,c in rows:
    a.errorbar(x,y,xerr=err,capsize=6,color=c,fmt='o',lw=2)
axs[0].axvspan(10.72,10.98,color=O,alpha=.28);axs[1].axvline(0,color=N,ls=':')
axs[0].set_title('Selang 95 % untuk masing-masing rerata',fontsize=10,loc='left');axs[1].set_title('Selang 95 % untuk selisih',fontsize=10,loc='left')
end(f,2,'selang-beda')
f,a=panel(7.3,4.35);a.axis('off');a.set(xlim=(0,9),ylim=(0,5.6))
for i,(stage,res) in enumerate([('Klorida dalam suasana asam','I   ·   Klorida sukar larut'),('Sulfida dalam suasana asam','II   ·   Sulfida sukar larut'),('Sulfida dalam penyangga amonia','III   ·   Hidroksida dan sulfida'),('Karbonat dalam penyangga amonia','IV   ·   Karbonat')]):
 y=4.65-i*1.15;kotak(a,.05,y,4.05,.57,stage);panah(a,4.13,y+.285,5.37,y+.285,R);kotak(a,5.4,y,3.5,.57,res,R,'#fff6ed')
 panah(a,2.08,y,2.08,y-.57,B)
a.text(2.08,5.45,'Larutan yang diteruskan',ha='center',weight='bold',color=B)
a.text(7.15,5.45,'Endapan yang dipisahkan',ha='center',weight='bold',color=R)
kotak(a,.05,.03,4.05,.58,'V   ·   Ion yang masih larut',G,'#eef8f4')
a.text(5.4,.31,'Uji amonium pada sampel awal.',fontsize=10,color=G,va='center')
end(f,6,'alur-ion')
f,a=panel(7,3.4);a.axis('off');a.set(xlim=(0,9),ylim=(0,4.5))
for x,z,c,t,u in [(0.45,'Zn',N,'Zn → Zn$^{2+}$ + 2e$^-$','Anode (−)  ·  oksidasi'),(5.45,'Cu',R,'Cu$^{2+}$ + 2e$^-$ → Cu','Katode (+)  ·  reduksi')]:
 a.add_patch(Rectangle((x,.85),3.1,1.55,fc='#e6f4fd',ec='none'));a.plot([x,x,x+3.1,x+3.1],[2.78,.85,.85,2.78],color=B)
 xm=.99 if x<2 else 8.01
 a.add_patch(Rectangle((xm-.14,1.54),.28,1.97,fc=c));a.text(xm+(.29 if x<2 else -.6),3.05,z,color=c,weight='bold')
 a.text(x+1.55,1.13,t,ha='center',color=c);a.text(x+1.55,.38,u,ha='center',weight='bold',color=c)
a.plot([.99,.99,8.01,8.01],[3.51,3.81,3.81,3.51],color=N);panah(a,3.6,3.81,5.6,3.81);a.text(4.5,4.05,'Elektron melalui kawat',ha='center')
a.plot([2.73,2.73,6.27,6.27],[1.77,2.95,2.95,1.77],color='#bde4d8',lw=13,solid_capstyle='butt');a.text(4.5,3.22,'Jembatan garam',ha='center',color=G)
panah(a,4.43,2.95,2.77,2.95,G);panah(a,4.57,2.95,6.23,2.95,G)
a.text(3.26,2.58,'Anion',ha='center',color=G);a.text(5.74,2.58,'Kation',ha='center',color=G)
end(f,12,'daniell')
f,a=panel(); x=np.linspace(0,200,401)
for h,c,ls in [(.009,B,'-'),(.024,R,'--'),(.001,G,'-.')]:
 a.plot(x,100*(1-np.exp(-h*x)),ls,color=c,lw=2,label='H = '+str(h).replace('.',','));a.plot(88,100*(1-np.exp(-h*88)),'o',color=c)
a.axvline(88,color=N,ls=':');a.set(xlabel='Volume gas / volume cairan',ylabel='Analit yang meninggalkan air (%)',ylim=(0,103),xlim=(0,200));a.legend(loc='center left',bbox_to_anchor=(1,.5),frameon=False)
end(f,14,'terambil')
f,ax=plt.subplots(1,2,figsize=(7.5,3.1),layout='constrained')
for a,lab,sign in zip(ax,['Osmosis','Osmosis balik'],['<','>']):
 a.set(xlim=(0,6),ylim=(0,5.1));a.axis('off')
 a.add_patch(Rectangle((.2,.8),2.8,2.5,fc='#ecf6fb'));a.add_patch(Rectangle((3,.8),2.8,2.5,fc='#c5e4f7'))
 a.plot([.2,.2,5.8,5.8],[3.6,.8,.8,3.6],color=N);a.plot([3,3],[.8,3.58],lw=3,color=G)
 a.text(3,4.75,lab,ha='center',color=N,weight='bold',fontsize=12)
 a.text(3,4.15,'ΔP '+sign+' Δπ',ha='center',color=R)
 a.text(1.5,1.2,'Air murni',ha='center');a.text(4.45,1.2,'Larutan',ha='center')
 a.text(3,.25,'Membran',ha='center',color=G)
 a.text(1.6,2.68,'Air',color=B,ha='center')
 a.scatter([3.4,4.3,5.2,3.8,4.9],[2.8,2.9,2.65,1.66,1.72],color=R,s=18)
 panah(a,1 if sign=='<' else 5,2.22,5 if sign=='<' else 1,2.22,B)
 if sign=='>':a.plot([3.05,5.75],[3.3]*2,lw=4,color=R);panah(a,4.65,4.15,4.65,3.32,R)
end(f,17,'osmosis')
f,a=panel(7,3.35);x=np.linspace(.2,4.6,400)
for y,lab,c,ls in [(5+4/x+3*x,'H total',N,'-'),(x*0+5,'A',G,':'),(4/x,'B/u',B,'--'),(3*x,'Cu',R,'-.')]:a.plot(x,y,ls,label=lab,color=c,lw=2)
x0=np.sqrt(4/3); y0=5+2*np.sqrt(12);a.scatter([x0],[y0],s=48,color=R,zorder=5)
a.annotate('Minimum pada 1,15 mm/s',(x0,y0),(1.65,20),arrowprops={'arrowstyle':'->','color':N},fontsize=9)
a.set(xlabel='Kecepatan linear (mm/s)',ylabel='Tinggi pelat (µm)',ylim=(0,26),xlim=(0,4.6));a.legend(frameon=False,loc='center left',bbox_to_anchor=(1,.5))
end(f,18,'van-deemter')
f,axs=plt.subplots(2,2,figsize=(7,3.9),layout='constrained',sharex=True,sharey=True)
for a,rs in zip(axs.flat,[.5,.75,1.,1.5]):
 x=np.linspace(0,14,500); p,q=[np.exp(-.5*(x-7+t*rs)**2) for t in [-2,2]]
 a.plot(x,p+q,color=N,lw=2);a.plot(x,p,'--',color=R);a.plot(x,q,'--',color=B)
 a.set_title('R$_{s}$ = '+str(rs).replace('.',','),fontsize=10,color=N);a.set(ylim=(0,1.32),xlim=(0,14));a.set_xticks([0,4,8,12]);a.set_yticks([0,.5,1])
f.supxlabel('Waktu relatif (satuan simpangan baku)',fontsize=10);f.supylabel('Respons relatif',fontsize=10)
end(f,18,'resolusi')
# Bab 6. Ambang ion bebas. pH ekstrem ditunjukkan sebagai ekstrapolasi.
f,a=panel(7.1,4.05);x=np.linspace(-6,8,401)
a.axvspan(-6,-1,color='#f3f4f7');a.axvspan(6.5,8,color='#f3f4f7')
a.plot(x,np.log10(1.24e-22)+2*x,color=N,lw=2)
a.axvline(.5,color=G,ls=':',lw=2);a.text(.77,-31,'pH 0,5',color=G)
for i,(lab,ksp) in enumerate(zip(['CuS','CdS','ZnS','CoS','NiS','FeS','MnS'],[6.3e-36,8e-27,2.5e-22,4e-21,3.2e-19,6.3e-18,2.5e-10])):
 y=np.log10(ksp/.01);z=(y-np.log10(1.24e-22))/2
 a.hlines(y,-6,8,color=B,lw=.85,ls='--');a.plot(z,y,'o',color=R,ms=5)
 a.text(8.2,y,lab,ha='left',va='center',color=B,fontsize=9)
a.set(xlim=(-6,9.65),ylim=(-35,-4),xlabel='pH dalam model',ylabel='log ([S$^{2-}$] / M)');a.set_xticks(range(-6,9,2))
end(f,6,'ambang-sulfida')
def cabang(nama,top,rows):
 f,a=panel(7.5,1.36+.82*len(rows));a.axis('off');a.set(xlim=(0,10),ylim=(0,len(rows)+1.2))
 y=len(rows)+.38;kotak(a,.35,y,9.45,.73,top,N,'#eaf4fa',11)
 for i,(lhs,rhs) in enumerate(rows):
    y=len(rows)-1-i+.1
    a.plot([.6,.6],[y+.4,y+1.4],lw=1.15,color=N);panah(a,.6,y+.4,1.17,y+.4)
    kotak(a,1.2,y,3.65,.8,lhs,B,'#f3f9fd',9.5);panah(a,4.86,y+.4,5.32,y+.4,R)
    kotak(a,5.36,y,4.44,.8,rhs,R,'#fff8f1',9.5)
 end(f,6,nama)
cabang('gol-i','Golongan I   ·   Endapan awal AgCl, PbCl₂ dan Hg₂Cl₂',[
 ('Fraksi larut dalam air panas','Timbal   ·   PbCrO₄ kuning'),
 ('Sisa yang larut dalam amonia','Perak   ·   AgCl putih kembali\nketika kompleks terurai'),
 ('Sisa yang menghitam dengan amonia','Merkurium(I)   ·   campuran\nHg dan HgNH₂Cl')])
cabang('gol-ii','Golongan II   ·   Perilaku sulfida dalam amonium polisulfida',[
 ('Fraksi tidak larut\nSubgolongan tembaga','HgS, PbS, Bi₂S₃, CuS, CdS\nContoh petunjuk   ·   CdS kuning'),
 ('Fraksi larut sebagai tioanion\nSubgolongan arsen','As, Sb dan Sn\nContoh petunjuk   ·   As₂S₃ kuning')])
cabang('gol-iii','Golongan III   ·   Ikuti kembali setiap fraksi',[
 ('Fraksi tahan asam encer\nCoS dan NiS','Uji terpisah   ·   Co dengan tiosianat, biru\nNi dengan dimetilglioksim, merah'),
 ('Dari filtrat asam, kemudian mengendap\ndalam basa dan peroksida','Fe(OH)₃ cokelat kemerahan\nMnO₂ cokelat kehitaman'),
 ('Dari filtrat asam, kemudian larut\ndalam basa dan peroksida','Al(OH)$_4^-$, CrO$_4^{2-}$, Zn(OH)$_4^{2-}$\nKromat memberi warna kuning')])
cabang('anion','Identifikasi anion   ·   Pisahkan bagian sampel sejak awal',[
 ('Bagian awal   ·   pengamatan awal','Catat warna dan kemungkinan zat atsiri.\nPilih uji khusus yang sesuai.'),
 ('Bagian terpisah   ·   ion barium','Periksa kelarutan endapan dalam asam.\nBaSO₄ tetap sukar larut.'),
 ('Bagian terpisah   ·   ion perak','Bandingkan perilaku endapan halida.\nAgCl larut dalam amonia encer.'),
 ('Bagian pembanding   ·   blangko','Periksa apakah pereaksi menyumbang\nion yang sedang dicari.')])
# Bab 17
f,a=panel(7.1,3.45);a.axis('off');a.set(xlim=(0,9),ylim=(0,4.25))
a.add_patch(plt.Circle((2.35,2.1),1.97,facecolor='#eaf6fd',edgecolor=B,lw=1))
for y in [1.18,2.95]:
 xx=np.linspace(1,3.7,13);a.plot(xx,y+.09*(-1)**np.arange(13),color=N,lw=1.8)
a.plot([2.35,2.35],[1.28,2.86],color=R,lw=3)
for x,y,dy in [(1.3,1.22,.45),(3.25,2.99,-.45),(3.18,1.2,-.42),(1.76,2.95,.42)]:
 a.plot([x,x],[y,y+dy],color=N);a.text(x,y+dy,'–SO$_3^-$',ha='center',va='center',color=B,bbox={'fc':'white','ec':'none','pad':1})
for x,y in [(1.45,2.1),(2.92,1.82),(2.54,.53),(2.53,3.62)]:a.text(x,y,'Na$^+$',ha='center',color=G)
panah(a,3.57,1.89,5.22,1.89,G);panah(a,5.22,2.23,3.57,2.23,G)
for y,c,t in [(3.53,N,'Rantai polistirena'),(2.95,R,'Ikatan silang divinilbenzena'),(2.37,B,'Sulfonat terikat pada resin'),(1.79,G,'Ion lawan dapat bertukar')]:
 a.plot([5.5,5.94],[y,y],color=c,lw=3);a.text(6.1,y,t,va='center',color=c)
a.text(5.5,.75,'Skema jaringan terhidrasi',color=N,weight='bold')
end(f,17,'resin')
f,(a,b)=plt.subplots(1,2,figsize=(7.5,3.2),layout='constrained',gridspec_kw={'width_ratios':[1.45,1]})
x=np.linspace(50,300,501)
for t,s,c in [(141.3,'Na$^+$',B),(205.2,'K$^+$',R)]:
 a.plot(x,np.exp(-.5*((x-t)/14)**2),color=c,lw=2);a.text(t,1.04,s,ha='center',color=c)
a.set(ylim=(0,1.21),xlabel='Volume eluen (mL)',ylabel='Respons relatif')
x=np.linspace(-1.35,0,200)
for dv,z,c in [(28.26,1,B),(500,2,G)]:b.plot(x,np.log10(dv)-z*(x+1),color=c,lw=2,label='Muatan +'+str(z))
b.legend(frameon=False,fontsize=9);b.set(xlabel='log ([H$^+$] / M)',ylabel='log D$_v$')
end(f,17,'retensi-ion')
f,(a,b)=plt.subplots(1,2,figsize=(7.2,3.15),layout='constrained',gridspec_kw={'width_ratios':[1,1.4]})
a.axis('off');a.set(xlim=(0,5),ylim=(0,5))
for y in [1.3,3.65]:
 for x in [1.05,3.95]:
    a.add_patch(plt.Circle((x,y),.99,ec=B,fc='#eaf6fd'))
    for dx,dy in [(.45,.32),(-.45,.26),(.1,-.38)]:a.add_patch(plt.Circle((x+dx,y+dy),.21,color='white'))
panah(a,2.3,4.95,2.3,.12,R);a.scatter([2.3],[4.3],color=R,s=95)
a.plot([2.79,2.79,3.55,2.79,2.79,3.5,2.79,2.79],[4.9,4.2,3.91,3.48,2,1.56,1.11,.28],color=G,ls='--',lw=1.45);panah(a,2.79,.62,2.79,.07,G)
x=np.linspace(0,4,350)
for t,c,k in [(1,R,'Besar'),(3,G,'Kecil')]:
 b.plot(x,np.exp(-.5*((x-t)/.22)**2),color=c,lw=2);b.text(t,1.06,k,color=c,ha='center')
b.set(xlim=(0,4),ylim=(0,1.25),xlabel='Volume elusi',ylabel='Respons relatif',xticks=[1,3],xticklabels=['V$_0$','V$_0$ + V$_i$'])
b.xaxis.set_major_formatter(mpl.ticker.FixedFormatter(['V$_0$','V$_0$ + V$_i$']))
end(f,17,'eksklusi')
f,a=panel(7.3,3.3);a.axis('off');a.set(xlim=(0,10),ylim=(0,4.7))
for x,c,s in [(2,B,'K'),(4,R,'A'),(6,B,'K'),(8,R,'A')]:
 a.plot([x,x],[.48,3.9],lw=6,color=c);a.text(x,4.2,s,color=c,ha='center',weight='bold')
for x,t in [(3,'Konsentrat'),(5,'Diluat'),(7,'Konsentrat')]:
 a.text(x,.55,t,ha='center',weight='bold',fontsize=9)
for x,t in [(.82,'Anode (+)'),(9.18,'Katode (−)')]:a.text(x,2.4,t,ha='center',rotation=90,weight='bold')
for x in [2,6]:
 panah(a,x-.75,3.18,x+.75,3.18,B);a.text(x+.64,3.42,'Na$^+$',color=B,ha='center')
for x in [4,8]:
 panah(a,x+.75,1.78,x-.75,1.78,R);a.text(x-.64,2.02,'Cl$^-$',color=R,ha='center')
a.text(5,.01,'K meloloskan kation     ·     A meloloskan anion',ha='center',color=N)
end(f,17,'elektrodialisis')
# Bab 18. Pemisahan pigmen adalah skema, bukan data historis.
f,a=panel(7.1,3.4);a.axis('off');a.set(xlim=(0,10),ylim=(0,5.15))
bands=[('#859a2c','Klorofil b'),('#007a70','Klorofil a'),('#de8c22','Xantofil'),('#efc72f','Karoten')]
for j,x0 in enumerate([.5,2.5,4.5]):
 a.add_patch(Rectangle((x0,.55),1.1,4,ec=N,fc='#f3f6f9',lw=1.3))
 for i,(c,k) in enumerate(bands):
    y=4.18-[.04,.4,.82][j]*(i+1)
    a.add_patch(Rectangle((x0+.04,y-.11),1.02,.22,fc=c))
    if j==2:
        a.plot([x0+1.1,6.05],[y,y],color=c,lw=2);a.text(6.2,y,k,va='center')
 a.text(x0+.55,.13,['Awal','Kemudian','Lebih lanjut'][j],ha='center')
panah(a,1.7,2.5,2.36,2.5);panah(a,3.7,2.5,4.36,2.5)
a.text(7.5,4.4,'Arah elusi',ha='center',color=N);panah(a,9,4.6,9,.6)
end(f,18,'pita')
f,a=panel(7,3.5);x=np.linspace(0,10,800)
a.plot(x,np.exp(-.5*(x-6)**2),lw=2.3,color=N)
a.plot(x,.18*np.exp(-.5*((x-1.25)/.14)**2),lw=1.4,color=G)
for d in [-1,1]:
 t=np.array([6+2*d,6+.55*d]);a.plot(t,np.exp(-.5)*(2-d*(t-6)),ls='--',color=R)
a.vlines([1.25,6],0,[.18,1],color=N,linestyles=':');a.axhline(0,color=N,lw=1)
a.text(1.25,.24,'$t_M$',ha='center');a.text(6,1.05,'$t_R$',ha='center')
for half,yy,lab in [(2,0,'W = 4σ'),(np.sqrt(2*np.log(2)),.5,'W$_{1/2}$ ≈ 2,355σ')]:
 a.annotate('',(6+half,yy),(6-half,yy),arrowprops=dict(arrowstyle='<->',color=B,lw=2))
 a.text(6,yy+.07,lab,color=B,ha='center',bbox=dict(fc='white',ec='none',pad=1))
a.set(ylim=(-.08,1.21),xlim=(0,10),xlabel='Waktu (menit)',ylabel='Respons relatif')
end(f,18,'gauss')
f,a=panel(6.7,3.8);a.axis('off');a.set(xlim=(0,11),ylim=(-1.26,9))
a.add_patch(Rectangle((.6,-.95),6,9.7,fc='#f5f8fa',ec=N))
for y,lab in [(0,'Awal'),(8,'Depan pelarut')]:
 a.plot([.78,6.42],[y,y],ls='--',color=N);a.text(.16,y,lab,ha='center',va='center',rotation=90,fontsize=9)
for x,lab,spots in [(1.7,'Baku',[3.2]),(3.55,'Sampel',[1.6,3.2]),(5.5,'Campuran',[1.6,3.2])]:
 a.text(x,-.55,lab,ha='center');a.plot(x,0,'+',color=N)
 for y in spots:a.scatter(x,y,s=127,c=R if y>2 else B,zorder=4)
a.plot([5.9,8.3],[3.2,3.2],color=R,ls=':')
for x,y,lab in [(7.2,3.2,'3,2 cm'),(9,8,'8,0 cm')]:
 a.annotate('',(x,0),(x,y),arrowprops=dict(arrowstyle='<->',lw=1.5,color=N));a.text(x+.19,y*.5,lab,va='center')
a.text(3.62,5.75,'Arah rambat',ha='center',color=G);panah(a,3.62,6,3.62,7.37,G)
end(f,18,'klt')
def alat(kg):
 f,a=panel(7.4,2.8);a.axis('off');a.set(xlim=(0,11),ylim=(0,4))
 for i,lab in enumerate((['Gas\npembawa','Injektor','Kolom kapiler\ndalam oven','Detektor\nFID'] if kg else ['Pelarut','Pompa','Injektor\ndengan loop','Kolom C18','Detektor\nUV'])):
    w=2.6 if kg else 2.15; x=.1+i*w
    kotak(a,x,1.51,w-.38,1.01,lab,N if 'Kolom' not in lab else R,'#eef7fc' if 'Kolom' not in lab else '#fff6ea')
    if i>0:panah(a,x-.38,2,x,2,B)
 inj=.1+(1.5 if kg else 2.5)*w-.19
 a.text(inj,3.58,'Sampel',ha='center',color=G);panah(a,inj,3.39,inj,2.54,G)
 if not kg:
    a.text(x+w/2-.19,.35,'Limbah',ha='center',color=B);panah(a,x+w/2-.19,1.5,x+w/2-.19,.62,B)
 a.plot([x+.3,x+.3,x-1.6],[1.49,.62,.62],color=G,ls='--')
 a.text(x-1.8,.62,'Sinyal ke pencatat',color=G,ha='right',va='center')
 end(f,18,'kg' if kg else 'kckt')
alat(True);alat(False)
# Data kasus baru
f,a=panel(6.8,3.2)
for i,(s,c) in enumerate([('A',376),('B',352)]):
 for j,extra in enumerate([0,40]):
    x=i*2+j
    a.bar(x,c,color=B,width=.6);a.bar(x,376-c,bottom=c,color=O,width=.6);a.bar(x,extra,bottom=376,color=G,width=.6)
    a.text(x,383+extra,str(376+extra),ha='center')
a.set_xticks(range(4));a.xaxis.set_major_formatter(mpl.ticker.FixedFormatter(['A awal','A + baku','B awal','B + baku']))
a.set(ylabel='Respons (mg ekuivalen askorbat)',ylim=(0,465))
a.legend(handles=[Rectangle((0,0),1,1,fc=c,label=l) for c,l in [(B,'Askorbat'),(O,'Pengganggu'),(G,'Baku tambahan')]],frameon=False,loc='center left',bbox_to_anchor=(1,.5))
end(f,13,'bias-tetap')
from scipy.optimize import brentq
x=np.linspace(.002,.96,400); r=np.array([brentq(lambda z:(np.log(z/.5)+2.5*np.log(.5/(1-z)))/1.5-np.log(1-d),1e-10,.5) for d in x])
f,a=panel();tot=.5-(1-x)*r
for y,lab,c,st in [(tot/x,'Kemurnian rata-rata',B,'-'),(2*tot,'Benzena yang pulih',R,'--')]:
 a.plot(100*x,100*y,st,color=c,label=lab,lw=2)
 for xx in [50,80]:a.plot(xx,np.interp(xx,100*x,100*y),'o',color=c)
a.set(xlabel='Campuran awal yang tertampung (% mol)',ylabel='Persen',xlim=(0,100),ylim=(0,103));a.legend(frameon=False,loc='lower right')
end(f,15,'fraksi')
f,a=panel(6.7,3.2);a.barh([2,1,0],[1000,800,640],height=.54,color=[N,B,G])
for i,z in enumerate([1000,800,640]):a.text(z+13,2-i,str(z),va='center',color=N)
a.set_yticks([2,1,0]);a.yaxis.set_major_formatter(mpl.ticker.FixedFormatter(['A   Baku dalam pelarut','B   Ditambah sesudah ekstraksi','C   Ditambah sebelum ekstraksi']))
a.set(xlim=(0,1160),xlabel='Respons bersih (satuan relatif)')
end(f,16,'matriks')
