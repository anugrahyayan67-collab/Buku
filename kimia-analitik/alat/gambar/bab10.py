#!/usr/bin/env python3
# Gambar Bab 10 Kimia Analitik 1: titrasi. -> bab10/fig/*.png
import os, numpy as np, matplotlib
matplotlib.use('Agg'); import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter

D = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'bab10', 'fig'); os.makedirs(D, exist_ok=True)
plt.rcParams.update({'font.family': 'Liberation Sans', 'font.size': 10, 'axes.edgecolor': '#0e2748', 'axes.labelcolor': '#0e2748',
                     'xtick.color': '#0e2748', 'ytick.color': '#0e2748', 'axes.spines.top': False, 'axes.spines.right': False,
                     'mathtext.fontset': 'custom', 'mathtext.rm': 'Liberation Sans', 'mathtext.it': 'Liberation Sans:italic', 'mathtext.default': 'regular'})
TUA, BIRU, MUDA, JG, JGT, HIJ = '#0e2748', '#1b75bc', '#7fc0f0', '#f0a060', '#b5541c', '#1a8a6a'
koma = FuncFormatter(lambda v, p: (f'{v:g}').replace('.', ',').replace('-', '−'))
def k(v, d=2): return f'{v:.{d}f}'.replace('.', ',').replace('-', '−')
def simpan(f, nama): f.savefig(f'{D}/{nama}.png', dpi=220, bbox_inches='tight'); plt.close(f); print('ok', nama)
def sumbu(ax, x=True, y=True):
    if x: ax.xaxis.set_major_formatter(FuncFormatter(lambda v, p: (f'{v:g}').replace('.', ',').replace('-', '−')))
    if y: ax.yaxis.set_major_formatter(FuncFormatter(lambda v, p: (f'{v:g}').replace('.', ',').replace('-', '−')))
from scipy.optimize import brentq
cl,ii=1.8e-10,8.3e-17
def plot(n=1):
    f,axes=plt.subplots(n,1,figsize=(7.35,6.2 if n==2 else 4.3),layout='constrained',squeeze=False)
    for a in axes[:,0]:
        sumbu(a);a.grid(axis='y',alpha=.20,lw=.65)
    return f,axes[:,0]
def tag(a,x,y,u,v,t,col=JGT):
    a.plot(x,y,'o',color=col,ms=5,zorder=5)
    a.annotate(t,(x,y),(u,v),ha='center',va='center',fontsize=9,color=col,
        bbox=dict(fc='white',ec='none',alpha=.93,pad=1),
        arrowprops=dict(arrowstyle='->',lw=1,color=col))
def curve(v,c=.1):
    d=c*(v-25)/(50+v)
    a=(np.abs(d)+np.sqrt(d*d+4*cl))/2
    a=np.where(d>=0,a,cl/a)
    assert np.max(np.abs(a-cl/a-d))<1e-12
    assert np.all(a*(v+50)<=c*v)
    return -np.log10(a)
def mix(v):
    t=50+v
    def r(p):
        a=10**-p
        return a*t+max(0,2.5-ii*t/a)+max(0,4-cl*t/a)-.1*v
    p=brentq(r,0,18,xtol=1e-13)
    assert abs(r(p))<1e-10
    return p
def mo(p,n):
    a=np.sqrt(1.2e-12*(1+10**(6.51-p))/.0025)
    b=10**3.31;g=10**7.22
    h=1+10**(9.25-p)+a*b
    l=2*n/(h+np.sqrt(h*h+8*a*g*n))
    assert np.max(abs(l*h+2*a*g*l*l-n))<1e-12
    return 4000*(a*(1+b*l+g*l*l)-cl/a)
