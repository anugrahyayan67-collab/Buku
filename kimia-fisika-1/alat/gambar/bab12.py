"""Gambar Bab 12. Jalankan: python3 -B alat/gambar/bab12.py [nama ...]  Data dan model tertulis di tiap fungsi."""
import sys,io
import matplotlib as mpl; mpl.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Circle,Rectangle,FancyArrowPatch
from matplotlib.ticker import FuncFormatter
from PIL import Image
from pathlib import Path
import numpy as np
out=Path(__file__).resolve().parents[2]/'bab12'/'fig'; out.mkdir(exist_ok=True)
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
RT=2478.82;b_='#3b6ea5'
rng=np.random.default_rng(4)
def gelas(a,x,w,h,isi,c,n=0,cn=r,s=0):
    a.add_patch(Rectangle((x,0),w,isi,fc=c,ec='none'));a.plot([x,x,x+w,x+w],[h,0,0,h],color=k,lw=2)
    if n:
        r_=np.random.default_rng(s+3);nx=int(np.ceil((n*w/isi)**.5));ny=int(np.ceil(n/nx));q=0
        for i in range(ny):
            for j in range(nx):
                if q<n: a.add_patch(Circle((x+(j+.5+r_.uniform(-.2,.2))*w/nx,(i+.5+r_.uniform(-.2,.2))*isi/ny),.1,fc=cn,ec=k,lw=.5));q+=1
def cawan():
    fig,ax=start(2,2.7,7.4,True);air='#cfe3ee'
    for a,j,h1,h2 in zip(ax,('Awal','Beberapa minggu kemudian'),(1.5,.04),(1.5,2.95)):
        a.set(xlim=(-.5,8.5),ylim=(-.6,5),aspect='equal');a.set_title(j,weight='bold',size=11)
        gelas(a,.7,2.7,2.2,h1,air);gelas(a,4.6,2.7,3.1,h2,'#e6d9ea',9,r)
        th=np.linspace(0,np.pi,60);a.plot(4+4.2*np.cos(th),.6+3.9*np.sin(th),color=k,lw=1.2);a.plot([-.2,-.2],[-.1,.6],color=k,lw=1.2);a.plot([8.2,8.2],[-.1,.6],color=k,lw=1.2);a.plot([-.5,8.5],[-.1,-.1],color=k,lw=2.5)
        a.text(2.05,-.5,'air murni',ha='center',fontsize=9.5);a.text(5.95,-.5,'larutan gula',ha='center',fontsize=9.5)
    arr(ax[0],(2.1,2.5),(5.9,2.5),t,cs='arc3,rad=-.45');ax[0].text(4,3.75,'uap air',color=t,ha='center',fontsize=9.5);save(fig,'cawan')
def tetangga():
    fig,ax=start(2,3,7,True)
    for i,a in enumerate(ax):
        a.set(xlim=(-3,3),ylim=(-3,3),aspect='equal');a.set_title(('A murni','Di dalam campuran')[i],weight='bold',size=11);q=0
        for y in range(-2,3):
            for x in np.arange(-2.5,3,1)+(.5 if y%2 else 0):
                if abs(x)>2.6: continue
                pus=(y==0 and abs(x-.5)<.1);B=i and not pus and [1,0,1,0,0,1,1,0,1,1,0,1,0,1,0,1,1,0,0,1,1,0,1,0,1,0,0,1][q%28];q+=1
                a.add_patch(Circle((x,y*.87),.46,fc=t if B else g,ec=k,lw=2.4 if pus else .6))
                a.text(x,y*.87,'B' if B else 'A',ha='center',va='center',fontsize=10,color='w' if B else k,weight='bold' if pus else 'normal')
    save(fig,'tetangga')
def campur():
    fig,a=start(1,3.3,5.8);x=np.linspace(1e-6,1-1e-6,600);G=RT*(x*np.log(x)+(1-x)*np.log(1-x))/1e3
    a.plot(x,-G,color=t,lw=2.2);a.plot(x,G,color=r,lw=2.2);a.axhline(0,color=k,lw=1.4,ls='--')
    a.text(.5,1.35,'$T$Δ$S$',ha='center',color=t);a.text(.5,-1.45,'Δ$G$',ha='center',color=r);a.text(.5,.12,'Δ$H$',ha='center');a.set(xlabel='$x$ komponen A',ylabel='kJ mol$^{-1}$',xlim=(0,1),ylim=(-2.1,2.1));save(fig,'campur')
