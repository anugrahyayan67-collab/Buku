"""Gambar Bab 9. Jalankan: python3 -B alat/gambar/bab09.py [nama ...]  Data dan model tertulis di tiap fungsi."""
import sys,io
import matplotlib as mpl; mpl.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Circle,Rectangle,FancyArrowPatch
from matplotlib.ticker import FuncFormatter
from PIL import Image
from pathlib import Path
import numpy as np
out=Path(__file__).resolve().parents[2]/'bab09'/'fig'; out.mkdir(exist_ok=True)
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
from math import log
F=96485;T0=298.15
def tegangan():
    fig,ax=start(2,3.1,7.6)
    a=ax[0];E=np.array([0,1.1,1.3,1.4,1.45,1.661]);L=2*F*E/1e3;x=np.arange(6)
    a.bar(x,L,color=t,width=.62,label='listrik');a.bar(x,350.46-L,bottom=L,color=g,width=.62,label='kalor')
    a.set_xticks(x);a.set_xticklabels(['dibakar','1,10','1,30','1,40','1,45','1,661'],fontsize=9);a.set(xlabel='tegangan (V)',ylabel='energi (kJ)',ylim=(0,440));a.legend(ncol=2,loc='upper center',fontsize=9)
    a=ax[1];e=np.linspace(0,2,50);s=-100.555+(350460-2*F*e)/T0
    a.plot(e[e<=1.67],s[e<=1.67],color=r,lw=2.2);a.axhline(0,color=k,lw=.8);a.axvspan(1.661,2,color='#ead9cf');a.axvline(1.661,color=k,lw=1,ls='--')
    a.plot([0,1.1,1.3,1.4,1.45],[1074.9,362.9,233.5,168.8,136.4],'o',color=r,ms=5);a.text(1.83,560,'tidak dapat\ndicapai',rotation=90,ha='center',va='center',fontsize=9)
    a.set(xlabel='tegangan (V)',ylabel='entropi total (J K$^{-1}$)',xlim=(0,2),ylim=(-150,1200));save(fig,'tegangan')
def kendala():
    fig,ax=start(3,2.9,7.6,True)
    jd=['Terisolasi','Bejana kaku, termostat','Piston, termostat'];kr=['Δ$S$ ≥ 0','Δ$A$ ≤ 0','Δ$G$ ≤ 0'];tt=['$U$ dan $V$ tetap','$T$ dan $V$ tetap','$T$ dan $p$ tetap']
    for i,a in enumerate(ax):
        a.set(xlim=(0,10),ylim=(0,10.5),aspect='equal');a.set_title(jd[i],weight='bold',size=10)
        if i: a.add_patch(Rectangle((.4,2.2),9.2,6.6,fc='#dcebe6',ec=t,lw=1));a.text(.7,2.45,'bak bersuhu $T$',fontsize=8,color=t)
        if i==0:
            a.add_patch(Rectangle((1.8,2.8),6.4,5.4,fc='#cfc3bb',ec=k,lw=1));a.add_patch(Rectangle((2.6,3.6),4.8,3.8,fc=bg,ec=k,lw=1.5))
        elif i==1: a.add_patch(Rectangle((2.8,3.7),4.4,3.6,fc=bg,ec=k,lw=2.6))
        else:
            a.add_patch(Rectangle((2.8,3.5),4.4,3.2,fc=bg,ec='none'));a.plot([2.8,2.8,7.2,7.2],[8.4,3.5,3.5,8.4],color=k,lw=2.4);a.add_patch(Rectangle((2.85,6.7),4.3,.5,fc=k));arr(a,(5,9.9),(5,7.3),r);a.text(5.3,9.0,'$p$',color=r)
        np.random.seed(i);P=np.random.rand(9,2);[a.add_patch(Circle((3.2+3.6*p[0],4.2+1.9*p[1]),.17,color=r)) for p in P]
        if i: arr(a,(8.9,4.9),(7.4,4.9),o,'<|-|>',2);a.text(8.2,5.3,'$q$',ha='center')
        a.text(5,1.25,tt[i],ha='center',fontsize=10);a.text(5,.1,kr[i],ha='center',fontsize=12,color=r,weight='bold')
    save(fig,'kendala')
