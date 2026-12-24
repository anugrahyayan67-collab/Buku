"""Hitung ulang kunci Soal Bab 6 dari data soal. Soal alasan tidak dinilai di sini."""
from hitung_bab06 import *
from pathlib import Path
import re
z=(Path(__file__).resolve().parents[1]/'bab06'/'_soal.txt').read_text().splitlines()
Q=[l.split('|||') for l in z if '|||' in l]
assert all(len(a)==2 and a[1].strip() for a in Q)
def s(awal,nilai,tol=.006):
    """Cari soal dengan potongan teksnya. Setiap nilai harus muncul sebagai angka di kunci (dalam toleransi relatif)."""
    c=[a for a in Q if awal in a[0]]; assert len(c)==1,(awal,len(c))
    k=re.sub(r'(?<=\d)[ \u00a0](?=\d{3}(?!\d))','',c[0][1].replace('−','-').replace('–',' ')).replace('{,}','.');k=re.sub(r'(?<=\d),(?=\d)','.',k);k=re.sub(r'(\d[\d.]*) × 10³',lambda m:str(float(m.group(1))*1e3),k)
    A=[float(x) for x in re.findall(r'-?\d+(?:\.\d+)?',k)]
    for v in (nilai if isinstance(nilai,(list,tuple)) else [nilai]):
        ok=any(abs(a-v)<=tol*abs(v)+1e-9 for a in A); print('ok ' if ok else 'BEDA',awal[:40],round(v,4)); assert ok,(awal,v,A)