def beta():
    fig,a=start(1,3.4,5.8);x=np.linspace(1e-6,1-1e-6,600);f=lambda b:x*np.log(x)+(1-x)*np.log(1-x)+b*x*(1-x)
    for b,c in ((0,k),(1,t),(2,teks),(3,r)):
        y=f(b);a.plot(x,y,color=c,lw=2);a.text(.5,y[300]+(.03 if b<3 else .03),f'β = {b}',ha='center',color=c,fontsize=10)
    a.plot([.0707,.9293],[-.0583]*2,'o--',color=r,ms=5,lw=1);a.set(xlabel='$x$ komponen A',ylabel='Δ$G$ / $RT$ per mol',xlim=(0,1),ylim=(-.75,.15));save(fig,'beta')
A_,T_=12.7,3.8
def raoult():
    fig,a=start(1,3.7,6.2);x=np.linspace(0,1,200);p=T_+(A_-T_)*x;y=x*A_/p
    a.plot(x,p,color=k,lw=2.4);a.plot(x,x*A_,color=r,lw=1.6);a.plot(x,(1-x)*T_,color=t,lw=1.6);a.plot(y,p,color=k,lw=1.6,ls='--')
    a.plot([.4,.690],[7.36]*2,'o-',color=teks,lw=1.8);a.text(.28,7.6,'cairan',color=teks);a.text(.72,7.0,'uap',color=teks)
    a.text(.12,5.4,'total',rotation=33);a.text(.8,9.35,'benzena',color=r,rotation=43);a.text(.72,1.45,'toluena',color=t,rotation=-15)
    a.set(xlabel='fraksi mol benzena',ylabel='tekanan (kPa)',xlim=(0,1),ylim=(0,13.5));save(fig,'raoult')
def suling():
    fig,a=start(1,4,4.4);x=np.linspace(0,1,200);f=lambda x:x*A_/(T_+(A_-T_)*x);a.plot(x,f(x),color=r,lw=2.2);a.plot([0,1],[0,1],color=k,lw=1)
    c=.4;X=[.4];Y=[.4]
    for i in range(3): d=f(c);X+=[c,d];Y+=[d,d];a.text(c+.02,d-.05,f'{i+1}',color=t,weight='bold');c=d
    a.plot([.4,.4],[0,.4],color=t,lw=1,ls=':');a.plot(X,Y,color=t,lw=1.8);a.set(xlabel='$x$ benzena di cairan',ylabel='$y$ benzena di uap',xlim=(0,1),ylim=(0,1),aspect='equal');save(fig,'suling')
def aseton():
    fig,a=start(1,3.9,6.6);D=np.array([[0,0,293],[.2003,.1434,262],[.4188,.4368,248],[.5061,.5625,255],[.6034,.6868,267],[.8147,.8961,307],[1,1,344.5]]);x=D[:,0];pa=D[:,1]*D[:,2]*.133322;pc=(1-D[:,1])*D[:,2]*.133322
    ax_=np.polyfit((1-x[1:-1])**1,np.log(pa[1:-1]/x[1:-1]/pa[-1])/(1-x[1:-1])**2,1);cx=np.polyfit(x[1:-1],np.log(pc[1:-1]/(1-x[1:-1])/pc[0])/x[1:-1]**2,1)
    X=np.linspace(0,1,200);a.plot(X,X*pa[-1]*np.exp((1-X)**2*np.polyval(ax_,1-X)),color=r,lw=2.2);a.plot(X,(1-X)*pc[0]*np.exp(X**2*np.polyval(cx,X)),color=t,lw=2.2)
    a.plot(x,pa,'o',color=r,ms=6);a.plot(x,pc,'s',color=t,ms=6);a.plot(X,X*pa[-1],color=r,lw=1,ls='--');a.plot(X,(1-X)*pc[0],color=t,lw=1,ls='--')
    m=X<=.45;a.plot(X[m],16.6*X[m],color=r,lw=1.4,ls=':');a.plot(1-X[m],18.7*X[m],color=t,lw=1.4,ls=':')
    print('K kurva',pa[-1]*np.exp(np.polyval(ax_,1)),pc[0]*np.exp(np.polyval(cx,1)))
    a.text(.73,38.5,'aseton',color=r,ha='right');a.text(.03,28.5,'kloroform',color=t);a.text(.46,6.3,'Henry',color=r,fontsize=9.5);a.text(.5,10.2,'Henry',color=t,fontsize=9.5,ha='right');a.text(.5,25.2,'Raoult',color=r,fontsize=9.5,ha='right',rotation=36)
    a.set(xlabel='fraksi mol aseton di cairan',ylabel='tekanan parsial (kPa)',xlim=(0,1),ylim=(0,48));save(fig,'aseton')