def es():
    fig,a=start(1,3.2,6);x=np.linspace(-20,20,50);T=x+273.15
    a.plot(x,0*x+6010,color=r,lw=2.2);a.plot(x,T*22.003,color=t,lw=2.2);a.fill_between(x,6010,T*22.003,where=x<0,color=g,alpha=.3);a.fill_between(x,6010,T*22.003,where=x>0,color=t,alpha=.15)
    a.text(-19,6035,'Δ$H$',color=r);a.text(13,6410,'$T$Δ$S$',color=t,ha='right');a.text(-13,5895,'Δ$G$ > 0\nes stabil',ha='center',va='center',fontsize=9.5);a.text(14,6120,'Δ$G$ < 0\nair stabil',ha='center',va='center',fontsize=9.5)
    a.plot(0,6010,'o',color=k);a.set(xlabel='suhu (°C)',ylabel='energi (J mol$^{-1}$)',xlim=(-20,20),ylim=(5500,6500));save(fig,'es')
def kuadran():
    fig,a=start(1,4,5.4);x=np.array([-300,300]);a.grid(False)
    a.fill_between(x,x*.29815,-420,color='#dcebe6');a.plot(x,x*.29815,color=k,lw=1.6);a.axhline(0,color=k,lw=.7);a.axvline(0,color=k,lw=.7)
    for s,h,l,dx,dy in ((-198.1,-91.88,'(a) amonia',0,-50),(159,178.5,'(b) kapur',-10,24),(137.6,-285.4,'(c) ozon terurai',10,-45),(-137.6,285.4,'(d) ozon dibuat',-10,24)):
        a.plot(s,h,'o',color=r,ms=8);a.text(s+dx,h+dy,l,ha='center',fontsize=9.5)
    a.text(215,90,'Δ$G$ = 0',rotation=16,ha='center',va='center',fontsize=9.5);a.text(-205,-330,'tetap turun bila dingin',ha='center',fontsize=9,color=t);a.text(195,-190,'spontan pada\nsemua suhu',ha='center',fontsize=9,color=t);a.text(-205,130,'tidak spontan pada\nsuhu mana pun',ha='center',fontsize=9,color=r);a.text(195,330,'perlu suhu tinggi',ha='center',fontsize=9,color=r)
    a.set(xlabel='Δ$S$° (J K$^{-1}$ mol$^{-1}$)',ylabel='Δ$H$° (kJ mol$^{-1}$)',xlim=(-300,300),ylim=(-400,400));save(fig,'kuadran')
def dinding():
    fig,a=start(1,3.1,6);V=np.linspace(2,27,300);f=lambda v:-R*.3*(np.log(v/10)+2*np.log((30-v)/20));a.plot(V,f(V),color=t,lw=2.3)
    a.plot(15,f(15),'o',ms=10,color=g,mec=k);a.plot(10,0,'o',ms=10,color=r,mec=k);arr(a,(14.3,f(14.3)+.32),(10.9,.42),k);a.text(15.6,.25,'awal',va='center');a.text(10,-.48,'setimbang',ha='center')
    a.set(xlabel='volume kiri (L)',ylabel='$A$ − $A$ terendah (kJ)',xlim=(0,30),ylim=(-.6,5));save(fig,'dinding')
