#!/usr/bin/env python3
# Gambar Bab 9 Kimia Analitik 1: titrasi asam–basa. -> bab09/fig/*.png
import os, numpy as np, matplotlib
matplotlib.use('Agg'); import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'bab09', 'fig'); os.makedirs(D, exist_ok=True)
plt.rcParams.update({'font.family': 'Liberation Sans', 'font.size': 10, 'axes.edgecolor': '#0e2748', 'axes.labelcolor': '#0e2748',
                     'xtick.color': '#0e2748', 'ytick.color': '#0e2748', 'axes.spines.top': False, 'axes.spines.right': False,
                     'mathtext.fontset': 'custom', 'mathtext.rm': 'Liberation Sans', 'mathtext.it': 'Liberation Sans:italic', 'mathtext.default': 'regular'})
TUA, BIRU, MUDA, JG, JGT, HIJ = '#0e2748', '#1b75bc', '#7fc0f0', '#f0a060', '#b5541c', '#1a8a6a'
koma = FuncFormatter(lambda v, p: (f'{v:g}').replace('.', ',').replace('-', '−'))
def k(v, d=2): return f'{v:.{d}f}'.replace('.', ',').replace('-', '−')
def simpan(f, nama): f.savefig(f'{D}/{nama}.png', dpi=220, bbox_inches='tight'); plt.close(f); print('ok', nama)
from scipy.optimize import brentq
def fr(p,pk):
    logs=np.r_[0.,np.cumsum(p-np.asarray(pk))]
    x=10**(logs-logs.max())
    return x/x.sum()
def solve(v,pk,c=.1,u=50,s=0,strong=False):
    def g(p):
        a=fr(p,pk)
        z=np.dot(np.arange(len(a)),a) if not strong else 1.
        return 10**(-p)-10**(p-14)+(c*u*(s-z)+(.1*v if s==0 else -.1*v))/(u+v)
    r=brentq(g,0,14,xtol=1e-12)
    assert abs(g(r))<1e-11
    return r
def grid(end,points):
    return np.unique(np.r_[np.linspace(0,end,801),*[v+np.r_[-np.geomspace(1e-6,1,190),0,np.geomspace(1e-6,1,190)] for v in points]])
def panel(n=1):
    f,axes=plt.subplots(n,1,figsize=(7.3,3.65 if n==1 else 6.1),layout='constrained',squeeze=False)
    for ax in axes[:,0]:
        ax.set_ylabel('pH');ax.set_ylim(0,14)
        ax.xaxis.set_major_formatter(koma);ax.yaxis.set_major_formatter(koma)
        ax.grid(axis='y',lw=.5,alpha=.22)
    return f,axes[:,0]
def tag(ax,v,p,x,y,l,col=HIJ):
    ax.plot(v,p,'o',ms=5,color=col,zorder=5)
    ax.annotate(l,(v,p),(x,y),fontsize=9,ha='center',va='center',color=col,
        bbox=dict(facecolor='white',edgecolor='none',pad=1,alpha=.89),
        arrowprops={'arrowstyle':'->','color':col,'lw':1.1})
def curve(ax,V,args,col,ls='-'):
    y=np.array([solve(v,*args) for v in V])
    assert np.all(np.diff(y)>=-1e-9) or np.all(np.diff(y)<=1e-9)
    ax.plot(V,y,ls,color=col,lw=2 if ls=='-' else 1.6)
def vol(ax,limit,name):
    ax.set_xlim(*limit);ax.set_xlabel('Volume '+name+' 0,1000 M (mL)')
