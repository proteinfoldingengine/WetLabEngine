"""Local release tests for R27. Python with assertions and mpmath."""
import contextlib,io
from itertools import combinations
from functools import lru_cache
from mpmath import iv
with contextlib.redirect_stdout(io.StringIO()):
    import finite as cert
iv.dps=60
R,C=iv.mpf,iv.mpc
def cj(z):return C(z.real,-z.imag)
def sq(z):return z.real**2+z.imag**2
def nz(z):return z.a>0 or z.b<0
def det(A):
    @lru_cache(None)
    def rec(cols):
        if not cols:return R(1)
        row=A[len(A)-len(cols)]
        return sum((-1)**k*row[j]*rec(cols[:k]+cols[k+1:]) for k,j in enumerate(cols))
    return rec(tuple(range(len(A))))
edges=list(combinations(range(4),2))
W=(64,3,5)
def derivatives(box):
    z=[R([a,b])/cert.B for a,b in box]
    x,y,v,w=[C(*z[k:k+2]) for k in range(0,8,2)]
    U=[[C(1),C(1),C(1)],[C(1),x*v,y*w],[C(1),x,y],[C(1),v,w]]
    # Six free angles followed by changes in weights 1 and 2 of each column.
    def direction(h):
        D=[[C(0) for _ in W] for _ in U]
        if h<6:
            i,j=1+h//2,1+h%2
            D[i][j]=C(0,1)*U[i][j]
        else:
            i,j=divmod(h-6,2)
            D[i][0]=-U[i][0]/(2*W[0])
            D[i][1+j]=U[i][1+j]/(2*W[1+j])
        return D
    def dot(a,b):return sum(m*cj(x)*y for m,x,y in zip(W,a,b))
    G=[dot(U[i],U[j]) for i,j in edges]
    slopes=[]
    for h in range(14):
        D=direction(h)
        slopes.append([2*(cj(g)*(dot(D[i],U[j])+dot(U[i],D[j]))).real
                       for g,(i,j) in zip(G,edges)])
    J=[list(row) for row in zip(*slopes[:6])]
    dj=det(J)
    assert nz(dj)
    # Squared complementary determinants after constant row rescaling.
    def minors(A):
        return [det([a for j,a in enumerate(A) if j!=i]) for i in range(4)]
    M=minors(U)
    S=sum(map(sq,M))
    assert S.a>0
    out=[]
    for h in range(14):
        rhs=[R(int(i==h)) if h<6 else -slopes[h][i] for i in range(6)]
        a=[det([row[:k]+[r]+row[k+1:] for row,r in zip(J,rhs)])/dj for k in range(6)]
        D=direction(h) if h>=6 else [[C(0) for _ in W] for _ in U]
        for k in range(6):
            i,j=1+k//2,1+k%2
            D[i][j]+=C(0,1)*U[i][j]*a[k]
        T=[minors(U[:i]+[D[i]]+U[i+1:]) for i in range(4)]
        d=[2*(cj(m)*sum(t[j] for t in T)).real for j,m in enumerate(M)]
        out.append([(u*S-sq(m)*sum(d))/S**2 for u,m in zip(d,M)])
    return out
for k,box in enumerate(cert.seen):
    A=derivatives(box)
    assert all(nz(v) for row in A for v in row)
    for i in range(6,14,2):
        assert any(nz(det([[A[l][j] for j in js] for l in [i,i+1]]))
                   for js in combinations(range(3),2))
    for vertex in range(4):
        assert nz(det([A[l][:3] for l,e in enumerate(edges) if vertex in e]))
    print(k,'minimum absolute slope, overlap and local',
          *[min(float(abs(v).a) for row in part for v in row) for part in [A[:6],A[6:]]])
assert len(cert.seen)==16