def botol():
    fig,a=start(1,3.1,5.8);H=55.51/1670;V=np.linspace(.02,.5,200);f=lambda V:H*V/(H*V+(.53-V)*100/RT);a.plot((.5-V)/.5*100,100*f(V),color=r,lw=2.3);a.plot([50],[100*f(.25)],'o',color=k);a.text(53,46,'Contoh 12.kepala'.replace('kepala',KEP))
    a.set(xlabel='bagian yang sudah dituang (%)',ylabel='CO₂ yang tetap di cairan (%)',xlim=(0,100),ylim=(0,100));save(fig,'botol')
def oksigen():
    fig,a=start(1,3.1,5.8);T=np.linspace(0,45,100);f=lambda T:.21/(4.34e4*np.exp(1500*(1/298.15-1/(273.15+T))))*55.51*32e3
    a.plot(T,f(T),color=b_,lw=2.4);a.axhspan(0,5,color='#f3dcd2');a.text(1,3.6,'banyak ikan mulai tertekan',fontsize=9.5);a.plot([25,35],[f(25),f(35)],'o',color=k);a.text(25.5,f(25)+.4,'8,6');a.text(35.5,f(35)+.4,'7,3');a.set(xlabel='suhu (°C)',ylabel='O₂ terlarut (mg L$^{-1}$)',xlim=(0,45),ylim=(0,15));save(fig,'oksigen')
def muT():
    fig,a=start(1,3.8,6.8);T=np.linspace(0,10,50);tf,tb=3,7
    s=lambda T:-.28*(T-tf);l=lambda T:-.55*(T-tf);v=lambda T:l(tb)-2.0*(T-tb);d=.42
    a.plot(T,s(T),color=b_,lw=2);a.plot(T,l(T),color=t,lw=2);a.plot(T,l(T)-d,color=t,lw=2,ls='--');m=T>5;a.plot(T[m],v(T[m]),color=r,lw=2)
    t1=tf-d/.27;t2=tb+d/1.45;yb=-4.6
    for x,y,c in((tf,l(tf),k),(tb,l(tb),k),(t1,s(t1),teks),(t2,v(t2),teks)): a.plot([x,x],[y,yb],color=c,lw=.9,ls=':');a.plot(x,y,'o',color=c,ms=6)
    arr(a,(tf,-4.1),(t1,-4.1),teks);arr(a,(tb,-4.1),(t2+.12,-4.1),teks);a.text((tf+t1)/2,-3.95,'Δ$T_f$',ha='center',color=teks);a.text(tb-.15,-4.2,'Δ$T_b$',color=teks,ha='right')
    a.text(9.2,-1.55,'padat',color=b_);a.text(.1,1.75,'cair murni',color=t);a.text(4.3,-1.75,'larutan',color=t);a.text(5.1,1.6,'uap',color=r)
    a.set(xlabel='suhu',ylabel='potensial kimia pelarut',xlim=(0,10),ylim=(yb,2.2),xticks=[],yticks=[]);a.grid(False);save(fig,'muT')
def es():
    fig,a=start(1,3.3,6);T=np.linspace(.05,20,800)
    for b,l,c,x,y in((.1,'0,10 mol kg$^{-1}$',b_,7,6),(1.03,'setara air laut',t,9.5,28),(5,'5,0 mol kg$^{-1}$',r,14.5,79)):
        a.plot(-T,100*np.minimum(1,1.86*b/T),color=c,lw=2.2);a.text(-x,y,l,color=c,ha='center',fontsize=9.5)
    a.set(xlabel='suhu (°C)',ylabel='air yang masih cair (%)',xlim=(-20,0),ylim=(0,105));save(fig,'es')
def larut():
    fig,a=start(1,3.4,6)
    for n,H,Tm,c,x,y in(('naftalena',19010,353.4,t,38,.55),('fenantrena',16460,372.4,b_,84,.62),('antrasena',29370,489,r,150,.2)):
        T=np.linspace(273,Tm,200);a.plot(T-273.15,np.exp(-H/8.314*(1/T-1/Tm)),color=c,lw=2.2);a.plot(Tm-273.15,1,'o',color=c);a.text(x,y,n,color=c,ha='right' if n=='naftalena' else 'left')
    a.set(xlabel='suhu (°C)',ylabel='kelarutan ideal, $x$',xlim=(0,225),ylim=(0,1.06));save(fig,'larut')
