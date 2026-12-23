"""Gambar Bab 8. Jalankan: python3 -B alat/gambar/bab08.py [nama ...]  Data dan model tertulis di tiap fungsi."""
import sys,io
import matplotlib as mpl; mpl.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Circle,Rectangle,FancyArrowPatch
from matplotlib.ticker import FuncFormatter
from PIL import Image
from pathlib import Path
import numpy as np
out=Path(__file__).resolve().parents[2]/'bab08'/'fig'; out.mkdir(exist_ok=True)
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

def dua_catatan():
    fig,ax=start(2,3.1,sharey=True); V=np.linspace(12.5,25,100); p=.08314*300/V
    for a in ax:
        a.set(xlim=(9,28.5),ylim=(0,2.5),xlabel='Volume (L)',xticks=[12.5,25]);a.plot([12.5,25],[p[0],p[-1]],'o',color=k,ms=8,zorder=5)
        a.text(12.5,2.13,'awal\n300 K',ha='center',va='bottom',size=9.5);a.text(25,1.13,'akhir\n300 K',ha='center',va='bottom',size=9.5)
    ax[0].set_ylabel('Tekanan (bar)');ax[0].set_title('Ke ruang hampa',weight='bold',size=11);ax[1].set_title('Reversibel di dalam bak air',weight='bold',size=11)
    ax[0].text(18.2,1.55,'?',size=26,color=r,ha='center',va='center',weight='bold');ax[0].text(18.2,.42,'q = 0',color=r,ha='center',size=11,weight='bold')
    ax[1].plot(V,p,color=t,lw=2.4);ax[1].fill_between(V,0,p,color=t,alpha=.13,lw=0);ax[1].text(18.2,.6,'q = 1 729 J',color=t,ha='center',size=11,weight='bold')
    save(fig,'dua-catatan')
def dua_urutan():
    fig,ax=start(2,3.2,sharey=True); a1,b1=2.5*R*np.log(2),R*np.log(3)
    for a,first in zip(ax,('panas','muai')):
        S=np.linspace(0,a1,80);T=300*np.exp(S/(2.5*R))
        if first=='panas': x=np.r_[S,a1+b1];y=np.r_[T,600];lab='Panaskan dahulu';q='11 716 J';c=r
        else: x=np.r_[0,S+b1];y=np.r_[300,T];lab='Muaikan dahulu';q='8 976 J';c=t
        a.plot(x,y,color=c,lw=2.5);a.fill_between(x,0,y,color=c,alpha=.15,lw=0);a.plot([0,a1+b1],[300,600],'o',color=k,ms=7,zorder=5)
        a.text(12,130,q,color=c,weight='bold',size=13,ha='center');a.set_title(lab,weight='bold',size=11);a.set(xlim=(-1.5,26),ylim=(0,690),xlabel='Δ$S$ dari keadaan awal (J K$^{-1}$)',xticks=[0,5,10,15,20,23.54])
    ax[0].set_ylabel('Suhu (K)');save(fig,'dua-urutan')
def gas_tv():
    fig,ax=start(2,3.0);T=np.linspace(298.15,1000,200)
    ax[0].plot(T,2.5*R*np.log(T/298.15),color=r,lw=2.3);ax[0].plot(T,1.5*R*np.log(T/298.15),color=t,lw=2.3,ls='--')
    ax[0].text(700,20.3,'tekanan tetap',color=r,ha='right',weight='bold');ax[0].text(790,9.2,'volume tetap',color=t,ha='left',weight='bold')
    arr(ax[0],(1000,15.09),(1000,25.15),k,'<|-|>',1.3);ax[0].text(985,20,'10,1',ha='right',va='center',size=10)
    ax[0].set(xlabel='Suhu akhir (K)',ylabel='Δ$S$ (J K$^{-1}$ mol$^{-1}$)',xlim=(280,1030),ylim=(0,28))
    v=np.array([.25,.5,1,2,4,8]);ax[1].plot(v,R*np.log(v),'-o',color=r,lw=2,ms=6);ax[1].set_xscale('log',base=2);ax[1].set_xticks(v);ax[1].set_xticklabels(['¼','½','1','2','4','8']);ax[1].axhline(0,color=k,lw=.9)
    ax[1].plot([2,4,4],[R*np.log(2)]*2+[R*np.log(4)],color=k,lw=1,ls=':');ax[1].text(4.25,8.3,'5,76',va='center',size=10);ax[1].set(xlabel='$V$ akhir / $V$ awal',ylabel='Δ$S$ (J K$^{-1}$ mol$^{-1}$)');save(fig,'gas-tv')
