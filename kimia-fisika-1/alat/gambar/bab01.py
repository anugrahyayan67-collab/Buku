"""Gambar 1.1, 1.4, 1.7 dan 1.10. Jalankan dari paket hasil dengan Python dan matplotlib."""
from pathlib import Path
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch,Rectangle
out=Path(__file__).resolve().parents[2]/'bab01'/'fig'
out.mkdir(parents=True,exist_ok=True)
ink,r,o,y='#3d1418','#b4442b','#f4a261','#e9b949'
plt.rcParams.update({'font.family':'Liberation Sans','font.size':12,'text.color':ink})
def start():
    global f,a
    f,a=plt.subplots(figsize=(7.4,3.65))
    f.subplots_adjust(0,0,1,1)
    a.set(xlim=(0,10),ylim=(0,5))
    a.axis('off')
def line(xs,ys,c=ink,ls='-',w=1.6):
    a.plot(xs,ys,color=c,ls=ls,lw=w)
def label(x,h,t,s=12,b=False):
    a.text(x,h,t,ha='center',va='center',fontsize=s,weight='bold' if b else 'normal')
def arrow(x,h,k,both=False):
    a.annotate('',(x,k),(x,h),arrowprops=dict(arrowstyle='<->' if both else '-|>',lw=1.6,color=r))
def save(name):
    f.savefig(out/name,dpi=220)
    plt.close(f)
start()
a.add_patch(FancyBboxPatch((1,.22),8,1.02,boxstyle='round,pad=0,rounding_size=.42',ec=ink,fc='#fff0de',lw=1.7))
label(5,.7,'Gas dalam satu tabung',14,True)
for x,t,v in [(2.4,'Tekanan ukur','2,00 bar'),(7.6,'Tekanan absolut','3,00 bar')]:
    label(x,4.68,t,13,True)
    label(x,4.14,v,17,True)
    a.add_patch(Rectangle((x-.22,1.15),.44,1,fc='#fff0de'))
    a.add_patch(Rectangle((x-1.3,1.93),2.6,.8,fc='#fff0de'))
    for d in [-1,1]:
        line([x+d*.22,x+d*.22,x+d*1.3,x+d*1.3],[1.24,1.93,1.93,3.74])
    if x>5: line([x-1.3,x+1.3],[3.74]*2)
    label(x,3.46,'Udara luar' if x<5 else 'Vakum')
    if x<5: arrow(x,3.29,2.76)
    arrow(x,2,2.71)
    line([x-1.3,x+1.3],[2.73]*2,r,w=3)
label(5,2.94,'Selaput',11)
line([3.75,6.25],[2.73]*2,ink,':',1)
# Dua jarak pada satu skala, titik akhir p yang sama.
f.set_size_inches(7.4,5.47)
a.set_ylim(-2.48,5)
a.add_patch(FancyBboxPatch((.29,-2.33),9.42,2.31,boxstyle='round,pad=0,rounding_size=.12',fc='#fff8ee',ec='none',zorder=-3))
for j,t in enumerate(('0','1,00','2,00','3,00')):
    x=1+2.66*j
    if j!=2: line([x,x],[-2.04,-.81],c='#a79687',ls=':',w=1.15)
    label(x,-.64,t,11,True)
    line([x,x],[-.77,-.93],w=1.1)
for x,t in ((1,'Vakum'),(3.66,'Udara'),(8.98,'Gas')):
    label(x,-.27,t,11)
line([1,8.98],[-.85]*2,w=1.3)
for x,h,txt,c in ((3.66,-1.30,'Tekanan ukur  2,00 bar',r),(1,-2.00,'Tekanan absolut  3,00 bar',ink)):
    a.annotate('',(8.98,h),(x,h),arrowprops=dict(arrowstyle='|-|',color=c,lw=1.9,shrinkA=0,shrinkB=0))
    a.text((8.98+x)/2,h,txt,ha='center',va='center',fontsize=11,weight='bold',color=c,bbox=dict(edgecolor='none',facecolor='#fff8ee',pad=3))
