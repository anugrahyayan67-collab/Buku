"""Saringan untuk persamaan tercetak, termasuk setengah reaksi. Panah narasi dan fragmen dicatat.
Semua teks dibaca dari naskah. Tidak mengambil koefisien dari kalkulator pembuat buku.
"""
import re,csv
from pathlib import Path
from collections import Counter
from fractions import Fraction as F
P=Path(__file__).resolve().parent
root=P.parents[1]
sub='₀₁₂₃₄₅₆₇₈₉'
sup='⁰¹²³⁴⁵⁶⁷⁸⁹⁺⁻'
digits='0123456789'
def norm(x):
 x=re.sub(r'\\(?:long)?rightarrow|\\to\b','→',x).replace(r'\rightleftharpoons','⇌').replace(r'\leftrightharpoons','⇌')
 x=re.sub(r'\\(?:text|mathrm)\{([^{}]+)\}',r'\1',x)
 x=re.sub(r'\^\{?(\d*[+-])\}?',lambda m:m[1].translate(str.maketrans(digits+'+-',sup)),x)
 x=re.sub(r'_\{?(\d+)\}?',lambda m:m[1].translate(str.maketrans(digits,sub)),x)
 x=x.replace('\\,','').replace('&',' ').replace('$',' ').replace('–','').replace('_(','(')
 x=re.sub(r'\s+',' ',x)
 return x
def molecule(spec):
 k=re.match(r'(\d+|½)?(.*)',spec)
 coeff=F(k[1] if k[1] and k[1]!='½' else '1/2' if k[1]=='½' else 1)
 spec=re.sub(r'\((?:aq|s|g|l|org)\)','',k[2])
 def atoms(term):
  term=term.translate(str.maketrans(sub,digits))
  tokens=re.findall(r'[A-Z][a-z]?|e|\d+|[()\[\]]|[⁰¹²³⁴⁵⁶⁷⁸⁹]*[⁺⁻]',term)
  assert ''.join(tokens)==term and tokens
  def mult():return int(tokens.pop(0)) if tokens and tokens[0].isdigit() else 1
  def seq(end=None):
   out=Counter()
   while tokens:
    t=tokens.pop(0)
    if t in ')]':
     assert t==end
     return out
    if t[-1] in '⁺⁻':
     out['muatan']+=(-1 if t[-1]=='⁻' else 1)*int(t[:-1].translate(str.maketrans(sup[:10],digits)) or 1);continue
    if t=='e':continue
    if t in '([':g=seq(')' if t=='(' else ']')
    else:
     assert t[0].isupper()
     g={t:1}
    n=mult()
    for a,v in g.items():out[a]+=v*n
   assert not end
   return out
  n=mult();v=seq()
  return {a:i*n*coeff for a,i in v.items()}
 result=Counter()
 for v in spec.split('·'):result.update(atoms(v))
 return result
def side(terms):
 g=Counter()
 for term in terms:g.update(molecule(term))
 return g
unit=r'(?:[0-9½]*[\[(]*[A-Ze][A-Za-z₀-₉⁰¹²³⁴⁵⁶⁷⁸⁹⁺⁻()\[\]·0-9]*)'
rx=unit+'(?: \\+ '+unit+')*'
out=[]
for folder in [*sorted(root.glob('bab??')),root/'lampiran']:
 files=sorted(folder.glob('[a-y]-*.md'))
 if folder.name!='lampiran':files.extend([folder/'_soal.txt',folder/'_akhir.md'])
 for p in files:
  for ix,original in enumerate(p.read_text().splitlines(),1):
   if not re.search(r'⇌|→|harpoon|rightarrow|\\to\b',original):continue
   t=norm(original)
   for point in re.finditer(r'[⇌→]',t):
    l=t[:point.start()].rstrip();r=t[point.end():].lstrip()
    al=re.search(rx+'$',l); ar=re.match(rx,r)
    label=l[-35:]+point[0]+r[:35]
    status='di luar pola'
    if al and ar:
     left,right=al[0],ar[0]
     label=left+' '+point[0]+' '+right
     try:
      g=side(left.split(' + '));g.subtract(side(right.split(' + ')))
      d={j:str(i) for j,i in g.items() if i}
      status='setara' if not d else str(d)
     except (AssertionError,ValueError):pass
    out.append([str(p.relative_to(root)),ix,label,status])
with (P/'Reaksi.csv').open('w',encoding='utf-8-sig',newline='') as f:
 w=csv.writer(f);w.writerow(['Sumber','Baris','Segmen yang dikenali','Uji atom dan muatan']);w.writerows(out)
print(len(out),'segmen',sum(row[-1]=='setara' for row in out),'setara')
for j,(p,i,t,result) in enumerate(out):
 if result.startswith('{'): print(j,p,i,t,result[:45])
