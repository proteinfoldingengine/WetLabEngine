"""Interval corroboration of the two ref303 diagnostic magnitudes."""
from mpmath import iv

iv.dps = 75
one, two, eight = (iv.mpf(i) for i in (1,2,8))
l, k = one/3, iv.sqrt(eight)/3
p, q = one/12+two*iv.sqrt(two)/9, one/4
s, t = iv.sqrt(one-p*p), iv.sqrt(one-q*q)
c, d = l*p/(k*s), l*q/(k*t)
r, upper = q/(k*s), p/(k*t)
square = c*c+d*d
f = (square+r*r-upper*upper)/(two*square)
g = iv.sqrt(r*r/square-f*f)
al, be = -c+f*c+g*d, f*d-g*c
x = al*al+be*be
delta = l*k*(p*s+q*t)*(al-be)
br = l*l*(one+p*p+q*q)+delta
bi = -delta-k*k*(s*s+t*t)*x
norm = iv.sqrt(br*br+bi*bi)
a, n = br-8*bi, bi+8*br
h, j = a/norm, n/norm
length = 9*norm/2
axis = iv.sqrt((h+length)**2+j*j)-length
barrier = (two/3)*n*n/(iv.sqrt(iv.mpf(65))*norm+a)
drop = (65-axis*axis)/81
unit = iv.mpf(1000000)
assert iv.mpf(149657)/unit < barrier < iv.mpf(149658)/unit
assert iv.mpf(21764)/unit < drop < iv.mpf(21765)/unit
print("PASS interval brackets: cubic rise (149657,149658)/10^6; outer-fidelity decrease (21764,21765)/10^6")