def campur():
    fig,a=start(1,3.1,5.4);x=np.linspace(1e-6,1-1e-6,800);f=lambda x:-R*(x*np.log(x)+(1-x)*np.log(1-x));a.plot(x,f(x),color=r,lw=2.5)
    for q,dx,dy in ((.01,.035,0),(.1,.04,-.1),(.5,0,.38)):
        a.plot(q,f(q),'o',color=k,ms=6);a.text(q+dx,f(q)+dy,koma(f(q)),va='center',ha='center' if q==.5 else 'left',size=10.5)
    a.set(xlim=(0,1),ylim=(0,6.8),xlabel='Fraksi mol salah satu gas',ylabel='Δ$_\\mathrm{mix}$$S$ (J K$^{-1}$ mol$^{-1}$)');save(fig,'campur')
def identik():
    rng=np.random.default_rng(4);fig,a=start(1,3.5,7.3,True);a.set(xlim=(0,20),ylim=(0,9.3),aspect='equal')
    def pts(n,x0,y0):
        P=[]
        while len(P)<n:
            q=rng.uniform((x0+.35,y0+.35),(x0+3.05,y0+2.65))
            if all(np.hypot(*(q-z))>.62 for z in P):P.append(q)
        return P
    def box(x,y,isi,buka):
        for i in (0,1): a.add_patch(Rectangle((x+i*4,y),3.4,3,fc=bg,ec=k,lw=1.5))
        a.add_patch(Rectangle((x+3.4,y+1.25),.6,.5,fc=bg,ec=k,lw=1.2));
        if not buka:a.plot([x+3.7]*2,[y+1.0,y+2.0],color=k,lw=3.5)
        for i in (0,1):
            for q,c in zip(pts(8,x+i*4,y),isi[i]): a.add_patch(Circle(q,.25,fc={'A':r,'H':'white'}[c],ec=r if c=='A' else t,lw=1.7))
    box(1.6,4.9,('A'*8,'H'*8),0);box(11.9,4.9,('AHAHAHAH','HAHAHAHA'),1);box(1.6,.5,('A'*8,'A'*8),0);box(11.9,.5,('A'*8,'A'*8),1)
    for y in (6.4,2.0):arr(a,(9.7,y),(11.3,y))
    a.text(5.3,8.5,'Katup tertutup',ha='center',weight='bold');a.text(15.6,8.5,'Katup terbuka',ha='center',weight='bold')
    a.text(1.2,6.4,'Ar dan He\n\nΔ$S$ = +11,5',ha='right',va='center',size=10);a.text(1.2,2.0,'Ar dan Ar\n\nΔ$S$ = 0',ha='right',va='center',size=10);a.set_xlim(-2.6,20);save(fig,'identik')
def dua_luas():
    fig,ax=start(2,3.2);T=np.linspace(298.15,1000,300);C=44.22+8.79e-3*T-8.62e5/T**2
    for a,f,y in ((ax[0],lambda c:c,'$C_{p,\\mathrm{m}}$ (J K$^{-1}$ mol$^{-1}$)'),(ax[1],lambda c:1000*c/T,'$C_{p,\\mathrm{m}}$ / $T$ (10$^{-3}$ J K$^{-2}$ mol$^{-1}$)')):
        ct=f(np.full_like(T,37.11));cc=f(C);a.fill_between(T,0,ct,color=g,alpha=.35,lw=0);a.fill_between(T,ct,cc,color=r,alpha=.55,lw=0);a.plot(T,cc,color=r,lw=2.4);a.plot(T,ct,color=k,lw=1.4,ls='--');a.set(xlabel='Suhu (K)',ylabel=y,xlim=(250,1030),ylim=(0,cc.max()*1.13))
    ax[0].text(650,17,'33,0 kJ mol⁻¹',ha='center',weight='bold',size=12);ax[1].text(570,29,'55,3 J K⁻¹ mol⁻¹',ha='center',weight='bold',size=12);save(fig,'dua-luas')
def tangga_air():
    fig,a=start(1,3.4,6.0);s=lambda T,T0,S0,C:S0+C*np.log(T/T0);T1,T2=273.15,373.15
    Sl1=s(T1,298.15,69.95,75.3);Sl2=s(T2,298.15,69.95,75.3);Ss=Sl1-6010/T1;Sg=Sl2+40660/T2
    for lo,hi,T0,S0,C,c,n,xy in ((230,T1,T1,Ss,37.7,t,'es',(247,51)),(T1,T2,298.15,69.95,75.3,r,'air',(322,92)),(T2,420,T2,Sg,33.6,g,'uap',(398,207))):
        T=np.linspace(lo,hi,60);a.plot(T,s(T,T0,S0,C),color=c,lw=2.8);a.text(*xy,n,color=c if c!=g else '#b8661f',weight='bold',ha='center')
    a.plot([T1]*2,[Ss,Sl1],color=k,lw=2);a.plot([T2]*2,[Sl2,Sg],color=k,lw=2);a.text(T1-3,(Ss+Sl1)/2+5,'+22,0',ha='right',size=10.5);a.text(T2-4,(Sl2+Sg)/2,'+109,0',ha='right',size=10.5)
    a.set(xlabel='Suhu (K)',ylabel='$S_\\mathrm{m}$ (J K$^{-1}$ mol$^{-1}$)',xlim=(228,422),ylim=(0,220),xticks=[240,273.15,320,373.15,400]);save(fig,'tangga-air')