def neraca():
    fig,a=start(1,2.9,7.3);d=[('H₂, terbaik',237.1,48.7,0,285.8),('H₂ pada 0,70 V',135.1,48.7,102.05,285.8),('Zn pada 1,30 V',250.9,30.0,69.6,350.5)]
    for i,(n,w,q,l,H) in enumerate(d[::-1]):
        i+=1
        a.barh(i,w,color=t,height=.55);a.barh(i,q,left=w,color=o,height=.55);a.barh(i,l,left=w+q,color=r,height=.55)
        a.text(w/2,i,koma(w,1),ha='center',va='center',color='white');a.text(w+q/2,i,koma(q,1),ha='center',va='center',fontsize=9.5)
        if l: a.text(w+q+l/2,i,koma(l,1),ha='center',va='center',color='white')
    s=1/8;a.barh(0,2880*s,color=t,height=.55);a.plot([2803*s]*2,[-.34,.34],color=k,lw=2);a.text(2880*s/2,0,'2 880 (skala 1 : 8)',ha='center',va='center',color='white');a.text(2880*s+6,0,'garis tegak: Δ$H$, 2 803',va='center',fontsize=8.8)
    a.set_yticks(range(4));a.set_yticklabels(['Glukosa, terbaik']+[x[0] for x in d[::-1]]);a.grid(False);a.set(xlabel='energi per mol bahan bakar (kJ)',xlim=(0,470),ylim=(-.5,4.1))
    for x,c,l in ((5,t,'listrik'),(110,o,'kalor wajib'),(250,r,'kerja yang hilang')): a.add_patch(Rectangle((x,3.6),14,.25,color=c));a.text(x+19,3.72,l,va='center',fontsize=9.5)
    save(fig,'neraca')
def atp():
    fig,a=start(1,3,6.2);a.grid(False)
    for x,y,l,va in ((0,0,'glukosa\n+ fosfat',-1),(1,14.2,'glukosa-6-fosfat',1),(2,-16.3,'glukosa-6-fosfat\n+ ADP',-1)):
        a.plot([x-.28,x+.28],[y,y],color=k,lw=4);a.text(x,y+1.6*va,l,ha='center',va='bottom' if va>0 else 'top',fontsize=9.5)
    arr(a,(.32,.3),(.72,13.7),r);a.text(.38,8.4,'+14,2',color=r,ha='right');arr(a,(1.3,13.6),(1.72,-15.7),t);a.text(1.6,1,'−30,5\n(ATP)',color=t);arr(a,(.32,-.8),(1.68,-16),o);a.text(.92,-11.5,'−16,3',color=teks,ha='right')
    a.set(xlim=(-.5,2.5),ylim=(-27,20),ylabel='$G$ (kJ mol$^{-1}$)',xticks=[]);save(fig,'atp')
def Gw(T,p):
    s0=CP.PropsSI('SMOLAR','T',T0,'P',1e5,'Water');g0=CP.PropsSI('GMOLAR','T',T0,'P',1e5,'Water');return CP.PropsSI('GMOLAR','T',T,'P',p,'Water')-g0-(69.95-s0)*(T-T0)
def iris():
    fig,ax=start(2,3,7.6);a=ax[0];x=np.linspace(5,45,40);a.plot(x,[Gw(i+273.15,1e5)/1e3 for i in x],color=t,lw=2.3);a.plot(x,-.06995*(x-25),color=r,ls='--',lw=1.4)
    a.plot([15,20,25,30,35],[.6867,.3466,0,-.3529,-.712],'o',color=t);a.text(26,.45,'$p$ tetap, 1 bar\nkemiringan −$S_m$',fontsize=9.5);a.set(xlabel='suhu (°C)',ylabel='$G_m$ − $G_m$(25 °C, 1 bar) (kJ mol$^{-1}$)')
    a=ax[1];p=np.linspace(1,1001,40);a.plot(p,[Gw(T0,i*1e5)/1e3 for i in p],color=t,lw=2.3);a.plot(p,18.0686e-4*(p-1),color=r,ls='--',lw=1.4);a.text(60,1.45,'$T$ tetap, 25 °C\nkemiringan $V_m$',fontsize=9.5);a.set(xlabel='tekanan (bar)',ylim=(0,1.95));save(fig,'iris')
