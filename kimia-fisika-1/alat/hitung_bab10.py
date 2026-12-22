"""Semua angka materi Bab 10. python3 alat/hitung_bab10.py
Data uap jenuh: NIST Chemistry WebBook (IAPWS-95; Span-Wagner untuk CO2). Garis leleh dan sublimasi: IAPWS R14-08(2011)."""
from math import exp, log
import numpy as np
R = 8.314; T0 = 273.15; Tt, pt = 273.16, 611.657
Hf, Hv0, Hv = 6010., 45050., 40660.; Hs = Hf + Hv0
def cc(p1, T1, H, T2): return p1 * exp(-H / R * (1 / T2 - 1 / T1))
def Tcc(p1, T1, H, p2): return 1 / (1 / T1 - R / H * log(p2 / p1))
def leleh_pa(T):                      # IAPWS, es Ih, 251,165-273,16 K
    t = T / Tt; return pt * (1 + sum(a * (1 - t**b) for a, b in ((1195393.37, 3.0), (80818.3159, 25.75), (3338.2686, 103.75))))
def sublim_pa(T):
    t = T / Tt; return pt * exp(sum(a * t**b for a, b in ((-21.2144006, .00333333333), (27.3203819, 1.20666667), (-6.1059813, 1.70333333))) / t)
def bagi(f, a, b, y):
    for _ in range(80):
        m = (a + b) / 2; a, b = (m, b) if (f(m) - y) * (f(a) - y) > 0 else (a, m)
    return m
