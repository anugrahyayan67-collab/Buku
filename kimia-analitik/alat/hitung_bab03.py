#!/usr/bin/env python3
# Angka contoh Bab 3 (sampling, kalibrasi, jaminan mutu)
import numpy as np
from scipy import stats
p = print
# kA varians sampling + analisis
for sm, ss in [(2.0, 6.0), (1.0, 6.0), (2.0, 3.0), (0.5, 6.0)]:
    p('kA', sm, ss, 'so', round(np.hypot(sm, ss), 2))
# kB jumlah sampel n = (t s_s / e)^2 iterasi
def nsampel(ss, e, cl=0.95):
    n = (1.96*ss/e)**2
    for _ in range(50):
        nn = (stats.t.ppf(1-(1-cl)/2, max(int(np.ceil(n))-1, 1))*ss/e)**2
        if abs(nn-n) < 1e-9: break
        n = nn
    return n
for ss, e in [(6.0, 4.0), (6.0, 2.0)]:
    n0 = (1.96*ss/e)**2; p('kB', ss, e, 'z', round(n0, 2), 'iter', round(nsampel(ss, e), 2))
# cek iterasi manual untuk ss=6,e=4
for n in range(2, 12):
    t = stats.t.ppf(0.975, n-1); p('  n', n, 't', round(t, 3), 'n_hit', round((t*6/4)**2, 2))
# kC Ingamells
Ks = 1.0*5.0**2; p('kC Ks', Ks, 'm untuk R=2%', Ks/2**2, 'R untuk 0,25 g', np.sqrt(Ks/0.25))
# kD partikel
p_ = 0.01; sr = 0.01
n = (1-p_)/(p_*sr**2); p('kD n partikel', n)
for d in (0.1, 0.05, 0.02):  # mm
    mp = np.pi/6*(d/10)**3*2.6
    p('  d', d, 'massa partikel g', mp, 'massa sampel g', n*mp)
# kE destruksi Pb tanah
m = 0.5012; c = 0.842; cb = 0.012; V = 50.00
p('kE', (c-cb)*V/1000/m*1000, 'mg/kg; tanpa koreksi', c*V/1000/m*1000)
# kF baku primer: KHP vs asam oksalat dihidrat untuk 2,5 mmol NaOH (0,1 M x 25 mL)
for nama, M, nH in [('KHP', 204.22, 1), ('H2C2O4.2H2O', 126.07, 2), ('Na2CO3? (HCl)', 105.99, 2)]:
    mm = 2.5e-3/nH*M; u = 0.0001*np.sqrt(2)
    p('kF', nama, round(mm, 4), 'g', 'urel %', round(u/mm*100, 3))
# kG kalibrasi Fe-fenantrolin
x = np.array([0, 1, 2, 3, 4, 5.]); y = np.array([0.004, 0.201, 0.397, 0.603, 0.792, 0.998])
n = len(x); xb, yb = x.mean(), y.mean(); Sxx = ((x-xb)**2).sum(); Sxy = ((x-xb)*(y-yb)).sum()
mm = Sxy/Sxx; b = yb-mm*xb; res = y-(mm*x+b); sy = np.sqrt((res**2).sum()/(n-2))
sm = sy/np.sqrt(Sxx); sb = sy*np.sqrt((x**2).sum()/(n*(x**2).sum()-x.sum()**2)); r = np.corrcoef(x, y)[0, 1]
p('kG xb yb Sxx Sxy', xb, yb, Sxx, Sxy); p('m', mm, 'b', b, 'sy', sy, 'sm', sm, 'sb', sb, 'r', r, 'R2', r*r)
p('  residu', np.round(res, 4)); p('  sum x2', (x**2).sum(), 'sum x', x.sum())
for i in range(n): p('   ', x[i], y[i], round(x[i]-xb, 2), round(y[i]-yb, 4), round((x[i]-xb)**2, 2), round((x[i]-xb)*(y[i]-yb), 4))
yu = np.array([0.452, 0.447, 0.455]); ym = yu.mean(); xu = (ym-b)/mm
t4 = stats.t.ppf(0.975, n-2)
def sx(k, yy): return sy/abs(mm)*np.sqrt(1/k+1/n+(yy-yb)**2/(mm**2*Sxx))
p('kH sampel ybar', ym, 'x', xu, 'sx k=3', sx(3, ym), 'k=1', sx(1, ym), 't', t4, 'CI', t4*sx(3, ym))
for yy in (0.05, yb, 0.95): p('   sx di', yy, sx(3, yy))
# kI adisi standar ganda: 10,00 mL sampel + Vs mL baku 10,0 mg/L, total 25,00 mL
Vs = np.array([0, 1, 2, 3, 4.]); S = np.array([0.218, 0.316, 0.415, 0.509, 0.611])
xa = Vs*10.0/25.00  # tambahan konsentrasi dalam labu, mg/L
na = len(xa); xab = xa.mean(); yab = S.mean(); Sxx2 = ((xa-xab)**2).sum()
m2 = ((xa-xab)*(S-yab)).sum()/Sxx2; b2 = yab-m2*xab; res2 = S-(m2*xa+b2); sy2 = np.sqrt((res2**2).sum()/(na-2))
xE = b2/m2; sxE = sy2/m2*np.sqrt(1/na+yab**2/(m2**2*Sxx2)); t3 = stats.t.ppf(0.975, na-2)
p('kI m', m2, 'b', b2, 'sy', sy2, 'xE (dlm labu)', xE, 'sampel asli', xE*25/10, 'sxE', sxE, 'asli', sxE*2.5, 'CI', t3*sxE*2.5)
p('   kalibrasi eksternal dgn kemiringan 0,2950 hasil salah:', b2/0.2950*2.5, 'pers', (b2/0.2950*2.5/(xE*2.5)-1)*100)
# adisi tunggal
Sx, Ssp = 0.218, 0.415; cadd = 2*10.0/25.00
p('kJ tunggal: x dlm labu', Sx*cadd/(Ssp-Sx), 'asli', Sx*cadd/(Ssp-Sx)*2.5)
# kK standar internal etanol / 1-propanol (KG)
cX, cS = 5.00, 2.00; AX, AS = 41250, 18910  # campuran baku % v/v
F = (AX/cX)/(AS/cS); p('kK F', F)
AXu, ASu = 58900, 19475; cSu = 2.00*1.00/1.00  # IS ditambah sama
cXu = AXu/ASu*cSu/F; p('   cX dalam larutan ukur', cXu)
# sampel diencerkan: 1,00 mL sanitizer -> 10,00 mL (+IS) -> faktor 10
p('   kadar sanitizer % v/v', cXu*10)
# kL LOD LOQ
sbl = 0.0012; p('kL LOD', 3*sbl/mm, 'LOQ', 10*sbl/mm)
# kM perolehan kembali
cu, cs, cadd = 4.25, 9.02, 5.00; p('kM rec', (cs-cu)/cadd*100)
# kN kartu kendali
mu, sig = 10.00, 0.15
p('kN batas peringatan', mu-2*sig, mu+2*sig, 'tindakan', mu-3*sig, mu+3*sig)
# kO skor z uji profisiensi
X, sp = 52.3, 2.1
for xi in (57.8, 49.6, 44.1): p('kO z', xi, round((xi-X)/sp, 2))
