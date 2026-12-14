"""Hitungan independen Bab 11. Jalankan dengan Python 3, tanpa paket tambahan.
Konsentrasi M, volume mL, jumlah mmol, massa mg. Titik desimal pada keluaran mentah."""
from math import log10 as l,log
D=[0,1.5,2,2.69,6.13,10.37]
E=[2,2.68,8.85,9.46]
def dist(p,d=D):
    w=[1.]
    for a in d[::-1]:w.append(w[-1]*10**(a-p))
    return [x/sum(w) for x in w]
def a(p,d=D):return l(dist(p,d)[0])
def root(f,lo=0,hi=14):
    assert f(lo)<=0<=f(hi)
    for _ in range(120):
        t=(lo+hi)/2
        if f(t)>0:hi=t
        else:lo=t
    return (lo+hi)/2
def ph(k,b=8,d=D):return root(lambda p:k+a(p,d)-b)
def ligand(c,logs):
    w=[1]+[10**b*c**i for i,b in enumerate(logs,1)]
    return [x/sum(w) for x in w]
def zn(c):return l(ligand(c,[2.21,4.50,6.86,8.89])[0])
def cu(c):return ligand(c,[4.04,7.47,10.27,11.75])
def kf(k,p=10):return 10**(k+a(p))
ca,mg=kf(10.65),kf(8.79)
def mix(y,*pairs):
    def B(u):return [c*(k*u/(1+k*u)) for c,k in pairs]
    u=root(lambda u:u+sum(B(u))-y,0,y)
    return [u]+B(u)
def pm(v,k=mg,c=.01,w=50,e=.02):
    u=mix(e*v/(v+w),(c*w/(v+w),k))[0]
    return l((1+k*u)*(v+w)/(c*w))
def vol(p,*args):return root(lambda v:pm(v,*args)-p,0,100)
def ind(p):return 7+a(p,[6.3,11.6])
def salt(k,s):return root(lambda t:t*t-k*s*(.05-t),0,.05)
g=-8.314462618*298.15*log(10)/1000
def out(i,*v):print(i,*(f'{x:.8g}' if type(x)==float else x for x in v))
out(2,g*9.93)
out(3,*[1/(1+10**b*c**n) for b,n,c in [(8.37,6,.2),(18.3,3,.1),(8.37,6,.002),(18.3,3,.001)]])
out(4,*cu(.01))
out(5,28.74*.1*2*65.116/428.5*100)
out(6,25*.08/.05/2,25*.08/.05)
out(9,*dist(8)[:3])
out(11,.5*.02*372.24)
out(12,25.12/100.09/24.35,25.12/24.35)
out(13,16.35/65.38/20.44)
out(15,*[g*k for k in (13.89,14.3,16.45,18.4,18.78,16.5,2.28)])
for v in [2,5,10]:
    p=9.24+l((v-1)/(.175*v+1))
    out('16/bufer',v,p,a(p),10.65+a(p),8.79+a(p))
out(17,dist(4.41)[2])
for p in [1.5,2,3,4,5,5.5,6,7,8,9,10,11,12,13]:out('18/19',p,10**a(p),a(p),18.4+a(p),18+a(p))
for k in [25.1,18.78,18.4,18,16.5,16.4,10.65,8.79,16.45,13.89,14.3,8.72]:out(20,k,ph(k))
u=mix(.005,(.005,kf(8.79,9)))[0]
out(21,u,u*20000)
out(23,6-l(.005),ph(8.79,6-l(.005)),l(mg*.005),l(10**8.79*.0005))
out(25,*[pm(v,mg,.02,25) for v in [5,12.5,24.9,25,25.1,30]])
for p in [5,7]:
    v=vol(p,ca)
    out(26,v,4*(v-25))
out(27,16.5+a(5.5),pm(25,kf(16.5,5.5),.005,50,.01))
out(29,1/cu(.05)[0],cu(.05)[0],18.78+a(10)+l(cu(.05)[0]))
for c in [.2,.1,1,.01]:
    k=kf(16.5)*10**zn(c)
    out(30,c,zn(c),l(k))
    for v in ([20] if c==.2 else [49.9,50,50.1]):
        t=pm(v,k,.002,20,.002) if c==.2 else pm(v,k,.001,50,.001)
        out('Zn',v,t,t-zn(c))
