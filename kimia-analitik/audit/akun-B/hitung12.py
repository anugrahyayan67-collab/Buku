"""Uji mandiri Bab 12. Python 3 tanpa dependensi tambahan. Tidak membaca kunci.
Titik desimal pada keluaran. Satuan mengikuti keterangan tiap baris."""
from math import log10 as lg, log, exp,sqrt
F=96485
s=.05916
ag=.7996
cu=.3419
fe=.771
zn=-.762
def out(i,*x):
 print(i,*(f'{v:.9g}' if isinstance(v,float) else v for v in x))
def slope(t):return s*1000*(273.15+t)/298.15
def cell(i,e,n):out(i,'V, kJ/mol',e,-n*F*e/1000)
def thermo(i,n,e,b):
 g=-n*F*e;ds=n*F*b
 out(i,'kJ/mol, J/(mol K), kJ/mol',g/1000,ds,(g+298.15*ds)/1000)
def cal(i,x,y,z):
 m=(y-x)/(6.865-4.005)
 out(i,'mV/pH, %, pH',m,-100*m/59.16,4.005+(z-x)/m)
def decay(i,t,u,x,y,n,m,r):
 k=log(x/y)/(u-t);i0=x*exp(k*t)
 q=i0/k/1000
 out(i,'k, I0 mA, C, mg, s, delta um (Cu)',k,i0,q,q*m*1000/F/n,-log(r)/k,7e-6*150/200/k*1e4 if n==2 else '-')
def add(i,v,d,c,e,m,mass):
 ratio=10**(e/m)
 u=d*c/((v+d)*ratio-v)
 assert abs(m*lg(((v*u+c*d)/(v+d))/u)-e)<1e-10
 out(i,'rasio, M, mg/L',ratio,u,u*mass*1000)
def fit(i,x,y,samples):
 a=sum(x)/len(x);b=sum(y)/len(y)
 m=sum((t-a)*(v-b) for t,v in zip(x,y))/sum((t-a)**2 for t in x)
 h=b-a*m
 out(i,'m,b',m,h)
 for z,c in samples:
  w=(z-h)/m;u=10**w
  out(i,'log, M, mg/L F, galat %',w,u,18998*u,100*(u/c-1) if c else '-')
