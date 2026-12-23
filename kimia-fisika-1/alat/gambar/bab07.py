"""Gambar Bab 7. Jalankan: python3 -B alat/gambar/bab07.py [nama ...]  Data dan model tertulis di tiap fungsi."""
import sys,io
import matplotlib as mpl; mpl.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Circle,Rectangle,FancyArrowPatch
from matplotlib.ticker import FuncFormatter
from PIL import Image
from pathlib import Path
import numpy as np
out=Path(__file__).resolve().parents[2]/'bab07'/'fig'; out.mkdir(exist_ok=True)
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
def dua_film():
    fig,ax=start(2,2.7,7.3,True)
    for a,jd,q,c in ((ax[0],'Film asli',1,t),(ax[1],'Film mundur',-1,r)):
        a.set(xlim=(0,10),ylim=(0,5.6),aspect='equal');a.set_title(jd,weight='bold',size=11)
        a.add_patch(Rectangle((.3,.5),9.4,4.3,fc='white',ec=k,lw=3))
        a.add_patch(Rectangle((1,1.4),2.7,2.3,fc='#eaa58f',ec=k,lw=1.4));a.add_patch(Rectangle((6.3,1.4),2.7,2.3,fc='#b9d8d3',ec=k,lw=1.4))
        a.text(2.35,2.9,'400 K',ha='center',weight='bold');a.text(7.65,2.9,'300 K',ha='center',weight='bold')
        a.text(2.35,1.9,'−100 J' if q>0 else '+100 J',ha='center');a.text(7.65,1.9,'+100 J' if q>0 else '−100 J',ha='center')
        p=((3.9,2.55),(6.1,2.55));arr(a,*(p if q>0 else p[::-1]),c,lw=4);a.text(5,3.0,'100 J',ha='center',color=c,weight='bold')
        a.text(5,.75,'jumlah Δ$U$ = 0',ha='center',size=10)
    save(fig,'dua-film')
def laju():
    fig,a=start(1,3.2,6.6);x=np.logspace(0,5.4,400)
    for tau,ls in ((125,'-'),(25000,'--')):
        a.plot(x,350+50*np.exp(-x/tau),color=r,lw=2.3,ls=ls);a.plot(x,350-50*np.exp(-x/tau),color=t,lw=2.3,ls=ls)
    a.set_xscale('log');a.set_xticks([1,60,3600,86400]);a.set_xticklabels(['1 s','1 menit','1 jam','1 hari']);a.minorticks_off();a.set(xlim=(1,2.5e5),ylim=(290,410),ylabel='Suhu (K)',xlabel='Waktu setelah dihubungkan')
    a.text(55,371,'batang tembaga',ha='right',size=10);a.text(22000,383,'batang kayu',ha='left',size=10);a.text(1.3,403,'balok kiri',color=r,weight='bold');a.text(1.3,308,'balok kanan',color=t,weight='bold');save(fig,'laju')
def mesin():
    fig,ax=start(2,3.7,7.3,True)
    for a,balik in ((ax[0],0),(ax[1],1)):
        a.set(xlim=(0,10),ylim=(0,10),aspect='equal');a.set_title('Mesin pendingin' if balik else 'Mesin kalor',weight='bold',size=11)
        a.add_patch(Rectangle((.8,8.3),6.4,1.4,fc='#eaa58f',ec=k,lw=1.3));a.text(4,9,'reservoir panas $T_h$',ha='center',va='center')
        a.add_patch(Rectangle((.8,.3),6.4,1.4,fc='#b9d8d3',ec=k,lw=1.3));a.text(4,1,'reservoir dingin $T_c$',ha='center',va='center')
        def band(x0,y0,x1,y1,w,c):
            d=np.array([x1-x0,y1-y0],float);L=np.hypot(*d);d/=L;n=np.array([-d[1],d[0]]);P=np.array([x0,y0]);Q=np.array([x1,y1]);h=.7;B=Q-d*h
            a.add_patch(plt.Polygon([P+n*w/2,B+n*w/2,B+n*(w/2+.28),Q,B-n*(w/2+.28),B-n*w/2,P-n*w/2],fc=c,ec='none',alpha=.85))
        # 1000 J = lebar 2,0
        if not balik: band(4,8.2,4,6.05,2.0,r);band(4,3.95,4,1.8,1.2,t);band(5.1,5,8.6,5,.8,o)
        else: band(4,6.05,4,8.2,2.0,r);band(4,1.8,4,3.95,1.2,t);band(8.6,5,5.15,5,.8,o)
        a.add_patch(Circle((4,5),1.15,fc=bg,ec=k,lw=1.8,zorder=4));a.text(4,5,'mesin',ha='center',va='center',weight='bold',zorder=5)
        a.text(2.45,7.1,'1 000 J',ha='right',va='center');a.text(2.9,2.9,'600 J',ha='right',va='center');a.text(6.9,5.95,'kerja 400 J',ha='center')
    save(fig,'mesin')
