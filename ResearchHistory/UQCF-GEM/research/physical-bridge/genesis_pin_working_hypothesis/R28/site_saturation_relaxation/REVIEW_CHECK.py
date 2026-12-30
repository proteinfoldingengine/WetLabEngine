"""Independent interval audit of the explicit site's peak departure."""
from mpmath import iv

iv.dps = 75
one, two = iv.mpf(1), iv.mpf(2)
l, k = one/3, iv.sqrt(iv.mpf(8))/3
p, q = one/12+two*iv.sqrt(two)/9, one/4
s, t = iv.sqrt(one-p*p), iv.sqrt(one-q*q)
c, d, lo, hi = l*p/(k*s), l*q/(k*t), q/(k*s), p/(k*t)
radius = c*c+d*d
f = (radius+lo*lo-hi*hi)/(two*radius)
g = iv.sqrt(lo*lo/radius-f*f)
a, b = -c+f*c+g*d, f*d-g*c
x = a*a+b*b
delta = l*k*(p*s+q*t)*(a-b)
br = l*l*(1+p*p+q*q)+delta
bi = -delta-k*k*(s*s+t*t)*x
g0 = p*q+s*t
# Direct real products for the two outer overlaps; beta = i alpha.
Q = p*q + (q*l+t*k*a)*(p*l+s*k*a) + t*s*k*k*b*b
Q += (q*l-t*k*b)*(p*l-s*k*b) + t*s*k*k*a*a
L = 2*g0+Q
N, A = bi+8*br, br-8*bi
E = (two/3)*N*N/(iv.sqrt(iv.mpf(65)*(br*br+bi*bi))+A)
eta = E/(3*(L+iv.sqrt(L*L-2*E/3)))
peak = eta*(2*g0-eta)
assert iv.mpf(21291017)/10**9 < peak < iv.mpf(21291018)/10**9
assert 1-8*x*br/(-bi) > iv.mpf(1)/6
print("PASS interval peak between 0.021291017 and 0.021291018, and Schur residual > 1/6")
