#!/usr/bin/env python3
# Jawaban soal Bab 3
import numpy as np
from scipy import stats
p = print
def nsamp(ss, e, cl=.95):
    for n in range(2, 500):
        if (stats.t.ppf(1-(1-cl)/2, n-1)*ss/e)**2 <= n: return n
def fit(x, y):
    x, y = np.array(x, float), np.array(y, float); n = len(x); xb, yb = x.mean(), y.mean(); Sxx = ((x-xb)**2).sum()
    m = ((x-xb)*(y-yb)).sum()/Sxx; b = yb-m*xb; sy = np.sqrt(((y-m*x-b)**2).sum()/(n-2))
    return dict(m=m, b=b, sy=sy, sm=sy/np.sqrt(Sxx), sb=sy*np.sqrt((x**2).sum()/(n*(x**2).sum()-x.sum()**2)), xb=xb, yb=yb, Sxx=Sxx, n=n, r=np.corrcoef(x, y)[0, 1])
# 3.1
p('31a ss', np.sqrt(8.2**2-1.5**2)); p('31c', 0.9/np.sqrt(3), np.sqrt(3.1**2-(0.9/np.sqrt(3))**2)); p('31e sm max', np.sqrt(4**2-3.5**2))
# 3.2
p('32a n', nsamp(8, 5), (1.96*8/5)**2); p('32b', 0.5*36, 18/4, np.sqrt(18/0.1))
p('32d n', 0.95/(0.05*0.005**2), 'massa', 0.95/(0.05*0.005**2)*np.pi/6*(0.0075)**3*3.0)
n = 0.9999/(1e-4*0.05**2); p('32e emas n', n, 'massa', n*np.pi/6*0.01**3*2.7, 'd 0,05', n*np.pi/6*0.005**3*2.7)
p('32g ss 4 e 2 99%', nsamp(4, 2, .99), nsamp(4, 2))
# 3.3 bagi dua
p('33', np.log2(32/1))
# 3.4
p('34 Zn', (0.356-0.008)*0.05/0.7520e-3, 'kering', (0.356-0.008)*0.05/0.7520e-3/(1-0.12))
p('34 Ca susu', (12.4-0.3)*100.0/1000/2.0016*1000/1000)  # placeholder
# susu bubuk: 2,0016 g diabukan, larutan 100,0 mL, pengenceran 1:10, Ca terukur 4,85 mg/L
p('34 Ca', 4.85*10*0.1000/2.0016*1000, 'mg/kg ->', 4.85*10*0.1000/2.0016*100/1000, '%')
# 3.5
for nama, M, f in [('Na2CO3', 105.99, 0.5), ('Tris', 121.14, 1), ('asam benzoat', 122.12, 1), ('KHP', 204.22, 1)]:
    m = 2.5e-3*f*M; p('35', nama, round(m, 4), round(0.0001*np.sqrt(2)/m*100, 3))
# 3.6
d = fit([0, 2, 4, 6, 8, 10], [0.003, 0.152, 0.307, 0.449, 0.601, 0.748]); p('36', d)
res = np.array([0.003, 0.152, 0.307, 0.449, 0.601, 0.748])-(d['m']*np.array([0, 2, 4, 6, 8, 10])+d['b']); p('  res', np.round(res, 4))
p('  t b', d['b']/d['sb'], stats.t.ppf(.975, 4))
# 3.7
def sx(d, yy, k): return d['sy']/abs(d['m'])*np.sqrt(1/k+1/d['n']+(yy-d['yb'])**2/(d['m']**2*d['Sxx']))
for yy, k in [(0.380, 2), (0.380, 4), (0.050, 2), (0.700, 2)]:
    p('37', yy, k, 'x', (yy-d['b'])/d['m'], 'sx', sx(d, yy, k), 'CI', stats.t.ppf(.975, 4)*sx(d, yy, k))
# 3.8 adisi: 5,00 mL sampel + 0..2,00 mL Pb 50,0 µg/L ke 10,00 mL; arus µA
xa = np.array([0, 0.5, 1.0, 1.5, 2.0])*50.0/10.0; S = [0.82, 1.31, 1.83, 2.30, 2.81]
a = fit(xa, S); xE = a['b']/a['m']; sxE = a['sy']/a['m']*np.sqrt(1/a['n']+a['yb']**2/(a['m']**2*a['Sxx']))
p('38', a, 'xE', xE, 'asli', xE*2, 'sxE', sxE*2, 'CI', stats.t.ppf(.975, 3)*sxE*2)
# adisi tunggal: Ix 0,82, I(S+X) 1,83 dgn [S]f 5,00
p('38 tunggal', 0.82*5.0/(1.83-0.82), '*2', 0.82*5.0/(1.83-0.82)*2)
# adisi tunggal yang mengencerkan (tidak ke volume sama): 25,0 mL sampel sinyal 2,40; + 1,00 mL 100 mg/L -> sinyal 3,95
Vx, Vs, cs = 25.0, 1.00, 100.0; Ix, Isx = 2.40, 3.95
# Ix/Isx = cx / [ (cx Vx + cs Vs)/(Vx+Vs) ]
cx = Ix*cs*Vs/(Isx*(Vx+Vs)-Ix*Vx); p('38 tunggal encer', cx)
p('38 matriks kem', 0.1012, 0.0847, (0.0847/0.1012-1)*100)
# 3.9
F = (12450/0.500)/(10870/0.400); p('39 F', F); cx = (8720/11230)*0.400/F; p('   cx', cx, 'asal *', cx*25.00/5.00)
# ICP Y: rasio
p('39 icp', (0.0420/0.0105*1.00))
# 3.10
p('310', 3*0.0021/0.0748, 10*0.0021/0.0748, 3*0.0021, 0.012+3*0.0021)
p('310 b', 3*0.15/2.48, 10*0.15/2.48)
# 3.11
p('311', (21.1-12.4)/10*100, (6.15-1.92)/4.00*100, 2**(1-0.5*np.log10(1.2e-5)))
for C in (1e-1, 1e-3, 1e-7, 1e-8): p('  horwitz', C, 2**(1-0.5*np.log10(C)))
# 3.12
mu, s = 25.0, 0.4; p('312', mu-2*s, mu+2*s, mu-3*s, mu+3*s)
for x in (128.4, 119.0, 135.5, 124.9): p('  z', x, (x-124.0)/3.1)
# tambahan
p('31f', np.sqrt(6**2+2**2), np.sqrt(6**2+2**2)/6-1, np.sqrt(6**2+0.5**2)/6-1)
xc = [0, 1, 2, 3, 4, 5]; yc = [0.002, 0.212, 0.405, 0.574, 0.722, 0.846]; c = fit(xc, yc)
p('36 lengkung', c['m'], c['b'], c['r'], np.round(np.array(yc)-(c['m']*np.array(xc)+c['b']), 3))
p('34 air', (5.0000-4.6125)/5.0000*100, 0.85/(1-(5.0000-4.6125)/5.0000))
p('311 horrat', 2**(1-0.5*np.log10(1e-6)), 18/16)
p('32 Ks giling', 'Ks ∝ d^3: 25 g pada 1 mm -> 0,25 mm', 25*(0.25)**3, 'm for R=1 %', 25*(0.25)**3)
# 3.2 contoh sampel komposit/ss jumlah sampel e 2,5 %
p('32 n e2.5', nsamp(8, 2.5))
