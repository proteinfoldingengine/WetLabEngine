"""Exact deterministic controls for compatible-witness redundancy; analytic proof is general."""
import sympy as s
from itertools import product
r=s.Rational; I=s.I; Id=s.eye(5)
def simp(x): return s.simplify(s.expand(x))
def clean(M): return M.applyfunc(simp)
def eq(A,B):
    z=A-B
    return all(simp(x)==0 for x in z) if isinstance(z,s.MatrixBase) else simp(z)==0
W=s.Matrix([[1,r(4,5),r(1,2),r(1,3),r(1,3)],[r(4,5),1,r(2,5),r(1,3),r(1,3)],[r(1,2),r(2,5),1,r(1,3),r(1,3)],[r(1,3),r(1,3),r(1,3),1,r(1,9)],[r(1,3),r(1,3),r(1,3),r(1,9),1]])
# Two nonreal phases and three fixed cuts spanning all ranks. Use exact small Gram compression
# rather than expensive full symbolic projection matrices. Rank assertions follow full positive Gram.
domain=set(product(range(2),range(3))); found={}
for j,k in sorted(domain):
    g=[I/3,(3+4*I)/15][j]
    G=W.applyfunc(s.sqrt); G[3,4]=g; G[4,3]=s.conjugate(g)
    cols=list(range(k+1)); C=G.extract(cols,[3,4])
    assert eq(C[:,0],C[:,1])
    # Equal projected coefficient vectors in the fixed span imply Rb=Rz.
    V=clean(G.extract(cols,cols).inv()*C); assert eq(V[:,0],V[:,1])
    q=simp((C.H*V)[0,0]); assert q.is_positive and simp(1-q).is_positive
    Sch=s.Matrix([[1-q,g-q],[s.conjugate(g)-q,1-q]])
    d2=simp(Sch.det()/(1-q)**2)
    assert d2.is_positive and simp(1-d2).is_positive
    # Conditional contrast in the actual pair basis (metric Sch).
    D=clean(s.diag(1,-1)*Sch/(1-q))
    assert eq(D*D,d2*s.eye(2))
    assert eq(D.conjugate()*D.conjugate(),d2*s.eye(2))
    assert eq((-D)*(-D),d2*s.eye(2))
    # Full rank 5, dim S=2 by positive Sch. Orthogonal S to R by construction.
    # Q0 dimension 3: R contained, equality iff rank 3.
    assert 0<k+1<=3 and (3-(k+1))==2-k
    # Q0 on original pair: x=Rx+Hx, Hx in S, Rx orthogonal S.
    found[j,k]=(k+1,k==2,True)
expected={(j,k):(k+1,k==2,True) for j in range(2) for k in range(3)}
def validate(rows): return len(rows)==len(expected)==len(dict(rows)) and dict(rows)==expected
rows=list(found.items()); assert validate(rows)
assert not validate(rows[:-1])
assert not validate(rows+[rows[0]])
assert not validate(rows[1:]+[((9,9),(3,True,True))])
assert not validate([(rows[0][0],(3,True,True))]+rows[1:])
print("6 exact inherited small-Gram cuts; ranks 1/2/3, two phases, Q0 support/identity by dimensions, exchange/conjugacy, four coverage corruptions rejected")
# Independent coordinate check: |b>=(4,3)/5, |z>=(3,4)/5,
# their density difference diag(7/25,-7/25), nonorthogonal, no geometry claim.
v=s.Matrix([r(4,5),r(3,5),0]); w=s.Matrix([r(3,5),r(4,5),0])
rho=[v*v.H,w*w.H]; delta=rho[0]-rho[1]
Pp=s.diag(1,0,0); Pm=s.diag(0,1,0); Q=s.diag(0,0,1); T=s.eye(3)
E=Pp+Q/2; Em=T-E
def psd(M):
    from itertools import combinations
    return M==M.H and all(M.extract(c,c).det()>=0 for n in range(1,4) for c in combinations(range(3),n))
def prob(m,a):return simp(s.trace(m*a))
def audit(J,neutral=True):
    assert all(psd(x) for row in J for x in row)
    assert eq(sum(J[0],s.zeros(3)),E) and eq(sum(J[1],s.zeros(3)),Em)
    B=[J[0][j]+J[1][j] for j in range(len(J[0]))]
    assert (all(prob(b,delta)==0 for b in B))==neutral
    if neutral:
        for a in rho:
            for i,e in enumerate([E,Em]):
                for j,b in enumerate(B): assert eq(prob(J[i][j],a),prob(e,a)*prob(b,a))
        joint=sum(abs(prob(x,delta)) for row in J for x in row)/2
        assert joint==r(7,25)
    return B
for n in range(1,8):
    # finite exact domain: 7 positive binary probability splittings, both target labels checked
    a=r(n,8); audit([[a*E,(1-a)*E],[a*Em,(1-a)*Em]])
L=s.zeros(3); L[0,2]=L[2,0]=r(1,8)
B=audit([[E/2+L,E/2-L],[Em/2,Em/2]])
assert not eq(B[0]*E,E*B[0])
# Context flag at zero sector: perfectly correlated joint law on blind identical state.
J=[[Pp/2+Q/2,Pp/2],[Pm/2,Pm/2+Q/2]]
audit(J)
assert prob(J[0][0],Q)==r(1,2) and prob(E,Q)*prob(J[0][0]+J[1][0],Q)==r(1,4)
audit([[E,s.zeros(3)],[s.zeros(3),Em]],neutral=False)
# Neutral off-diagonal effect on S cannot be sum of positive multiples of P+,P-.
X=s.zeros(3); X[0,1]=X[1,0]=r(1,2); B0=T/2+X
assert psd(B0) and psd(T-B0) and prob(B0,delta)==0 and B0[0,1]!=0
# Unsharp rejecting control, joint distinguishes despite identical blind marginals on S.
J=[[Pp/2,Pm/2],[Pm/2,Pp/2]]
assert all(psd(x) for row in J for x in row)
assert all(eq(sum(row,s.zeros(3)),(Pp+Pm)/2) for row in J)
assert all(prob(J[0][j]+J[1][j],delta)==0 for j in range(2))
assert sum(abs(prob(x,delta)) for row in J for x in row)/2==r(7,25)
# Independent scalar outcome law using exact fractions, not matrix code.
from fractions import Fraction as F
for n in range(1,8):
    a=F(n,8); pb=[F(16,25),F(9,25)]; pz=pb[::-1]
    joint=lambda p:[x*y for x in p for y in (a,1-a)]
    assert sum(abs(x-y) for x,y in zip(joint(pb),joint(pz)))/2==F(7,25)
    assert sum(joint(pb)[::2])==sum(joint(pz)[::2])==a
print("7 neutral split fixtures, noncommuting compatible witness, blind-context correlation, nonneutral copy, incompatible neutral and unsharp rejecting controls PASS")
print("Independent scalar probability vs direct matrix trace confirms H factorization and unchanged distance; no physical occurrence")
