"""CNFA exact bounded controls; only formal finite-QM comparisons."""
import sympy as S
from itertools import product
Q=S.Rational; I=S.I
def eq(a,b=0):
    d=a-b
    return all(S.simplify(x)==0 for x in d) if isinstance(d,S.MatrixBase) else S.simplify(d)==0
def simp(x):return S.simplify(x)
def ge(x):
    x=simp(x)
    assert x.is_nonnegative is not None, x
    return x.is_nonnegative
def rho(v):return v*v.H
def calc(c,d):
    eta=S.sqrt(d*(1-d)); delta=c*eta
    lo=(1-c)/(1-c*d); hi=1-(1-c)/(1-c*(1-d))
    assert eq((hi-lo)*(1-c*d)*(1-c*(1-d)),delta**2-(1-c)**2)
    return delta,lo,hi
# Matrix implementation independent of scalar Schur derivation.
u,s,y,t1,t2=[S.eye(5)[:,j] for j in range(5)]
U,V,Y,T1,T2,B1,B2=[S.eye(7)[:,j] for j in range(7)]
matrix=0; scalar=0; rejected=0
for d,c in product([Q(1,4),Q(1,2),Q(3,4)],[0,Q(1,2),Q(2,3),Q(3,4),Q(4,5),1]):
    c=S.sympify(c); delta,lo,hi=calc(c,d)
    r=S.sqrt(d)*u+S.sqrt(1-d)*s
    scalar+=1
    if c==0:
        assert eq(rho(t1)*rho(u),S.zeros(5)); continue
    if not ge(delta-(1-c)):
        assert not ge(hi-lo)
        # Saturation forces t diagonal at least 2(1-c), error budget at most delta.
        assert ge(2*(1-c)-((1-c)+delta)) and not eq(2*(1-c),1-c+delta)
        rejected+=1;continue
    assert ge(hi-lo)
    p=simp((lo+hi)/2)
    if c==1:p=Q(1,2)
    assert ge(p) and ge(1-p) and p!=0 and p!=1
    L=S.Matrix.hstack(U,V,Y,S.sqrt(p)*T1+S.sqrt(1-p)*B1,S.sqrt(p)*T2+S.sqrt(1-p)*B2)
    E=rho(U)+rho(T1)+rho(T2)
    assert eq(L.H*L,S.eye(5))
    assert eq(E*L*u,L*u) and eq(E*L*s,S.zeros(7,1)) and eq(E*L*y,S.zeros(7,1))
    assert not eq(E*L*L.H-L*L.H*E,S.zeros(7))
    CR=d*rho(U)+(1-d)*rho(V)+rho(T1)+rho(T2)+rho(B1)+rho(B2)
    R=rho(r)+rho(t1)+rho(t2)
    assert eq(L.H*CR*L-R,-S.sqrt(d*(1-d))*(u*s.H+s*u.H))
    for vec,plus,minus in [(t1,T1,B1),(t2,T2,B2),((t1+I*t2)/S.sqrt(2),(T1+I*T2)/S.sqrt(2),(B1+I*B2)/S.sqrt(2))]:
        a=S.sqrt(c)*r+S.sqrt(1-c)*vec
        ap=S.sqrt(c*d)*U+S.sqrt((1-c)/p)*plus
        am=S.sqrt(c*(1-d))*V+S.sqrt((1-c)/(1-p))*minus
        C=rho(ap)+rho(am)
        assert ge(1-(ap.H*ap)[0]) and ge(1-(am.H*am)[0]) and eq((ap.H*am)[0])
        assert eq(E*C-C*E,S.zeros(7))
        D=L.H*C*L-rho(a)
        assert eq(D,-delta*(u*s.H+s*u.H)+(1-c)*rho(vec))
        assert eq(D*u,-delta*s) and eq(D*s,-delta*u)
        assert ge(delta-(1-c))
        if c!=1:
            # compression of domination difference fails: Schur direction with t coefficient 1.
            B=L.H*(CR-C)*L
            v=vec+S.sqrt(c*d/(1-c))/d*u+S.sqrt(c*(1-d)/(1-c))/(1-d)*s
            assert eq((v.H*B*v)[0],-1)
        matrix+=1
# Original FCR Gram and rank; check two opposite phases and other nonreal rays.
W=S.Matrix([[1,Q(4,5),Q(1,2),Q(1,3),Q(1,3)],[Q(4,5),1,Q(2,5),Q(1,3),Q(1,3)],[Q(1,2),Q(2,5),1,Q(1,3),Q(1,3)],[Q(1,3),Q(1,3),Q(1,3),1,Q(1,9)],[Q(1,3),Q(1,3),Q(1,3),Q(1,9),1]])
A=W[:3,:3].applyfunc(S.sqrt); a=S.ones(3,1)/S.sqrt(3)
q=simp((a.H*A.inv()*a)[0]); assert eq(q,(13-4*S.sqrt(5)-2*S.sqrt(2))/3)
assert all(ge(A[:i,:i].det()) and not eq(A[:i,:i].det()) for i in range(1,4))
fcr=[]
for g in [I/3,-I/3,(3+4*I)/15,(3-4*I)/15,(-1+I*S.sqrt(99))/30,(-1-I*S.sqrt(99))/30]:
    assert eq(g*S.conjugate(g),Q(1,9))
    sch=S.Matrix([[1-q,g-q],[S.conjugate(g)-q,1-q]])
    assert ge(1-q) and not eq(1-q) and ge(sch.det()) and not eq(sch.det())
    G=A.row_join(a.row_join(a)).col_join(a.H.col_join(a.H).row_join(S.Matrix([[1,g],[S.conjugate(g),1]])))
    assert eq(G.multiply_elementwise(G.conjugate()),W)
    d=simp(sch.det()/Q(8,9)); c=simp(1/(3*q))
    # Rational radical inequality using squared expression, avoiding sign assumptions on square-root simplification.
    yes=ge(c*c*d*(1-d)-(1-c)**2)
    fcr.append(yes)
    # Derived singleton residual Gram (all three original rays in T), inner products retained.
    gram=A-q**-1*a*a.H
    assert eq(gram.det()) and eq(gram.diagonal(),S.ones(1,3)*(1-c))
    assert eq((gram*A.inv()*a),S.zeros(3,1))
assert fcr==[True,True,True,True,False,False],fcr
print("scalar fixtures",scalar,"strict lower-floor rejects",rejected,"exact matrix contexts",matrix)
print("FCR full-rank Gram",len(fcr),"attaining",sum(fcr),"strict gap",len(fcr)-sum(fcr))
print("common split, phase/exchange, aggregate calibration and dominance rejection PASS")
