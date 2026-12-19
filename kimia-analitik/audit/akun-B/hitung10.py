"""Pembanding Bab 10. Volume mL, jumlah mmol, konsentrasi mol/L.
Nomor polos untuk soal, C contoh, K kuis, T tabel dan pemeriksaan tambahan.
Hanya pustaka standar. Persamaan diuji melalui neraca jumlah zat.
"""
from math import log10 as lg, sqrt, hypot
cl,br,ii,sc,cr=1.8e-10,5e-13,8.3e-17,1.1e-12,1.2e-12
b1,b2,b3=10**3.31,10**5.31,10**5.35
def root(f,a,b):
    fa=f(a)
    assert fa*f(b)<=0,(a,b,fa,f(b))
    for _ in range(95):
        m=(a+b)/2
        if fa*f(m)>0:a=m
        else:b=m
    return (a+b)/2
def o(n,*xs):print(n,*(f'{x:.9g}' for x in xs))
def pag(v,k=cl,c=.1,u=50,x=.05,mix=False):
    # min unsur bebas setara dengan max jumlah padat 0 atau n awal - n terlarut jenuh
    salts=[(ii,2.5),(cl,4)] if mix else [(k,x*u)]
    def residual(p):
        a=10**-p
        return a*(v+u)+sum(max(0,n-ks*(v+u)/a) for ks,n in salts)-c*v
    p=root(residual,-1,30)
    assert abs(residual(p))<1e-10
    return p
def vol(p,k=cl,c=.1,u=50,x=.05):
    return root(lambda v:pag(v,k,c,u,x)-p,.0001,100)
def jump(k,c):
    a,b=[pag(v,k,c,50,c/2) for v in [24.95,25.05]]
    return a,b,a-b
def limits(k,c):
    return [pag(v,k,c,50,c/2) for v in (25.025,24.975)]
def err(p,k=cl,c=.1):
    return (vol(p,k,c,50,c/2)-25)*4
def gran(u,start,data):
    x=list(range(start,start+len(data)))
    y=[(u+v)*10**((e-400)/59.16) for v,e in zip(x,data)]
    xm,ym=sum(x)/len(x),sum(y)/len(y)
    m=sum((a-xm)*(b-ym) for a,b in zip(x,y))/sum((a-xm)**2 for a in x)
    b=ym-m*xm
    return (*y,m,b,-b/m,-b/m*(.05 if u==40 else .1)/u)
def dav(mu):return 10**(-.51*(sqrt(mu)/(1+sqrt(mu))-.3*mu))
def sol(x):return cl*(1/x+b1+b2*x+b3*x*x)
def alpha(p,pk):return 1/(1+10**(pk-p))
def mohr(p,n=0):
    r=alpha(p,6.51)
    a=sqrt(cr/(.0025*r))
    d=10**7.22
    l=root(lambda t:t/alpha(p,9.25)+a*(b1*t+2*d*t*t)-n,0,n) if n else 0
    total=a*(1+b1*l+d*l*l)
    assert abs(l/alpha(p,9.25)+a*(b1*l+2*d*l*l)-n)<1e-12
    return r,a,l,a/total,total,4000*(total-cl/a)
def back(ag,h,t=.1,p=.03):
    s=ag-h
    u=hypot(.1*p,.001*ag,.02*t,.001*s)
    return s/t,u,100*u/h
def vh(f):
    s=6.4e-6/(10**3.03*f)
    a=sc/s
    return s,a,cl/a,-10000*cl/a/3.832,-1e4*(cl/a+s+6.4e-6-a)/3.832