def fase():
    fig,a=start(1,3.4,6.2);x=np.linspace(-40,140,90);T=x+273.15
    # Cp tetap: es 37,0; air 75,3; uap 33,6. S di 0 C; uap diikat ke titik didih normal 1 bar 99,6 C
    f=lambda S,C:(-S*(T-273.15)+C*((T-273.15)-T*np.log(T/273.15)))/1e3
    e=f(41.35,37);l=f(63.36,75.3);v=f(185.9,33.6);i=np.interp(99.6,x,l-v);v=v+i
    a.plot(x,e,color=t,lw=2.2);a.plot(x,l,color='#2f7fb5',lw=2.2);a.plot(x,v,color=r,lw=2.2);a.set(xlabel='suhu (°C)',ylabel='$G_m$ (kJ mol$^{-1}$)',xlim=(-40,140),ylim=(-18,16))
    a.text(135,e[-1]+1.3,'es',color=t,ha='right');a.text(-38,l[0]+.9,'es dan air hampir berimpit',fontsize=9);a.text(136,l[-1]+1.1,'air',color='#2f7fb5',ha='right');a.text(26,8,'uap, 1 bar',color=r)
    a.plot([0,99.6],[0,np.interp(99.6,x,l)],'o',color=k);a.annotate('melebur',(0,0),(-6,-4.4),ha='center');a.annotate('mendidih',(99.6,np.interp(99.6,x,l)),(82,-12.6),ha='center');save(fig,'fase')
def jarak():
    fig,a=start(1,3.2,6.1);x=np.linspace(-15,15,40);e=-41.35*x;l=-63.36*x;a.plot(x,e,color=t,lw=2.2);a.plot(x,l,color='#2f7fb5',lw=2.2)
    for u in (-10,10):
        a.plot([u,u],[-41.35*u,-63.36*u],color=r,lw=0);arr(a,(u,-41.35*u),(u,-63.36*u),r)
    a.text(-9.8,700,'+220',color=r);a.text(9.8,-760,'−220',color=r,ha='right');a.plot(0,0,'o',color=k);a.text(-14.6,480,'es',color=t);a.text(-14,975,'air',color='#2f7fb5',ha='right');a.text(1,60,'tinggi sama,\nkemiringan berbeda',fontsize=9.5)
    a.set(xlabel='suhu (°C)',ylabel='$G_m$ − $G_m$(0 °C) (J mol$^{-1}$)',xlim=(-16,16));save(fig,'jarak')
def voltmeter():
    fig,a=start(1,3,5.8);x=np.linspace(-15,55,20);f=lambda c:(350460-(c+273.15)*100.555)/2/F;a.plot(x,f(x),color=t,lw=2.2);a.plot([5,25,45],[1.6712,1.6608,1.6503],'o',color=r,ms=7)
    a.set(xlabel='suhu (°C)',ylabel='tegangan reversibel (V)');a.plot([5,45,45],[1.6712,1.6712,1.6503],color=k,ls=':',lw=1.2);a.text(25,1.6725,'40 K',ha='center');a.text(46,1.661,'−0,0209 V',va='center',fontsize=9.5);a.set_xlim(-15,62);save(fig,'voltmeter')
def kotak():
    fig,a=start(1,3.4,3.8,True);a.set(xlim=(-.5,4.5),ylim=(-.5,4.5),aspect='equal');a.add_patch(Rectangle((0,0),4,4,fc=bg,ec=k,lw=1.6))
    for x,y,l,c in ((0,4,'$V$',k),(2,4,'$A$',r),(4,4,'$T$',k),(4,2,'$G$',r),(4,0,'$p$',k),(2,0,'$H$',r),(0,0,'$S$',k),(0,2,'$U$',r)):
        a.add_patch(Circle((x,y),.38,fc='white' if c==k else '#f7dfd2',ec=c,lw=1.4,zorder=3));a.text(x,y,l,ha='center',va='center',fontsize=15,color=c,zorder=4)
    arr(a,(.35,.35),(3.65,3.65),t,lw=2);arr(a,(3.65,.35),(.35,3.65),t,lw=2);save(fig,'kotak')