if __name__ == '__main__':
    J = lambda k, *v: print(f'{k:42s}', *[f'{x:.6g}' if isinstance(x, float) else x for x in v])
    J('kesesuaian IAPWS di titik tripel', leleh_pa(Tt), sublim_pa(Tt))
    print('--- 10.1'); 
    for t in (-10, -20): J(f'dG beku {t} C (J/mol)', -Hf * (1 - (T0 + t) / T0))
    J('RT 263,15', R * 263.15); dS = -2090 / 286.35
    J('timah dS, dG(-30), dG(25), dG(0)', dS, -2090 - 243.15 * dS, -2090 - 298.15 * dS, -2090 - 273.15 * dS)
    J('air -10 C terisolasi: fraksi beku', 75.3 * 10 / 6010)
    c = 37.3 * (-10 + 263.15 * log(273.15 / 263.15)); J('dGfus -10 dengan dCp 37,3', 220.026 + c, 'koreksi', c)
    print('--- 10.2'); Vl, Ves = 18.015 / .99984, 18.015 / .9167; dV = (Vl - Ves) * 1e-6
    J('Vl, Ves, dV cm3', Vl, Ves, dV * 1e6); J('mu air - es pada -1 C, tekanan imbang bar', Hf / T0, 1.013 + Hf / T0 / -dV / 1e5, leleh_pa(272.15) / 1e5)
    for p in (1, .02, .01, .0317, .01585): J(f'mu(g)-mu(l) 25 C, {p} bar', 8550 + R * 298.15 * log(p))
    J('p setimbang 25 C (bar)', exp(-8550 / R / 298.15)); 
    J('mu air cair naik 1 bar J/mol; uap 1 bar->2 bar', 18.07e-6 * 1e5, R * 298.15 * log(2))
    print('--- 10.3'); k = Hf / T0 / dV; J('kemiringan es Pa/K, bar/K', k, k / 1e5); J('es 100 bar dT', 98.987 / (k / 1e5)); J('Thomson: K per atm', 1.01325 / (k / 1e5), 'K 19 atm', 19 * 1.01325 / (k / 1e5), 'F', 19 * 1.01325 / (k / 1e5) * 1.8)
    J('palung 1100 bar: lurus', 1100 / (k / 1e5), 'IAPWS', bagi(leleh_pa, 251.2, 273.1, 1.1e8) - T0)
    for t in (-2, -5, -10, -20): J(f'p leleh {t} C IAPWS bar; lurus', leleh_pa(T0 + t) / 1e5, -t * -k / 1e5)
    P = 70 * 9.81 / 2e-4; J('sepatu luncur Pa, dT', P, P / k); J('benzena dT/dp K/bar', 278.7 * 10.3e-6 / 9870 * 1e5, 'bar/K', 9870 / 278.7 / 10.3e-6 / 1e5)
    Vg = R * 373.15 / 101325; J('uap 100 C Vm ideal, dp/dT', Vg, Hv / 373.15 / (Vg - 18.8e-6)); Vr = 18.015e-3 / .598142; J('Vm nyata; dp/dT', Vr, Hv / 373.15 / (Vr - 18.8e-6), 'Vl/Vg %', 18.8e-6 / Vg * 100, 'nisbah thd es', -k / (Hv / 373.15 / (Vg - 18.8e-6)))
    print('--- 10.4'); t = np.array([20, 40, 60, 80, 100.]); p = np.array([2.339, 7.385, 19.95, 47.41, 101.4]); x = 1 / (t + T0); m, b = np.polyfit(x, np.log(p), 1)
    J('1000/T', *(1000 * x)); J('ln p', *np.log(p)); J('kemiringan, potongan, H kJ', float(m), float(b), float(-m * R / 1000)); J('sisa maks %', float(100 * max(abs(np.exp(m * x + b) / p - 1))))
    J('dua titik 20-40; 80-100 kJ', R * log(p[1] / p[0]) / (x[0] - x[1]) / 1e3, R * log(p[4] / p[3]) / (x[3] - x[4]) / 1e3)
    pS = 1.01325 * (1 - .0065 * 3676 / 288.15)**5.2559; J('Semeru atmosfer baku bar', pS)
    for q in (.65, 2.0, .34, 1.05, 1.0): J(f'didih {q} bar', Tcc(1.01325, 373.15, Hv, q), Tcc(1.01325, 373.15, Hv, q) - T0)
    J('didih 0,65 bar: 1/T1, suku, 1/T2 (e-3)', 1000 / 373.15, -1000 * R / Hv * log(.65 / 1.01325), 1000 / Tcc(1.01325, 373.15, Hv, .65), 'presto', 1000 / Tcc(1.01325, 373.15, Hv, 2.))
    J('galat tekanan 0,01 bar -> dT', Tcc(1.01325, 373.15, Hv, .66) - Tcc(1.01325, 373.15, Hv, .65)); J('dHv +5%: didih Semeru', Tcc(1.01325, 373.15, Hv * 1.05, .65) - T0)
    Ht = 85 * 353.2; J('benzena Trouton H, ln, p; H=33,8', Ht, -Ht / R * (1 / 298.15 - 1 / 353.2), cc(1.01325, 353.2, Ht, 298.15), cc(1.01325, 353.2, 33900, 298.15))
    J('es -20: 1/T, p; IAPWS', 1 / 253.15 - 1 / Tt, cc(pt, Tt, Hs, 253.15), sublim_pa(253.15)); J('dingin-lewat -20', cc(pt, Tt, Hv0, 253.15), 'nisbah', cc(pt, Tt, Hv0, 253.15) / cc(pt, Tt, Hs, 253.15), 'exp(dGfus/RT)', exp(Hf * (1 - 253.15 / Tt) / R / 253.15))
    J('es kering dHsub', R * log(5.18 / 1.01325) / (1 / 194.65 - 1 / 216.59)); J('es -40, -30 Pa', cc(pt, Tt, Hs, 233.15), sublim_pa(233.15), cc(pt, Tt, Hs, 243.15), sublim_pa(243.15))
    J('uji ideal: Z uap air 100 C', 101418 * Vr / R / 373.15, 'Z CO2 tripel', 5.18e5 * 44.01e-3 / 13.76 / R / 216.59)
    print('--- 10.5'); J('(b) T sublim 300 Pa', Tcc(pt, Tt, Hs, 300) - T0, bagi(sublim_pa, 250, 273, 300) - T0); J('(c) es -5 Pa', cc(pt, Tt, Hs, 268.15), sublim_pa(268.15))
    J('Mars 1200 Pa', Tcc(pt, Tt, Hv0, 1200), Tcc(pt, Tt, Hv0, 1200) - T0, 'suku', 1000 / Tt, 1000 * R / Hv0 * log(1200 / pt)); J('1000 Pa', Tcc(pt, Tt, Hv0, 1000) - T0)
    th = 373.15 / 355; J('es VII leleh 100 C, bar', 22160 * exp(1.73683 * (1 - 1 / th) - .0544606 * (1 - th**5) + .806106e-7 * (1 - th**22)))
    a = R * log(73.8 / 5.18) / (1 / 216.59 - 1 / 304.13); J('CO2 dHvap ujung', a, 'fus', R * log(5.18 / 1.01325) / (1 / 194.65 - 1 / 216.59) - a)
    a2 = R * log(9.98959 / 5.17950) / (1 / 216.592 - 1 / 233.0); J('CO2 dHvap 216-233', a2, 'NIST tripel', 18.9425 - 3.52229); Vc = (1 / 1178.5 - 1 / 1512) * 44.0095e-3; J('CO2 garis leleh bar/K (rho padat 1512, cair 1178,5; dH 9,02)', 9020 / 216.59 / Vc / 1e5); J('CO2 didih 10 bar NIST ~233,0; lurus', Tcc(5.18, 216.59, a, 10.))
    print('--- 10.6'); s1, s2 = pt * Hv0 / R / Tt**2, pt * Hs / R / Tt**2; J('kemiringan tripel', s1, s2, s2 / s1, -k / s1); J('CO2 nisbah', 26100 / 16600)
    J('vdW Tc CO2', 8 * 3.640 / 27 / .0831446 / .04267)
    for t, h in ((25, 43.99), ): J('dHvap', t, h)
    print('--- 10.7'); J('kombinasi 4C3, 5C3', 4, 10); print('--- 10.8'); J('dSfus', Hf / T0, 'R ln 2', R * log(2))
    J('belerang dS', 400 / 368.65)
    print('=== pendalaman')
    J('T tripel/T kritis O2 H2O NH3 N2 Ar CO2', 54.4 / 154.6, 273.16 / 647.1, 195.5 / 405.6, 63.2 / 126.2, 83.8 / 150.7, 216.6 / 304.1)
    J('S air dan es 0 C dari S(298,15)=69,95', 69.95 - 75.3 * log(298.15 / 273.15), 69.95 - 75.3 * log(298.15 / 273.15) - 6010 / 273.15)
    J('intan: dV, p seimbang kbar', 12.011 / 3.513 - 12.011 / 2.26, 2900 / (12.011 / 2.26 - 12.011 / 3.513) / 1e-6 / 1e8, 'bila 3170', 3170 / (12.011 / 2.26 - 12.011 / 3.513) / 1e-6 / 1e8)
    M = 18.015; m = 10.; rl, rv = 997.003, .0230748; mv = (1e-3 - m / 1e3 / rl) / (1 / rv - 1 / rl) * 1e3; J('botol 1 L 10 g air 25 C: g uap, mL cair', mv, (m - mv) / .997003); J('batas massa uap jenuh 1 L 25 C mg; 100 C g', rv * 1e3, .59817)
    J('0,015 g air 1 L 25 C ideal kPa', .015 / M * R * 298.15 / 1e-3 / 1e3)
    mv = (1e-3 - m / 1e3 / 958.349) / (1 / .59817 - 1 / 958.349) * 1e3; J('10 g pd 100 C: g uap', mv)
    q = .75 * 4.24697; J('titik embun 30 C RH75: p', q, 'T', Tcc(4.24697, 303.15, 43770., q) - T0); J('dHvap 30 C', 46.0388 - 2.26513); J('AC 24 C: jenuh 2,986; bagian uap mengembun', 1 - 2.98580 / q, 'g/m3', q * 1e3 * M / R / 303.15, 2985.8 * M / R / 297.15, 'embun kaca 10 C')
    J('RH75 pada 24 C bila air tak keluar', q / 2.98580)
    v = 3.0 / 2.0; f = (1 / .667 - 1 / .710502) / (1 / .242732 - 1 / .710502); J('CO2 2,00 kg dlm 3,00 L: rho, fraksi massa uap', 2000 / 3.0, (3.0 / 2 - 1 / .710502) / (1 / .242732 - 1 / .710502)); J('T saat penuh cair (rho=666,7)', 300 + (679.239 - 666.667) / (679.239 - 658.690)); J('fraksi vol cair 25 C', (666.667 - 242.732) / (710.502 - 242.732))
    a = 56220.; b_ = -41.7
    for t, d in ((20, 2.339), (40, 7.385), (60, 19.95), (80, 47.41), (120, 198.67)): J(f'dCp {t} C', 101.418 * exp(-a / R * (1 / (T0 + t) - 1 / 373.15) + b_ / R * log((T0 + t) / 373.15)), 'tetap', cc(101.418, 373.15, Hv, T0 + t), 'data', d)
    J('uap lampau: gelembung r utk 1 bar lebih, um', 2 * .0589 / 1e5 * 1e6)