def setara():
    fig,a=start(1,3.6,6.6,True);a.set(xlim=(0,12),ylim=(0,7.4),aspect='equal')
    a.add_patch(Rectangle((.5,6.2),11,.95,fc='#eaa58f',ec=k,lw=1.3));a.text(6,6.67,'reservoir panas',ha='center',va='center');a.add_patch(Rectangle((.5,.25),11,.95,fc='#b9d8d3',ec=k,lw=1.3));a.text(6,.72,'reservoir dingin',ha='center',va='center')
    a.add_patch(Rectangle((1.3,2.35),9.3,2.7,fc='none',ec=k,lw=1.4,ls='--'))
    for x,s in ((3.2,'mesin\nterlarang'),(8.6,'kulkas')): a.add_patch(Circle((x,3.7),1.05,fc=bg,ec=k,lw=1.7));a.text(x,3.7,s,ha='center',va='center',weight='bold',size=10)
    arr(a,(3.2,6.15),(3.2,4.8),r,lw=2.2);a.text(3.45,5.55,'400 J',va='center');arr(a,(4.3,3.7),(7.5,3.7),teks,lw=2.2);a.text(5.9,3.95,'kerja 400 J',ha='center')
    arr(a,(8.6,4.8),(8.6,6.15),r,lw=5);a.text(8.95,5.55,'2 000 J',va='center');arr(a,(8.6,1.25),(8.6,2.6),t,lw=4);a.text(8.95,1.8,'1 600 J',va='center');save(fig,'setara')
def carnot():
    fig,a=start(1,3.9,5.9);b=(5/3)**1.5;P=lambda T,V:.08314*T/V
    V1=np.linspace(10,20,80);V2=np.linspace(20,20*b,80);V3=np.linspace(20*b,10*b,80);V4=np.linspace(10*b,10,80)
    p1=P(500,V1);p2=P(500,20)*(20/V2)**(5/3);p3=P(300,V3);p4=P(500,10)*(10/V4)**(5/3)
    a.fill(np.r_[V1,V2,V3,V4],np.r_[p1,p2,p3,p4],color=o,alpha=.3,lw=0)
    for V,p,c,ls in ((V1,p1,r,'-'),(V2,p2,k,'--'),(V3,p3,t,'-'),(V4,p4,k,'--')): a.plot(V,p,color=c,lw=2.4,ls=ls)
    for n,V,p,dx,dy in (('A',10,p1[0],-1.7,0),('B',20,p1[-1],.9,.13),('C',20*b,p3[0],.9,.1),('D',10*b,p3[-1],-1.2,-.33)): a.plot(V,p,'o',color=k,ms=6,zorder=5);a.text(V+dx,p+dy,n,weight='bold',size=12)
    a.text(15.5,2.95,'500 K, +2 881 J',color=r,weight='bold');a.text(28,.42,'300 K, −1 729 J',color=t,weight='bold',ha='center');a.text(20.6,1.5,'1 153 J',ha='center',size=10,weight='bold')
    a.text(30,1.32,'adiabat',size=10);a.text(12.6,1.75,'adiabat',size=10,ha='right');a.set(xlim=(5,48),ylim=(0,4.6),xlabel='Volume (L)',ylabel='Tekanan (bar)');save(fig,'carnot')
def efisiensi():
    fig,a=start(1,3.5,6.4);x=np.linspace(25,800,400)
    for tc,c,ls,n,ty in ((25,r,'-','$T_c$ = 25 °C',.735),(80,t,'--','$T_c$ = 80 °C',.615)):
        X=x[x>=tc];y=1-(tc+273.15)/(X+273.15);a.plot(X,y,color=c,lw=2.3,ls=ls)
    a.text(805,.735,'$T_c$ = 25 °C',color=r,ha='right',weight='bold');a.text(805,.575,'$T_c$ = 80 °C',color=t,ha='right',weight='bold')
    for n,h,tc,e,dx,ha in (('West Thurrock',565,25,.36,12,'left'),('CANDU',300,25,.30,12,'left'),('Larderello',250,80,.16,12,'left')):
        m=1-(tc+273.15)/(h+273.15);a.plot([h,h],[e,m],color=k,lw=1,ls=':');a.plot(h,m,'s',color=k,ms=4);a.plot(h,e,'o',color=o,mec=k,ms=9);a.text(h+dx,e-.005,n,va='center',ha=ha,size=10)
    a.set(xlim=(0,820),ylim=(0,.8),xlabel='Suhu reservoir panas (°C)',ylabel='Efisiensi');save(fig,'efisiensi')
