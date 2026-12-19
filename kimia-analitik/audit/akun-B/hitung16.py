"""Audit Bab 16. Satuan volume mL kecuali dinyatakan lain. C contoh, K kuis, P pertanyaan."""
from math import log,log10,sqrt,exp,ceil,comb
def out(k,*v):print(k,*[f'{x:.10g}' for x in v])
def org(d,w=1,o=1):
 c=1/(w+o*d)
 assert abs(w*c+o*d*c-1)<1e-10
 return o*d*c
def rec(d,w,o,n):
 s=1
 for i in range(n):s-=s*org(d,w,o)
 return 100*(1-s)
def ha(k,p,t):return k/(1+10**(t-p))
def base(k,p,t):return ha(k,t,p)
def fit(p,d,h,e):
 slope=(1/e-1/d)/(10**h-10**p)
 a=1/d-slope*10**p
 return 1/a,slope/a,-log10(slope/a)
def back(k,p,t,w,d):
 a=ha(k,p,t);b=ha(k,p,2)
 return 100*(1-org(d)**2),a,1-org(a)**2,b,100*org(b,2*w,w)*(1-org(a)**2)
def dist(n,p):
 # Bangun baris berikut tanpa faktorial. Cek silang dengan binomial.
 a=[1.]
 for i in range(n):a=[x*(1-p)+y*p for x,y in zip(a+[0],[0]+a)]
 assert abs(sum(a)-1)<1e-12
 assert all(abs(x-comb(n,r)*p**r*(1-p)**(n-r))<1e-12 for r,x in enumerate(a))
 return a
def cut(n,r,p):
 a,b=[sum(dist(n,x)[:r+1]) for x in (.5,p)]
 return a,b,100*a/(a+b),100*(1-b)/(2-a-b),100*(1-b)
def res(p):
 m=2*(.5+sqrt(p*(1-p)))/(p-.5)
 return 10/m,(1.5*m)**2,ceil((1.5*m)**2)
def pair(d):return d,100*org(d)
if __name__=='__main__':
 g=-8.314*298.15/1000
 k=(.05/.0032-1)*2.5
 out(1,k*.0032,k,log10(k));out(2,rec(85,100,5,1),20*org(85,100,5));out(3,g*log(85));out(5,g*2.4*log(10),3.4)
 out(7,*[ha(.4,4.76,t) for t in (3,4.76,6)]);out(8,85/(1+710*.5));out(11,*fit(1.5,85,5,9))
 out(12,*[(20*c+2*500*(20*c)**2)/c for c in (.0001,.001)])
 out(13,*[rec(5,100,60/n,n) for n in (1,2,3,6)],100*(1-exp(-3)))
 out(14,1-org(2,50,20),*[100-rec(2,50,20,n) for n in (11,12)])
 out(15,99*100/50);out(17,*back(60,4.5,11,40,500))
 out(18,*[z for t in (7,10,12) for z in pair(ha(30,9.99,t))]);out(19,*[base(20,10.64,t) for t in (9,12.64)])
 out(20,9.99+log10(29));out(23,*[100*org(ha(k,p,t)) for t in (7,8,9) for k,p in ((80,4.9),(40,10))])
 r=log10(99);h=1/3-log10(.05)
 out(24,h,h-r/3,h+r/3);out(25,*pair(10**1.8*(.1/.01)**2));out(29,6,3+r/2,6-r/2)
 out(32,*pair(2000*.001),*pair(2000*.005));out(35,99/5000,*pair(.5*99/5000))
 a=dist(30,.75);out(37,.75,30*.75,a.index(max(a)),sqrt(30*.75*.25),a[22],a[23]);out(38,*res(.6));out(40,*cut(60,32,.6))
 out(41,48.62,48.62/.938);out(44,480*5/120,.7**20)
 out(45,250/.5*.92,2000/460);out(48,801*.3,801*.3*.6);out(51,100*org(500,20,.000612),1000*org(500,20,.000612))
 out(54,(.84/.63)**6);out(56,rec(4,80,20,3),rec(4,80,15,4));out(59,100*19.8/25,8.6*25/19.8)
 out('P2',g*log(1000))
 out('C1',rec(85,50,10,1),.05/900,.05/900*85);out('C2',25*(.02-.0035)/10/.0035,g*log(85),.88+.5)
 out('C3',85/72,rec(85/72,50,10,1));out('C4',*fit(1,120,6,7.12))
 out('C5',*[rec(3,50,50/n,n) for n in (1,2,5,10)],100*(1-exp(-3)));out('C6',*back(100,4.2,12,50,2000))
 for t in (2,7,12):out('C7',t,*pair(ha(100,4.2,t)),*pair(base(50,9.5,t)))
 out('asp',ha(1,3.5,1.5),ha(1,3.5,7.4),ha(1,3.5,1.5)/ha(1,3.5,7.4))
 for t in (6,7,8,8.3,9,9.5):out('C8',t,*pair(ha(100,4.2,t)),*pair(ha(30,9.99,t)))
 out('C9',.1+r/2,2.1-r/2,*pair(10**2.8),*pair(10**-1.2))
 h=.1-log10(.5)/2;out('C10',h,3.6,h+r/2,3.6-r/2,3.6-h-r)
 out('C11',100/51,100/51**2,rec(.001,1,1,2),199*(1.001/51)**2)
 for q in (.001,.01):out('C12',*pair(10000*q),*pair(q))
 out('C13',*res(2/3))
 for n in (20,100,300):
  out('C13',n,*[x for p in (.5,2/3) for x in (n*p,sqrt(n*p*(1-p)))],res(2/3)[0]*sqrt(n/100))
 for n,r in [(100,58),(300,174)]:out('C14',*cut(n,r,2/3))
 out('C15',(102.8123-102.3456)*20)
 out('C16',360*4/60,.8**24,*[ceil(log(.001)/log(q)) for q in (.8,.9)])
 out('C17',500*.95,500/475);out('C18',*[.3*(1+k) for k in (2000,200,50)])
 out('C19',*[100*org(k,10,.000612) for k in (1000,100000)])
 out('C20',*[rec(8,100,20,n) for n in (4,5)]);out('C21',41.5*2,12.3/.83);out('C22',800/1000,640/800,640/1000)
 out('K1-4',50*99/85,ha(100,4.2,4.2),rec(3,50,25,5),rec(3,50,25,6),4.2+log10(99))
 out('K5-10',-log10(1/.1),2*log10(99)/3,dist(20,.5)[10],org(5000,10,.000612))
