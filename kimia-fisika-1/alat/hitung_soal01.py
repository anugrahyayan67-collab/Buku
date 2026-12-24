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
cek(11,((131-125.4)/28,'0.200'))
cek(12,(.25*6.02214076,'1.51'),(.25*2,'0.500'))
cek(13,(6.6/.15,'44.0'))
a,b=5.6/28,3.2/32
cek(14,(100*3.2/(5.6+3.2),'36.4'),(100*b/(a+b),'33.3'))
cek(15,(8/32*28,'7.00'))
cek(16,(.997*1e6/18.015/1e4,'5.53'))
cek(17,(.1*28+(.3-.1)*44,'11.6'))
cek(18,(.1,'0.100'),(2*.1,'0.200'))
cek(22,(18.015/.997,'18.1'))
cek(24,(9*2/6,'3.00'),(9/6,'1.50'))
cek(25,(3*2.5,'7.50'),(3*2.5/(3*.1),'25.0'))
cek(26,(4/1,'4'))
assert 1.2-1>0
# Suhu. Aturan tempat desimal pada konversi, angka penting pada rasio.
cek(31,(37+273.15,'310.2'),(77-273.15,'-196'))
T=273.16*9.02/6.69
cek(32,(T,'368'),(T-273.15,'95'))
cek(33,(273.15/273.16,'0.99996'))
cek(34,((30-20)*100/(20+273.15),'3.4'))
cek(37,(32/(1-1.8),'-40'),((310.15-273.15)*1.8+32,'98.6'))
cek(38,(273.16*.0683/.05,'373'))
# Tekanan dalam Pa untuk rho*g*h
atm,g,mm=101325,9.807,133.3224
cek(42,(atm/1000,'101'),(atm/1e5,'1.01'),(760/100,'7.60'))
cek(43,(755*mm/1000,'100.7'))
cek(44,(atm/(789*g),'13.1'))
cek(45,(762-42,'720'),((762-42)*mm/1000,'96.0'))
p=atm+1025*g*50
cek(46,(p/1e5,'6.04'),(p/atm,'5.96'))
cek(47,(atm*1/1e5,'1.01'))
cek(48,(atm/(997*g),'10.4'))
cek(49,(32*6.895+101.3,'322'))
dp=850*g*.18
cek(50,(dp/1000,'1.50'),(dp/mm,'11.3'))
# Lintasan dan grafik
t=[15,45,10,25]
d=[j-i for i,j in zip(t,t[1:])]
cek(55,(sum(d),'10.0'),(sum(map(abs,d)),'80.0'))
assert sum(d)==t[-1]-t[0] and (298+310)/2==304
cek(63,(3-.98,'2.02'),(3,'3.00'))
assert (3-3)/(1.02-.98)==0
cek(65,(2.01-(3-1.02),'0.03'))
lo,hi=[1.54+.97+k*(.02+.01) for k in (-1,1)]
cek(66,(lo,'2.48'),(hi,'2.54'))
cek(67,(2.56-.01-hi,'0.01'))
cek(68,(.0200*1e5/1000,'2.00'))
cek(70,(2+.985,'3.0'))
konsep={64:'Nol',1:'Terisolasi',2:'terbuka',3:'listrik',4:'Kalor',5:'gabungan tertutup',6:'khayal',7:'Tertutup',8:'pengembunan',21:'Intensif',23:'faktor',27:'lokal',28:'kanan',35:'ke-nol',36:'Ekstrapolasi',39:'SI',53:'volume',54:'Aliran',56:'identitas',57:'merata',58:'lebih rendah',59:'kembali',60:'komposisi',69:'pergeseran'}
cek(9,(100*(1-50/200)**3,'42.2'))
cek(10,(100+12-9,'103'),(100,'100'))
cek(19,(92.9-.1-90,'2.80'),(96-(92.9-.1),'3.20'),(100*(2.8/28)/(2.8/28+3.2/32),'50.0'))
cek(20,(.2*(.75+.25*2),'0.250'),(.2*2,'0.400'))
hvy=(92-100*.8)/(1.2-.8)
cek(29,(100-hvy,'70'),(hvy,'30'))
cek(30,(9/.6,'15.0'),(2.25/(.6*.75),'5.00'))
cek(40,((20*42+2*20)/22,'40.0'),((42*42+2*20)/44,'41.0'))
cek(41,(2*300.06-300.12,'300.00'))
cek(51,(1-.15,'0.85'),(.92-.1,'0.82'),(.92-.1-(1-.15),'-0.03'))
cek(52,(1000*9.81*.04/100,'3.9'))
cek(61,(15/5,'3'),(4+5/2.5,'6'),(6-3,'3'))
cek(62,((12-9)*30,'90'))
cek(71,(max(0,846.18-846.19),'0'),(846.22-846.15,'0.07'))
cek(72,(2.15-.05,'2.10'),(2.205/1.05,'2.10'))
for i,k in konsep.items():assert k in keys[i]
assert seen.isdisjoint(konsep) and seen|set(konsep)==set(keys)==set(range(1,73))
print(len(seen),'kunci numerik dan',len(konsep),'penanda kunci konsep sesuai.')
