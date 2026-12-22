"""Uji ulang mandiri Bab 1. Jalankan dari lokasi mana pun.
Toleransi setengah unit terakhir nilai cetak. Masukan soal dalam satuan naskah.
Untuk soal konsep, uji keberadaan kata kunci setelah pembacaan manual.
"""
from pathlib import Path
from decimal import Decimal
import re
base=Path(__file__).resolve().parents[1]/'bab01'
keys={i:s.split('|||')[1].strip() for i,s in enumerate(
    [s for s in (base/'_soal.txt').read_text().splitlines() if '|||' in s],1)}
seen=set()
def cek(i,*pairs):
    seen.add(i)
    print(i,*(v for v,_ in pairs))
    for value,shown in pairs:
        # Angka mantisa bila hasil dicetak dalam notasi ilmiah
        expected=Decimal(shown)
        tol=Decimal('0.5')*Decimal(10)**expected.as_tuple().exponent
        assert abs(Decimal(str(value))-expected)<=tol+Decimal('1e-12'),(i,value,shown)
        assert shown.replace('.',',') in keys[i].replace('{,}',',').replace('−','-'),(i,shown)
# Jumlah zat dari massa, banyaknya entitas dan neraca komposisi
cek(9,((131-125.4)/28,'0.200'))
cek(10,(.25*6.02214076,'1.51'),(.25*2,'0.500'))
cek(11,(6.6/.15,'44.0'))
a,b=5.6/28,3.2/32
cek(12,(100*3.2/(5.6+3.2),'36.4'),(100*b/(a+b),'33.3'))
cek(13,(8/32*28,'7.00'))
cek(14,(.997*1e6/18.015/1e4,'5.53'))
cek(15,(.1*28+(.3-.1)*44,'11.6'))
cek(16,(.1,'0.100'),(2*.1,'0.200'))
cek(18,(18.015/.997,'18.1'))
cek(20,(9*2/6,'3.00'),(9/6,'1.50'))
cek(21,(3*2.5,'7.50'),(3*2.5/(3*.1),'25.0'))
cek(22,(4/1,'4'))
assert 1.2-1>0
# Suhu. Aturan tempat desimal pada konversi, angka penting pada rasio.
cek(25,(37+273.15,'310.2'),(77-273.15,'-196'))
T=273.16*9.02/6.69
cek(26,(T,'368'),(T-273.15,'95'))
cek(27,(273.15/273.16,'0.99996'))
cek(28,((30-20)*100/(20+273.15),'3.4'))
cek(31,(32/(1-1.8),'-40'),((310.15-273.15)*1.8+32,'98.6'))
cek(32,(273.16*.0683/.05,'373'))
# Tekanan dalam Pa untuk rho*g*h
atm,g,mm=101325,9.807,133.3224
cek(34,(atm/1000,'101'),(atm/1e5,'1.01'),(760/100,'7.60'))
cek(35,(755*mm/1000,'100.7'))
cek(36,(atm/(789*g),'13.1'))
cek(37,(762-42,'720'),((762-42)*mm/1000,'96.0'))
p=atm+1025*g*50
cek(38,(p/1e5,'6.04'),(p/atm,'5.96'))
cek(39,(atm*1/1e5,'1.01'))
cek(40,(atm/(997*g),'10.4'))
cek(41,(32*6.895+101.3,'322'))
dp=850*g*.18
cek(42,(dp/1000,'1.50'),(dp/mm,'11.3'))
# Lintasan dan grafik
t=[15,45,10,25]
d=[j-i for i,j in zip(t,t[1:])]
cek(45,(sum(d),'10.0'),(sum(map(abs,d)),'80.0'))
assert sum(d)==t[-1]-t[0] and (298+310)/2==304
cek(51,(3-.98,'2.02'),(3,'3.00'))
assert (3-3)/(1.02-.98)==0
cek(53,(2.01-(3-1.02),'0.03'))
lo,hi=[1.54+.97+k*(.02+.01) for k in (-1,1)]
cek(54,(lo,'2.48'),(hi,'2.54'))
cek(55,(2.56-.01-hi,'0.01'))
cek(56,(.0200*1e5/1000,'2.00'))
cek(58,(2+.985,'3.0'))
konsep={52:'Nol',1:'Terisolasi',2:'terbuka',3:'listrik',4:'Kalor',5:'gabungan tertutup',6:'khayal',7:'Tertutup',8:'pengembunan',17:'Intensif',19:'faktor',23:'lokal',24:'kanan',29:'ke-nol',30:'Ekstrapolasi',33:'SI',43:'volume',44:'Aliran',46:'identitas',47:'merata',48:'lebih rendah',49:'kembali',50:'komposisi',57:'pergeseran'}
for i,k in konsep.items():assert k in keys[i]
assert seen.isdisjoint(konsep) and seen|set(konsep)==set(keys)==set(range(1,59))
print(len(seen),'kunci numerik dan',len(konsep),'penanda kunci konsep sesuai.')
