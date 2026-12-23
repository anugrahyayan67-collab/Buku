# Label contoh mengikuti Astra 07. Lihat peta nomor di sumber/bab04.md. B telah diperbarui untuk Astra 11.
"""Hitungan Bab 4. Python 3 + numpy. Opsi --acuan memakai CoolProp 8.1.0.
Tekanan bar absolut, volume molar L/mol, massa molar g/mol, suhu K.
Untuk reproduksi tanpa CoolProp, tabel acuan dicatat di bawah.
"""
import numpy as np
from math import log,sqrt
import sys
R=.08314
gas={'He':(.0346,.0238),'H2':(.2476,.02661),'N2':(1.37,.0387),
'O2':(1.382,.03186),'Ar':(1.355,.03201),'CH4':(2.283,.04278),
'CO2':(3.64,.04267),'NH3':(4.225,.0371),'H2O':(5.536,.03049)}
def roots(t,p,g='CO2'):
 a,b=gas[g]
 v=np.roots([p,-(p*b+R*t),a,-a*b])
 return np.sort(v.real[(abs(v.imag)<1e-8)&(v.real>b)])
def press(t,v,g='CO2'):
 a,b=gas[g]
 return R*t/(v-b)-a/v**2
def z(t,p,g='CO2'):
 if p==0:return 1.
 return p*roots(t,p,g)[-1]/R/t
def area(t,p):
 a,b=gas['CO2']
 l,_,h=roots(t,p)
 # integral selisih tekanan, argumen logaritma tanpa dimensi
 return R*t*log((h-b)/(l-b))+a*(1/h-1/l)-p*(h-l)
def zero(fun,l,h):
 assert fun(l)*fun(h)<0
 for _ in range(55):
  m=(l+h)/2
  if fun(m)*fun(l)>0:l=m
  else:h=m
 return (l+h)/2
def red(t,p):
 if p==0:return 1.
 v=np.roots([3*p,-p-8*t,9,-3])
 return 3*p*max(v.real[abs(v.imag)<1e-7])/(8*t)
def err(x,y):return 100*(x/y-1)
def acuan():
 from CoolProp.CoolProp import PropsSI as P
 for f in ['CO2','N2','O2','Ar','Helium','Water','Methane','Ammonia','Propane','n-Butane']:
  print(f,'Tc,pc,Vc,M',P('Tcrit',f),P('Pcrit',f)/1e5,1e6/P('rhomolar_critical',f),P('M',f)*1000)
  if f in ['CO2','N2','O2','Ar','Helium']:
   print('B273, B298.15',*[P('Bvirial','T',t,'P',1e4,f)*1e6 for t in [273,298.15]])
  if f in ['Propane','n-Butane']:print('psat 303.15',P('P','T',303.15,'Q',1,f)/1e5)
 for f,t,p in [('N2',350,100),('CO2',350,100),('CO2',350,450),('Methane',298.15,200),('Methane',250,92),('N2',298.15,20),('CO2',273.15,1),('CO2',273.15,10),('CO2',313.15,100),('CO2',313.15,90)]:
  v=1000/P('Dmolar','T',t,'P',p*1e5,f)
  print(f,t,p,'Vm,Z,rho',v,p*v/R/t,P('D','T',t,'P',p*1e5,f))
 print('p at 300 K 0.5',P('P','T',300,'Dmolar',2000,'CO2')/1e5)
 print('N2 valve',P('T','P',1e5,'H',P('H','P',10e5,'T',298.15,'N2'),'N2'))
