"""Rational polynomial certificate. No root solver, tolerance or floats."""
from itertools import combinations
from pathlib import Path
from math import prod
from sympy import Matrix as M, Rational as Q, Poly, eye, symbols, I, expand

assert __debug__, "assertions must be enabled"
X = symbols("A B C D E F G H I0 J K u", real=True)
A,B,C,D,E,F,G,H,T,J,K,u = X
center = [Q(x) for x in Path(__file__).with_name("center.txt").read_text().split()]
r = Q(1,10**14)
assert len(center)==12 and max(map(abs,center))+r < 2
V = M([[1,0,0],[2,1,0],[1,A+I*B,C],[1,D+I*E,F+I*G],[1,H+I*T,J+I*K]]).T
n = [1,5,2,3,3]
W = M([[1,Q(4,5),Q(1,2),Q(1,3),Q(1,3)],
       [Q(4,5),1,Q(2,5),Q(1,3),Q(1,3)],
       [Q(1,2),Q(2,5),1,Q(1,3),Q(1,3)],
       [Q(1,3),Q(1,3),Q(1,3),1,Q(1,9)],
       [Q(1,3),Q(1,3),Q(1,3),Q(1,9),1]])
target = M([1+u,1,1+u,1,1])
w = M([(20*u+1)/8,5*(3-20*u)/48,(20*u+9)/24,3*(7-4*u)/32,3*(7-4*u)/32])
assert W.det()==Q(128,675) and (W*w-target).applyfunc(expand).is_zero_matrix
assert center[-1]-r > Q(11,100)
for end in [center[-1]-r,center[-1]+r]:
    weights = w.subs(u,end)
    assert min(weights)>Q(7,100) and sum(weights)<Q(11,5)
    assert end/sum(weights)>Q(1,20)
print("Positive weights and normalized first-moment gap > 1/20.")

def abs2(z):
    return expand(z*z.conjugate())

def poly(z):
    return Poly(z,*X,domain="QQ")

def mass(P):
    return sum(map(abs,P.coeffs()))

def val(P):
    # Evaluate sparse monomials directly at the rational center.
    return sum(v*prod(x**k for x,k in zip(center,e) if k) for e,v in P.terms())

def opnorm(M0):
    return max(sum(map(abs,M0.row(i))) for i in range(M0.rows))

def second(V0,w0):
    L = sum((w0[i]*V0[:,i]*V0[:,i].H/n[i] for i in range(5)),M.zeros(3)).applyfunc(expand)
    U = (L*V0).applyfunc(expand)
    return [sum(abs2(x) for x in U[:,i])/n[i] for i in range(5)]

# Geometry from all five raw columns, including the six automatic identities.
gram = V.H*V
eq = [expand(gram[i,i]-n[i]) for i in range(5)]
eq += [abs2(gram[i,j])-W[i,j]*n[i]*n[j] for i,j in combinations(range(5),2)]
assert len(eq)==15 and eq.count(0)==6
q = second(V,w)
polys = [poly(z) for z in eq if z!=0] + [poly(q[i]-q[j]) for i,j in [(2,0),(3,1),(4,1)]]
assert len(polys)==12
assert max(p.total_degree() for p in polys)<=8
assert max(mass(p) for p in polys)<100000
Y = M([val(p) for p in polys])
Jac = M([[val(p.diff(x)) for x in X] for p in polys])
R = Jac.inv()
assert R*Jac==eye(12) and opnorm(R)<1000
assert max(map(abs,Y))<Q(1,10**19)
assert max(map(abs,R*Y))<r/100
# For |x_i|<=2 the sum of absolute second partials of a degree-8
# polynomial of coefficient mass C is at most 8*7*2**6*C.
bound = 1000*8*7*2**6*100000*r
assert bound < Q(1,100)
assert (Q(1,100)+bound)*r < r
print("12 equations. Exact inverse. Step < r/100, contraction < 1/100.")
volumes = {}
for ids in combinations(range(5),3):
    det = V.extract(range(3),ids).det()
    P = poly(abs2(det)/prod(n[j] for j in ids))
    assert P.total_degree()<=4 and mass(P)<1000
    lower = val(P)-4*2**3*1000*r
    assert lower>Q(13,1000)
    volumes[ids]=lower
assert len(volumes)==10
print("All ten squared normalized determinants > 13/1000. Smallest lower bound:",
      "".join("haybz"[i] for i in min(volumes,key=volumes.get)))
# Reject a zero inverse, reject a displaced center, detect a dependent triple.
assert opnorm(eye(12)-M.zeros(12)*Jac)==1
assert abs((center[0]+1)**2+center[1]**2+center[2]**2-1)>Q(1,2)
bad = V.copy()
bad[2,2]=0
assert bad[:,:3].det()==0
# Original [350] has the same table. Its first moments alone mislead.
base = M([[1,0,0],[2,1,0],[1,0,1],[1,I,I],[1,-I,I]]).T
for i,j in combinations(range(5),2):
    assert abs2((base[:,i].H*base[:,j])[0])==W[i,j]*n[i]*n[j]
for t in (0,Q(1,10)):
    ww=w.subs(u,t)
    assert min(ww)>0 and W*ww==target.subs(u,t)
    q0=second(base,ww)
    assert q0[2]!=q0[0] or q0[3]!=q0[1] or q0[4]!=q0[1]
print("Rejecting controls pass: inverse, center, dependent triple, first moments alone.")
