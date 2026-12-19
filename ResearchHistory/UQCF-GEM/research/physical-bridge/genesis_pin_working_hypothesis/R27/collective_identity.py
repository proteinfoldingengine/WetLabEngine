"""Exact seven-ray identity and simultaneous volume checks. Use SymPy, assertions on."""
import contextlib,io
from itertools import combinations
import sympy as s
if not __debug__: raise RuntimeError("Enable assertions")
with contextlib.redirect_stdout(io.StringIO()):
    from cycle_weakening import G,C,L,t,outer,M,S,K
R=s.Rational
indices=range(7)
relation=s.Matrix([36]*4+[-10,-3,-131])
assert outer.nullspace()==[-relation/131] and sum(relation)==0
P=outer[:,:4]*s.ones(4,1)/4
assert P==outer[:,4:]*s.Matrix([10,3,131])/144
print("Unique normalized disjoint mixture weights:",list(relation/144))
# Canonical mixture is positive definite in physical coordinates.
D=s.diag(10,3,131)
k=s.sqrt(R(3,131))
U=M.T*(S+s.I*t*K)*M
N=s.diag(*[1/s.sqrt(l) for l in L[4:]])
U=s.simplify(N*U*N)
assert U[0,1]==U[0,2]==0 and s.simplify(abs(U[1,2].coeff(t))**2)==k**2
det0=R(10*3*131,144**3)
d=s.factor((D*U/144).det())
assert s.simplify(d-det0*(1-k**2*t**2))==0
print("Canonical state determinant:",d,"archive",d.subs(t,1),"real endpoint",d.subs(t,0))
lam=s.symbols("lambda")
assert s.expand((D*U).charpoly(lam).as_expr()-(lam-10)*((lam-3)*(lam-131)-9*t**2))==0
print("Scaled eigenvalues: 10, 67 +/- sqrt(4096+9t^2)")
# Every dependent triple stays zero, all 29 nonzero squared volumes expand.
counts=[0]*3
for J in combinations(indices,3):
    dJ=s.factor(G.extract(J,J).det()/s.prod(L[j] for j in J))
    if dJ==0:
        counts[0]+=1
        continue
    assert dJ.subs(t,1)>0 and s.simplify(dJ/dJ.subs(t,1)-(131-3*t*t)/128)==0
    counts[1]+=1
    counts[2]+=int(set(J)<=set(range(4)))
assert counts==[6,29,4]
print("Dependent triples, expanding triples, expanding original triples",counts)
# Spectral preservation despite redistribution of the three overlap squares.
a,b,c=s.symbols('a b c', real=True)
V=s.Matrix([[1,s.I*a,s.I*b],[-s.I*a,1,s.I*c],[-s.I*b,-s.I*c,1]])
delta=a*a+b*b+c*c
weighted=30*a*a+1310*b*b+393*c*c
assert s.expand((D*V).det()-D.det()*(1-delta))==0
assert s.expand(((D*V)**2).trace()-(D**2).trace()-2*weighted)==0
u=s.symbols('u', nonnegative=True)
sq={a*a:917*u,b*b:363*u,c*c:k**2-1280*u}
assert s.expand(delta.subs(sq)-k**2)==s.expand(weighted.subs(sq)-393*k**2)==0
example=V.subs({a:s.sqrt(917*k**2/1280),b:s.sqrt(363*k**2/1280),c:0})
assert (D*example).charpoly(lam)==(D*U.subs(t,1)).charpoly(lam)
print("Isospectral control with original 56 overlap removed: PASS")
# Fixing only purity permits expansion.
pur=V.subs({a:0,b:s.sqrt(393*k**2/1310),c:0})
assert s.simplify(((D*pur)**2).trace()-((D*U.subs(t,1))**2).trace())==0
assert (D*pur).det()>(D*U.subs(t,1)).det()
print("Equal purity expansion factor",s.factor((D*pur).det()/(D*U.subs(t,1)).det()))
print("PASS")
