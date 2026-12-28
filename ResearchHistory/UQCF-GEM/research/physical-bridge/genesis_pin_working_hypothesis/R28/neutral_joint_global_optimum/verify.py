"""Exact supported-space controls; fixed E and neutral joint effects, not enacted operations."""
import sympy as S
from itertools import product, combinations
from hashlib import sha256
from functools import lru_cache
r=S.Rational; I=S.I
@lru_cache(None)
def sim(x): return S.simplify(S.expand_complex(x))
def mat(x): return x.applyfunc(sim)
def eq(x,y):
    return all(sim(z)==0 for z in x-y) if isinstance(x,S.MatrixBase) else sim(x-y)==0
def psd(x):
    return eq(x,x.H) and all(sim(x.extract(c,c).det()).is_nonnegative is True
        for n in range(1,x.rows+1) for c in combinations(range(x.rows),n))
def tr(x,y): return sim(S.trace(x*y))
def tv(atoms,delta): return sim(sum(abs(tr(a,delta)) for a in atoms)/2)
Id=S.eye(3); R=S.diag(1,0,0); H=Id-R; e=Id[:,0]
def admissible(g,q): return 0<q<1 and S.im(g)!=0 and sim(1-abs((g-q)/(1-q))**2)>0
def check(g,q,swap):
    assert admissible(g,q)
    s=sim((g-q)/(1-q)); d=S.sqrt(sim(1-s*S.conjugate(s)))
    u=Id[:,1]; v=S.Matrix([0,s,d])
    b=S.sqrt(q)*e+S.sqrt(1-q)*u; z=S.sqrt(q)*e+S.sqrt(1-q)*v
    assert eq((b.H*z)[0],g) and eq((b.H*b)[0],1) and eq((z.H*z)[0],1)
    # Separate phase gauges: align each by its own R projection, then identify common r.
    bg=I*b; zg=-z
    assert eq(bg*(bg[0].conjugate()/abs(bg[0])),b)
    assert eq(zg*(zg[0].conjugate()/abs(zg[0])),z)
    B=b*b.H; Z=z*z.H; U=u*u.H; V=v*v.H
    h=u-v; m=S.sqrt(sim((h.H*h)[0])); n=S.sqrt(sim(((u+v).H*(u+v))[0]))
    D=mat(U-V); P=[mat((H+i*D/d)/2) for i in (1,-1)]
    E=[p+R/2 for p in P]
    A=sim((1-q)*d); sig=sim(S.sqrt(q*(1-q))*m); T=sim(S.sqrt(A*A+sig*sig))
    assert eq(T,S.sqrt(1-abs(g)**2)) and (T-A).is_positive
    a=[sim((1+j*A/T)/2) for j in (1,-1)]
    x=[sim(a[k]*(j*T-A)) for k,j in enumerate((1,-1))]
    beta=[sim(x[k]**2/(2*sig**2*a[k])) for k in range(2)]
    assert eq(sum(a),1) and eq(sum(x),0) and eq(sum(beta),r(1,2))
    def construct(P,h):
        J=[]
        for i,p in zip((1,-1),P):
            hi=mat(p*h); hh=sim((hi.H*hi)[0])
            assert eq(hh,m*m/2)
            row=[]
            for k in range(2):
                c=sim(i*x[k]/(2*S.sqrt(q*(1-q))*hh))
                row.append(mat(a[k]*p+beta[k]*R+c*(hi*e.H+e*hi.H)))
                assert psd(row[-1]) and eq(row[-1]**2,(a[k]+beta[k])*row[-1])
            assert eq(sum(row,S.zeros(3)),p+R/2)
            J.append(row)
        return J
    J=construct(P,h); Js=construct(P[::-1],-h)
    assert all(eq(J[i][j],Js[1-i][j]) for i,j in product(range(2),repeat=2))
    cols=[mat(J[0][j]+J[1][j]) for j in range(2)]
    atoms=[a for row in J for a in row]; assert eq(sum(atoms,S.zeros(3)),Id)
    delta=mat((1-2*swap)*(B-Z)); dd=mat((1-2*swap)*(U-V))
    pin=mat(R*delta*R+H*delta*H)
    for j,C in enumerate(cols):
        assert psd(C) and eq(tr(C,delta),0) and eq(tr(C,dd),0)
        assert eq(tr(C,U),a[j]) and eq(tr(C,V),a[j])
        for i in range(2):
            assert eq(H*J[i][j]*H,a[j]*P[i])
            assert eq(tr(J[i][j],U),a[j]*tr(E[i],U))
            assert eq(tr(J[i][j],V),a[j]*tr(E[i],V))
            assert eq(tr(J[i][j],delta),(-1)**(i+j+swap)*a[j]*T)
    assert eq(tv(atoms,delta),T) and eq(tv(E,delta),A)
    assert eq(tv(atoms,dd),d) and eq(tv(atoms,pin),A)
    assert eq(tv(atoms,R-R),0)
    # Same fixed E, visibility-maximizing binary F and its unique supported atoms.
    w=mat((u+v)/n)
    F=mat((Id+e*w.H+w*e.H)/2)
    fJ=[[mat(p/2+R/4+j*(p*w*e.H+e*w.H*p)/2) for j in (1,-1)] for p in P]
    assert all(psd(f) for row in fJ for f in row)
    assert eq(fJ[0][0]+fJ[1][0],F)
    assert all(eq(sum(row,S.zeros(3)),E[i]) for i,row in enumerate(fJ))
    C0=sim(2*S.sqrt(q*(1-q))*d/n); old=tv([x for row in fJ for x in row],delta)
    assert eq(old,S.Max(A,C0)) and sim(T-old).is_positive
    assert eq(tr(F,B)-tr(F,R*B*R+H*B*H),S.sqrt(q*(1-q))*n/2)
    for p in P: assert eq(tr(p,w*w.H),r(1,2))
    # Non-positive wrong-support alternative; asymmetric coefficient violates neutrality.
    bad=mat(J[0][0]+P[1]*h*e.H+e*h.H*P[1])
    assert not psd(bad)
    assert not eq(tr(cols[0]+P[0]/10,dd),0)
    return tuple(map(str,(A,sig,T,*a,*beta,old)))