def sea(v,c,m):return v*c*35.45/m,1.80655*v*c*35.45/m
def main():
    xmin=root(lambda x:b2*x*x+2*b3*x**3-1,1e-6,.1)
    o(1,4246.8/169.87/250)
    o(2,210.4/58.44/35.62)
    o(3,*(1e4*sqrt(k) for k in (cl,br,ii)))
    o(5,1/35.45,.5*169.87/35.45)
    o(6,.028/.001,28*.1*58.44,35*.1*58.44/.98)
    o(7,sqrt(br),dav(.1),sqrt(br)/dav(.1),100*(1/dav(.1)-1))
    o(8,sol(.05),sol(.5),xmin,sol(xmin),sol(.5)/sol(xmin))
    o(10,*(w for v in (10,20,24.5,25,25.5,30,40) for p in [pag(v,br,.1,25,.1)] for w in (p,-lg(br)-p)))
    o(11,*(vol(p,br,.1,25,.1) for p in (9,7,5)))
    o(12,*(pag(v,sc,.08,40,.05) for v in (10,24.9,25,25.1)))
    o(13,*(pag(v,cl,.02,50,.02) for v in (49.5,49.9,50,50.1,50.5)),-lg(cl*99.9/.002))
    o(16,*gran(40,33,[382.9,395,403,409]))
    o(17,*(558-59.16*p for p in (4.87,8.04)))
    o(18,*(jump(cl,c)[2] for c in (.2,.1,.05)))
    o(19,-lg(cl/10)/2,jump(cl,.1)[2],jump(cl/10,.1)[2])
    o(21,*(w for k in [cl,br,ii] for w in jump(k,.005)))
    o(22,*(err(p,br) for p in (7,6,5,4)),*limits(br,.1))
    o(23,*(err(-lg(cl)/2+i) for i in (1,-1)))
    o(24,cl/.1,ii*.1/cl,1000*ii/cl)
    o(25,100*br/cl,1.5,-1.5)
    o(26,1.83/25,1.83/25*166,2.435/25,2.435/25*74.55)
    x=(5.84*119-500)/(119-58.44);o(27,x,x*58.44/5,100-x*58.44/5)
    f,g=143.318/74.548,187.772/119.002
    a=(520-300*g)/(f-g);o(29,f,g,a/3,100-a/3,1/(f-g))
    a=sqrt(cr/.001);o(31,a,cl/a,(a-cl/a)*4000)
    o(32,(32.15-.1)*.1012*35.45/2.5)
    o(33,*mohr(5.5))
    o(37,*(w for p in (7,7.5,8) for w in mohr(p,.05)),root(lambda p:mohr(p,.05)[-1]-.5,7,7.5))
    a=sqrt(cr/.005);o(38,a,14+lg(2e-8/a))
    o(39,26.3*.095/25)
    o(40,(4-1.125)*79.904/3.5,br/sc)
    o(41,*vh(.1))
    o(42,(1.25-8.6*.04)/10)
    o(45,*back(2.5,2),*back(5,2))
    o(47,18.75*.05*74.55/20)
    o(50,*(alpha(p,k) for p in (5,8) for k in (6.4,4)))
    o(51,153.2/119,153.2/119/25.94)
    o(53,alpha(6.5,6.4),alpha(6.5,4))
    o(54,6/(6.47*.1),5/.1)
    o(56,(21.45-.15)*.0282*35.45/.05)
    o(57,(2.5-1.33)*58.44/20)
    o(58,20.1*.1*74.55*4/100)
    o(59,19.35*1.80655)
    iod=.05/214
    o(60,iod,iod/(999.95/58.44)*100,iod*.001/.1,iod*.001/.1*sqrt(cr/.0025))
    y=sea(18.1,.15,5*1.024); z=y[0]*107.868*.3285234/35.45; o(62,*y,z,z*1.80655,z*1.80655*.02/18.1)
    for k in (cl,sc,br,ii):o('C1',1/k,sqrt(k),-lg(k)/2,2000*sqrt(k))
    for j in (.01,.1,.5):o('C2',dav(j),sqrt(cl)/dav(j),100/dav(j)-100)
    o('C3',*(sol(x) for x in (1e-4,.001,.01,.1,1)),xmin,sol(xmin))
    o('C4',146.2/58.44,146.2/58.44/24.85,1000/107.868,584.4/107.868)
    for v in (5,10,20,24,24.9,25,25.1,26,30):o('C5',v,pag(v),-lg(cl)-pag(v))
    o('C6',*(vol(p) for p in (6,5,4.87,4.5,3)))
    e=[190.2,205.7,247.1,323.5,344]
    z=[(j-i)*10 for i,j in zip(e,e[1:])]
    w=[(j-i)*10 for i,j in zip(z,z[1:])]
    o('C7',*z,*w,24.6+.1*w[1]/(w[1]-w[2]),*gran(50,26,[395.8,409.5,418.2,424.5]))
    for c in [.1,.01,.001]:o('T',c,*(w for k in (cl,br,ii) for w in jump(k,c)))
    o('C8',*(root(lambda c:jump(k,c)[2]-1,1e-6,1) for k in (cl,ii)))
    for c in (.1,.01):o('C9',*(err(p,cl,c) for p in (3.5,4,4.5,5,5.5,6)),*limits(cl,c))
    v=root(lambda x:10**-pag(x,ii)*(x+50)-cl*4**-1*(x+50)**2,24,25)
    o('C10',v,ii/cl*4/2.5,*(pag(w,mix=True) for w in [15,24.9,25,40,64.9,65,65.1]))
    y=(626.6-4*143.318)/44.454;o('C11',y,(4-y)*58.44/4,y*102.89/4,10/(44.454*y),.2*143.318/(44.454*y))
    a=sqrt(cr/.0025);o('C12',cr/cl,a,cl/a,4000*(a-cl/a))
    for p in (5,6,6.5,7,8):o('TMohr',p,*mohr(p))
    o('C13',14+lg(2e-8/a),14+lg(2e-8/.001))
    for p in (7,8,9):o('C13',p,*mohr(p,.01))
    o('C14',4.17*107.868*2)
    o('C15',3.832*35.45/2.5)
    o('C16',cl/sc,*vh(.01))
    o('C17',2.5/31.28,*(v for h in (4.6,3.83,2.5,1) for v in back(5,h,.08,.05)),*(100*hypot(.001,.002/h) for h in (3.83,1)))
    o('C18',15.38*.05*58.44/50)
    for pk in (6.4,4):o('C19',*(alpha(p,pk) for p in range(4,9)))
    o('C20',6.65*.0141*35.45/.1)
    o('C21',16.84*58.44/10)
    o('C22',17.6*58.44/50)
    o('C23',*sea(19.7,.28,10.25),5.516*107.868*.3285234/10.25)
    o('K1',sqrt(cl)/.001);o('K2',pag(12.5));o('K3',*jump(cl,.1))
    o('K4',cl/.05,br/cl);o('K5',sqrt(cr/.005));o('K6',18.4*.05/25)
    o('K8',9.2*.0141*35.45/.05)
if __name__=='__main__':main()