out(33,*[ind(p) for p in (9,9.5,10,10.5,11)])
for c,w,e in [(.01,50,.01),(.001,25,.001),(.01,50,.02)]:
    v=vol(ind(10),mg,c,w,e)
    out('34/38',pm(c*w/e,mg,c,w,e),v,100*(v*e/(c*w)-1))
out(35,ca/mg)
out(40,(50-21.4)*.01/25,.01144*58693)
out(41,(.5-.268)*5*101.96/341.2*100)
out(42,18.22*.02*200.59/125*100)
out(43,24.6*.05/2*141.94/500*100)
out(44,(.3-.1185)*96.06/.1)
for k,s in [(kf(18),1.6e-8),(ca,1.7e-9),(kf(7.88),1.1e-10),(kf(7.88,12),1.1e-10)]:out(45,k*s,salt(k,s),salt(k,s)*233.39)
out(47,27.8+a(1.5),18+a(1.5))
b=15.2*.02*4*208.98/5
t=7.5*.02*4*207.2/5
out(48,b,t,100-b-t)
out(49,12.15*.01/50,(32.4-12.15)*.01/50)
out(52,21.5+a(10)-25.8)
out(54,1.462*100.09,1.462*100.09/17.85,1.005*40.078,.457*24.305)
out(55,18*17.85,18*17.85/100.09)
out(56,.74*100.09,.722*100.09)
out(57,850/100.09)
out(58,15.38*.01*4*40.078*20)
for p in [8,9,10]:out(60,p,10.97+a(p,E),5.21+a(p,E))
out(60,ph(10.97,6-l(.005),E))
for h,z in [(-57.3,6.55),(-56.5,10.62)]:out('C1',g*z,(h-g*z)*1000/298.15)
for c in [1,.1,.01,.001]:
    x=1/(1+10**6.55*(2*c)**4);y=1/(1+10**10.62*c*c)
    out('Cd',x,y,x/y)
for n in [.03,.04,.05]:
    u=root(lambda x:x+.01*sum(i*f for i,f in enumerate(cu(x)))-n,0,n)
    out('C2',u,2-l(cu(u)[0]),*cu(u))
out('C3/K2',18.42*.2*49.008/10,37.85*.2*65.116/5.012)
for p in [3,5,10]:out('C4,8',p,*dist(p),mix(.01,(.01,kf(10.65,p)))[0])
out('C6',100.1/100.09/4/24.85)
out('C9',ph(10.65,6-l(.005)),ph(10.65,10))
for p in [6,8,10,12]:
    k=kf(10.65,p)
    out('C10',p,*[pm(v,k) for v in [20,24.9,25,25.1,26,30]],pm(25.1,k)-pm(24.9,k),100*(10**.5-10**-.5)/(k*.005)**.5)
for p in [7,7.5,8,8.5,9,10,11]:
    u=.2/(1+10**(9.24-p))
    out('NH3',p,u,16.5+a(p)+zn(u))
out('C12',*[pm(v) for v in [24.9,25,25.1]],vol(ind(10)-1.6,ca),pm(24,ca),pm(24.5,ca))
out('C14/15',(.05*25-.02*44.62)*780,(.5-.184)*96.06/.05)
cn=.08/(1+10**(-.79))
z=16.5+a(10)-19.6-4*l(cn)
out('C18',cn,19.6+4*l(cn),z,z-8.7)
for k,j in [(kf(25.1,2),kf(16.5,2)),(mg,10**z)]:
    u,r,s=mix(.005,(.005,k),(.005,j))
    out('C17/18',u,s/.005,j*u)
out('C19',12.4*.01*24.305/.025,8.75*.01*65.38/.025)
out('C20/21',4.276*100.09,2.812*40.078,1.464*24.305,24.92*.02*25*40.078)
for k,j in [(ca,mg),(10**(10.97+a(10,E)),10**(5.21+a(10,E)))]:
    c=.103/20.3
    u,r,s=mix(c,(c,k),(.532/20.3,j))
    out('C22',u,r/c,s/c)
