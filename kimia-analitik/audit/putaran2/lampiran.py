"""Uji isi Lampiran A.2 dan F.1–F.5. Hanya membaca naskah, tidak mengimpor skrip penyusun."""
import re,csv
from math import *
from scipy.stats import t,norm,chi2,f
from pathlib import Path
P=Path(__file__).resolve().parent
L=P.parents[1]/'lampiran'
def rows(s):
 return [[x.strip() for x in l.strip('|').split('|')] for l in s.splitlines() if l.startswith('|') and '---' not in l]
def num(s):return inf if s=='∞' else float(s.replace(',','.').rstrip('% '))
out=[]
def check(tab,row,col,key,v):
 tol=.5000001*10**(-len(key.split(',')[-1]))
 ok=abs(num(key)-v)<tol
 out.append([tab,row,col,key,str(round(v,9)).replace('.',','),'sesuai' if ok else 'periksa'])
 if not ok:print(out[-1])
A,B=(L/'a-massa.md').read_text().split('\nTabel A.2')
M={row[j]:num(row[j+2]) for row in rows(A)[1:] for j in (1,5)}
def mass(s):
 parts=s.translate(str.maketrans('₀₁₂₃₄₅₆₇₈₉','0123456789')).split(' (')[0].replace('Na2H2EDTA','Na2C10H14N2O8').split('·')
 def parse(p):
  tokens=re.findall(r'[A-Z][a-z]?|[0-9]+|[()]',p)
  assert ''.join(tokens)==p
  def factor():return int(tokens.pop(0)) if tokens and tokens[0].isdigit() else 1
  def seq():
   x=0
   while tokens:
    u=tokens.pop(0)
    if u==')':break
    x+=(seq() if u=='(' else M[u])*factor()
   return x
  return factor()*seq()
 return sum(map(parse,parts))
for a,k in rows(B)[1:]:check('A.2',a,'g/mol',k,mass(a))
def exp(s):
 m,p=s.split(' × 10')
 return num(m)*10**int(p.translate(str.maketrans('⁻⁰¹²³⁴⁵⁶⁷⁸⁹','-0123456789')))
for line in rows((L/'b-ksp.md').read_text())[1:]:
 for j in (0,3):
  a,k,pk=line[j:j+3]
  if a: check('B.1',a,'pKsp',pk,-log10(exp(k)))
for a,m,pk,k in rows((L/'c-ka.md').read_text().split('\nTabel C.2')[0])[1:]:
 if k=='—':continue
 x=pk.split(' (')[0].replace(' dan ','; ').split('; ')
 y=k.split(' (')[0].replace(' dan ','; ').split('; ')
 assert len(x)==len(y)
 for j,(aa,bb) in enumerate(zip(x,y),1):
  if 'H₂S' in m and j==2: check('C.1',a,j,aa,-log10(exp(bb)))
  else:
   coeff,expon=bb.split(' × 10')
   value=10**(-num(aa))
   check('C.1',a,'koefisien Ka'+str(j)+' × 10'+expon,coeff,value*num(coeff)/exp(bb))
for a,l,ks,b in rows((L/'d-kompleks.md').read_text().split('\nTabel D.2')[0])[1:]:
 check('D.1',a+' / '+l,'log β',b,sum(map(num,ks.split('; '))))
for row in rows((L/'e-potensial.md').read_text()):assert len(row)==2
Q=[[941,970,994],[765,829,926],[642,710,821],[560,625,740],[507,568,680],[468,526,634],[437,493,598],[412,466,568]]
for j,b in enumerate(re.split(r'^Tabel F\.\d ',(L/'f-statistika.md').read_text(),flags=re.M)[1:],1):
 head,*data=rows(b)
 for l in data:
  for start in ([0,4] if j==5 else [0]):
   n=num(l[start])
   for key,h in zip(l[start+1:start+4] if j==5 else l[1:],head[start+1:]):
    a=num(h)
    if j==1:v=(t.isf((1-a/100)/2,n) if isfinite(n) else norm.isf((1-a/100)/2))
    if j in (2,3):
     p=.05 if j==2 else .025
     if n==inf:v=1 if a==inf else chi2.isf(p,a)/a
     else:v=n/chi2.ppf(p,n) if a==inf else f.isf(p,a,n)
    if j==4:v=Q[int(n)-3][[90,95,99].index(a)]/1000
    if j==5:
     z=t.isf((1-a/100)/(2*n),n-2)
     v=(n-1)/sqrt(n)*z/sqrt(n-2+z*z)
    check('F.'+str(j),l[start],h,key,v)
from collections import Counter
print(Counter(l[0] for l in out))
with (P/'Lampiran.csv').open('w',encoding='utf-8-sig',newline='') as g:
 w=csv.writer(g);w.writerow(['Tabel','Baris','Kolom','Buku','Hitungan atau nilai rujukan','Pembulatan']);w.writerows(out)
assert all(x[-1]=='sesuai' for x in out)
