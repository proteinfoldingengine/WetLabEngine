"""Extra controls for exchange and real-structure conditions."""
from overlaps import *
e=q(1,10000)
r0=v+e
d=(L+M)*e/(4*k2*r0)
assert 0<d<r0
audit(rt(r0),rt(r0-d)+I*rt(d),2,'Equal magnitudes only',r0,r0)
F=k2*q(9,16)
G=L+M/4
p2=(G-rt(G**2-4*F*g*b))/(2*F)
assert p2>0
audit(rt(p2),rt(p2)/2,2,'Reality only',p2,p2/4)
