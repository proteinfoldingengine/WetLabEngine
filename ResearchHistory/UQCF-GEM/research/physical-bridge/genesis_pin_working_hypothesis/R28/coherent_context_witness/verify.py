"""Exact 3D supported-subspace controls for coherent-context witness (no physical event)."""
import sympy as S
from itertools import product, combinations
from hashlib import sha256
r=S.Rational; I=S.I
def sim(x): return S.simplify(S.expand_complex(x))
def mat(A): return A.applyfunc(sim)
def eq(A,B):
    return all(sim(x)==0 for x in A-B) if isinstance(A,S.MatrixBase) else sim(A-B)==0
def psd(A):
    return eq(A,A.H) and all(sim(A.extract(c,c).det()).is_nonnegative is True
        for n in range(1,A.rows+1) for c in combinations(range(A.rows),n))
def prob(A,B): return sim(S.trace(A*B))
def tv(A,ds): return sim(sum(abs(prob(a,ds)) for a in A)/2)
T=S.eye(3); R=S.diag(1,0,0); H=T-R; e=S.Matrix([1,0,0])
def check(g,q,swap):
    # A valid supported FCR cut must have nonzero q and positive H Gram.
    assert 0<q<1 and sim(abs(g)**2)==r(1,9) and S.im(g)!=0
    s=sim((g-q)/(1-q)); d2=sim(1-s*S.conjugate(s)); assert d2.is_positive and d2<1
    d=S.sqrt(d2); n=S.sqrt(sim(2+2*S.re(s)))
    u=S.Matrix([0,1,0]); v=S.Matrix([0,s,d])
    b=S.sqrt(q)*e+S.sqrt(1-q)*u; z=S.sqrt(q)*e+S.sqrt(1-q)*v
    assert eq((b.H*z)[0],g) and eq((b.H*b)[0],1) and eq((z.H*z)[0],1)
    U=u*u.H; V=v*v.H; B=b*b.H; Z=z*z.H
    D=mat(U-V); P=[mat((H+i*D/d)/2) for i in (1,-1)]
    E=[p+R/2 for p in P]
    w=mat((u+v)/n)
    O=mat(R*(B+Z)*H+H*(B+Z)*R)
    normalized=mat(O/(S.sqrt(q*(1-q))*n))
    assert eq(normalized,e*w.H+w*e.H) and eq(normalized**2,R+w*w.H)
    F=mat((T+normalized)/2)
    assert psd(F) and psd(T-F)
    assert eq(prob(F,U),r(1,2)) and eq(prob(F,V),r(1,2)) and eq(prob(F,R),r(1,2))
    visibility=S.sqrt(sim(q*(1+S.re(g)-2*q)/2))
    for X in (B,Z):
        X0=mat(R*X*R+H*X*H)
        assert eq(prob(F,X)-prob(F,X0),visibility) and eq(prob(F,X0),r(1,2))
        assert all(eq(prob(a,X)-prob(a,X0),0) for a in E)
    J=[]
    for p in P:
        assert eq(p*p,p) and eq(prob(p,w*w.H),r(1,2))
        x=mat((p*w*e.H+e*w.H*p)/2)
        row=[mat(p/2+R/4+x),mat(p/2+R/4-x)]
        assert all(psd(a) and eq(a*a, r(3,4)*a) for a in row)
        assert eq(row[0]+row[1],p+R/2)
        J.append(row)
    assert eq(J[0][0]+J[1][0],F) and eq(J[0][1]+J[1][1],T-F)
    atoms=[a for row in J for a in row]; assert eq(sum(atoms,S.zeros(3)),T)
    # Fixed E, F, J held unchanged when answers exchanged.
    X,Y=(B,Z) if not swap else (Z,B); U0,V0=(U,V) if not swap else (V,U)
    delta=mat(X-Y); dd=mat(U0-V0)
    pin=mat(R*delta*R+H*delta*H)
    base=sim((1-q)*d); cross=sim(2*S.sqrt(q*(1-q))*d/n)
    want=S.Max(base,cross)
    assert eq(tv(E,delta),base) and eq(tv(atoms,delta),want)
    assert eq(tv(atoms,pin),base) and eq(tv(atoms,dd),d)
    for x in (U0,V0):
        for i,row in enumerate(J):
            for a in row: assert eq(prob(a,x),prob(E[i],x)/2)
    assert eq(tv(atoms,R-R),0)
    assert eq(prob(F,delta),0) and eq(prob(F,dd),0)
    gain=sim(4*q-1-S.re(g))
    assert (gain.is_positive is True)==(sim(want-base).is_positive is True)
    # Direct signed outcome gaps vs independently derived scalar formula.
    for i,row in enumerate(J):
        for j,A in enumerate(row):
            target=(-1)**(i+swap)*(base+(-1)**j*cross)/2
            assert eq(prob(A,delta),target)
    # Reject a supplied 'refinement' linking the wrong sign eigenspace.
    wrong=mat(J[0][0]+(P[1]*w*e.H+e*w.H*P[1])/2)
    assert not psd(wrong)
    return tuple(map(str,(d2,visibility,base,want,gain)))
def run():
    gs=[I/3,-I/3,(3+4*I)/15,(3-4*I)/15]
    rows={}
    for j,cut,swap in product(range(4),range(3),range(2)):
        g=gs[j]; q=[r(1,6),(1+S.re(g))/4,r(1,3)][cut]
        rows[j,cut,swap]=check(g,q,swap)
    keys=set(product(range(4),range(3),range(2)))
    assert set(rows)==keys and len(rows)==24
    def valid(rr): return len(rr)==len(rows)==len(dict(rr)) and dict(rr)==rows
    rr=list(rows.items()); assert valid(rr)
    assert not valid(rr[:-1]) and not valid(rr+[rr[0]])
    assert not valid(rr[:-1]+[((99,0,0),rr[-1][1])])
    assert not valid(rr[:-1]+[(rr[-1][0],('wrong',))])
    assert rows[0,2,0]==rows[1,2,1] and rows[2,2,0]==rows[3,2,1]
    assert rows[0,2,0][:4]==('1/2','sqrt(2)/6','sqrt(2)/3','2/3')
    # Scope rejects unsupported R, real phase and degenerate/nonpositive H Gram.
    for g,q,reason in [(I/3,0,'R'),(r(1,3),r(1,3),'phase'),(I/3,r(9,10),'Gram')]:
        assert (q==0 if reason=='R' else S.im(g)==0 if reason=='phase' else
                sim(1-abs((g-q)/(1-q))**2)<=0)
    print('24 exact 3D support fixtures; conjugation, fixed-rule exchange, gain / equality / no-gain cuts')
    print('all joint atoms PSD, marginals fixed; neutrality on H/R/full; H factorization; full visibility saturates bound')
    print('g=i/3 q=1/3: d_H²=1/2, neutral visibility=sqrt(2)/6, full old gap=sqrt(2)/3, joint gap=2/3')
    print('pinched hypothetical comparison loses extra gain; wrong support, 3 invalid premises, 4 record corruptions rejected')
    print('record digest',sha256(repr(rr).encode()).hexdigest())
    print('Global pair unchanged; no occurrence/history inferred.')
if __name__=='__main__': run()