def genjang():
    fig,ax=start(2,2.9,7.4);n=1;gm=5/3
    a=ax[0];V=np.linspace(8,16,200);T1,T2=300,330;c=R/100
    iso=lambda T,v:R*T/v/100;V1=10;ad=lambda Tref,Vr,v:R*Tref*Vr**(gm-1)/v**gm/100
    V2=11.6;Va,Vb=V1,V2;Vc=V2*(T2/T1)**1.5;Vd=V1*(T2/T1)**1.5
    for T,l in ((T2,'panas'),(T1,'dingin')):a.plot(V,iso(T,V),color=r if T==T2 else t,lw=1.2)
    for vr in (V1,V2):a.plot(V,ad(T2,vr,V),color=k,lw=1.1,ls='--')
    u=np.linspace(Va,Vb,30);w=np.linspace(Vb,Vc,30);x=np.linspace(Vc,Vd,30);y=np.linspace(Vd,Va,30)
    a.fill(np.r_[u,w,x,y],np.r_[iso(T2,u),ad(T2,V2,w),iso(T1,x),ad(T2,V1,y)],color=o,alpha=.75);a.set(xlabel='$V$',ylabel='$p$',xlim=(8.8,14.8),ylim=(1.6,3.0));a.set_xticks([]);a.set_yticks([]);a.grid(False);a.text(13.1,2.15,'isoterm',color=r,fontsize=9);a.text(10.55,2.86,'adiabat',fontsize=9)
    a=ax[1];a.add_patch(Rectangle((1,1),1.3,1,fc=o,alpha=.75));[a.axhline(q,color=c,lw=1.2) for q,c in ((1,t),(2,r))];[a.axvline(q,color=k,lw=1.1,ls='--') for q in (1,2.3)]
    a.set(xlabel='$S$',ylabel='$T$',xlim=(.2,3.4),ylim=(.3,2.8));a.set_xticks([]);a.set_yticks([]);a.grid(False);a.text(2.4,2.08,'isoterm',color=r,fontsize=9);a.text(2.35,2.55,'adiabat',fontsize=9);a.text(1.65,1.5,'luas sama',ha='center',va='center');save(fig,'genjang')
def karet():
    fig,ax=start(2,1.9,7.3,True)
    for i,(a,w,h) in enumerate(((ax[0],2.6,1.0),(ax[1],7.6,.3))):
        a.set(xlim=(0,10),ylim=(-2.1,2.1),aspect='equal');x0=5-w/2
        for j in range(4):
            rg=np.random.default_rng(j+3);n=26;s=np.linspace(0,1,n);y=np.cumsum(rg.normal(0,1,n));y-=s*y[-1];y=y/abs(y).max()*h*.62;xx=x0+w*s+np.sin(np.pi*s)*rg.normal(0,.42 if i==0 else .06,n)
            u=np.linspace(0,1,300);from scipy.interpolate import CubicSpline as C;a.plot(C(s,xx)(u),C(s,y+(j-1.5)*h*.5)(u),color=[r,t,o,k][j],lw=1.7)
        for z in (x0,x0+w):a.plot([z,z],[-h*1.5,h*1.5],color=k,lw=4)
        a.set_title(['Kendur: banyak susunan','Ditarik: sedikit susunan'][i],size=10.5,weight='bold')
        if i: arr(a,(x0-.1,0),(.1,0),r);arr(a,(x0+w+.1,0),(9.9,0),r);a.text(5,-1.75,'kalor keluar',ha='center',color=teks,fontsize=9.5)
    save(fig,'karet')
