"""Gambar 1.1 dan 1.2. Jalankan dari paket hasil dengan Python dan matplotlib."""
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
save('dua-acuan.png')
# Gambar lama digambar ulang agar kaki bawah barometer terbuka ke bak.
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

# Gambar 1.3. Prediksi pada p absolut tetap dan satu bacaan rekaan.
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
