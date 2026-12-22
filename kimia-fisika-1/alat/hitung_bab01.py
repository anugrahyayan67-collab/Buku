"""Uji ulang mandiri. Data latihan dalam g, mol, L, K, kPa atau bar sesuai label."""
from math import isclose
def uji(label, nilai, acuan, tol=1e-8):
    print(label, nilai)
    assert isclose(nilai, acuan, abs_tol=tol), label
# 1.1: uap melintas / energi saja / tak ada pertukaran.
n,o=2.8/28,2.8/32
uji('1.2 N2 mol',n,.100)
uji('O2 mol',o,.0875)
uji('campuran mol',n+o,.1875)
uji('massa balik g',28*n+32*o,5.6)
uji('persen N2 mol',100*n/(n+o),53.3,.05)
uji('persen N2 massa',100*2.8/5.6,50)
uji('kuis O2 g',.1*32,3.2)
for f in (1,.5,.25):
    uji('1.3 volume molar L/mol',4.8*f/(.2*f),24)
    print('L, mol',4.8*f,.2*f)
uji('jumlah labu',1/.2,5)
T=273.16*36.17/26.66
uji('1.4 suhu K',T,370.6,.05)
uji('suhu Celsius',T-273.15,97.5,.05)
uji('p balik kPa',T*(26.66/273.16),36.17)
uji('galat persen',100*abs(T/370.50-1),.027,.0005)
uji('kuis persen',100*10/293.15,3.4,.05)
uji('tripel Celsius',273.16-273.15,.01)
uji('1.5 bar',2+1,3)
uji('kertas Pa',.1*9.81/1,.981)
uji('atm bar',101325/1e5,1.01325)
uji('selisih persen',100*(101325/1e5-1),1.3,.05)
uji('torr Pa',101325/760,133.322,.0005)
h=101325/(1000*9.81)
uji('air m',h,10.3,.05)
uji('raksa m',h/13.6,.759,.0005)
P=13600*9.81*.760
uji('cek kolom Pa',P,101396.16)
uji('selisih persen',100*abs(P/101325-1),.070,.0005)
uji('kolom hipotetis kPa',100-2,98)
uji('galat uap persen',2/100*100,2)
uji('1.6 mmHg',755+125,880)
uji('kPa',(755+125)*.1333224,117.3,.05)
uji('1.7 suhu K',25-20,(40-20)+(25-40))
print('puncak °C',max(20,25),max(20,40,25))
for s in (-1,1):
    uji('1.8 batas bar',(2+s*.02)+(1+s*.01),3+s*.03)
    print('batas alat kedua bar',3.02+s*.01)
x=[.98,1.,1.02]
y=[3-v for v in x]
print('Gambar 1.4',list(zip(x,y,[3]*3)))
uji('gradien',(y[-1]-y[0])/(x[-1]-x[0]),-1)
uji('jarak kuis bar',2.01-.01-y[-1],.02)
uji('tekanan ukur nol bar',.98-.98,0)

# Pemeriksaan pengembangan Astra 06.
uji("selisih penimbangan g",128.20-125.40,2.80)
uji("perbandingan N2/O2",n/o,8/7)
uji("persen dari rasio",100*8/15,100*n/(n+o))
uji("volume molar sesudah pemampatan L/mol",2.40/.200,12.)
uji("kenaikan suhu mutlak %",100*(293.15/283.15-1),3.5,.05)
uji("gaya gas N",3e5*1e-4,30.)
uji("gaya udara N",1e5*1e-4,10.)
uji("selisih dorongan N",(3e5-1e5)*1e-4,20.)
uji("manometer terbalik mmHg",755-125,630.)
uji("dua lokasi K",(308+300)/2,304)
uji("galat bersama bar",(3.02+.05)-(2+.05+1),.02)
uji("penutup jika barometer turun",2.02+.98,3.)
uji("penutup jika barometer tetap",2.02+1,3.02)
uji("perbedaan acuan Pa",101325-100000,1325)

uji("tiga alat awal bar",1.02+1.98,3)
uji("tiga alat ulangan bar",1.04+1.96,3)
uji("selisih berlawanan",1.04-1.02,1.98-1.96)
uji("serah 1.3 sampel seperempat",1.2/.05,24.)
uji("serah 1.3 piston seperempat",1.2/.2,6.)

uji("Gambar 1.2 simbol terisi di kiri",.010*10,.1)
uji("Gambar 1.2 simbol setelah dimampatkan",.010*20,.2)
