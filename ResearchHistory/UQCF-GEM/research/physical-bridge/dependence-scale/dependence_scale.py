"""Python 3 + SymPy. Run with assertions enabled. Exact inequalities and Sturm counts."""
from sympy import I, eye, symbols, resultant, Poly, Rational as Q, oo
from itertools import combinations
x,t=symbols('x t',real=True)
edges=list(combinations(range(4),2))
weights=[502,505,508,511,514,517]
z=(1+I*t)**2/(1+t*t)
def matrix(first):
    H=0*eye(4)
    for (a,b),w in zip(edges,weights):
        H[a,b]=w*(z if not first or (a,b)==(1,3) else I)
        H[b,a]=H[a,b].conjugate()
        assert (H[a,b]*H[b,a]-w**2).cancel()==0
    return H
def char(M):
    f=(x*eye(M.rows)-M).det(method='berkowitz').cancel()
    p,d=f.as_numer_denom()
    assert not d.has(x) and not p.has(I)
    assert Poly(d,t).count_roots(-1,1)==0
    return p
def certify(M,a,b):
    p=char(M)
    for j in range(4):
        q=char(M.minor_submatrix(j,j))
        R=Poly(resultant(p,q,x),t)
        assert not R.is_zero and R.count_roots(a,b)==0
        print('No shared eigenvalue on',a,b,'for deletion',j+1)
    return p
def bracket(p,s,L,U):
    poly=Poly(p.subs(t,s),x)
    assert poly.count_roots(-oo,L)==0 and poly.count_roots(-oo,U)==1
    assert poly.eval(U)!=0
    print('t =',s,'least eigenvalue strictly in',L,U)
A,B=matrix(True),matrix(False)
assert (A-B).subs(t,1).applyfunc(lambda a:a.expand()).is_zero_matrix
P=certify(A,-1,1)
R=certify(B,Q(2,5),1)
bracket(P,-1,-892,-891)
bracket(P,1,-1231,-1230)
bracket(R,Q(2,5),-889,-888)
bracket(R,Q(1,2),-966,-965)
faces=[(0,1,2),(0,2,3),(0,3,1),(1,3,2)]
for i,j,k in faces:
    def phase(M):
        return (M[i,j]*M[j,k]*M[k,i]/(weights[edges.index(tuple(sorted((i,j))))]*weights[edges.index(tuple(sorted((j,k))))]*weights[edges.index(tuple(sorted((k,i))))])).cancel()
    assert phase(A).subs(t,-1).expand()==I
    assert (phase(B)-(z if i==0 and j!=3 else z.conjugate())).cancel()==0
assert (A[1,3]*A[3,2]*A[2,1]).subs(t,0)<0
assert Q(502,892)>Q(1,2) and Q(517,1230)<Q(1,2)
print('PASS: rank-three path, equal endpoint magnitudes by continuity, W=1 to W=0')
# Additional numerical diagnostics only
from sympy import sqrt
def scale(p,t0):
    return -min(float(a) for a in Poly(p.subs(t,t0),x).nroots())
for p,t0 in [(P,-1),(P,0),(P,1)]:
    d=scale(p,t0)
    print('scale, min, max, RMS', d,502/d,517/d,float(sqrt(sum(w*w for w in weights)/6))/d)
