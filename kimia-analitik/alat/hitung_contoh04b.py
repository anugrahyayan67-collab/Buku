# Contoh tambahan subbab 4.6 dan 4.7
import math
L=math.log10
# 4.6 (a) jus lemon pH 2,30 vs air hujan 5,60
print('rasio', 10**(5.60-2.30))
# (b) air kapur [OH-]=3,2e-3 pada 25 dan 37 C
OH=3.2e-3
for pKw in (14.00,13.62):
    print('pKw',pKw,'pOH',-L(OH),'pH',pKw+L(OH),'[H]',10**-(pKw+L(OH)))
# 4.7 (a) pengenceran HCl
Kw=1e-14
for c in (1e-2,1e-4,1e-6,1e-8):
    h=(c+math.sqrt(c*c+4*Kw))/2; print('c',c,'pH tepat',-L(h),'sederhana',-L(c))
# (b) 25,00 mL HCl 0,1000 + 20,00 mL NaOH 0,1000
nH=25e-3*0.1-20e-3*0.1; V=45e-3; print('sisa mol',nH,'[H]',nH/V,'pH',-L(nH/V))
nOH=30e-3*0.1-25e-3*0.1; V=55e-3; print('kelebihan OH',nOH/V,'pH',14+L(nOH/V))
