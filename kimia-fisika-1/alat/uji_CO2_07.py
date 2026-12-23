"""Uji tabel 4.8. Memerlukan CoolProp. Semua tekanan dalam bar."""
from CoolProp.CoolProp import PropsSI
import CoolProp
print('CoolProp',CoolProp.__version__)
R,Tc,pc,w,V=.08314,304.1,73.8,.22394,.5
assert abs(PropsSI('acentric','CO2')-w)<.000005
print('T/K  Acuan/bar  RK/bar  PR/bar  Galat RK/%  Galat PR/%')
for T,nom in zip((300,350,400),[(38.738,38.956,38.203),(49.254,48.839,48.561),(59.318,58.520,58.729)]):
 k=.37464+1.54226*w-.26992*w*w
 a,b=.45724*(R*Tc)**2/pc,.07780*R*Tc/pc
 PR=R*T/(V-b)-a*(1+k*(1-(T/Tc)**.5))**2/(V**2+2*V*b-b*b)
 a,b=.42748*R**2*Tc**2.5/pc,.08664*R*Tc/pc
 RK=R*T/(V-b)-a/T**.5/V/(V+b)
 p=PropsSI('P','Dmolar',1000/V,'T',T,'CO2')/1e5
 print(T,*(round(x,7) for x in [p,RK,PR,100*(RK/p-1),100*(PR/p-1)]))
 assert all(abs(x-y)<.0005 for x,y in zip((p,RK,PR),nom))