if __name__=='__main__' and '--acuan' in sys.argv:acuan()
def main():
 a,b=gas['CO2']
 for g,v in [('N2',.29883927763558),('CO2',.19234686694218)]:
  vi=R*350/100
  print('pembuka',g,vi,v,v/vi,err(vi,v),z(350,100,g),err(vi*z(350,100,g),v))
 for p in [400,440,445,450,455,460,500]:
  print('kurva',p,z(350,p),err(z(350,p),1))
 print('4.1',20/R/300,R*300/.5,err(R*300/.5,40),err(40,R*300/.5),1.10-1)
 print('4.2',err(z(350,450),.79028871753),err(1,.79028871753))
 print('4.3',2**(1/6)*.3405,119.8*8.314,298*8.314,87.3*8.314,298/119.8,87.3/119.8)
 for g in ['He','N2','CH4','CO2']:
  x,y=gas[g]
  print('4.4',g,R*300/(.5-y),x/.25,press(300,.5,g))
 v=a*b/(a-R*350*b)
 print('titik potong',v,a/v**2,R*350/v)
 for t,p,vr in [(298.15,200,.10212205421519),(250,92,.15946415260164)]:
  vi=R*t/p
  vm=roots(t,p,'CH4')[0] if p==200 else vi*red(t/190.6,p/46)
  print('4.5/8',p,vm,50/vm,50/vi,vi/vm,err(vi,vm),err(vr,vi),err(vr,vm),.802/vi,.802/vm,.802/vr)
 for v in [.1,.105,.10169]:print('balik',v,press(298.15,v,'CH4'))
 print('luas pada 52 dan 53 bar',area(280,52),area(280,53))
 print('toleransi 5%',38.73837684*np.array([.05,.95,1.05]),'galat B',err(-5.06961530,-4.910245))
 sat=zero(lambda p:area(280,p),52,53)
 v=roots(280,50)
 print('4.6',v,44.01/v,sat,err(sat,41.607),area(280,sat),roots(280,sat))
 assert np.allclose(press(280,v),50)
 tc=8*a/(27*R*b);pc=a/(27*b*b)
 print('Maxwell',zero(lambda p:area(.85*tc,p),.49*pc,.52*pc)/pc)
 print('4.7',tc,pc,3000*b,err(tc,304.1),err(pc,73.8),err(3000*b,94),73.8*.094/(R*304.1))
 print('LPG',3000/50*R*298.15,3000/44.1*R*298.15,3000/58.12*R*298.15)
 for t in [250/190.6,2]:
  print('4.8/9',t,red(t,2),red(t,2)*8*t/6,err(1,red(t,2)))
 print('4.9',2*np.array([126.2,34,304.1,73.8]))
 print('4.10 interpolasi',-10.33*(1-327.2/298.15)/(1-327.2/273))
 for t,p,B,ref in [(298.15,20,-.00507,.9970155727),(273.15,1,-.15030,.9934087719),(273.15,10,-.15030,.9300542343)]:
  u=1+B*p/(R*t)
  print('4.10/11',t,p,R*t,u,err(u,1),err(1,u),err(u,ref),err(1,ref))
 for g,Tb in [('N2',327.2),('He',22.6)]:
  x,y=gas[g];print('4.12',x/R/y,err(x/R/y,Tb))
 x=.42748*R**2*304.1**2.5/73.8;y=.08664*R*304.1/73.8
 rep=R*300/(.5-y);att=x/sqrt(300)/.5/(.5+y)
 print('4.13',R*304.1,x,y,rep,att,rep-att)
 for p in [R*600,press(300,.5),rep-att]:print(err(p,38.73837684))
 v=roots(313.15,100)[0]
 print('4.14',v,R*313.15,4401/R/313.15,44.01/v,err(44.01/v,628.61173),err(4401/R/313.15,628.61173),err(485.50196,628.61173))
 assert abs(z(350,1e-6)-1)<1e-7
# Latihan lanjutan 4.6: Tr = 2, pr = 1 pada persamaan (4.8). Awas 4.1: Z acuan CO2 kembali satu di 350 K.
def tambahan():
 v=[x.real for x in np.roots([3,-17,9,-3]) if abs(x.imag)<1e-9]
 print('4.6 lanjutan',v,.375*v[0]/2); assert len(v)==1 and abs(.375*v[0]/2-.96)<.005
 try:
  import CoolProp.CoolProp as C
  from scipy.optimize import brentq
 except ImportError: print('4.1 potong Z=1: 614 bar (tersimpan)'); return
 q=brentq(lambda p:p*1000/C.PropsSI('Dmolar','T',350,'P',p*1e5,'CO2')/(R*350)-1,450,790);print('4.1 potong Z=1 bar',q);assert abs(q-614)<1
if __name__=='__main__':main();tambahan()