def cop():
    fig,a=start(1,3.3,6.0);d=np.linspace(4,60,300);a.plot(d,313/d,color=r,lw=2.4);a.plot(d,273/d,color=t,lw=2.4,ls='--');a.text(11.5,31,'pompa kalor',color=r,weight='bold');a.text(6.2,20,'pendingin',color=t,weight='bold',ha='center')
    for q in (20,40):a.plot(q,313/q,'o',color=r,ms=6);a.text(q+1,313/q+1.4,koma(313/q,1),size=10,color=r);a.plot(q,273/q,'o',color=t,ms=6);a.text(q-1,273/q-1.4,koma(273/q,1),size=10,ha='right',va='top',color=t)
    a.set(xlim=(0,62),ylim=(0,60),xlabel='Beda suhu yang harus diatasi (K)',ylabel='COP terbesar');save(fig,'cop')
def ubin():
    fig,a=start(1,4.3,5.4,True);n=5/3
    # sketsa: isoterm pV = T, adiabat pV^4 = exp(s); pangkat 4 supaya kemiringannya mudah dibedakan
    xy=lambda T,s:(np.exp((s-np.log(T))/3),T/np.exp((s-np.log(T))/3))
    th=np.linspace(0,2*np.pi,400);Tc=1+.36*np.sin(th);Sc=1.2+1.15*np.cos(th)
    a.plot(*xy(Tc,Sc),color=k,lw=3,zorder=5)
    N=8;e=np.linspace(Sc.min(),Sc.max(),N+1)
    for i in range(N):
        m=(e[i]+e[i+1])/2;up=th<np.pi
        f=lambda mask:np.interp(m,*map(np.array,zip(*sorted(zip(Sc[mask],Tc[mask])))))
        T1,T0=f(up),f(~up);s=np.linspace(e[i],e[i+1],12);T=np.linspace(T0,T1,30)
        X=np.r_[xy(T1,s)[0],xy(T[::-1],e[i+1])[0],xy(T0,s[::-1])[0],xy(T,e[i])[0]];Y=np.r_[xy(T1,s)[1],xy(T[::-1],e[i+1])[1],xy(T0,s[::-1])[1],xy(T,e[i])[1]]
        a.fill(X,Y,fc=(g if i%2 else o),alpha=.35,ec=r,lw=1.2)
    x0,x1=a.get_xlim();y0,y1=a.get_ylim();a.set(xlim=(x0-.16,x1),ylim=(y0-.12,y1+.03));arr(a,(x0-.1,y0-.05),(x1,y0-.05),k,lw=1.1);arr(a,(x0-.1,y0-.05),(x0-.1,y1),k,lw=1.1);a.text(x1,y0-.07,'volume',ha='right',va='top');a.text(x0-.07,y1,'tekanan',va='top');save(fig,'ubin')
def ts():
    fig,a=start(1,3.5,5.6);w=5.763;a.fill([0,w,w,0],[300,300,500,500],color=t,alpha=.25,lw=0);a.fill([0,w,w,0],[0,0,300,300],color=g,alpha=.3,lw=0);a.plot([0,w,w,0,0],[500,500,300,300,500],color=k,lw=2.3)
    for n,x,y,dx,dy in (('A',0,500,-.35,12),('B',w,500,.12,12),('C',w,300,.12,-12),('D',0,300,-.35,-12)):a.plot(x,y,'o',color=k,ms=6);a.text(x+dx,y+dy,n,weight='bold',size=12,va='center')
    a.text(w/2,400,'kerja 1 153 J',ha='center',va='center',weight='bold',color=t,size=12);a.text(w/2,150,'dibuang 1 729 J',ha='center',va='center',weight='bold',color=teks,size=12);a.set(xlim=(-.9,7),ylim=(0,570),xlabel='Entropi terhadap keadaan A (J K$^{-1}$)',ylabel='Suhu (K)');save(fig,'ts')
def puncak():
    fig,a=start(1,3.3,6.0);x=np.linspace(296,404,300);f=lambda x:500*np.log(x*(700-x)/120000);a.plot(x,f(x),color=r,lw=2.5);a.plot([400,350],[0,f(350)],'o',color=k,ms=7,zorder=5)
    a.text(351.5,10.9,'10,31',ha='left');a.text(396,.35,'awal film',ha='right') ;a.axvline(350,color=k,lw=.9,ls=':')
    arr(a,(391,5.6),(371,10.2),t);arr(a,(309,5.6),(329,10.2),t);a.set(xlim=(294,406),ylim=(-1.6,12.8),xlabel='Suhu balok kiri (K)',ylabel='Δ$S$ total (J K$^{-1}$)');save(fig,'puncak')