save('dua-acuan.png')
# Gambar 1.4. Simbol mewakili jumlah zat, bukan jalur atau cuplikan dinamika.
start()
f.set_size_inches(7.4,4.24)
a.set_ylim(-.18,5.58)
x0=2.44
length=5
h=1.11
x1=x0+length
xm=(x0+x1)*.5
a.text(.08,5.27,'Pilihan sampel',weight='bold',fontsize=11.3,va='center')
label((x0+x1)/2,5.27,'Daerah yang diamati',11.4,True)
label(8.76,5.27,'Volume per mol',11.3,True)
line([.07,9.95],[5.02,5.02],w=.9)
groups=(
    (3.69,'Semula','4,80 L','0,200 mol','24,0 L/mol'),
    (2.04,'Ada sekat','2,40 L','0,100 mol','24,0 L/mol'),
    (.39,'Ada piston','2,40 L','0,200 mol','12,0 L/mol'))
# Titik di bagian kiri dan kanan sengaja tidak membentuk kisi kristal.
near=[(.11,.23),(.09,.74),(.28,.47),(.35,.81),(.50,.20),(.56,.61),(.68,.79),(.78,.30),(.90,.63),(.95,.18)]
far=[(.08,.44),(.15,.8),(.23,.19),(.38,.76),(.43,.4),(.57,.18),(.66,.62),(.79,.84),(.83,.32),(.94,.67)]
dense=[(.08,.18),(.09,.79),(.13,.46),(.23,.69),(.25,.25),(.33,.88),(.36,.46),(.43,.14),(.47,.67),(.53,.4),(.57,.86),(.61,.14),(.66,.57),(.71,.82),(.73,.31),(.81,.55),(.83,.18),(.92,.83),(.96,.40),(.48,.91)]
for j,(low,title,vol,amount,ratio) in enumerate(groups):
    a.text(.1,low+.88,title,fontsize=12,weight='bold',va='center')
    a.text(.1,low+.52,vol,fontsize=11,va='center')
    a.text(.1,low+.18,amount,fontsize=11,va='center')
    a.add_patch(Rectangle((x0,low),length if j==0 else length/2,h,facecolor='#fff1d6',edgecolor=ink,linewidth=1.3))
    if j:
        a.add_patch(Rectangle((xm,low),length/2,h,facecolor='white',edgecolor=ink,linewidth=1.3))
    if j==2:
        a.add_patch(Rectangle((xm,low),.13,h,facecolor=ink,edgecolor=ink))
        line([xm+.13,x1+.1],[low+.5*h]*2,c='#7b6b66',w=4)
        a.annotate('',xy=(xm+.45,low+.79*h),xytext=(x1-.47,low+.79*h),arrowprops=dict(arrowstyle='-|>',lw=1.45,color=ink))
    if j==1:
        line([xm,xm],[low-.12,low+h+.12],w=2.6)
    for x,y0 in (dense if j==2 else near):
        a.scatter(x0+length*x/2,low+y0*h,s=33,c=r,edgecolors=ink,lw=.45,zorder=4)
    if j<2:
        for x,y0 in far:
            a.scatter(xm+length*x/2,low+y0*h,s=33,c='white' if j==1 else r,edgecolors='#837878' if j==1 else ink,lw=.80 if j==1 else .45,zorder=4)
    label(8.76,low+.53*h,ratio,12.5,True)
    if j<2: line([.1,9.95],[low-.26]*2,c='#dfcabc',w=.65)
a.scatter(1.09,-.012,s=30,c=r,edgecolors=ink,lw=.4)
a.text(1.28,-.012,'0,010 mol ikut dihitung',va='center',fontsize=10)
a.scatter(5.24,-.012,s=30,facecolors='white',edgecolors='#837878',lw=.8)
a.text(5.42,-.012,'0,010 mol di luar bagian yang diamati',va='center',fontsize=10)
save('sekat-piston.png')