def osmo():
    fig,a=start(1,3.5,5.6,True);a.set(xlim=(0,10),ylim=(0,8.3),aspect='equal')
    a.add_patch(Rectangle((1,1),3.4,2.6,fc='#cfe3ee'));a.add_patch(Rectangle((4.4,1),3.6,2.6,fc='#e6d9ea'));a.add_patch(Rectangle((5.9,3.6),.6,3.2,fc='#e6d9ea'))
    a.plot([1,1,8,8,6.5,6.5],[4.6,1,1,3.6,3.6,7.9],color=k,lw=2);a.plot([4.4,4.4,5.9,5.9],[4.6,3.6,3.6,7.9],color=k,lw=2);a.plot([4.4,4.4],[1,3.6],color=r,lw=3.5,ls=(0,(2,.8)))
    for x,y in((5.2,1.6),(6.3,2.9),(7.2,1.7),(7.4,3.0),(6.1,1.5),(5.3,2.9),(6.2,4.6),(6.2,6.1)): a.add_patch(Circle((x,y),.13,fc=r,ec=k,lw=.5))
    arr(a,(3.2,2.3),(5.5,2.3),t);a.text(1.2,3.05,'air murni');a.text(4.4,.3,'membran',color=r,ha='center');a.text(8.15,2.2,'larutan')
    a.plot([4.4,7.4],[3.6,3.6],color=k,lw=.7,ls=':');arr(a,(7.2,3.65),(7.2,6.8),k,'<|-|>',1.2);a.plot([6.5,7.4],[6.8,6.8],color=k,lw=.7,ls=':');a.text(7.4,5.1,'$h$,  Π = ρ$gh$');save(fig,'osmo')
def sel():
    fig,ax=start(3,2.7,7.6,True)
    for a,j,w,h,z in zip(ax,('Lebih encer','Isotonik','Lebih pekat'),(1.55,1.35,1.2),(1.5,.8,.7),(1,0,-1)):
        a.set(xlim=(-2.6,2.6),ylim=(-2.4,2.4),aspect='equal');a.set_title(j,weight='bold',size=11);a.add_patch(Rectangle((-2.5,-2.3),5,4.6,fc='#eaf2f5',ec=k,lw=.8));th=np.linspace(0,2*np.pi,400)
        f=1+(.09*np.sin(14*th) if z<0 else 0);X=w*f*np.cos(th);Y=h*f*np.sin(th)*(1 if z else .72+.28*np.cos(th)**2*1.0);a.fill(X,Y,fc='#cf5a45',ec='#7e2317',lw=1.6)
        for s in(-1,1):
            if z>0: arr(a,(s*2.35,0),(s*1.2,0),b_);arr(a,(0,s*2.2),(0,s*1.15),b_)
            if z<0: arr(a,(s*.8,0),(s*2.2,0),b_);arr(a,(0,s*.4),(0,s*1.7),b_)
            if z==0: arr(a,(s*.9,0),(s*2.1,0),b_,'<|-|>')
        n=(3,10,26)[ax.tolist().index(a)];q=0
        while q<n:
            x,y=rng.uniform(-2.3,2.3),rng.uniform(-2.1,2.1)
            if (x/w)**2+(y/h)**2>1.7 and abs(y)>.25 and abs(x)>.25: a.add_patch(Circle((x,y),.07,fc=o,ec=k,lw=.4));q+=1
    save(fig,'sel')
def separuh():
    fig,a=start(1,3.3,6);f=np.linspace(.001,.8,200);a.plot(f*100,25.9/(1-f),color=r,lw=2.2);a.plot(f*100,-25.9*np.log(1-f)/f,color=t,lw=2.2);a.text(47,58,'air laut yang tersisa',color=r,ha='right');a.text(38,22,'rata-rata, setara kerja',color=t,fontsize=10);a.plot(50,35.9,'o',color=k)
    a.set(xlabel='bagian air yang diambil (%)',ylabel='tekanan (bar)',xlim=(0,80),ylim=(0,130));b=a.secondary_yaxis('right',functions=(lambda p:p/36,lambda e:e*36));b.set_ylabel('kerja terkecil (kWh m$^{-3}$)');b.yaxis.set_major_formatter(fmt);save(fig,'separuh')
def pipa():
    fig,a=start(1,3.3,6);d=np.linspace(0,12000,400);y=(25.9e5/9.81-25*d)/1000;m=d>=258
    a.plot(d[m]/1e3,-y[m],color=b_,lw=2.4);a.axhline(0,color=k,lw=1.2);a.text(.2,12,'permukaan laut',fontsize=9.5);a.plot(10.56,0,'o',color=r);a.text(10.4,22,'10,6 km',color=r,ha='right');a.text(5.3,-165,'air tawar di dalam pipa',color=b_)
    a.set(xlabel='kedalaman ujung pipa (km)',ylabel='letak permukaan (m)',xlim=(0,12),ylim=(-290,60));save(fig,'pipa')