keys=list(product(range(2),range(3),range(2)))
rows={(g,q,w):check([I/3,-I/3][g],[r(1,6),r(1,4),r(1,3)][q],w) for g,q,w in keys}
assert len(rows)==len(keys) and set(rows)==set(keys)
for q in range(3): assert rows[0,q,0]==rows[1,q,1]
assert rows[0,2,0]==('sqrt(2)/3','sqrt(6)/3','2*sqrt(2)/3','3/4','1/4','1/8','3/8','2/3')
for g,q in [(I/3,0),(r(1,3),r(1,3)),(I/3,r(9,10))]: assert not admissible(g,q)
rr=list(rows.items())
def valid(x):return len(x)==len(rr)==len(dict(x)) and dict(x)==rows
assert valid(rr) and not valid(rr[:-1]) and not valid(rr+[rr[0]])
assert not valid(rr[:-1]+[((9,0,0),rr[-1][1])]) and not valid(rr[:-1]+[(rr[-1][0],('bad',))])
print('12 exact support fixtures: conjugate g, three cuts, fixed-rule label exchange, separate phase gauges.')
print('PSD, fixed marginals, H/full neutrality, H factorization and algebraic full optimum verified.')
print('g=i/3, q=1/3: '+str(rows[0,2,0]))
print('All 12: CCW fixed binary witness gap strictly below global T; new joint gap equals T.')
print('Wrong support / nonneutral column, three invalid premises, four corrupt records rejected.')
print('Digest',sha256(repr(rr).encode()).hexdigest())
print('No physical operation or prior access inferred.')

