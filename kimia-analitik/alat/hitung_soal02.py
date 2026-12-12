# Jawaban soal Bab 2
import numpy as np
from scipy import stats
def sd(x): x=np.array(x,float); return x.mean(), x.std(ddof=1)
def tk(nu,cl=0.95): return stats.t.ppf(1-(1-cl)/2,nu)
P=print
P('2.2 indikator', [0.04/v*100 for v in (5,20,40)])
P('2.2 pipet', (24.96/25-1)*100)
P('2.2 AgCl min', 0.30/0.001)
P('2.3 abs rel', 0.1032-0.1025, (0.1032-0.1025)/0.1025*100)
P('2.3 4,52', (4.52-4.60)/4.60*100)
for d in ([10.08,10.11,10.05,10.09],[9.85,10.32,10.01,9.70]): P(sd(d), max(d)-min(d))
P('2.4 tetap')
m=np.array([0.1000,0.2500,0.5000,1.0000]); f=np.array([17.58,45.12,91.13,183.50])
r=stats.linregress(m,f); P(r.slope,r.intercept,r.intercept_stderr, f/(m*1000)*100)
P('2.4 blangko', (23.45-0.15)*0.1000, 23.45*0.1000, 0.15/23.45*100)
P('2.5 op', 4.184*23.7/1.0, 106.1-0.85+2.371, np.log10(6.02e-4), 10**-7.40)
P('2.5 pH9,26', 10**-9.26, 1.00e-14/10**-9.26)
P('2.5 Na2CO3', 2*22.990+12.011+3*15.999)
P('2.5 c', 0.2000/58.44/0.1000)
P('2.6 selisih', 15.2346-14.7241, np.hypot(1e-4,1e-4))
P('2.6 anggaran Fe')
c,uc,V,uV,mm,um=0.02000,0.00004,28.40,0.035,0.4500,0.00014
parts=np.array([uc/c,uV/V,um/mm]); rel=np.sqrt((parts**2).sum()); fe=5*c*V*55.845/(mm*1000)*100
P(fe,parts*100,rel*100,fe*rel,(parts**2)/rel**2*100)
P('2.6 bola', 3*0.02/2.00*100, np.pi/6*2.00**3)
P('2.6 pH7,40', 10**-7.40, 2.303*0.02*100, 10**-7.40*2.303*0.02)
P('   dari H', -np.log10(4.0e-8), 0.434*0.2/4.0)
c1,V1,c2,V2=0.1000,25.00,0.1000,5.20
a=c1*V1;ua=a*np.hypot(0.0002/0.1,0.03/25); b=c2*V2;ub=b*np.hypot(0.0002/0.1,0.03/5.20)
P('2.6 balik',a-b,np.hypot(ua,ub),np.hypot(ua,ub)/(a-b)*100, ua/a*100, ub/b*100)
P('2.6 pengenceran', np.sqrt(3*(0.2**2+0.05**2)), np.sqrt(3*0.2**2+3*0.05**2))
A,B,uA,uB=10.0,5.0,0.2,0.2; x=A/(A+B); dA=B/(A+B)**2; dB=-A/(A+B)**2; P('2.6 umum',x,np.hypot(dA*uA,dB*uB), np.hypot(dA*uA,dB*uB)/x*100)
rho,ur,w,uw=1.19,0.01,0.370,0.005; cc=1000*rho*w/36.46; P('2.6 HCl',cc,cc*np.hypot(ur/rho,uw/w),np.hypot(ur/rho,uw/w)*100)
P('2.7 data'); d=[0.4312,0.4298,0.4325,0.4307,0.4319]; m_,s_=sd(d); P(m_,s_,s_/m_*100, s_/m_*1000, s_/np.sqrt(5))
sets=[[12.1,12.4,12.0],[8.6,8.3,8.5,8.8],[15.2,15.6]]
num=sum(((np.array(g)-np.mean(g))**2).sum() for g in sets);dof=sum(len(g)-1 for g in sets);P('pool',[sd(g) for g in sets],num,dof,np.sqrt(num/dof))
P('2.7 z', (stats.norm.cdf(0.5/0.3)-stats.norm.cdf(-0.5/0.3))*100, stats.norm.sf(2.5)*100)
P('2.7 var', np.hypot(0.8,0.3), np.hypot(0.8,0.1))
P('2.7 mu-s..mu+2s', (stats.norm.cdf(2)-stats.norm.cdf(-1))*100)
d2=[6.42,6.38,6.51,6.45,6.40,6.47,6.36,6.44]; m2,s2=sd(d2); P('range',max(d2)-min(d2),(max(d2)-min(d2))/2.85, s2, m2)
P('2.8 CI'); d=[12.62,12.71,12.58,12.66]; m_,s_=sd(d)
for cl in (0.9,0.95,0.99): P(cl, m_, s_, tk(3,cl)*s_/2)
P('2.8 ci P', 'sigma 0,05 N=4', 1.96*0.05/2, 'N for 0,03', (1.96*0.05/0.03)**2, 'with s:', tk(3)*0.05/2)
P('2.8 N=2', d[:2], sd(d[:2]), tk(1)*sd(d[:2])[1]/np.sqrt(2))
P('2.8 N needed', (1.96*0.8/0.5)**2, (2.576*0.8/0.5)**2)
P('2.9 srm Cu'); d=[2.47,2.53,2.49,2.55]; m_,s_=sd(d); t=abs(m_-2.50)/(s_/2); P(m_,s_,t,tk(3))
P('2.9 Pb satu sisi'); d=[10.6,11.2,10.9,10.4,11.0]; m_,s_=sd(d); t=(m_-10)/(s_/np.sqrt(5)); P(m_,s_,t,stats.t.ppf(0.95,4),tk(4))
P('2.9 tablet'); d=[496,489,502,493,491,498]; m_,s_=sd(d); t=abs(m_-500)/(s_/np.sqrt(6)); P(m_,s_,t,tk(5))
P('2.10 dua rerata'); A=[0.1012,0.1007,0.1015,0.1010]; B=[0.1021,0.1018,0.1024,0.1016,0.1019]
ma,sa=sd(A); mb,sb=sd(B); F=max(sa,sb)**2/min(sa,sb)**2
sp=np.sqrt((3*sa**2+4*sb**2)/7); t=abs(ma-mb)/sp*np.sqrt(20/9); P(ma,sa,mb,sb,F,stats.f.ppf(0.975,3,4),stats.f.ppf(0.975,4,3),sp,t,tk(7))
P('2.10 berpasangan'); a=[2.15,3.42,1.87,4.06,2.93,3.58,2.41]; b=[2.08,3.30,1.85,3.95,2.80,3.52,2.29]
dd=np.array(a)-np.array(b); m_,s_=sd(dd); t=m_/(s_/np.sqrt(7)); P(dd,m_,s_,t,tk(6)); P(stats.ttest_ind(a,b))
P('2.10 welch'); m1,s1,n1,m2,s2,n2=24.31,0.04,5,24.48,0.18,5
P(stats.ttest_ind_from_stats(m1,s1,n1,m2,s2,n2,equal_var=False), (s2/s1)**2, stats.f.ppf(0.975,4,4))
se=np.sqrt(s1**2/n1+s2**2/n2); nu=se**4/((s1**2/n1)**2/(n1-1)+(s2**2/n2)**2/(n2-1)); P(se,nu)
P('2.10 lab'); m1,s1,n1,m2,s2,n2=15.42,0.11,6,15.61,0.09,6
sp=np.sqrt((5*s1**2+5*s2**2)/10); t=abs(m1-m2)/sp*np.sqrt(36/12); P((s1/s2)**2, sp,t,tk(10))
P('2.11 F'); P((0.0021/0.0012)**2, stats.f.ppf(0.975,6,7), stats.f.ppf(0.95,6,7))
P((0.85/0.42)**2, stats.f.ppf(0.95,9,9), stats.f.ppf(0.975,9,9))
P((0.31/0.19)**2, stats.f.ppf(0.975,4,9), stats.f.ppf(0.975,9,4))
P('2.12 Q N=5'); q=sorted([7.24,7.31,7.29,7.68,7.27]); P(q,(q[-1]-q[-2])/(q[-1]-q[0])); m_,s_=sd(q); P((7.68-m_)/s_)
P('2.12 P 10 data'); q=[54.2,54.6,54.4,53.1,54.8,54.3,54.5,54.7,54.1,54.4]; qs=sorted(q); P(qs,(qs[1]-qs[0])/(qs[-1]-qs[0])); m_,s_=sd(q); P(m_,s_,(m_-53.1)/s_)
q2=[v for v in q if v!=53.1]; P(sd(q2), np.median(q), tk(8)*sd(q2)[1]/3)
P('2.12 Q N=4'); q=sorted([0.512,0.518,0.515,0.535]); P((q[-1]-q[-2])/(q[-1]-q[0]))
P('2.13 laporan P'); d=[18.42,18.37,18.45,18.39,17.96,18.44]; qs=sorted(d); Q=(qs[1]-qs[0])/(qs[-1]-qs[0]); m_,s_=sd(d); G=(m_-17.96)/s_; P(qs,Q,m_,s_,G)
d2=[v for v in d if v!=17.96]; m2,s2=sd(d2); P(m2,s2,tk(4)*s2/np.sqrt(5), s2/m2*100)
P('2.13 U', 2*0.031)
