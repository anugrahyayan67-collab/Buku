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
    cek('2.1 atm',2.50/.80,3.1,.05)
    cek('kuis danau',1+20/10.3,2.9,.05)
    cek('2.2 L',1.2*(T0-78)/T,.785,.0005)
    print('penyusutan %',100*(1-(T0-78)/T),'10 ke 20 %',100*10/(T0+10))
    print('Charles L',[(n,n*Rb*T) for n in (.04,.08,.12)])
    print('isoterm L bar',[Rb*t for t in (273,373,473)])
    cek('2.3 L',2.4*.3/.1,7.2)
    print('R',R,R/100,R/101.325)
    for temp,pressure in [(T0,101.325),(T0,100),(T,100)]:
        print('Vm L/mol',R*temp/pressure)
    n=2*10/(Ra*T)
    cek('2.4 mol',n,.817,.0005)
    cek('massa g',n*32,26.2,.05)
    print('SI mol',202650*.0100/(Rs*T),'beda %',100*abs(202650*.0100/(Rs*T)/n-1))
    ns=65/65.01
    print('azida mol, nitrogen mol',ns,1.5*ns)
    cek('2.5 L',ns*1.5*Ra*T,36.7,.05)
    p2=321.3*323.15/T
    print('2.6 kPa',p2,p2-101.3,'kenaikan %',100*(p2/321.3-1),100*(p2-321.3)/220)
    print('volume naik 2%',p2/1.02-101.3,100*(p2-p2/1.02)/(p2/1.02-101.3))
    cek('2.7 g/mol',1.25*Ra*T0,28,.05)
    print('rho g/L',[m/(Ra*T) for m in (4,28.97,44)])
    xs=[.7808,.2095,.0093,.0004]
    cek('jumlah fraksi',sum(xs),1)
    for x in xs:print('2.8 atm, mmHg, kPa',x,x*760,x*101.325)
    print('0.50 atm',.2095*.5,.2095*.5*101.325)
    rho,g=1025,9.807
    P=101325+rho*g*30
    print('2.9 Pa, atm, O2 atm',P,P/101325,.2095*P/101325)
    q=1.4/.2095*101325
    print('tekanan target atm, Pa, selisih Pa, h m',q/101325,q,q-101325,(q-101325)/(rho*g))
    d=755-23.76
    N=d*133.3224*2.5e-4/(Rs*T)
    print('2.10 mmHg, Pa, mol, g, galat %',d,d*133.3224,N,N*32,100*23.76/d,N*32*755/d)
    print('kontrol',100*(4.2/4-1),100*(3.77/3.75-1))
    print('kuis',1.2*2,44/2,2/2,1.25*2,3/2,755-20-23.76)
    # Contoh 2.4: suhu Celsius dimasukkan tanpa konversi; ruang sepuluh mol pada 2 atm
    cek('2.4 salah suhu mol',20/(.08206*25),9.75,.005); cek('2.4 L untuk 10 mol',10*.08206*298.15/2,122.3,.1)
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