# Gambar 1.7. Gambar lama digambar ulang agar kaki bawah barometer terbuka ke bak.
start()
label(2.2,4.73,'Barometer',14,True)
label(7.3,4.73,'Manometer ujung terbuka',14,True)
def liquid(x,h,w,d):
    a.add_patch(Rectangle((x,h),w,d,fc=o,alpha=.75))
liquid(.5,.52,3,.8)
liquid(1.1,1.32,.62,2.12)
line([.5,.5,3.5,3.5],[1.7,.52,.52,1.7])
line([1.1,1.1,1.72,1.72],[.78,4.25,4.25,.78])
label(2.65,3.99,'Hampir hampa',10)
line([1.72,2.45],[3.44]*2,ink,'--',1)
line([1.72,2.45],[1.32]*2,ink,'--',1)
arrow(2.3,1.32,3.44,True)
label(2.58,2.4,'h')
arrow(3.12,2.14,1.32)
label(3.25,2.36,'Udara',11)
label(2,.23,'p udara ≈ ρgh',11)
liquid(5.55,.55,3.56,.55)
liquid(5.55,1.1,.56,.94)
liquid(8.55,1.1,.56,2.12)
line([5.55,5.55,9.11,9.11],[3.45,.55,.55,3.8])
line([6.11,6.11,8.55,8.55],[3.45,1.1,1.1,3.8])
line([5.55,5.1,5.1,6.56,6.56,6.11],[3.45,3.45,4.24,4.24,3.45,3.45])
label(5.83,3.84,'Gas')
label(8.83,4.16,'Udara')
arrow(8.83,3.92,3.23)
arrow(5.83,3.08,2.04)
line([6.11,9.11],[2.04]*2,ink,':')
line([7.24,8.55],[3.22]*2,ink,'--',1)
arrow(7.35,2.04,3.22,True)
label(7.8,2.63,'Δh')
label(7.3,.23,'p gas = p udara + ρgΔh',11)
save('manometer.png')

# Gambar 1.10. Prediksi pada p absolut tetap dan satu bacaan rekaan.
from matplotlib.ticker import FuncFormatter
import numpy as np
x=np.array([.98,1,1.02])
f,(a,b)=plt.subplots(1,2,figsize=(8.2,3.95))
f.subplots_adjust(left=.095,right=.98,bottom=.18,top=.88,wspace=.28)
fmt=FuncFormatter(lambda v,pos:f'{v:.2f}'.replace('.',','))
for ax in (a,b):
    ax.set_xticks(x)
    ax.set_xlim(.974,1.026)
    ax.set_xlabel('Tekanan luar (bar)')
    ax.xaxis.set_major_formatter(fmt)
    ax.yaxis.set_major_formatter(fmt)
    ax.tick_params(labelsize=10,colors=ink)
    ax.spines[['top','right']].set_visible(False)
    ax.grid(color='0.88',lw=.7)
    ax.plot(x,3-x,'o-',color=r,lw=2,ms=6)
a.set_ylabel('Bacaan alat (bar)')
a.set_ylim(1.90,3.10)
a.set_yticks(np.arange(2,3.01,.2))
a.plot(x,[3]*3,'^--',color=ink,ms=7)
a.text(1,2.87,'Tekanan absolut',ha='center')
a.text(1,2.09,'Tekanan ukur',ha='center')
a.set_title('Kedua alat',color=ink)
b.set_title('Tekanan ukur diperbesar',color=ink)
b.set_ylim(1.972,2.034)
b.set_yticks(np.arange(1.98,2.031,.01))
b.errorbar(1.02,2.01,yerr=.01,fmt='s',capsize=6,capthick=1.7,lw=1.7,color=ink,mfc=y,ms=7)
b.text(1.016,2.012,'Titik uji',ha='right')
b.text(.986,1.985,'Prediksi',color=r)
b.annotate('',xy=(1.004,1.996),xytext=(.997,1.987),arrowprops=dict(arrowstyle='->',color=r))
save('grafik-tekanan.png')