F=96485
s('\\text{CO}(g) + \\tfrac12\\text{O}_2(g) \\rightarrow \\text{CO}_2(g)$, $\\Delta H = -282',-282.98+RT/2)
s('Berapa selisih *H* dan *U*',RT);s('penguapan etanol pada titik',38.6-R*.35145);s('hitung $\\Delta H - \\Delta U$',-3*RT);s('Entalpi sintesis amonia',-91.88+2*RT)
s('melepas 50,0 kJ kalor',[-50,-52]);s('@kaku',[5,7]);s('Sel bahan bakar hidrogen',[-2*F*.7/1e3,-285.83+2*F*.7/1e3]);s('elektrolisis air pada 298 K tidak',285830/2/F);s('ketika es (19,65',-.163,.03)
s('2,00 mol helium',[5*R/10,3*R/10],.003);s('Kapasitas kalor $C_{p,\\text{m}}$ CO₂',37.11-R)
o=29.96*200+4.18e-3/2*(25e4-9e4)+1.67e5*(1/500-1/300);s('@cpT',o/1e3);s('{{cpT}}',o/200);s('0,385 J g',25/.385);s('Berapa bagian kalor yang menjadi kerja',R/37.11*100,.02);s('Campuran 1,00 mol He dan',(2.5*R+37.11)*10);s('C_p/C_V',R*3.5);s('29,4, 30,1',50*(60.5/2+30.1)/1e3);s('@kamar',2.5*5e6*10/290/1e3)
s('1,000 g asam benzoat',26.434/2.64);s('1,000 g sukrosa',-16.5*342.3);s('Energi dalam pembakaran naftalena',-5150-2*RT);s('100 mL HCl',.05*55800/836.8);s('Pemanas listrik 12,0',7.2/1.8);s('5,00 g KNO₃',460*4/(5/101.1)/1e3);s('@lupa',40/458*100);s('menit ke-4',31.5+.24-25);s('@termo',.005*2**.5/.005*10/30)
s('melelehkan 50,0 g es',16.68);s('menguapkan 100 g air',100/18.015*40.65);s('500 g keringat',500/18.015*43.5/1e3);s('iodin',62.4-15.5);s('@kopi',25104/542.8);s('200 g susu',48000/(2256+4.184*35));s('Besi 100 g',(44.9*200+836.8*20)/881.7);s('80,0 g es',80-836.8*20/333.6);s('Panel lilin',5e6/300/3600,.01);s('kalorimeter es, sepotong',5.8*333.6/5000)
s('-571{,}66$ kJ mol⁻¹. Berapa nilainya',285.83);s('1,00 kg metana',890.4/16.043);s('44{,}01$ kJ',-285.83+44.01,.0001);s('butana',10/58.12*2878);s('@xi',[1.2,1.2*91.88]);s('71,0 g Cl₂',2/2.016*2*92.31);s('ke 1 000 bar',18.07e-6*999e5/1e3)
s('intan −395,41',1.9);s('−98,9 kJ',-296.81-98.9,.0001);s('2\\text{H}_2(g) \\rightarrow \\text{C}_2\\text{H}_6',f['C2H6']-f['C2H2']);s('kalsinasi',f['CaO']+f['CO2']-f['CaCO3'],.001)
G=6*(f['CO2']+f['H2Ol'])-f['glu'];s('glukosa per mol dan per gram',[G,G/180.16],.0005);s('2\\text{Fe}(s) + 3',3*f['CO2']-f['Fe2O3']-3*f['CO']);E=2*f['CO2']+f['H2Ol']-f['C2H2'];s('@etuna',[E,E/26.04],.001);s('peragian',2*f['EtOH']+2*f['CO2']-f['glu'],.001);s('3\\text{H}_2(g)$. ',f['CO']-f['CH4']-f['H2Og'],.001);s('CH}_3\\text{OH}(l)$',f['MeOH']-f['CO'],.001)
s('dari Tabel 6.2 dan bandingkan dengan Tabel 6.1',[678-862,2*f['HCl']],.001);s('@ikatNH',[945+3*436-6*388,16.88/6],.01);s('@hidro',[612+436-348-824,-136.4],.001);s('C–H rata-rata',[(716.7+872+74.81)/4,146.7+218+74.81],.001);s('NaF',107.5+495.8+79.4-328-923,.001)
s('+10{,}0$ J',1);q=33.58-28.84-14.69;s('pada 373 K dari',-241.83+q*.075,.0005);s('untuk 1 000 K',-241.83+q*.70185,.0005);s('pada 60 °C',43.99-.04171*35,.001);s('−20 °C',6.01-.0376*20,.001)
I=lambda a,b,c:(a*424.85+b*5e-4*(723**2-T0**2)-c*1e5*(1/723-1/T0))/1e3;s('@kirch',-91.88+2*I(29.75,25.1,-1.55)-I(28.58,3.77,-.5)-3*I(27.28,3.26,.5),.0005);s('@h2api',241830/(43.4+1.88*33.3)+298);s('-10{,}0$ kJ mol⁻¹. Pada suhu',298+400)
s('metanol (726',[726/32.04,1560.5/30.07],.002);s('1,00 L oktana',33.5e3/141.8);s('Biogas',.6*1e5/R/T0*890.4/1e3);s('nilai kalor bawah hidrogen',[241.83/2.016,84.6]);s('@thornton',[2219/5,1366.8/3,2803/6,285.8*2],.002);s('KCl dari',[17.46,-699.74],.0005);s('4,00 g NaOH',4443/(104*4.18));s('entalpi penetralan $',-285.83+230.02,.001);s('asam sulfat cair',-909.34+814,.001);s('20,0 g NH₄NO₃',20/80.04*25700/456,.01)
s('Pemanas 1 200',1200/(.5/60*4184),.02);s('Udara dimampatkan',1.005*155);s('Uap masuk ke turbin',1.4);s('Air terjun',490.5/4184,.03);s('@arus',11250/1041);s('suhu argon',-.366*99,.01);s('suhu CO₂',-1.09*49,.015);s('van der Waals suhu balik',2*3.46e-3/R/2.38e-5);s('@keran',.45*8);s('200 dan uap jenuh 400',.5)
print(len(Q),'soal, semua kunci angka cocok.')