def build():
    f,(a,)=plot()
    x=np.geomspace(1e-5,1,501)
    terms=cl*np.array([1/x,10**3.31+0*x,10**5.31*x,10**5.35*x*x])
    a.loglog(x,terms.sum(axis=0),lw=2.8,color=TUA,label='Total')
    for t,s,l,c in zip(terms,['Ag$^{+}$','AgCl(aq)','AgCl₂$^{-}$','AgCl₃$^{2-}$'],['--',':','-.','--'],[BIRU,HIJ,JGT,'#85559e']):
        a.loglog(x,t,l,label=s,color=c,lw=1.8)
    a.set(xlim=(1e-5,1),ylim=(1e-10,2e-4),xlabel='Konsentrasi klorida bebas (mol/L)',ylabel='Konsentrasi perak (mol/L)')
    a.legend(frameon=False,ncol=5,loc='lower center',bbox_to_anchor=(.5,1))
    tag(a,.00220776,5.30378e-7,.001,1.2e-5,'Minimum pada 0,00221 M')
    simpan(f,'kelarutan')
    f,ax=plot(2)
    for j,a in enumerate(ax):
        v=np.unique(np.r_[np.linspace(.01,35,901),np.linspace(24.85,25.15,601)])
        p=curve(v)
        a.plot(v,p,color=BIRU,lw=2,label='pAg');a.plot(v,-np.log10(cl)-p,'--',lw=2,color=HIJ,label='pCl')
        a.axvline(25,color=TUA,lw=.8,ls=':');a.plot(25,curve(25),'o',color=JGT)
        a.set(xlabel='Volume AgNO₃ 0,1000 M (mL)',ylabel='pAg atau pCl',xlim=(24.85,25.15) if j else (0,35),ylim=(3.3,6.5) if j else (0,10))
        a.legend(frameon=False,ncol=2,loc='upper center')
    tag(ax[0],25,curve(25),17,5,'25,00 mL  •  4,872')
    tag(ax[1],24.9,curve(24.9),24.91,5.12,'pAg 5,875',BIRU)
    tag(ax[1],25.1,curve(25.1),25.09,4.6,'pAg 3,871',BIRU)
    simpan(f,'pag-pcl')
    f,(a,b)=plot(2)
    d=np.diff([190.2,205.7,247.1,323.5,344.],2)*100
    a.axhline(0,color=TUA,lw=.85)
    a.plot([24.5,24.6,24.7],d,'o-',color=BIRU,lw=2)
    a.set(xlim=(24.48,24.72),ylim=(-6500,4900),ylabel='Turunan kedua (mV/mL²)',xlabel='Volume AgNO₃ (mL)',xticks=np.arange(24.5,24.71,.05))
    tag(a,24.6+.1*d[1]/(d[1]-d[2]),0,24.55,-2750,'24,64 mL')
    v=np.arange(26,30);g=(50+v)*10**((np.array([395.8,409.5,418.2,424.5])-400)/59.16)
    m,i=np.polyfit(v,g,1)
    b.axhline(0,color=TUA,lw=.85);b.plot(v,g,'o',color=HIJ)
    b.plot(v,m*v+i,color=HIJ,lw=2)
    b.plot([-i/m,26],[0,26*m+i],'--',color=HIJ)
    b.set(xlim=(24,29.3),ylim=(-16,224),xlabel='Volume AgNO₃ (mL)',ylabel='Fungsi Gran, G')
    tag(b,-i/m,0,25,110,'24,62 mL')
    simpan(f,'gran')
    f,(a,)=plot()
    v=np.linspace(24.94,25.06,401)
    a.axvspan(24.975,25.025,color=MUDA,alpha=.25)
    for c,col,line in [(.1,BIRU,'-'),(.01,HIJ,'--')]:
        a.plot(v,curve(v,c),line,color=col,lw=2,label='NaCl '+k(c/2,4)+' M')
        for s in [-1,1]:
            w=25+s*.025
            a.axvline(w,color=TUA,lw=.7,ls=':')
            tag(a,w,curve(w,c),25+s*.046,4.872-s*(.48 if c==.1 else .21),k(curve(w,c),3),col)
    a.set(xlim=(24.94,25.06),ylim=(3.98,5.78),xlabel='Volume AgNO₃ (mL)',ylabel='pAg',xticks=[24.95,24.975,25,25.025,25.05])
    a.legend(frameon=False,ncol=2,loc='lower center',bbox_to_anchor=(.5,1))
    a.text(25,5.6,'Galat dalam batas ±0,10 %',ha='center',color=TUA,fontsize=9)
    simpan(f,'galat')
    f,(a,)=plot()
    dx=np.geomspace(1e-8,.5,300)
    v=np.unique(np.r_[np.linspace(.01,75,900),25-dx,25,25+dx,65-dx,65,65+dx])
    a.plot(v,[mix(t) for t in v],color=TUA,lw=2.15)
    for w in (25,65):a.axvline(w,color=JGT,ls=':',lw=.9)
    tag(a,25,mix(25),14,6.4,'25,00 mL\npAg 8,47')
    tag(a,65,mix(65),53,3.4,'65,00 mL\npAg 4,87')
    tag(a,40,mix(40),43,11,'40,00 mL  •  pAg 8,19',HIJ)
    a.annotate('',(65,14),(25,14),arrowprops=dict(arrowstyle='<->',color=BIRU))
    a.text(45,14.45,'Tambahan untuk klorida  40,00 mL',ha='center',color=BIRU)
    a.set(xlim=(0,75),ylim=(0,16),xticks=[0,10,20,25,30,40,50,60,65,75],xlabel='Volume AgNO₃ 0,1000 M (mL)',ylabel='pAg')
    simpan(f,'campuran-halida')
    f,(a,)=plot()
    p=np.linspace(5,9,400)
    for n,col,l,label in [(0,HIJ,'--','Tanpa amonium'),(.01,BIRU,'-','Amonia total 0,010 M'),(.05,JGT,'-.','Amonia total 0,050 M')]:
        a.semilogy(p,mo(p,n),l,color=col,lw=2,label=label)
    a.axhline(.5,color=TUA,lw=.9,ls=':')
    a.text(5.18,.58,'Batas latihan 0,50 %',color=TUA,fontsize=9)
    a.set(xlim=(5,9.06),ylim=(.04,220),xlabel='pH',ylabel='Galat pada awal pengendapan kromat (%)',yticks=[.05,.1,.2,.5,1,2,5,10,20,50,100,200])
    a.yaxis.set_major_formatter(koma)
    a.legend(frameon=False,loc='upper left')
    tag(a,7.22424,.5,6.96,.105,'pH 7,224',JGT)
    tag(a,9,mo(9,.01),8.45,1.6,'7,79 %',BIRU)
    simpan(f,'mohr')
if __name__=='__main__':build()