def sinyal():
    fig,a=start(1,3.8,6.6);M=np.logspace(1.5,6,100);n=10/M
    for y,l,c,x in((n*.997e3*RT/10,'tekanan osmotik',r,2.2e4),(n*1.86/.001,'titik beku',b_,3.2e2),(n/55.51*3169,'tekanan uap',teks,45)): a.loglog(M,y,color=c,lw=2.2);a.text(x,np.interp(x,M,y)*(1.6),l,color=c)
    a.axhspan(1e-3,1,color='#efe6df');a.axhline(1,color=k,lw=1);a.text(40,.35,'tidak terbaca',fontsize=9.5);a.set(xlabel='massa molar (g mol$^{-1}$)',ylabel='sinyal / batas baca',xlim=(30,1e6),ylim=(1e-2,1e6))
    p=FuncFormatter(lambda x,i:'$10^{%d}$'%round(np.log10(x)));a.xaxis.set_major_formatter(p);a.yaxis.set_major_formatter(p)
    for x,l in((180,'glukosa'),(64500,'hemoglobin')): a.axvline(x,color=k,lw=.8,ls=':');a.text(x*1.1,2e5 if x>1e3 else .02,l,fontsize=9.5)
    save(fig,'sinyal')
def virial():
    fig,a=start(1,3.2,5.6);c=np.array([2,4,6,8.]);z=np.array([37.5,40.5,43.667,46.75]);X=np.array([0,9]);a.plot(X,34.375+1.5458*X,color=t,lw=2);a.plot(c,z,'o',color=k,ms=6);a.plot([0,8],[46.75]*2,color=r,lw=1.3,ls='--');a.plot(0,34.375,'o',color=t,ms=8,clip_on=False)
    a.text(.3,34.4,'$RT/M$ → 72 kg mol$^{-1}$',color=t,va='top');a.text(.3,47.2,'53 kg mol$^{-1}$, keliru',color=r);a.set(xlabel='ρ polimer (g L$^{-1}$)',ylabel='Π / ρ (J kg$^{-1}$)',xlim=(0,9),ylim=(30,50));save(fig,'virial')
def diagram():
    fig,a=start(1,3.8,6.6);d=.45;c=3.0
    es=lambda T:.35*np.exp(.62*(T-c));ca=lambda T:.35*np.exp(.33*(T-c));la=lambda T:ca(T)*.72
    t3=c+np.log(.72)/(.62-.33);T=np.linspace(t3,c,30);a.plot(np.linspace(0,c,60),es(np.linspace(0,c,60)),color=b_,lw=2.2)
    X=np.linspace(c,9.6,80);a.plot(X,ca(X),color=t,lw=2.2);X=np.linspace(t3,9.9,90);a.plot(X,la(X),color=t,lw=2,ls='--')
    a.plot([c,c-.12],[es(c),4],color=k,lw=2);a.plot([t3,t3-.12],[es(t3),4],color=k,lw=2,ls='--')
    p1=2.0;tb=c+np.log(p1/.35)/.33;tl=c+np.log(p1/.35/.72)/.33;a.axhline(p1,color=teks,lw=1,ls=':');a.text(.1,p1+.07,'1 atm',color=teks)
    for x in (tb,tl,c-.05,t3-.05): a.plot([x,x],[-.0,p1],color=teks,lw=.9,ls=':');a.plot(x,p1,'o',color=teks,ms=5)
    arr(a,(tb,.18),(tl,.18),teks);arr(a,(c-.05,.12),(t3-.05,.12),teks);a.text((tb+tl)/2,.27,'Δ$T_b$',ha='center',color=teks);a.text((c+t3)/2-.05,.55,'Δ$T_f$',ha='center',color=teks)
    a.text(.7,3,'padat');a.text(5,3,'cair');a.text(6.3,.42,'uap');a.set(xlabel='suhu',ylabel='tekanan',xlim=(0,10),ylim=(0,3.9),xticks=[],yticks=[]);a.grid(False);save(fig,'diagram')
KEP='18'
F_={n:v for n,v in list(globals().items()) if n in 'cawan tetangga campur beta raoult suling aseton botol oksigen muT diagram es larut osmo sel separuh pipa sinyal virial'.split()}
if __name__=='__main__':
    for n in (sys.argv[1:] or F_): F_[n]();print(n)
