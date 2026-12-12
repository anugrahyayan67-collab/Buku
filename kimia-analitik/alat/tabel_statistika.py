# Nilai kritis untuk Lampiran F dan Bab 2: t, F, Q (Dixon, diverifikasi simulasi), Grubbs
import numpy as np
from scipy import stats
print("t dua sisi")
for nu in list(range(1,21))+[25,30,40,60,120,10**9]:
    print(nu, [round(stats.t.ppf(1-a/2,nu),3) for a in (0.20,0.10,0.05,0.02,0.01,0.001)])
print("F 95% satu sisi (pembilang ν1 kolom 2..10,12,15,20,inf)")
c=[2,3,4,5,6,7,8,9,10,12,15,20,10**9]
for nu2 in [2,3,4,5,6,7,8,9,10,12,15,20,10**9]:
    print(nu2,[round(stats.f.ppf(0.95,a,nu2),2) for a in c])
print("F 97,5% (dua sisi 95%)")
for nu2 in [2,3,4,5,6,7,8,9,10,12,15,20,10**9]:
    print(nu2,[round(stats.f.ppf(0.975,a,nu2),2) for a in c])
print("Grubbs dua sisi")
for N in range(3,21):
    r=[]
    for a in (0.10,0.05,0.01):
        t=stats.t.ppf(1-a/(2*N),N-2); r.append(round((N-1)/np.sqrt(N)*np.sqrt(t*t/(N-2+t*t)),3))
    print(N,r)
print("Q simulasi (r10, uji dua sisi: ekstrem mana pun)")
rng=np.random.default_rng(1)
lit={3:(0.941,0.970,0.994),4:(0.765,0.829,0.926),5:(0.642,0.710,0.821),6:(0.560,0.625,0.740),7:(0.507,0.568,0.680),8:(0.468,0.526,0.634),9:(0.437,0.493,0.598),10:(0.412,0.466,0.568)}
for N in range(3,11):
    x=np.sort(rng.standard_normal((2_000_000,N)),axis=1); R=x[:,-1]-x[:,0]
    Q=np.maximum(x[:,-1]-x[:,-2],x[:,1]-x[:,0])/R
    print(N,[round(np.quantile(Q,p),3) for p in (0.90,0.95,0.99)],lit[N])