def jalan_beku():
    fig,a=start(1,3.0,6.6,True);a.set(xlim=(0,10),ylim=(0,5))
    def kot(x,y,s,c):a.add_patch(Rectangle((x-1.25,y-.48),2.5,.96,fc=c,ec=k,lw=1.4));a.text(x,y,s,ha='center',va='center',weight='bold',size=11)
    kot(1.8,1,'air, −10 °C','#dcebe8');kot(8.2,1,'es, −10 °C','#f7e3d2');kot(1.8,4,'air, 0 °C','#dcebe8');kot(8.2,4,'es, 0 °C','#f7e3d2')
    arr(a,(3.1,1),(6.9,1),r,lw=4);a.text(5,1.33,'yang terjadi',color=r,ha='center',weight='bold');a.text(5,.42,'q = −5 634 J',color=r,ha='center',size=10.5)
    arr(a,(1.8,1.52),(1.8,3.48),t);arr(a,(3.1,4),(6.9,4),t);arr(a,(8.2,3.48),(8.2,1.52),t)
    a.text(2.0,2.5,'+2,81',color=t,va='center',size=11.5);a.text(5,4.25,'−22,00',color=t,ha='center',size=11.5);a.text(8.0,2.5,'−1,41',color=t,va='center',ha='right',size=11.5);a.text(5,2.7,'lintasan hitung\nΔ$S$ = −20,60 J K$^{-1}$',color=t,ha='center',va='center',weight='bold');save(fig,'jalan-beku')
def trouton():
    D=[('Argon',73.7,0),('Metana',73.4,0),('Heksana',84.5,1),('Sikloheksana',84.8,1),('Toluena',86.6,1),('Benzena',87.1,1),('H₂S',87.5,1),('Amonia',97.3,2),('Metanol',104.5,2),('Air',109.0,2),('Etanol',111.3,2)]
    fig,a=start(1,3.6,6.8);a.axvspan(80,90,color=o,alpha=.25,lw=0)
    for i,(n,s,c) in enumerate(D):a.barh(i,s,color=[t,g,r][c],height=.66,hatch=['','','//'][c],ec='white',lw=0);a.text(s+1,i,koma(s,1),va='center',size=10)
    a.set_yticks(range(len(D)),[d[0] for d in D]);a.grid(axis='y',visible=False);a.set(xlim=(0,125),xlabel='Δ$_\\mathrm{vap}$$S$ pada titik didih normal (J K$^{-1}$ mol$^{-1}$)');a.yaxis.set_major_formatter(FuncFormatter(lambda x,i:D[int(round(x))][0] if 0<=round(x)<len(D) else ''));save(fig,'trouton')
def tangga_nitrogen():
    D=[('0–10 K',1.92,0),('padat I',25.25,0),('35,6 K',6.43,1),('padat II',23.38,0),('lebur',11.42,1),('cair',11.41,0),('didih',72.13,1),('gas',39.20,0),('koreksi',.92,0)]
    fig,a=start(1,3.5);b=0
    for i,(n,s,c) in enumerate(D):
        a.bar(i,s,bottom=b,color=[g,r][c],width=.72,ec=k,lw=.8);a.text(i,b+s/2 if s==39.20 else b+s+(6 if s==.92 else 3),'+'+koma(s),ha='center',va='center' if s==39.20 else 'baseline',size=9.5);b+=s
        if i<len(D)-1:a.plot([i+.36,i+.64],[b,b],color=k,lw=.8)
    a.axhline(b,color=t,lw=1.3,ls='--');a.text(-.4,b-4,'192,06',color=t,weight='bold',va='top')
    a.set_xticks(range(len(D)));a.xaxis.set_major_formatter(FuncFormatter(lambda x,i:D[int(round(x))][0]));a.set(ylim=(0,215),xlim=(-.55,8.55),ylabel='$S_\\mathrm{m}$ (J K$^{-1}$ mol$^{-1}$)');save(fig,'tangga-nitrogen')