def build():
    f,(a,b)=panel(2);vs=grid(70,[50]);ac=([4.756],)
    for ax,lim in [(a,(0,70)),(b,(49.85,50.15))]:
        vol(ax,lim,'NaOH')
        ax.axhspan(8.3,10,fc='#f9dce6');ax.axhspan(4.2,6.3,fc='#fff0cc')
        ax.axvline(50,color=TUA,lw=.8,ls=':')
        curve(ax,vs,ac,BIRU);curve(ax,vs,([],.1,50,0,True),TUA,'--')
    a.text(2,8.9,'Fenolftalein  8,3–10,0',color='#993457')
    a.text(2,5.65,'Merah metil  4,2–6,3',color=JGT)
    a.text(28,1,'HCl',color=TUA);a.text(30,3.6,'Asam asetat',color=BIRU)
    tag(a,25,solve(25,*ac),15,11.5,'25,00 mL\npH 4,76')
    tag(a,50,solve(50,*ac),60,4.8,'50,00 mL\npH 8,73',JGT)
    b.set_ylim(2.5,11);b.set_xticks(np.arange(49.85,50.151,.05))
    for v,x,y in [(49.95,49.91,9.4),(50.05,50.09,7.65)]:
        p=solve(v,*ac);b.axvline(v,color=HIJ,lw=.9,ls='--')
        tag(b,v,p,x,y,k(v)+' mL\npH '+k(p,3))
    tag(b,50,7,50.065,5,'HCl • pH 7,00',TUA)
    tag(b,50,solve(50,*ac),49.975,10.45,'Asetat • pH 8,73',BIRU)
    simpan(f,'asam-lemah')
    f,(a,)=panel();vol(a,(0,65),'HCl')
    am=([9.244],.1,50,1)
    curve(a,vs,am,BIRU);a.axhspan(4.2,6.3,fc='#fff0cc');a.axhspan(8.3,10,fc='#f9dce6')
    a.text(2,4.75,'Merah metil',color=JGT)
    a.text(2,8.55,'Fenolftalein',color='#993457')
    tag(a,25,solve(25,*am),17,12.6,'25,00 mL • pH 9,24')
    tag(a,50,solve(50,*am),35,3,'50,00 mL • pH 5,27',JGT)
    tag(a,38.8830819,8.7,48,11.8,'38,88 mL • pH 8,70',TUA)
    simpan(f,'amonia')
    f,(a,b)=panel(2);pk=[2.148,7.199,12.35];args=(pk,.1,25)
    vs=grid(80,[25,50,75]);curve(a,vs,args,TUA)
    A=np.array([fr(solve(v,*args),pk) for v in vs])
    assert np.allclose(A.sum(axis=1),1)
    for ax in (a,b):
        ax.set_xlim(0,80)
        for v in (25,50,75):ax.axvline(v,color=JGT,ls=':',lw=1)
    vol(b,(0,80),'NaOH'); b.set_ylim(0,1.06);b.set_ylabel('Fraksi spesies')
    for v,x,y in [(12.5,10,6),(25,34,2.6),(37.5,34,10.7),(50,58,6.4),(75,68,9.2)]:
        p=solve(v,*args);tag(a,v,p,x,y,k(v,1)+' mL\npH '+k(p),JGT if v%25==0 else HIJ)
    for j,(color,label,ls) in enumerate(zip([TUA,BIRU,HIJ,JGT],['H₃PO₄','H₂PO₄$^{-}$','HPO₄$^{2-}$','PO₄$^{3-}$'],['--','-','-.',':'])):
        b.plot(vs,A[:,j],ls,color=color,label=label,lw=2.5)
    b.legend(ncol=4,loc='lower center',bbox_to_anchor=(.5,1),frameon=False)
    tag(b,75,fr(solve(75,*args),pk)[3],61,.22,'0,40',JGT)
    simpan(f,'fosfat')
    f,(a,)=panel();vol(a,(0,30),'HCl');car=([6.351,10.329],.05,25,2)
    curve(a,grid(30,[12.5,25]),car,TUA)
    for x in [12.5,25]:a.axvline(x,ls=':',lw=1,color=JGT)
    for x,y,l in [(0,12.5,'12,50 mL'),(12.5,25,'12,50 mL lagi')]:
        a.annotate('',(x,12.6),(y,12.6),arrowprops=dict(arrowstyle='<->',color=BIRU))
        a.text((x+y)/2,12.85,l,ha='center',color=BIRU)
    tag(a,12.5,solve(12.5,*car),6,6.3,'Fenolftalein\npH 8,34')
    tag(a,25,solve(25,*car),18,2.5,'Jingga metil\npH 3,98',JGT)
    a.set_xticks([0,5,10,12.5,15,20,25,30]);simpan(f,'karbonat')
if __name__=='__main__':build()
