"""Exact proof controls, no random draws. Python 3.12/SymPy 1.14.
The spectrum proof supports arbitrary finite dimension; the direct density
construction uses 4 ordinary qubit factors. PR365 specimens separately checked.
"""
from itertools import product, combinations, permutations
from collections import Counter
from fractions import Fraction as Q
from math import prod
import contextlib, io
import sympy as sp
assert __debug__
ROOT=((1,0),(0,1),(-1,0),(0,-1))
def add(a,b): return (a[0]+b[0],a[1]+b[1])
def mul(a,r): return (a[0]*r,a[1]*r)
def div(a,r): return (Q(a[0],r),Q(a[1],r))
def conj(a): return a[0],-a[1]
def law4(pair):
    # All exponents mod 4; the 4th exponent is solved, not sampled.
    signs=tuple(1 if i in pair else -1 for i in range(4))
    return Counter(tuple(t)+((-sum(s*x for s,x in zip(signs,t))*signs[3])%4,)
                   for t in product(range(4),repeat=3))
def marginal(law,idx):
    out=Counter()
    for a,w in law.items(): out[tuple(a[i] for i in idx)]+=w
    return out
def moment(law,exps):
    out=(0,0)
    for a,w in law.items(): out=add(out,mul(ROOT[sum(x*y for x,y in zip(a,exps))%4],w))
    return div(out,sum(law.values()))
def bitvec(n): return list(product((0,1),repeat=n))
def opposite(b): return tuple(1-i for i in b)
def delta_formula(law,n):
    # Proof prediction: only complementary bit patterns; all phases counted.
    bits=bitvec(n)
    return [[div(moment(law,tuple(x-y for x,y in zip(b,c))),2**(n-1))
             if c==opposite(b) else (Q(0),Q(0)) for c in bits] for b in bits]
def direct(law,n):
    # Independent direct sum of all valid pure +/- product density matrices.
    # Each amplitude is 2^(-n/2) times an exact Gaussian root.
    bits=bitvec(n); N=len(bits)
    accum=[[[ (0,0) for _ in bits] for _ in bits] for _ in range(2)]
    for phase,weight in law.items():
        for sign in bits:
            side=sum(sign)%2
            amp=[sum(bi*(ai+2*si) for bi,ai,si in zip(b,phase,sign))%4 for b in bits]
            for i,j in product(range(N),repeat=2):
                accum[side][i][j]=add(accum[side][i][j],mul(ROOT[(amp[i]-amp[j])%4],weight))
    denominator=N*2**(n-1)*sum(law.values())
    a,b=[[[div(v,denominator) for v in row] for row in mat] for mat in accum]
    assert sum(a[i][i][0] for i in range(N))==sum(b[i][i][0] for i in range(N))==1
    return [[add(x,mul(y,-1)) for x,y in zip(rowa,rowb)] for rowa,rowb in zip(a,b)]
def projected(D,k):
    return [[v if sum(b)==sum(c)==k else (Q(0),Q(0)) for v,c in zip(row,bitvec(4))]
            for row,b in zip(D,bitvec(4))]
def as_matrix(D):
    return sp.Matrix([[sp.Rational(x)+sp.I*sp.Rational(y) for x,y in row] for row in D])
def gap(D):
    A=as_matrix(D)
    return sp.simplify(sum(abs(x)*m for x,m in A.eigenvals().items())/2)
def partial_gap_zero(D,n):
    bits=bitvec(n)
    for k in range(n):
        # partial trace over factor k, independently checked.
        for b,c in product(bitvec(n-1),repeat=2):
            ix=lambda v,t:bits.index(v[:k]+(t,)+v[k:])
            assert add(D[ix(b,0)][ix(c,0)],D[ix(b,1)][ix(c,1)])==(0,0)