def celah():
    fig,a=start(1,3.7,6.8);L=[(0,1.5,500),(1.5,3,480),(5,6.5,320),(6.5,8,300)]
    for x0,x1,T in L:a.plot([x0,x1],[T,T],color=k,lw=3);
    a.text(.05,510,'reservoir 500 K');a.text(1.75,452,'gas 480 K');a.text(5.05,332,'gas 320 K');a.text(6.6,272,'reservoir 300 K')
    for x,y0,y1,s,c in ((1.5,500,480,'+0,240 J K$^{-1}$',r),(6.5,320,300,'+0,400 J K$^{-1}$',r)):a.add_patch(Rectangle((x-.13,y1),.26,y0-y1,fc=c,ec='none',alpha=.8))
    a.text(1.8,490,'+0,240 J K$^{-1}$',color=r,weight='bold',va='center');a.text(6.8,322,'+0,400 J K$^{-1}$',color=r,weight='bold',va='center')
    arr(a,(3,480),(5,320),t,lw=3);a.text(4.25,410,'mesin reversibel\nkerja 960 J',color=t,weight='bold',va='center');a.text(2.1,390,'masuk 2 881 J\nkeluar 1 921 J',ha='center',va='center',size=10)
    a.set(xlim=(-.2,9),ylim=(255,535),ylabel='Suhu (K)',xticks=[]);a.spines['bottom'].set_visible(False);save(fig,'celah')
def empat():
    from itertools import combinations
    fig,a=start(1,4.2,6.8,True);a.set(xlim=(-.7,10),ylim=(-1.5,7.2),aspect='equal')
    for n in range(5):
        S=list(combinations(range(4),n))
        for i,s in enumerate(S):
            x,y=n*2,i*1.15;a.add_patch(Rectangle((x,y),1.6,.95,fc='white',ec=k,lw=1.1));a.plot([x+.8]*2,[y,y+.95],color=k,lw=.8,ls=':')
            for j in range(4):
                kiri=j in s;px=x+(.22 if kiri else 1.02)+.36*(j%2);py=y+.27+.41*(j//2);a.add_patch(Circle((px,py),.165,fc=r if kiri else t,ec='none'));a.text(px,py-.012,'abcd'[j],color='white',size=7.5,ha='center',va='center',weight='bold')
        a.text(n*2+.8,-.35,str(n),ha='center',weight='bold',va='center');a.text(n*2+.8,len(S)*1.15+.12,f'$W$ = {len(S)}',ha='center',size=10)
    a.text(4.8,-1.05,'jumlah partikel di ruang kiri',ha='center');save(fig,'empat')
def butir():
    fig,a=start(1,3.1,5.8);W=[28,63,90,100,90,63,28]
    a.bar(range(7),W,color=[r]+[g]*2+[t]+[g]*2+[r],width=.76)
    for i,w in enumerate(W):a.text(i,w+2,str(w),ha='center',size=10.5)
    a.set_xticks(range(7),['6|0','5|1','4|2','3|3','2|4','1|5','0|6']);a.xaxis.set_major_formatter(FuncFormatter(lambda x,i:['6|0','5|1','4|2','3|3','2|4','1|5','0|6'][int(round(x))] if 0<=round(x)<7 else ''));a.set(ylim=(0,115),xlabel='Butir energi di balok A | balok B',ylabel='Banyaknya keadaan mikro');save(fig,'butir')
def binomial():
    from math import lgamma
    fig,a=start(1,3.2,6.0)
    for N,c,ls in ((10,t,'--'),(100,teks,'-'),(1000,r,'-')):
        n=np.arange(N+1);l=np.array([lgamma(N+1)-lgamma(i+1)-lgamma(N-i+1) for i in n]);a.plot(n/N,np.exp(l-l.max()),color=c,lw=2.2,ls=ls,marker='o' if N==10 else None,ms=5)
    a.text(.2,.4,'10 molekul',color=t,weight='bold',ha='center');a.text(.6,.45,'100',color=teks,weight='bold',ha='left');a.text(.47,.95,'1 000',color=r,weight='bold',ha='right');a.set(xlim=(0,1),ylim=(0,1.08),xlabel='Fraksi molekul di separuh kiri',ylabel='Peluang relatif');save(fig,'binomial')
F=dict(dua_film=dua_film,laju=laju,mesin=mesin,setara=setara,carnot=carnot,efisiensi=efisiensi,cop=cop,ubin=ubin,ts=ts,puncak=puncak,celah=celah,empat=empat,butir=butir,binomial=binomial)
for n in (sys.argv[1:] or F): F[n.replace('-','_')]()
