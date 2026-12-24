"""Gambar Bab 6. Jalankan: python3 -B alat/gambar/bab06.py [nama ...]  Data dan model tertulis di tiap fungsi."""
import sys,io
import matplotlib as mpl; mpl.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Circle,Rectangle,FancyArrowPatch
from matplotlib.ticker import FuncFormatter
from PIL import Image
from pathlib import Path
import numpy as np
out=Path(__file__).resolve().parents[2]/'bab06'/'fig'; out.mkdir(exist_ok=True)
k='#3d1418';r='#b4442b';t='#13675d';o='#e9b949';g='#f4a261';bg='#fcf1e3';R=8.314
plt.rcParams.update({'font.family':['Liberation Sans','DejaVu Sans'],'font.size':10.5,'text.color':k,'axes.labelcolor':k,'axes.edgecolor':k,'xtick.color':k,'ytick.color':k,'axes.spines.right':False,'axes.spines.top':False,'legend.frameon':False,'mathtext.fontset':'custom','mathtext.rm':'Liberation Sans','mathtext.it':'Liberation Sans:italic'})
fmt=FuncFormatter(lambda x,i:('%g'%round(x,6)).replace('.',',').replace('-','−'))
def start(n=1,h=2.9,w=7.3,blank=False,**kw):
    fig,axs=plt.subplots(1,n,figsize=(w,h),squeeze=False,layout='constrained',**kw)
    for a in axs[0]:
        a.xaxis.set_major_formatter(fmt);a.yaxis.set_major_formatter(fmt)
        if blank:a.axis('off')
        else:a.grid(axis='y',color='#eae1da',lw=.6);a.set_axisbelow(True)
    return fig,(axs[0] if n>1 else axs[0,0])
def save(fig,s):
    b=io.BytesIO();fig.savefig(b,dpi=220,pad_inches=.06,bbox_inches='tight')
    Image.open(b).convert('RGB').quantize(colors=96).save(out/(s+'.png'),optimize=True);plt.close(fig)
def arr(a,p,q,c=k,sty='-|>',lw=1.8,ls='solid',cs=None):
    a.add_patch(FancyArrowPatch(p,q,arrowstyle=sty,color=c,lw=lw,linestyle=ls,mutation_scale=13,shrinkA=0,shrinkB=0,connectionstyle=cs))
def koma(x,n=2): return f'{x:.{n}f}'.replace('.',',').replace('-','−')
teks='#b8661f'
import CoolProp.CoolProp as CP
b_='#3b6ea5';air='#cfe3ee';T0=298.15
S={'N2':[(28.98641,1.853978,-9.647459,16.63537,.000117,500),(19.50583,19.88705,-8.598535,1.369784,.527601,2000),(35.51872,1.128728,-.196103,.014662,-4.55376,6000)],
'H2':[(33.066178,-11.363417,11.432816,-2.772874,-.158558,1000)],'NH3':[(19.99563,49.77119,-15.37599,1.921168,.189174,1400)],
'O2':[(31.32234,-20.23531,57.86644,-36.50624,-.007374,700),(30.03235,8.772972,-3.988133,.788313,-.741599,2000),(20.91111,10.72071,-2.020498,.146449,9.245722,6000)],
'CO2':[(24.99735,55.18696,-33.69137,7.948387,-.136638,1200),(58.16639,2.720074,-.492289,.038844,-6.447293,6000)],
'H2O':[(30.092,6.832514,6.793435,-2.53448,.082139,1700),(41.96426,8.622053,-1.49978,.098119,-11.15764,6000)]}
def cps(z,T):
    A,B,Cc,D,E=[c for c in S[z] if T<=c[5]][0][:5];x=T/1000
    return A+B*x+Cc*x*x+D*x**3+E/x**2
def dh(z,Ts):
    y=np.array([cps(z,T) for T in Ts]);return np.concatenate([[0],np.cumsum((y[1:]+y[:-1])/2*np.diff(Ts))])/1e3