def alfa():
    fig,a=start(1,3,5.9);x=np.linspace(.1,60,120);y=[CP.PropsSI('ISOBARIC_EXPANSION_COEFFICIENT','T',i+273.15,'P',1e5,'Water')*1e4 for i in x];a.plot(x,y,color=t,lw=2.3);a.axhline(0,color=k,lw=.9);a.fill_between(x,0,y,where=np.array(y)<0,color=r,alpha=.3)
    a.text(12,-.55,'menyusut bila dipanaskan',color=r,fontsize=9.5);a.plot(25,2.573,'o',color=r);a.text(26.5,2.3,'25 °C: 2,57');a.set(xlabel='suhu (°C)',ylabel='α (10$^{-4}$ K$^{-1}$)',xlim=(0,60),ylim=(-1,5.6));save(fig,'alfa')
def jt():
    fig,a=start(1,3.2,6.2)
    for n,l,c,lo,hi,s in (('Nitrogen','N₂',t,150,900,'-'),('Argon','Ar',o,180,900,'-'),('Hydrogen','H₂',r,60,900,'--'),('Helium','He',k,30,900,':')):
        T=np.linspace(lo,hi,200);a.plot(T,[CP.PropsSI('d(T)/d(P)|H','T',i,'P',2e4,n)*1e5 for i in T],color=c,lw=2.1,ls=s,label=l)
    a.axhline(0,color=k,lw=.9);a.axvline(298.15,color='#9a8d85',lw=1,ls='--');a.text(305,.86,'25 °C',fontsize=9);a.plot([607.9,200.8,763.3],[0,0,0],'o',color=k,ms=4.5);a.legend(ncol=2);a.text(640,.17,'mendingin di katup',fontsize=9,color=t);a.text(640,-.16,'menghangat di katup',fontsize=9,color=r)
    a.set(xlabel='suhu (K)',ylabel='μ$_{JT}$ (K bar$^{-1}$)',xlim=(0,900),ylim=(-.25,1));save(fig,'jt')
J=np.array([[298.15,-32.734],[400,-11.882],[500,9.6],[600,31.758],[700,54.38]])
def amonia():
    fig,a=start(1,3.2,6.2);T=np.linspace(280,750,100);a.plot(T,-91.88+T*.19811,color=t,lw=2);a.plot(T,-91.88+T*.19811-.04434*((T-T0)-T*np.log(T/T0)),color=r,ls='--',lw=1.8);a.plot(J[:,0],J[:,1],'o',color=k,ms=6);a.axhline(0,color=k,lw=.8)
    a.text(610,17,'Δ$H$ dan Δ$S$ tetap',color=t,fontsize=9.5);a.text(610,46,'dengan Δ$C_p$',color=r,ha='right',fontsize=9.5);a.set(xlabel='suhu (K)',ylabel='Δ$_rG$° (kJ mol$^{-1}$)');save(fig,'amonia')
def gh():
    fig,a=start(1,3.1,5.9);a.plot(1e3/J[:,0],J[:,1]/J[:,0]*1e3,'o-',color=t,lw=1.8,ms=6);a.axhline(0,color=k,lw=.8)
    for T,y in J: a.text(1e3/T+.05,y/T*1e3+4,f'{T:.0f} K',fontsize=9)
    a.text(1.6,-75,'kemiringan = Δ$_rH$°',color=r);a.set(xlabel='1 000 K / $T$',ylabel='Δ$_rG$°/$T$ (J K$^{-1}$ mol$^{-1}$)',xlim=(1.3,3.7),ylim=(-125,100));save(fig,'gh')
def tekanan():
    fig,a=start(1,3.1,6);p=np.linspace(1,200,400);a.plot(p,R*.29815*np.log(p),color=r,lw=2.2);a.plot(p,18.07e-4*(p-1),color=t,lw=2.2);a.text(110,10.6,'gas ideal, $RT$ ln $p$',color=r);a.text(110,.9,'air cair, $V_m$Δ$p$',color=t);a.set(xlabel='tekanan (bar)',ylabel='kenaikan $G_m$ (kJ mol$^{-1}$)',xlim=(0,200),ylim=(-.3,14));save(fig,'tekanan')