def check_marginals(law):
    for idx in combinations(range(4),3):
        actual=marginal(law,idx)
        assert len(actual)==64 and set(actual.values())=={sum(law.values())//64}
    for i,j in combinations(range(4),2):
        exps=[0]*4;exps[i]=1;exps[j]=-1
        assert moment(law,exps)==(0,0)
    assert all(law[tuple((a+1)%4 for a in key)]==v for key,v in law.items())
pairs=[(0,1),(0,2),(0,3)]
laws=[law4(p) for p in pairs]
sym=sum(laws,Counter())
ind=Counter(product(range(4),repeat=4))
for law in [*laws,sym,ind]: check_marginals(law)
for pi in permutations(range(4)):
    assert Counter({tuple(a[i] for i in pi):v for a,v in sym.items()})==sym
print("matched phase laws: all 4 triple marginals and 6 pair moments equal; symmetrized law invariant under all 24 permutations")
for label,law,rank,expected in [("quartet",(laws[0]),2,Q(1,8)),("symmetric quartet",sym,6,Q(1,8)),("independent",ind,0,Q(0))]:
    D=direct(law,4)
    assert D==delta_formula(law,4)==projected(D,2)
    partial_gap_zero(D,4)
    assert as_matrix(D).rank()==rank and gap(D)==expected
    print(label,": exact direct parity gap",gap(D),"rank",rank)
    if label=="symmetric quartet":
        # All three complementary balanced pairs have eigenvalues +/-1/24.
        assert as_matrix(D).eigenvals()=={sp.Rational(1,24):3,-sp.Rational(1,24):3,sp.Integer(0):10}
        Asym=as_matrix(D)
# A verifier for the permutation-invariant effect, not an inherited receiver.
bits=bitvec(4)
perms=((1,0,3,2),(2,3,0,1),(3,2,1,0))
T=sp.zeros(16)
for j,b in enumerate(bits):
    if sum(b)!=2: continue
    opponents=[tuple(b[i] for i in pi) for pi in perms if tuple(b[i] for i in pi)==opposite(b)]
    assert len(opponents)==2
    for c in opponents: T[bits.index(c),j]+=sp.Rational(1,2)
E=(sp.eye(16)+T)/2
assert E==E.H and set(E.eigenvals())=={sp.Integer(0),sp.Rational(1,2),sp.Integer(1)}
assert sp.trace(E*Asym)==sp.Rational(1,8)
for pi in permutations(range(4)):
    U=sp.zeros(16)
    for j,b in enumerate(bits): U[bits.index(tuple(b[i] for i in pi)),j]=1
    assert U*E==E*U
print("permutation-invariant effect saturates symmetric quartet gap; positive and <= I")
# n=1,3: continuous common charge projection kills all complementary parity terms.
# n=2: first relative phase moment 0 kills; correlated common phase survives.
for n in (1,2,3):
    l=Counter(product(range(4),repeat=n))
    D=direct(l,n); assert D==delta_formula(l,n); assert gap(D)==0
    if n%2:
        assert all(sum(b)!=sum(opposite(b)) for b in bitvec(n))
common2=Counter((a,a) for a in range(4))
assert gap(direct(common2,2))==sp.Rational(1,2)
# Deliberately failed/removed premises: one contrast zero, uncorrelated phase,
# invalid missing/substituted record in finite-law control, pair alignment.
assert gap(direct(ind,4))==0
bad=sym.copy(); bad.subtract({next(iter(sym)):1}); bad=+bad
assert any(len(set(marginal(bad,idx).values()))!=1 for idx in combinations(range(4),3))
bad=sym.copy(); keys=list(bad); bad[keys[0]]-=1; bad[keys[1]]+=1; bad=+bad
assert any(len(set(marginal(bad,idx).values()))!=1 for idx in combinations(range(4),3))
print("minimal full-parity order 4 under pair silence; missing/substituted phase-law rows rejected")
# Exact PR365 record contrast and source controls. Rebuild trace from Kraus legs,
# import frozen parent only to recover previously checked matched specimens.
with contextlib.redirect_stdout(io.StringIO()):
    import complete_receiver_phase as parent
p=lambda v:v*v.H
z,x,u=[sp.eye(3)[:,i] for i in range(3)]
P0,P1,P2=[sp.eye(3)-p(q)/(q.H*q)[0] for q in (z,z+x,z+x+u)]
K=[sp.eye(3)-P0,(sp.eye(3)-P1)*P0,(sp.eye(3)-P2)*P1*P0,
   (sp.eye(3)-P0)*P2*P1*P0,P0*P2*P1*P0]
assert sum((k.H*k for k in K),sp.zeros(3))==sp.eye(3)
f=sp.eye(5)[:,0]
def comp(B): return sp.Matrix(5,5,lambda i,j:sp.simplify(sp.trace(K[i]*B*K[j].H)))
for a in (1,sp.I):
    V=sp.eye(9)-p(parent.g)-p(parent.j)+a*parent.j*parent.g.H+sp.conjugate(a)*parent.g*parent.j.H
    B=parent.old(V*parent.W*parent.D*parent.W.H*V.H)
    X=comp(B); w=X*f
    assert (X-f*w.H-w*f.H).applyfunc(sp.simplify)==sp.zeros(5)
    assert sp.simplify((w.H*w)[0])==sp.Rational(49,176)
    assert sp.simplify(sp.trace(B*B)/2)==sp.Rational(49,88)
    assert sp.simplify((w.H*w)[0]**2/8)==sp.Rational(2401,247808)
assert comp(sp.zeros(3))==sp.zeros(5)
# Identity and pinched channels on cross-block source contrast.
b=x; B=z*b.H+b*z.H
assert sp.trace(B)==0 and p(z)*B*p(z)==sp.zeros(3) and P0*B*P0==sp.zeros(3)
assert sp.trace(p(z)*B*P0)==0
print("PR365 both matched completions: record quartet D = 2401/247808; source quartet D = 2401/61952")
print("stationary/identity, pinching, zero contrast and independent law are silent controls")
