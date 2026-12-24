"""Kunci soal Bab 10. python3 alat/hitung_soal10.py"""
from math import exp, log
from hitung_bab10 import R, T0, Tt, pt, Hf, Hv0, Hv, Hs, cc, Tcc, leleh_pa, sublim_pa, bagi
J = lambda k, *v: print(f'{k:46s}', *[f'{x:.5g}' if isinstance(x, float) else x for x in v])
k = 134.644
print('10.1'); J('dG beku -20', -Hf * 20 / T0); dS = -2090 / 286.35; J('timah 0 C', -2090 - 273.15 * dS)
J('air -15 C lalu inti: bagian beku', 75.3 * 15 / 6010); J('monoklin->rombik 25 C: dH -400, Ttrs 368,65', -400 * (1 - 298.15 / 368.65))
print('10.2'); J('0,0200 bar', 8550 + R * 298.15 * log(.02)); J('RH 50%', R * 298.15 * log(.5)); J('RH 80%', R * 298.15 * log(.8)); J('es-air -1 C 1 & 200 bar', 22.0, 22.0 - .1634 * 199)
J('Vm cair 18,07: mu naik 100 bar', 18.07e-6 * 1e7, 'faktor tekanan uap', exp(18.07e-6 * 1e7 / R / 298.15))
print('10.3'); J('raksa bar/K', 2290 / 234.3 / .517e-6 / 1e5); J('es -2 C bar', 2 * k + 1, leleh_pa(271.15) / 1e5); J('didih 1,050 bar: lewat dp/dT 3,62', 100 + 3.675 / 3.62, Tcc(1.01325, 373.15, Hv, 1.05) - T0)
J('gletser', 917 * 9.81 * 1000 / 1e5, 917 * 9.81 * 1000 / 1e5 / k); g = 3.36 / 1.90e-6 / 1e5; J('grafit-intan', g, 15 + g * 1202 / 1000); J('benzena 1,0 K; 50 bar', 9870 / 278.7 / 10.3e-6 / 1e5, 50 * .0290842); J('dHfus dari 40 bar/K', 40e5 * 300 * 5e-6 / 1e3)
J('presto dp/dT di 120 C pakai CC kPa/K', 198.67 * 39700 / R / 393.15**2)
print('10.4'); J('etanol', cc(101.325, 351.4, 38600, 298.15)); J('etanol 50 kPa', Tcc(101.325, 351.4, 38600, 50) - T0); J('raksa Pa', cc(101325, 629.9, 59100, 298.15)); J('iodin', cc(.0413, 298.15, 62400, 323.15)); J('eter H', R * log(101.325 / 58.9) / (1 / 293.15 - 1 / 307.75) / 1e3)
J('Everest', Tcc(1.01325, 373.15, Hv, .34) - T0); J('air 50 C garis', exp(18.451 - 5155.19 / 323.15)); J('es kering -90', cc(1.01325, 194.65, 26067, 183.15)); J('es -30', cc(pt, Tt, Hs, 243.15)); J('toluena Trouton', cc(101.325, 383.8, 85 * 383.8, 298.15), 'H 33,2', cc(101.325, 383.75, 33200, 298.15), 'dHvap 38,0', cc(101.325, 383.75, 38000, 298.15))
b = -41.7; a = 40660 - b * 373.15; u = -a / R * (1 / 298.15 - 1 / 373.15); v = b / R * log(298.15 / 373.15); J('dCp: a, u, v, p; tetap', a, u, v, 101.325 * exp(u + v), cc(101.325, 373.15, Hv, 298.15)); J('dHv 25', (a + b * 298.15) / 1e3)
J('dua titik 25-100', R * log(101.4 / 3.170) / (1 / 298.15 - 1 / 373.15) / 1e3); q = cc(101.325, 373.15, Hv, 363.15); J('90 C kPa; km (12%/km)', q, log(q / 101.325) / log(.88)); J('70 C kPa', cc(101.325, 373.15, 42000, 343.15)); J('jam presto: T utk 1,5 bar', Tcc(1.01325, 373.15, Hv, 1.5) - T0)
print('10.5'); J('Mars 1000', Tcc(pt, Tt, Hv0, 1000) - T0); J('es -10 lurus, IAPWS', 10 * k, leleh_pa(263.15) / 1e5); J('-60 C CO2 padat bar', cc(1.01325, 194.65, 26067, 213.15)); J('CO2 20 bar', Tcc(5.18, 216.59, 16620, 20.), 'K'); J('sublim 100 Pa', Tcc(pt, Tt, Hs, 100.) - T0)
print('10.6'); J('N2 Tc', 8 * 1.370 / 27 / .0831446 / .0387); J('CO2 nisbah', 26.1 / 16.6, 'NIST vap 15,4', (15.42 + 9.02) / 15.42); J('rho rata2 350 C', (574.707 + 113.606) / 2)
J('tabung 1 L 322 g air 25 C: vol cair mL', 322 / .997); J('tabung 1 L 700 g pd 300 C: fraksi vol cair', (700 - 46.168) / (712.136 - 46.168))
print('10.7'); J('5C3', 10); print('10.8'); J('R ln 2', R * log(2)); J('dS 0,40 kJ; dS air didih', 400 / 368.65, Hv / 373.15)
