"""Python 3.10+, SymPy. Static joint consistency, with both pair covers enforced."""
from pathlib import Path
import runpy
import sympy as s
from itertools import product
from collections import Counter
from contextlib import redirect_stdout
from io import StringIO
if not __debug__:
    raise RuntimeError("Assertions required")
with redirect_stdout(StringIO()):
    previous=runpy.run_path(str(Path(__file__).resolve().parents[1]/"kl_mutual_cover"/"check.py"))
    audit,a=previous["audit"],previous["a"]
counts=Counter()
for _,p in a['shapes'](7):
    rows,covers,tight,C=audit(p)
    d=len(tight)
    triples=[(x,y,z) for x,y in tight for w,z in tight if w==y]
    assert len(triples)==d and all(x==z for x,y,z in triples)
    assert all(len({t[k] for t in triples})==d for k in range(3))
    assert all(a['factor'](p,t,t)['steps']==[] for t in triples)
    counts.update(trees=1,independent=d*d,joint=d,unchanged=d)
    if p==(-1,0,0,1,2):
        print('fork',d*d,'independent',d,'joint')
print(dict(counts))
# Leaf bits. Root is implicit in all three rows.
bits=list(product((0,1),repeat=3))
rows,covers,tight,C=audit((-1,0))
row=lambda b:(0,1) if b else (0,)
valid=[t for t in bits if all((row(t[k]),row(t[k+1])) in covers for k in (0,1))]
print('pair covers',valid)
assert valid==[(0,1,0),(0,1,1),(1,0,1),(1,1,0),(1,1,1)]
def ket(word):
    return s.eye(8)[:,int(word,2)]
def reduce_to(M,keep):
    rest=[k for k in range(3) if k not in keep]
    index=lambda t,S:tuple(t[i] for i in S)
    sub=list(product((0,1),repeat=len(keep)))
    out=s.zeros(len(sub))
    for i,u in enumerate(bits):
        for j,v in enumerate(bits):
            if index(u,rest)==index(v,rest):
                out[sub.index(index(u,keep)),sub.index(index(v,keep))]+=M[i,j]
    return out
L,R=ket('010'),ket('101')
plus,minus=[(L+sign*R)/s.sqrt(2) for sign in (1,-1)]
mix=(L*L.T+R*R.T)/2
assert plus.dot(minus)==0
for keep in ((0,1),(1,2),(0,2)):
    assert reduce_to(plus*plus.T,keep)==reduce_to(minus*minus.T,keep)==reduce_to(mix,keep)
print('orthogonal signs and incoherent mixture identical on all pairs')
# Every independent pair-label combination represented with no extra row.
U=s.Matrix.hstack(*(ket(str(x)+str(1-x*z)+str(z)) for x,z in product((0,1),repeat=2)))
assert U.T*U==s.eye(4)
P=s.diag(*[int(t in valid) for t in bits])
assert P*U==U
E=[s.diag(*[int(t[i]==t[i+1]) for t in bits]) for i in (0,1)]
D=P*(s.eye(8)-(s.eye(8)-E[0])*(s.eye(8)-E[1]))
assert (P-D).rank()==2
weights=[(U.T*e*U).trace()/4 for e in (D,*E)]
assert weights==[s.Rational(1,2),s.Rational(1,4),s.Rational(1,4)]
print('four distinct inputs, mean defect (union, left, right)',weights)
# Verify which off-diagonal terms survive and saturate the bound.
M=s.Matrix(8,8,lambda i,j:s.Symbol('m%d%d'%(i,j)))
assert reduce_to(P*M*P,(0,1))[1,2]==M[3,5]
assert reduce_to(P*M*P,(1,2))[1,2]==M[5,6]
q=s.symbols('q',real=True,nonnegative=True)
v=(R+q*(ket('011')+ket('110'))/s.sqrt(2))
rho=v*v.T/(1+q*q)
delta=(D*rho).trace()
c=[reduce_to(rho,k)[1,2] for k in ((0,1),(1,2))]
assert c[0]==c[1] and s.simplify(sum(t*t for t in c)-delta*(1-delta))==0
print('symmetric saturation for delta =',delta)
