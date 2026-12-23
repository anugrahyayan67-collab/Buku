"""Data dan uji numerik Bab 2. Jalankan dengan python3 alat/hitung_bab02.py."""
from math import isclose
R=8.31446261815324
Ra,Rb,Rs=.08206,.08314,8.314
V=[2.,1.60,1.50,1.20,1.]
p=[3.,3.77,4.20,5.,6.]
u=.03
T0=273.15
T=298.15
def cek(label,actual,expected,tol=1e-9):
    assert abs(actual-expected)<=tol+1e-10,(label,actual,expected)
    print(label,actual)
if __name__=='__main__':
    C=p[0]*V[0]
    for v,q in zip(V,p):
        print('L, 1/L, bar, L bar, prediksi, % selisih, batas prediksi, batas bacaan',
              v,1/v,q,q*v,C/v,100*(q*v/C-1),[(p[0]+s*u)*V[0]/v for s in (-1,1)], [q-u,q+u])
    cek('alat ukur bar',C/V[-1]-1,5)
    cek('Contoh 2.1 atm',2.50/.80,3.1,.05)
    cek('kuis danau',1+20/10.3,2.9,.05)
    cek('Contoh 2.3 L',1.2*(T0-78)/T,.785,.0005)
    print('penyusutan %',100*(1-(T0-78)/T),'10 ke 20 %',100*10/(T0+10))
    print('Charles L',[(n,n*Rb*T) for n in (.04,.08,.12)])
    print('isoterm L bar',[Rb*t for t in (273,373,473)])
    cek('Contoh 2.5 L',2.4*.3/.1,7.2)
    print('R',R,R/100,R/101.325)
    for temp,pressure in [(T0,101.325),(T0,100),(T,100)]:
        print('Vm L/mol',R*temp/pressure)
    n=2*10/(Ra*T)
    cek('Contoh 2.7 mol',n,.817,.0005)
    cek('massa g',n*32,26.2,.05)
    print('SI mol',202650*.0100/(Rs*T),'beda %',100*abs(202650*.0100/(Rs*T)/n-1))
    ns=65/65.01
    print('azida mol, nitrogen mol',ns,1.5*ns)
    cek('Contoh 2.8 L',ns*1.5*Ra*T,36.7,.05)
    p2=321.3*323.15/T
    print('Contoh 2.9 kPa',p2,p2-101.3,'kenaikan %',100*(p2/321.3-1),100*(p2-321.3)/220)
    print('volume naik 2%',p2/1.02-101.3,100*(p2-p2/1.02)/(p2/1.02-101.3))
    cek('Contoh 2.11 g/mol',1.25*Ra*T0,28,.05)
    print('rho g/L',[m/(Ra*T) for m in (4,28.97,44)])
    xs=[.7808,.2095,.0093,.0004]
    cek('jumlah fraksi',sum(xs),1)
    for x in xs:print('Contoh 2.14 atm, mmHg, kPa',x,x*760,x*101.325)
    print('0.50 atm',.2095*.5,.2095*.5*101.325)
    rho,g=1025,9.807
    P=101325+rho*g*30
    print('Contoh 2.15 Pa, atm, O2 atm',P,P/101325,.2095*P/101325)
    q=1.4/.2095*101325
    print('tekanan target atm, Pa, selisih Pa, h m',q/101325,q,q-101325,(q-101325)/(rho*g))
    d=755-23.76
    N=d*133.3224*2.5e-4/(Rs*T)
    print('Contoh 2.17 mmHg, Pa, mol, g, galat %',d,d*133.3224,N,N*32,100*23.76/d,N*32*755/d)
    print('kontrol',100*(4.2/4-1),100*(3.77/3.75-1))
    print('kuis',1.2*2,44/2,2/2,1.25*2,3/2,755-20-23.76)
    # Contoh 2.7: suhu Celsius dimasukkan tanpa konversi; ruang sepuluh mol pada 2 atm
    cek('Contoh 2.7 salah suhu mol',20/(.08206*25),9.75,.005); cek('Contoh 2.7 L untuk 10 mol',10*.08206*298.15/2,122.3,.1)
    # Otak-atik 2.7: udara jenuh uap air pada 25 C, 1 atm
    xw=3.17/101.325; Ml=(1-xw)*28.97+xw*18.02
    cek('2.7 x air',xw,.0313,5e-5); cek('2.7 M lembap',Ml,28.63,.005)
    cek('2.7 rho lembap',Ml/(.08206*298.15),1.170,5e-4); cek('2.7 rho kering',28.97/(.08206*298.15),1.184,5e-4)
    cek('2.7 selisih %',100*(1-Ml/28.97),1.2,.05)
    cek('perbandingan bacaan',5/2,2.5)
    cek('batas bawah uji',4.20-u,4.17)
    cek('taksiran awal balon %',100*(.8/(1.2*(T0-78)/T)-1),1.9,.05)
    cek('volume tambahan L',2.4*.2/.1,4.8)
    cek('volume gabungan L',2.4*2,4.8)
    cek('kuis 2.4 rasio p',2/2,1)
    cek('He galat %',100*abs(22.414/22.427-1),.058,.0005)
    cek('Ar galat %',100*abs(22.414/22.369-1),.20,.005)
    cek('sisa g',1-.01,.99)
    cek('sisa galat %',100*(1-.99),1)
    cek('fraksi sisa',1-sum(xs[:3]),.0004)
    cek('parsial kuis atm',3*(2/2)/(2/2+32/32),1.5)
    cek('total kuis mmHg',755-20,735)
    # Penambahan dan uji silang untuk Astra 09
    cek('dua dugaan di 1,50 L', (6+3)/2,4.50)
    cek('selisih terdekat',4.2-.03-3.03*2/1.5,.13)
    v=(3*2-5*1)/(5-3)
    cek('Contoh 2.2 ruang',v,.5)
    cek('Contoh 2.2 uji',3*(2+v)/(1.5+v),3.75)
    cek('Contoh 2.4 suhu',300*4.2/4,315)
    cek('Contoh 2.6 volume',6-2*2+2*2,6)
    cek('2.4 tiga perubahan',10/2*1.5*.8,6)
    cek('Contoh 2.9 bacaan kPa',p2-101.3,247,.5)
    for obs,temp,target in zip([4.2,4.13,4.06,4.02,4.0],[315,309,305,301,300],[4,4.01,3.99,4.01,4]):
        cek('Contoh 2.10 setara',obs*300/temp,target,.005)
        assert abs(obs*300/temp-4)<=.03*300/temp
    cek('Contoh 2.12 gram',.2*1.5*28/(Rb*300),.34,.005)
    cek('Contoh 2.13 M',(125.561-125.112)/.8*Rb*300/.5,28,.05)
    cek('Contoh 2.13 tengah',(125.561+125.112)/2,125.337,.0005)
    cek('Contoh 2.14 oksigen kPa',.2095*101.325,21.2,.05)
    cek('Contoh 2.15 tekanan',.2095*P/101325,.83,.005)
    cek('Contoh 2.15 kedalaman',(q-101325)/(rho*g),57,.5)
    cek('Contoh 2.16 A',.2/2*2,.2)
    cek('Contoh 2.16 B',.2/2,.1)
    cek('Contoh 2.17 oksigen',N*32,.315,.0005)
    head=997*9.81*.3/1000
    for sign,ref,err,tol in [(1,99.76,.24,.005),(-1,93.9,6.5,.05)]:
        dry=100+sign*head-3.17
        cek('Contoh 2.18 gas kering',dry,ref,.005)
        cek('Contoh 2.18 galat',100*(100/dry-1),err,tol)
    dry1=98*.05/(Rs*293.15);dry2=97*.25/(Rs*298.15)
    cek('Contoh 2.19 mmol',(dry2-dry1)*1000,7.77,.005)
    cek('Contoh 2.19 galat relatif %',100*(dry2*.8/(dry2-dry1)-1),.69,.005)
    cek('Contoh 2.19 mL awal setara',50*98/97*298.15/293.15,51.4,.05)
    for temp,kpa in [(293.15,2.34),(298.15,3.17)]:
        cek('Antoine NIST kPa',100*10**(5.40221-1838.675/(temp-31.737)),kpa,.005)