def menuju_nol():
    # model: S1 = s0*T^2/(T^2+a) dan S2 lebih rendah; keduanya nol di T = 0
    fig,a=start(1,3.4,6.0);S1=lambda T:1.9*T/(T+.55);S2=lambda T:1.9*T/(T+1.75);inv=lambda s:.55*s/(1.9-s);T=np.linspace(0,1.12,300)
    a.plot(T,S1(T),color=r,lw=2.4);a.plot(T,S2(T),color=t,lw=2.4);x=1.0
    for i in range(3):
        s=S2(x);arr(a,(x,S1(x)),(x,s),k,lw=1.4);n=inv(s);arr(a,(x,s),(n,s),k,lw=1.4);x=n
    a.text(.62,1.18,'tanpa medan',color=r,ha='right',weight='bold');a.text(.88,.44,'dengan medan',color=t,weight='bold',ha='left');a.set(xlim=(0,1.14),ylim=(0,1.4),xlabel='Suhu (terhadap suhu awal)',ylabel='Entropi (satuan sembarang)',yticks=[0]);save(fig,'menuju-nol')
def tabel_entropi():
    P=[('Intan',2.38),('Grafit',5.74),('Fe',27.28),('CaO',38.1),('H₂O(l)',69.95),('NaCl',72.1),('Hg(l)',75.90),('CaCO₃',92.9),('I₂(s)',116.14)];G=[('He',126.15),('H₂',130.68),('Ar',154.85),('CH₄',186.26),('H₂O(g)',188.84),('N₂',191.61),('NH₃',192.77),('CO',197.66),('O₂',205.15),('CO₂',213.79),('I₂(g)',260.69)]
    D=P+G;fig,a=start(1,3.5);x=[i+(1 if i>=len(P) else 0) for i in range(len(D))]
    for i,(n,s) in zip(x,D):
        tanda=n.startswith(('H₂O','I₂'));a.bar(i,s,color=t if i<len(P) else g,width=.74,ec=k if tanda else 'none',lw=1.8,hatch='//' if tanda else None);a.text(i,s+4,f'{s:.0f}',ha='center',size=8.5)
    a.set_xticks(x);a.xaxis.set_major_formatter(FuncFormatter(lambda v,i:dict(zip(x,[d[0] for d in D])).get(int(round(v)),'')));a.tick_params(axis='x',rotation=60,labelsize=9.5);a.text(4,235,'padat dan cair',color=t,weight='bold',ha='center');a.text(12,235,'gas',color='#b8661f',weight='bold',ha='center');a.set(ylim=(0,285),ylabel='$S$°$_\\mathrm{m}$ (J K$^{-1}$ mol$^{-1}$)');save(fig,'tabel-entropi')
def beku_total():
    fig,ax=start(2,3.1);T=np.linspace(253.15,293.15,100);H=6010;s=H/273.15
    ax[0].plot(T,H/T,color=r,lw=2.4);ax[0].axhline(s,color=t,lw=2.4,ls='--');ax[0].text(274.2,23.35,'lingkungan naik',color=r,weight='bold',va='bottom',ha='left',rotation=0,size=10);ax[0].text(292.5,22.12,'air turun',color=t,weight='bold',ha='right');ax[0].set(ylabel='|Δ$S$| (J K$^{-1}$ mol$^{-1}$)',xlabel='Suhu (K)')
    d=H/T-s;ax[1].plot(T,d,color=k,lw=2.3);ax[1].axhline(0,color=k,lw=.9);ax[1].fill_between(T,0,d,where=d>=0,color=r,alpha=.3,lw=0);ax[1].fill_between(T,0,d,where=d<0,color=t,alpha=.25,lw=0);ax[1].text(262,1.35,'membeku',color=r,weight='bold',ha='left');ax[1].text(283,-1.35,'mencair',color=t,weight='bold',ha='center');ax[1].set(ylabel='Δ$S$ total (J K$^{-1}$ mol$^{-1}$)',xlabel='Suhu (K)',ylim=(-1.9,2.1))
    for a in ax:a.axvline(273.15,color=k,lw=.9,ls=':');a.set_xticks([253.15,263.15,273.15,283.15,293.15])
    ax[0].set_ylim(20.2,24.2);save(fig,'beku-total')
F=dict(dua_catatan=dua_catatan,dua_urutan=dua_urutan,gas_tv=gas_tv,campur=campur,identik=identik,dua_luas=dua_luas,tangga_air=tangga_air,jalan_beku=jalan_beku,trouton=trouton,tangga_nitrogen=tangga_nitrogen,menuju_nol=menuju_nol,tabel_entropi=tabel_entropi,beku_total=beku_total)
for n in (sys.argv[1:] or F): F[n.replace('-','_')]()