def junction(x):return 25.69*log(426.1/(x+76.3))
def gas(p):return 1/(1+10**(9.25-p))
def err(e,z):return 100*(10**(z*e/59.16)-1)
water=2*F/18015
out(6,(6*25*.02-27.5*.1)/4*46.069/10)
out(7,5/3)
cell(8,ag-zn,2);cell(9,1.72-fe,1);cell(10,cu+.126,2)
thermo(12,1,.2223,(.216-.2223)/10)
out(14,(fe-2*.447)/3);out(15,fe-.536)
out(16,.521-.153,.368/s,10**(.368/s))
out(18,fe+s*lg(4))
out(19,cu+s/2*lg(.2)-(zn+s/2*lg(.01)),2*(cu-zn)/s,10**(-2*(cu-zn)/s))
out(20,s*lg(100));out(21,-4*s,-10*s)
out(22,1.33-s/6*lg(.005**2/(.01*1e-28)))
out(23,1.229-4*s,1.229-10*s,4*(1.358-1.229)/s,4*(1.358-1.229)/s+28)
out(24,1.524/s,1.524/s-14)
out(25,.70-s*lg(9),fe-s*lg(9),10**(.071/s))
out(26,ag+s*lg(1.1e-12));out(27,ag-s*7.23)
out(29,.47/s,10**(.47/s))
out(30,10**((-.152-ag)/s));out(31,(ag-.373)/s)
K=10**(2*(ag-cu)/s)
x=.02/(1+sqrt(1+.08*K))
out(32,lg(K),(.01-x)/2,x)
out(33,fe+s,fe+s-.241,fe+s-.197)
out(34,10**((.405+.241-ag)/s));out(35,10**((.2223-.087-.241)/s))
out(37,junction(38.7),junction(73.5),junction(38.7)-junction(73.5),(junction(38.7)-junction(73.5))/59.16)
cal(39,172.8,4.6,-40.2)
out(40,-slope(15),-slope(50));out(41,-lg(1e-12+.5e-11))
out(43,-slope(10),7+4*283.15/298.15,7-5*283.15/298.15)
out(45,1e-3*10**(-16.3/28.6),40.078*10**(-16.3/28.6))
add(46,25,1,.05,15.4,59.16,22.990)
out(47,.01*.0005*1e5,.14**2*.001*1e5,(.01*.0005+.14**2*.001)*1e5)
out(48,*[err(.3,z) for z in (-1,1,-2,2)])
w=(18.5-200)/29.1
out(50,w,10**w,40078*10**w)
out(51,*[9.25+lg(.002*gas(p)) for p in (9.25,12)],100*(.5/gas(12)-1))
out(53,ag-6*s,cu+s/2*lg(.05))
out(54,.1254/.002)
out(55,cu+s/2*lg(.05)-1.229-1.5*.5-.85)
out(57,.5*600/F*107.87)
out(58,4.825*352.4*82.14/(2*F))
out(59,3.482/water,3.482/water/2.135)
out(60,.02*425/F/.01)
out(61,water/.05)
decay(62,120,600,85,21.3,1,107.87,.0001)
q=(6*25*.01667-16.85*.1)/4
out('C2',q,q*46.069,q*46.069*50/789/5*100)
cell('C3',cu-zn,2);thermo('C4',2,1.1,-.0022/20)
out('C5',2*cu-.153)
out('C6',*[1.507+s/5*(1-8*p) for p in [0,1,2,3,5]])
out('C7',cu-zn-s)
out('Otak',*[fe+s*z for z in [2,1,0,-1,-2]])
out('C8',*[4*(e-1.229)/s for e in [1.44,1.7,1.507,1.92]],20*(1.507-1.229)/s)
out('C9',fe+s*lg(.18/.4),10**((.44-fe)/s))
out('C10',ag+s*lg(1.8e-10))
out('C11',.76/s,1/(1+10**(.38/s)))
out('C12',(.2223-ag)/s,10**((.2223-ag)/s))
out('C13',junction(73.5),junction(50.1),3.1/59.16,err(3.1,1))
out('C14',.70-.241,.70-.197,-.367+.241)
out('C15',*[ag-.241-s*p for p in (8.31,5.87,4.87,3.87,2.20)])
cal('C16',176.4,9.4,-112.3)
out('C17',-lg(10**-12.5+1e-12))
out('C18',-slope(37),7-3*310.15/298.15,7+2.5*310.15/298.15)
fit('C19',[-5,-4,-3,-2],[239.1,180.6,121.5,62.6],[(195,0)])
for e in [11.8,12.8,13.8]:add('C20',50,.5,.1,e,29.58,40.078)
out('C21',100*2e-4*.14/.004)
fit('C22',[-4,-3,-2],[155.5,96.9,38],[(255,0),(232.8,3e-6),(210.3,1e-5)])
out('C23',*[6.10+lg(10/(.0307*p)) for p in (20,40,80)],slope(37)*lg(2))
out('C24',cu-s/2,cu-3*s,-.126-s)
out('C25',.3214*200,.0142*207.2/239.2*200)
decay('C26',60,300,120,48,2,63.546,.001)
out('C27',2.456*197.84*1000/(4*F))
out('C28',water,12.43/water*1000/.5012)
out('K2,4,5,6,7,8,9,11',ag-cu,ag+s*lg(.005),14*s/6,10**(2*(.2681-.7973)/s),1.24/s,.2223+3*s-.241,1.5/59.16,err(.5,2),err(.5,-1),3600*107.87/F)
out('P20',s*lg(999**2))
