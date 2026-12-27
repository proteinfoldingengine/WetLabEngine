"""Exact Gram certification. Run with Python 3 and SymPy, assertions on."""
from sympy import Matrix as M, Rational as Q, I, eye, sqrt, expand, symbols, simplify
from itertools import combinations
assert __debug__
r = sqrt(65)
p, s = (13+r)/26, (13-r)/12
u = 2/(9*s)
v = 1-s-u
c = [1, (7+3*I*sqrt(39))/20, (-5-I*sqrt(39))/8]
assert 0 < p < 1 and Q(1,3) < s < Q(1,2) and u > 0 and v > 0
assert expand(p*s) == Q(1,3) and expand(p*(1-p)) == Q(2,13)
assert sum(a*b for a,b in zip([2,5,6],c)) == 0
W = M([[1,Q(4,5),Q(1,2),Q(1,3),Q(1,3)],
       [Q(4,5),1,Q(2,5),Q(1,3),Q(1,3)],
       [Q(1,2),Q(2,5),1,Q(1,3),Q(1,3)],
       [Q(1,3),Q(1,3),Q(1,3),1,Q(1,9)],
       [Q(1,3),Q(1,3),Q(1,3),Q(1,9),1]])
assert W.det() == Q(128,675)
assert W*M([4,10,12,21,21]) == 32*M.ones(5,1)
assert Q(68,21) < 4 and Q(5,21) == (1-3*Q(21,68))/Q(21,68)
x = symbols("x", real=True)
e = (1-Q(8,17))/2
assert e-Q(1,4)==Q(1,68)
L = Q(7,34)+e*x*x-2*x*(e-3*Q(1,68)+x/68)
assert expand(L-(7+8*x*x-15*x)/34)==0
assert L.diff(x,2)>0 and L.diff(x).subs(x,Q(5,21))<0
assert L.subs(x,Q(5,21))-W[3,4]==Q(23,7497)
print("Lower bound: unique tie, dimension bound and excess 23/7497 checked.")
# Form Gram entries from the row contributions, without a spectral tolerance.
t = symbols("t", positive=True)
for d in [3,4]:
    G = eye(5)
    for j,k in combinations(range(3),2):
        G[j,k] = expand(p+(1-p)*c[j].conjugate()*c[k])
    for j in range(3):
        for k in [3,4]:
            G[j,k] = sqrt(3)/3
    if d == 3:
        G[3,4] = simplify(s+v-u)-2*I*sqrt(simplify(v*u))
    else:
        G[3,4] = expand(s+(Q(2,3)-s)-Q(1,3))
    for j,k in combinations(range(5),2):
        G[k,j] = G[j,k].conjugate()
    assert (G.multiply_elementwise(G.conjugate())-W).applyfunc(simplify).is_zero_matrix
    # Nonzero minor and the coordinate construction give exact occupied rank.
    ind = [0,1,3] if d==3 else [0,1,3,4]
    assert simplify(G.extract(ind,ind).det())>0
    D = M.diag(2,5,6,t,t)
    H = G
    moments = []
    for k in range(d):
        a = [expand(H[j,j]) for j in range(5)]
        assert a[0]==a[1]==a[2] and a[3]==a[4]
        moments.append(a)
        H = (H*D*G).applyfunc(expand)
    assert expand(moments[1][0]-moments[1][3]-(42-4*t)/9)==0
    gap = simplify((moments[2][0]-moments[2][3]).subs(t,Q(21,2))/34**2)
    assert gap != 0 and gap.is_zero is False
    print("Rank",d,"all 10 overlaps and moments 0.."+str(d-1),
          "pass; normalized second-moment gap at tie:",gap)
    bad = W*M([3,5,6,1,1])
    assert bad[0]!=bad[1] and bad[1]!=bad[2]
# Positive Gram completion: leading 3 minors and Schur spectrum.
G = W.applyfunc(sqrt)
assert [simplify(G[:i,:i].det()) for i in (1,2,3)]==[1,Q(1,5),Q(1,10)]
n = (13-4*sqrt(5)-2*sqrt(2))/3
assert n < Q(2,3)
S = G[3:,3:]-G[3:,:3]*G[:3,:3].inv()*G[:3,3:]
assert (S-2*eye(2)/3-(Q(1,3)-n)*M.ones(2)).applyfunc(simplify).is_zero_matrix
assert len(set(W*M.ones(5,1)))==4
assert G.extract([0,1,2,4,3],[0,1,2,4,3])==G
print("Rank 5: positive Gram, swap and 4 row sums checked. Perturbation rejected.")