def kotak(a,x,y,w,h,fc,ec='none',lw=0,z=1): a.add_patch(Rectangle((x,y),w,h,fc=fc,ec=ec,lw=lw,zorder=z))
def tingkat(a,x0,x1,y,s,c=k,dy=.15,ha='center',xt=None,fs=10):
    a.plot([x0,x1],[y,y],color=c,lw=2.4);a.text((x0+x1)/2 if xt is None else xt,y+dy,s,ha=ha,va='bottom' if dy>0 else 'top',fontsize=fs,color=k)
def termo(a,x,y,h,isi):
    a.plot([x,x],[y,y+h],color=k,lw=6,solid_capstyle='round',zorder=5);a.plot([x,x],[y,y+h],color='w',lw=3.6,solid_capstyle='round',zorder=6);a.plot([x,x],[y,y+h*isi],color=r,lw=3.6,solid_capstyle='round',zorder=7)
def seng():
    fig,ax=start(2,3.9,7.6,True)
    for i,a in enumerate(ax):
        a.set(xlim=(0,10),ylim=(-1.1,10),aspect='equal');a.set_title(('Kapsul kaku','Silinder berpiston')[i],weight='bold',size=11.5)
        kotak(a,.8,.3,8.4,5.6,air);a.plot([.8,.8,9.2,9.2],[6.8,.3,.3,6.8],color=k,lw=2.2)
        H=5 if i==0 else 8.2;kotak(a,3.4,1,3.2,H-1,'#fff');kotak(a,3.4,1,3.2,1.5,'#f3dfa8')
        a.plot([3.4,3.4,6.6,6.6],[H if i==0 else 8.9,1,1,H if i==0 else 8.9],color=k,lw=4 if i==0 else 2.2)
        if i==0:a.plot([3.4,6.6],[5,5],color=k,lw=4)
        else:kotak(a,3.4,7.0,3.2,.55,'#8a7b72',k,1.2,3);arr(a,(5,7.7),(5,9.3),t);a.text(5.3,8.45,'190 J',color=t,fontsize=10,va='center')
        rg=np.random.default_rng(2)
        top=4.7 if i==0 else 6.8
        for q in range(12):
            x,y=3.75+(q%4)*.83+rg.uniform(-.1,.1),2.95+(q//4)*(top-3.1)/2.6+rg.uniform(-.1,.1);a.add_patch(Circle((x,y),.15,fc=g,ec=k,lw=.6,zorder=4))
        kotak(a,4.5,1.02,1.0,.28,'#8d9499',k,.8,4)
        for y in(1.7,3.4):arr(a,(3.25,y),(1.9,y),r);arr(a,(6.75,y),(8.1,y),r)
        termo(a,1.5,2.2,6.2,.62 if i==0 else .6);a.text(5,-.8,('bak naik 2,980 K','bak naik 2,933 K')[i],ha='center',fontsize=11.5,weight='bold')
    save(fig,'seng')
def dorong():
    fig,a=start(1,2.5,6.8,True);a.set(xlim=(0,14),ylim=(-.6,4.6),aspect='equal')
    kotak(a,0,1,14,2.2,'#f7ead9');kotak(a,4.4,1,3.2,2.2,g);a.plot([0,14],[1,1],color=k,lw=2.4);a.plot([0,14],[3.2,3.2],color=k,lw=2.4)
    a.plot([7.7,7.7],[.5,3.9],color=t,lw=2,ls='--');arr(a,(1.8,2.1),(4.3,2.1),r,lw=2.6);a.text(1.7,2.45,'gaya $pA$',color=r,ha='center');a.text(6,2.1,'1 mol',ha='center',va='center',weight='bold')
    a.annotate('',(4.4,.55),(7.6,.55),arrowprops=dict(arrowstyle='<->',color=k));a.text(6,-.15,'panjang $V_{\\mathrm{m}}/A$',ha='center');arr(a,(8.3,2.1),(10.6,2.1),k);a.text(9.4,2.45,'arah aliran',ha='center');a.text(7.7,4.05,'garis yang dilewati',ha='center',color=t);save(fig,'dorong')
def cp():
    fig,a=start(1,3.4,6);T=np.linspace(298.15,1200,200)
    for z,c,l in(('CO2',r,'CO₂'),('H2O',b_,'H₂O'),('N2',t,'N₂')):
        y=[cps(z,x) for x in T];a.plot(T,y,color=c,lw=2.2);a.text(1212,y[-1],l,va='center',color=c)
    a.axhline(20.79,color=k,lw=2.2,xmax=.9);a.text(1212,20.8,'He',va='center');a.set(xlabel='Suhu (K)',ylabel='$C_{p,\\mathrm{m}}$ (J K$^{-1}$ mol$^{-1}$)',xlim=(298,1300),ylim=(15,60));save(fig,'cp')
def bom():
    fig,a=start(1,4.1,6.2,True);a.set(xlim=(0,13.4),ylim=(-.3,9.4),aspect='equal')
    kotak(a,.5,.2,8,7.6,'#e8ded4',k,1.6);kotak(a,1.2,.8,6.6,6.4,air,k,1.4);kotak(a,3,1.6,3,3.9,'#8a7b72',k,1.4,3);kotak(a,3.35,1.95,2.3,3.2,'#fff',k,1,4)
    a.add_patch(Rectangle((3.5,2.1),2,2.9,fc='none',ec=r,ls='--',lw=1.8,zorder=6));a.add_patch(Rectangle((.15,-.1),8.7,8.5,fc='none',ec=t,ls='--',lw=1.8))
    a.plot([4,5],[2.6,2.6],color=k,lw=2,zorder=6);kotak(a,4.2,2.62,.6,.35,g,k,.8,7);a.plot([4.25,4.25,4.5,4.75,4.75],[9.1,3.6,3.0,3.6,9.1],color=k,lw=1.1,zorder=6)
    termo(a,7,3,5.9,.6);a.plot([2,2],[2,9],color=k,lw=2);a.plot([1.55,2.45],[2,2],color=k,lw=4)
    for y,s,x in((8.9,'termometer',7.1),(6.6,'air',7.6),(4.6,'O₂, sekitar 30 bar',5.3),(2.8,'sampel',4.75),(1.75,'dinding bom',5.9),(.45,'isolasi',8.3)):
        a.plot([x,9.3],[y,y],color=k,lw=.8,zorder=8);a.text(9.45,y,s,va='center',fontsize=10.5)
    a.text(1.35,9.1,'pengaduk',ha='center',fontsize=9.5);save(fig,'bom')
def busa():
    fig,a=start(1,3.7,5.4,True);a.set(xlim=(0,12),ylim=(-.2,8.6),aspect='equal')
    from matplotlib.patches import Polygon
    a.add_patch(Polygon([(2.9,0),(7.1,0),(7.9,6),(2.1,6)],fc='#efe6dc',ec=k,lw=1.6));a.add_patch(Polygon([(3.3,.4),(6.7,.4),(7.25,4.4),(2.75,4.4)],fc=air,ec='none'));a.plot([2.5,3.3,6.7,7.5],[6,.4,.4,6],color=k,lw=1.2);kotak(a,1.9,6,6.2,.45,'#d9cbbd',k,1.4)
    termo(a,6,1.4,6.6,.6);a.plot([4,4],[1.2,8],color=k,lw=1.8);a.plot([3.55,4.45],[1.2,1.2],color=k,lw=4)
    a.add_patch(Circle((5,2.4),.45,fc=g,ec=k));arr(a,(5,2.9),(5,3.9),r);a.text(8.4,3.4,'1  larutan',va='center');a.plot([6.3,8.3],[3.4,3.4],color=k,lw=.8)
    a.text(8.4,1.9,'2  gelas dan\n    termometer',va='center');a.plot([7.1,8.3],[1.9,1.9],color=k,lw=.8);arr(a,(5,6.6),(5,8.2),r,ls='--');a.text(8.4,7.6,'3  udara',va='center');a.plot([5.2,8.3],[7.6,7.6],color=k,lw=.8);save(fig,'busa')
def termogram():
    fig,a=start(1,3.3,6);x=np.linspace(5,28,400);gr=lambda x:28.02-.024*(x-5);y=gr(x)-3.02*np.exp(-.9*(x-5))
    a.plot([0,5],[25,25],color=r,lw=2.4);a.plot(x,y,color=r,lw=2.4);a.plot([5,15],[28.02,27.78],color=t,ls='--',lw=1.8);a.plot([5,5],[25,28.02],color=k,lw=1,ls=':');a.plot(5,28.02,'o',color=t,ms=7);a.plot([15,25],[27.78,27.54],'o',color=k,ms=5)
    a.text(5.3,28.14,'28,02 °C',color=t);a.annotate('puncak 27,87 °C',(10.3,27.86),(11.2,27.15),arrowprops=dict(arrowstyle='-',color=k,lw=.8));a.text(5.25,25.1,'pencampuran');a.set(xlabel='Waktu (menit)',ylabel='Suhu (°C)',xlim=(0,28),ylim=(24.7,28.5));save(fig,'termogram')
def pemanasan():
    fig,a=start(1,3.4,6.3);q=np.cumsum([0,.0377*20,6.01,7.53,40.65,.0336*30]);y=[-20,0,0,100,100,130]
    a.plot(q,y,color=r,lw=2.6)
    a.text(1.3,-17,'es',color=k);a.text(3.7,7,'meleleh\n6,01 kJ',ha='center',color=t);a.text(12.2,45,'air');a.text(34,107,'menguap 40,65 kJ',ha='center',color=t);a.text(52.5,121,'uap',ha='center');a.set(xlabel='Kalor yang masuk (kJ mol$^{-1}$)',ylabel='Suhu (°C)',xlim=(0,57.5),ylim=(-27,140));save(fig,'pemanasan')
def hess():
    fig,a=start(1,3.7,5.6,True);a.set(xlim=(0,10),ylim=(-440,45))
    tingkat(a,1,9,0,'C(grafit) + O₂',dy=8);tingkat(a,1,9,-393.51,'CO₂',dy=-10);tingkat(a,5,9,-110.53,'CO + ½O₂',dy=8,xt=8.1)
    arr(a,(2.5,-3),(2.5,-390),r);a.text(2.7,-200,'−393,51');arr(a,(6,-3),(6,-107),'#c58b00',lw=3);a.text(6.2,-55,'−110,53',weight='bold');arr(a,(6,-114),(6,-390),t);a.text(6.2,-255,'−282,98')
    a.text(2.7,-232,'kJ mol$^{-1}$',fontsize=9.5);save(fig,'hess')
def formasi():
    fig,a=start(1,3.9,6.2,True);a.set(xlim=(0,11),ylim=(-1830,160))
    tingkat(a,.6,10.4,0,'unsur: 2C + 3H₂ + 3½O₂',dy=25);tingkat(a,.6,4.8,-277.7,'C₂H₅OH + 3O₂',dy=-30,xt=1.6);tingkat(a,6,10.4,-1644.5,'2CO₂ + 3H₂O(l)',dy=-30)
    arr(a,(3.4,-10),(3.4,-268),t);a.text(3.6,-150,'−277,7',va='center');arr(a,(8.6,-10),(8.6,-1634),t);a.text(8.8,-800,'−1 644,5',va='center')
    a.plot([4.8,6.6],[-277.7]*2,color=k,lw=.9,ls=':');arr(a,(6.4,-285),(6.4,-1634),r,lw=2.6);a.text(6.2,-930,'Δ$_\\mathrm{c}H$° = −1 366,8',ha='right',color=r,weight='bold');a.text(6.2,-1040,'kJ mol$^{-1}$',ha='right',color=r);save(fig,'formasi')
def ikatan():
    fig,a=start(1,3.7,6.3,True);a.set(xlim=(0,11),ylim=(-1150,3050))
    tingkat(a,.4,3.4,0,'CH₄ + 2O₂',dy=-70);tingkat(a,3.6,7.2,2644,'atom C, 4H, 4O',dy=60);tingkat(a,7.5,10.6,-806,'CO₂ + 2H₂O(g)',dy=-70)
    arr(a,(2.6,30),(4.2,2600),r,lw=2.4);a.text(3.0,1450,'diputus\n4 C–H, 2 O=O\n+2 644',ha='right');arr(a,(6.6,2600),(8.6,-760),t,lw=2.4);a.text(8.0,1350,'terbentuk\n2 C=O, 4 O–H\n−3 450')
    a.plot([3.4,7.4],[0,0],color=k,lw=.9,ls=':');arr(a,(5.6,-20),(5.6,-790),'#c58b00',lw=2.8);a.plot([5.3,7.5],[-806]*2,color=k,lw=.9,ls=':');a.text(5.35,-440,'−806 kJ mol$^{-1}$',ha='right',weight='bold',va='center');save(fig,'ikatan')
def bornhaber():
    fig,a=start(1,5.0,7,True);a.set(xlim=(0,13),ylim=(-470,860))
    L=[(0,'Na(s) + ½Cl₂(g)'),(107.5,'Na(g) + ½Cl₂(g)'),(603.3,'Na⁺(g) + e⁻ + ½Cl₂(g)'),(724.6,'Na⁺(g) + e⁻ + Cl(g)'),(376.0,'Na⁺(g) + Cl⁻(g)')]
    tingkat(a,.4,8.3,0,L[0][1],dy=-10,xt=1.9)
    tingkat(a,.4,4.6,107.5,L[1][1],dy=10,xt=2.0);tingkat(a,.4,4.6,603.3,L[2][1],dy=-12,xt=2.0);tingkat(a,.4,8.3,724.6,L[3][1],dy=12,xt=3);tingkat(a,6.2,12.4,376,L[4][1],dy=12,xt=10.4);tingkat(a,.4,12.4,-411.1,'NaCl(s)',dy=-12,xt=6)
    for x,p,q,c,s in((4.2,0,107.5,r,'+107,5'),(4.2,107.5,603.3,r,'+495,8'),(4.2,603.3,724.6,r,'+121,3'),(7.4,724.6,376,t,'−348,6'),(4.2,0,-411.1,t,'−411,1')):
        arr(a,(x,p),(x,q),c);a.text(x+.2,(p+q)/2,s,va='center',color=c)
    arr(a,(9.6,-411.1),(9.6,376),'#d49a1a',lw=3.4);a.text(9.9,-20,'entalpi kisi\n+787,1 kJ mol$^{-1}$',va='center',weight='bold');save(fig,'bornhaber')
def siklus():
    fig,a=start(1,3.1,6,True);a.set(xlim=(0,12),ylim=(0,6.6))
    for x,y,s in((2,5.2,'pereaksi, $T_2$'),(10,5.2,'hasil, $T_2$'),(2,1.2,'pereaksi, $T_1$'),(10,1.2,'hasil, $T_1$')):a.text(x,y,s,ha='center',va='center',bbox=dict(boxstyle='round,pad=.45',fc=bg,ec=k))
    arr(a,(3.9,5.2),(8.4,5.2),r,lw=2.6);a.text(6.1,5.65,'Δ$_\\mathrm{r}H$°($T_2$)',ha='center',color=r);arr(a,(3.9,1.2),(8.4,1.2),t,lw=2.6);a.text(6.1,.45,'Δ$_\\mathrm{r}H$°($T_1$)',ha='center',color=t)
    arr(a,(2,4.5),(2,1.9),t,lw=2.6);a.text(2.3,3.2,'pereaksi mendingin',va='center');arr(a,(10,1.9),(10,4.5),t,lw=2.6);a.text(9.7,3.2,'hasil dipanaskan',va='center',ha='right');save(fig,'siklus')
def kirchhoff():
    fig,a=start(1,3.3,6);T=np.linspace(T0,900,300);y=-91.88+2*dh('NH3',T)-dh('N2',T)-3*dh('H2',T);y2=-91.88-.04434*(T-T0)
    a.plot(T,y,color=r,lw=2.4);a.plot(T,y2,color=t,lw=2,ls='--');a.text(560,-99.6,'kapasitas kalor\nberubah',color=r);a.text(560,-112.5,'kapasitas kalor\ntetap',color=t)
    a.axvline(723,color=k,lw=.9,ls=':');a.text(730,-91.8,'723 K');a.set(xlabel='Suhu (K)',ylabel='Δ$_\\mathrm{r}H$° (kJ mol$^{-1}$)',xlim=(298,900),ylim=(-120,-90));save(fig,'kirchhoff')
def nyala():
    fig,a=start(1,3.5,6.2);T=np.linspace(T0,2800,1500);h=dh('CO2',T)+2*dh('H2O',T)+7.52*dh('N2',T);h2=h+7.52*dh('N2',T)+2*dh('O2',T)
    a.plot(T,h,color=r,lw=2.4);a.plot(T,h2,color=b_,lw=2.4);a.axhline(802.4,color=k,lw=1.3,ls='--');a.text(330,825,'802 kJ dari reaksi')
    for hh,c in((h,r),(h2,b_)):
        x=np.interp(802.4,hh,T);a.plot([x,x],[0,802.4],color=c,lw=1,ls=':');a.plot(x,802.4,'o',color=c,ms=6);a.text(x+25,40,f'{x:,.0f} K'.replace(',',' '),color=c)
    a.text(1730,330,'udara tepat cukup',color=r);a.text(1130,960,'udara dua kali',color=b_,ha='right');a.set(xlabel='Suhu (K)',ylabel='Entalpi gas hasil (kJ)',xlim=(298,2800),ylim=(0,1150));save(fig,'nyala')
def bahanbakar():
    fig,ax=start(2,3.5,7.6);n=['H₂, 700 bar','metana, 1 bar','propana, cair','oktana, cair','etanol, cair','metanol, cair','grafit'];A=[141.8,55.5,50.3,47.9,29.7,22.7,32.8];B=[5.56,.036,24.8,33.5,23.3,17.8,74];c=[t]+[r]*3+[o]*2+[k]
    for a,v,l,m in zip(ax,(A,B),('kJ per gram','MJ per liter'),(172,90)):
        y=np.arange(7)[::-1];a.barh(y,v,color=c,height=.62);a.grid(False);a.set(xlabel=l,xlim=(0,m),yticks=y);a.set_yticklabels(n if a is ax[0] else []);a.spines['left'].set_visible(False);a.tick_params(axis='y',length=0)
        for yy,vv in zip(y,v):a.text(vv+m*.015,yy,('%g'%vv).replace('.',','),va='center')
    save(fig,'bahanbakar')
def pelarutan():
    fig,a=start(1,4.0,6.4,True);a.set(xlim=(0,12),ylim=(-90,870))
    tingkat(a,.5,8,787.1,'Na⁺(g) + Cl⁻(g)',dy=12);tingkat(a,.5,3.6,0,'NaCl(s)',dy=-14);tingkat(a,4.8,8,3.7,'Na⁺(aq) + Cl⁻(aq)',dy=-18)
    arr(a,(2,5),(2,780),r,lw=2.6);a.text(2.2,400,'entalpi kisi\n+787,1',va='center');arr(a,(6.4,780),(6.4,10),t,lw=2.6);a.text(6.6,400,'hidrasi\n−783,4',va='center')
    kotak(a,9.2,30,2.6,260,bg,k,1);a.plot([9.5,10.3],[80,80],color=k,lw=2.4);a.plot([10.7,11.5],[210,210],color=k,lw=2.4);arr(a,(10.5,80),(10.5,210),'#d49a1a',lw=2.8);a.text(10.5,300,'+3,7 kJ mol$^{-1}$',ha='center',weight='bold');a.text(10.5,-12,'diperbesar,\ntanpa skala',ha='center',va='top',fontsize=9.5);save(fig,'pelarutan')
def katup():
    fig,a=start(1,3.2,7.4,True);a.set(xlim=(0,16),ylim=(-1.2,6.4),aspect='equal');from matplotlib.patches import Polygon
    kotak(a,0,1,16,2.4,'#f7ead9');a.plot([0,16],[1,1],color=k,lw=2.6);a.plot([0,16],[3.4,3.4],color=k,lw=2.6)
    a.add_patch(Polygon([(7.4,1),(8.6,1),(8,2.05)],fc='#8a7b72',ec=k));a.add_patch(Polygon([(7.4,3.4),(8.6,3.4),(8,2.35)],fc='#8a7b72',ec=k))
    rg=np.random.default_rng(5)
    for q in range(40):a.add_patch(Circle((.35+(q%10)*.7+rg.uniform(-.12,.12),1.35+(q//10)*.57+rg.uniform(-.1,.1)),.11,fc=r,ec='none'))
    for q in range(9):a.add_patch(Circle((9.4+(q%5)*1.4+rg.uniform(-.2,.2),1.6+(q//5)*1.1+rg.uniform(-.2,.2)),.11,fc=r,ec='none'))
    a.add_patch(Rectangle((2.6,.45),10.8,3.5,fc='none',ec=t,ls='--',lw=2));a.text(8,4.2,'batas sistem',ha='center',color=t)
    termo(a,2.6,2.2,3.2,.72);termo(a,13.4,2.2,3.2,.62);a.text(3.1,5.3,'298,15 K',weight='bold');a.text(12.9,5.3,'296,23 K',weight='bold',ha='right')
    arr(a,(.3,.15),(2.4,.15),r,lw=2.4);a.text(.2,-.85,'didorong masuk: $p_1V_1$');arr(a,(13.6,.15),(15.7,.15),r,lw=2.4);a.text(15.9,-.85,'mendorong keluar: $p_2V_2$',ha='right');a.text(.2,5.3,'10 bar');a.text(15.8,5.3,'1 bar',ha='right');save(fig,'katup')
def jt():
    fig,a=start(1,3.7,6.2);PS=CP.PropsSI
    for f,l,c,m in(('Helium','He',b_,200),('Hydrogen','H₂',t,200),('Nitrogen','N₂',r,200),('Argon','Ar','#d49a1a',200),('CarbonDioxide','CO₂',k,50)):
        ps=np.linspace(1,m,60);y=[]
        for p in ps:y.append(PS('T','H',PS('H','T',T0,'P',p*1e5,f),'P',1e5,f)-T0)
        a.plot(ps,y,color=c,lw=2.2);a.text(ps[-1]+3,y[-1],l,color=c,va='center')
    a.plot([1,200],[0,-.215*199],color=r,lw=1.2,ls='--');a.axhline(0,color=k,lw=1);a.set(xlabel='Tekanan masuk (bar)',ylabel='Perubahan suhu di katup (K)',xlim=(0,215),ylim=(-85,22));save(fig,'jt')
def inversi():
    fig,a=start(1,3.7,5.8);PS=CP.PropsSI;m=lambda T,p:PS('d(T)/d(P)|H','T',T,'P',p*1e5,'Nitrogen')
    Tt=np.arange(100,607,4.);P=[]
    for T in Tt:
        ps=np.linspace(1,450,900);v=np.array([m(T,p) if (T>126.3 or p>1.05*PS('P','T',T,'Q',0,'Nitrogen')/1e5) else np.nan for p in ps]);i=[j for j in range(len(ps)-1) if v[j]>0>=v[j+1]];P.append(ps[i[0]] if i else np.nan)
    P=np.array(P);ok=~np.isnan(P);print('puncak',np.nanmax(P),Tt[np.nanargmax(P)],'298K',np.interp(298,Tt[ok],P[ok]))
    a.fill_betweenx(Tt[ok],0,P[ok],color='#cfe3ee');a.plot(P[ok],Tt[ok],color=r,lw=2.4);a.axhline(298,color=k,lw=1,ls='--');a.text(425,305,'298 K',ha='right');a.text(120,350,'mendingin\nμ$_\\mathrm{JT}$ > 0',ha='center',color=b_);a.text(330,520,'menghangat\nμ$_\\mathrm{JT}$ < 0',ha='center',color=r);a.set(xlabel='Tekanan (bar)',ylabel='Suhu (K)',xlim=(0,430),ylim=(80,650));save(fig,'inversi')
if __name__=='__main__':
    for n in(sys.argv[1:] or ['seng','dorong','cp','bom','busa','termogram','pemanasan','hess','formasi','ikatan','bornhaber','siklus','kirchhoff','nyala','bahanbakar','pelarutan','katup','jt','inversi']):globals()[n]()