def intan():
    fig,a=start(1,3.1,6);p=np.linspace(0,30,50);a.plot(p,5.298*p/10,color=k,lw=2.2);a.plot(p,2.897+3.419*p/10,color=t,lw=2.2);a.plot(15.4,8.16,'o',color=r,ms=8);a.plot([15.4]*2,[0,8.16],color=r,ls=':');a.text(16,.6,'15 kbar',color=r);a.text(25,14.6,'grafit',ha='right');a.text(24,10.1,'intan',color=t);a.set(xlabel='tekanan (kbar)',ylabel='$G_m$ − $G_m$(grafit, 1 bar) (kJ mol$^{-1}$)',xlim=(0,30),ylim=(0,17));a.yaxis.label.set_size(9);save(fig,'intan')
def lembah():
    fig,a=start(1,3.4,6.2);x=np.linspace(1e-6,1-1e-6,400);n=1+x;G=4.73*x+R*.29815*((1-x)*np.log((1-x)/n)+2*x*np.log(2*x/n));a.plot(x,G,color=t,lw=2.4);a.plot([0,1],[0,4.73],color=k,ls='--',lw=1.3);a.plot(.189,-.949,'o',color=r,ms=8)
    for q,m,y in ((.1,-3.224,-.82),(.5,5.443,-.0017)): d=.09;a.plot([q-d,q+d],[y-m*d,y+m*d],color=o,lw=3)
    a.text(.2,-1.5,'setimbang, ξ = 0,19',color=r,fontsize=9.5);a.text(.3,2.2,'tanpa pencampuran',ha='center',rotation=27,fontsize=9.5);a.set(xlabel='tingkat reaksi ξ (mol)',ylabel='$G$ − $G$(N₂O₄ murni) (kJ)',xlim=(0,1),ylim=(-1.9,5));a.text(.01,-1.8,'N₂O₄',fontsize=9.5);a.text(.99,-1.8,'NO₂',ha='right',fontsize=9.5);save(fig,'lembah')
def ellingham():
    fig,a=start(1,3.7,6.6);T=np.linspace(300,2500,50)
    for h,s,l,c,z,x,dy,ls in ((-700.92,-201.11,'2Zn + O₂ → 2ZnO',t,1180,640,-75,0),(-221.06,178.69,'2C + O₂ → 2CO',r,2500,2050,75,0),(-1117.13,-208.937,'⁴⁄₃Al + O₂ → ²⁄₃Al₂O₃',o,2500,1000,-85,0),(-393.51,2.893,'C + O₂ → CO₂',k,2500,1800,-38,0)):
        y=h-T*s/1e3;m=T<=z;a.plot(T[m],y[m],color=c,lw=2.2);
        if z<2500:a.plot(T[~m],y[~m],color=c,lw=1.4,ls=':')
        a.text(x,h-x*s/1e3+dy,l,color=teks if c==o else c,ha='center',fontsize=9)
    a.plot([1263,2312],[-446.8,-634.1],'o',color=k);a.text(1263,-535,'1 263 K',ha='center',fontsize=9);a.text(2330,-720,'2 312 K',ha='center',fontsize=9);a.set(xlabel='suhu (K)',ylabel='Δ$G$° per mol O₂ (kJ)',xlim=(300,2500),ylim=(-1150,-150));save(fig,'ellingham')
F_={n:v for n,v in list(globals().items()) if n in 'tegangan kendala es kuadran dinding neraca atp iris fase jarak voltmeter kotak genjang karet alfa jt amonia gh tekanan intan lembah ellingham'.split()}
if __name__=='__main__':
    for n in (sys.argv[1:] or F_): F_[n]();print(n)
