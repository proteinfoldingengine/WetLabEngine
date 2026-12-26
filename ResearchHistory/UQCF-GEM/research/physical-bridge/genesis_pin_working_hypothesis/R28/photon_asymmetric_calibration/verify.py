from fractions import Fraction as Q

h, q, mu, g2 = map(Q, (".150", ".771", ".561", ".086"))
nu = g2 * mu * mu
k = h*(1-q)/((1-h)*q)
L = mu-nu
H = (1-mu+nu/2,L,nu/2)

def compute(masses, values):
    assert sum(masses)==1 and min(masses)>=0
    return sum(x*y for x,y in zip(masses,values,strict=True))

def observed_q(rate, other_rate):
    return h*rate/(h*rate+(1-h)*other_rate)

assert compute(H,(0,1,2))==mu and compute(H,(0,0,2))==nu
a = Q(1,4)
for bg in [Q(0),Q(1,25)]:
    rate = compute(H,(bg,bg+a,bg+2*a))
    assert rate==bg+a*mu
    T = k*rate
    threshold = T/L
    print("background", bg, "b/a threshold", threshold/a, f"{float(threshold/a):.12f}")
    for b in [T/2, threshold*Q(9,10), threshold, threshold*Q(11,10), a/10, a]:
        s = min(Q(1),T/b)
        c1 = T if s==1 else b
        assert b<=c1<=1 and observed_q(rate,s*c1)==q
        assert (L-s>0)==(b>threshold)
        if b<=threshold:
            assert T/L>=b and observed_q(rate,compute(H,(0,T/L,0)))==q
    print("difference at b/a=1/10", L-T/(a/10), f"{float(L-T/(a/10)):.12f}")
assert L-k*mu==Q(64832018229,128500000000)
print("sharp branch, saturation, equal-law silence and common-response limit verified")

# This dimensionless control exercises T>L in the identical-law proof.
other_H = (Q(1,2),Q(0),Q(1,2))
A = compute(other_H,(Q(1,5),Q(3,5),Q(1)))
T = k*A
assert T>0 and observed_q(A,compute(other_H,(T,1,T)))==q
print("zero L with nonzero click ratio admits identical number laws")
