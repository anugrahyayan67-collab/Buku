"""Angka Bab 11. python3 alat/hitung_bab11.py   (NumPy, SciPy; CoolProp untuk nilai acuan gas)
Massa jenis etanol-air dari sumber/etanol-air.csv (tabel Lange lewat Wikipedia, lihat sumber/bab11.md)."""
import csv, os, numpy as np
from scipy.interpolate import UnivariateSpline
from scipy.integrate import quad
A = os.path.dirname(os.path.abspath(__file__)); R = 8.314462618; T0 = 298.15; RT = R * T0; F = 96485.33212
ME, MW = 46.069, 18.015
tab = np.array([[float(k) for k in b] for b in list(csv.reader(open(f'{A}/../sumber/etanol-air.csv'), delimiter=';'))[1:]])
W, D25 = tab[:, 0], tab[:, 2] * 0.999972                                       # g/mL; acuan air 4 °C
nE, nW = W / ME, (100 - W) / MW; X = nE / (nE + nW); VM = 100 / D25 / (nE + nW)
VW0, VE0 = VM[0], VM[-1]; VX = VM - X * VE0 - (1 - X) * VW0
# VX/[x(1-x)] dihaluskan terhadap fraksi volume, lalu diturunkan. Fungsi tunggal ini menjamin Gibbs-Duhem dipenuhi.
u = lambda x: x * VE0 / (x * VE0 + (1 - x) * VW0)
m = (X > 0.004) & (X < 0.985); sp = UnivariateSpline(u(X[m]), VX[m] / (X[m] * (1 - X[m])), w=X[m] * (1 - X[m]) / 0.0006, s=m.sum(), k=5)
vx = lambda x: x * (1 - x) * sp(u(x))
def dvx(x, h=1e-5): return (vx(x + h) - vx(x - h)) / (2 * h)
vE = lambda x: VE0 + vx(x) + (1 - x) * dvx(x)
vW = lambda x: VW0 + vx(x) - x * dvx(x)
Vtot = lambda ne, nw: (ne + nw) * (vx(ne / (ne + nw)) + (ne * VE0 + nw * VW0) / (ne + nw))
if __name__ == '__main__':
    print('murni', VE0, VW0, 'sisa maks', abs(vx(X[m]) - VX[m]).max(), 'simpul', len(sp.get_knots()))
    print('uji Marsh-Richards: VX(0,082) =', vx(.082), '(-0,420); VE-VE0 (0,038) =', vE(.038) - VE0, '(-5,23)')
    s = np.linspace(.004, .985, 2000); print('VX min', vx(s).min(), s[vx(s).argmin()], '| VE min', vE(s).min(), s[vE(s).argmin()], '| VW maks', vW(s).max(), s[vW(s).argmax()])
    for x in (.02, .05, .1, .15, .2, .235, .3, .4, .5, .6, .7, .8, .9, .95): print(x, 'Vm %.3f VX %.3f VE %.3f VW %.3f' % (vx(x) + x * VE0 + (1 - x) * VW0, vx(x), vE(x), vW(x)))
    print('\nPembuka: tambah 1 mol air ke 10,0 L campuran')
    for x in (.05, .90):
        n = 10000 / (vx(x) + x * VE0 + (1 - x) * VW0); print(x, 'n total %.1f, dV %.2f' % (n, Vtot(x * n, (1 - x) * n + 1) - 1e4))
    print('\nContoh komposisi: 50 mL + 50 mL')
    e, a = 50 * D25[-1] / ME, 50 * D25[0] / MW; x = e / (e + a); print('mol', e, a, 'x', x, 'V', Vtot(e, a), 'VE VW', vE(x), vW(x), e * vE(x) + a * vW(x))
    print('40%% massa: x %.4f b %.3f c25 %.3f %%vol %.2f' % (X[40], 400 / ME / .6, 400 / ME / (1000 / D25[40]) * 1000, 400 / D25[-1] / (1000 / D25[40]) * 100), 'rho', D25[40])
    print('20%% massa: b %.4f' % (200 / ME / .8), 'c(20,25,30)', [round(200 / ME / (1000 / (tab[20, k] * .999972)) * 1000, 4) for k in (1, 2, 3)], 'rho', tab[20, 1:])
    print('\nTambahan etanol ke 10,0 mol air + 2,00 mol etanol'); V0 = Vtot(2, 10); print('V', V0, 'rata-rata', V0 / 12, 'x', 2 / 12, 'VE', vE(1 / 6), 'VW', vW(1 / 6))
    for d in (4, 2, 1, .5, .1, .01): print(d, 'dV %.4f  dV/dn %.3f' % (Vtot(2 + d, 10) - V0, (Vtot(2 + d, 10) - V0) / d))
    print('gandakan semua', Vtot(4, 20) / V0, ' tambah 1 mol air', Vtot(2, 11) - V0)
    print('\nNaCl'); V = lambda b: 1002.96 + 16.62 * b + 1.77 * b ** 1.5 + .12 * b * b; dV = lambda b: 16.62 + 1.5 * 1.77 * b ** .5 + .24 * b
    for b in (.1, .5, 1.): print(b, 'V %.2f VNaCl %.2f Vair %.4f rho %.5f' % (V(b), dV(b), (V(b) - b * dV(b)) / (1000 / MW), (1000 + 58.44 * b) / V(b)))
    print('Vair murni', 1002.96 / (1000 / MW), 'data', [round(V(b), 2) for b in (.9, 1, 1.1)], 'NaCl padat', 58.44 / 2.165)
    print('\nx = 0,30: VX %.3f dVX %.3f potong %.3f %.3f' % (vx(.3), dvx(.3), vW(.3) - VW0, vE(.3) - VE0), 'Vm', vx(.3) + .3 * VE0 + .7 * VW0)
    print('ln x: 1 L x=0,5: n', 1000 / (vE(.5) + vW(.5)), 'mL etanol, air', 1000 / (vE(.5) + vW(.5)) * VE0, 1000 / (vE(.5) + vW(.5)) * VW0)
    print('x=0,30 1 L:', *(1000 / 29.217 * k for k in (.3 * VE0, .7 * VW0)))
    h = 1e-3; print('Gibbs-Duhem x=0,30: dVE %.3f dVW %.3f' % ((vE(.3 + h) - vE(.3 - h)) / 2 / h, (vW(.3 + h) - vW(.3 - h)) / 2 / h))
    g = lambda na, nb: RT / 1000 * (na * np.log(na / (na + nb)) + nb * np.log(nb / (na + nb)))
    print('\nG campuran 3 A + 1 B: G %.3f rata2 %.3f muA %.3f muB %.3f' % (g(3, 1), g(3, 1) / 4, RT / 1000 * np.log(.75), RT / 1000 * np.log(.25)), 'dG', [(d, round((g(3, 1 + d) - g(3, 1)) / d, 3)) for d in (1, .1, .01)], 'tabel', [round(g(3, k), 3) for k in (.9, 1, 1.1)])
    print('osmosis: dmu', -RT * np.log(.9813), 'bar', -RT * np.log(.9813) / 18.07e-6 / 1e5, 'air laut 60 bar', 60e5 * 18.07e-6, 'kolom air m', -RT * np.log(.9813) / 18.07e-6 / 997 / 9.81)
    print('RT(37)', R * 310.15, 'O2', R * 310.15 * np.log(40 / 100), 'CO2', R * 310.15 * np.log(40 / 45))
    print('udara dG', RT * (.79 * np.log(.79) + .21 * np.log(.21)), 'O2 murni', -RT * np.log(.21), 'N2', -RT * np.log(.79), 'DAC', -RT * np.log(.00042), -RT * np.log(.00042) / 44.01e-6 / 3.6e6, 'cerobong', -RT * np.log(.12), '200x', RT * np.log(200))
    print('\nCO2 10 bar B=-123:', -123e-6 * 1e6 / RT, np.exp(-123e-6 * 1e6 / RT))
    vdw = {'H2': (.2476, .02661), 'N2': (1.370, .0387), 'CH4': (2.283, .04278), 'CO2': (3.640, .04267)}
    def phiv(g, p, T=T0):
        a, b = vdw[g]; r = .08314; Ap, Bp = a * p / (r * T) ** 2, b * p / (r * T); Z = max(t.real for t in np.roots([1, -(1 + Bp), Ap, -Ap * Bp]) if abs(t.imag) < 1e-9); return np.exp(Z - 1 - np.log(Z - Bp) - Ap / Z), Z, Ap, Bp
    print('CH4 300 bar vdW', phiv('CH4', 300), 'f', 300 * phiv('CH4', 300)[0])
    try:
        import CoolProp.CoolProp as C
        def acuan(f, p, T=T0):
            s = C.AbstractState('HEOS', f)
            def z(q): s.update(C.PT_INPUTS, q * 1e5, T); return s.compressibility_factor()
            return np.exp(quad(lambda q: (z(q) - 1) / q, 1e-3, p, limit=300)[0]), z(p)
        for g, p, T in (('CO2', 10, T0), ('CO2', 45, 300), ('CH4', 300, T0), ('N2', 200, T0), ('H2', 300, T0), ('N2', 50, T0), ('H2', 100, T0), ('CH4', 10, T0)): print('acuan', g, p, T, 'phi %.4f Z %.4f' % acuan(g, p, T), 'vdW %.4f' % phiv(g, p, T)[0])
    except ImportError: print('CoolProp tidak ada')
    print('\nAsam sulfat (kJ per mol asam terhadap r mol air)'); r = np.array([0, .5, 1, 1.5, 2, 3, 4, 5, 10]); H = np.array([0, -15.73, -28.07, -36.90, -41.92, -48.99, -54.06, -58.03, -67.03])
    for i in range(len(r) - 1): print('r %.2f–%.2f: per mol air %.2f' % (r[i], r[i + 1], (H[i + 1] - H[i]) / (r[i + 1] - r[i])))
    i = 4; sl = (H[5] - H[3]) / (r[5] - r[3]); print('r=2: H air %.2f, H asam %.2f' % (sl, H[4] - 2 * sl))
    ma = 10 * 1.84; mol = ma * .98 / 98.08; rr = (ma * .02 + 100) / 18.015 / mol; print('10 mL asam:', ma, mol, 'r', rr, 'r awal', ma * .02 / 18.015 / mol, 'q', mol * 73.3, 'dT', mol * 73300 / (ma + 99.7) / 4.0)
    w = -6.0; x = .25; print('reguler', w * x * (1 - x), w * x * x, w * (1 - x) ** 2, 'dT', 1125 / 120)
    RT2 = R * 293.15; om = 2 * np.pi * 8000 / 60; q = om ** 2 * (.072 ** 2 - .068 ** 2); print('\nsentrifus omega', om, 'omega2dr2', q)
    for nm, M, v in (('mioglobin', 17.8, .741), ('BSA', 66.4, .733), ('IgG', 150, .739)): Me = M * (1 - v * .998); print(nm, Me, Me * q / 2 / RT2, np.exp(Me * q / 2 / RT2))
    Me = 2 * RT2 * np.log(2.5) / q; print('tak dikenal', Me, Me / (1 - .73 * .998), 'a', om ** 2 * .07, om ** 2 * .07 / 9.81); Mb = 66.4 * (1 - .733 * .998); print('tinggi gravitasi', Mb * q / 2 / Mb / 9.81)
    print('skala tinggi N2, CO2 (km, 288 K)', R * 288 / .028014 / 9.81 / 1e3, R * 288 / .04401 / 9.81 / 1e3, 'rasio 1 km', np.exp(-(44.01 - 28.014) * 1e-3 * 9.81 * 1000 / R / 288))
    r37 = R * 310.15 / 1000
    for nm, z, i, o in (('K', 1, 140, 5), ('Na', 1, 12, 145), ('Ca', 2, 1e-4, 1.2), ('Cl', -1, 10, 110)): print(nm, 'kimia %.2f listrik %.2f jumlah %.2f' % (r37 * np.log(i / o), z * F * -.07 / 1000, r37 * np.log(i / o) + z * F * -.07 / 1000), 'Nernst mV %.1f' % (1000 * R * 310.15 / z / F * np.log(o / i)))
