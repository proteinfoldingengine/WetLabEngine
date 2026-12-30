from itertools import combinations, product, permutations
from sympy import Matrix, Rational as Q, I, eye, diag, expand, conjugate

def rot(x,y,z):
    d=1+x*x+y*y+z*z
    a,b,c,f=[Q(v,d) for v in (2*x,2*y,2*z,1-x*x-y*y-z*z)]
    return Matrix([[a+b*I,c+f*I],[-c+f*I,a-b*I]])
def real(t):
    return Matrix([[1-t*t,-2*t],[2*t,1-t*t]])/(1+t*t)
def simp(M): return M.applyfunc(expand)
def edge(V,i,j): return simp(V[j]*V[i].H)
def sq(z): return expand(z/conjugate(z))
def endpoint(V,i,j):
    m=edge(V,i,j); return sq(expand(m[0,1]/m[0,0]))
def bloch(v):
    a,b=v[0,0],v[0,1]; z=expand(conjugate(a)*b)
    return Matrix([expand(z+conjugate(z)),expand((z-conjugate(z))/I),expand(a*conjugate(a)-b*conjugate(b))])
def det(V,t): return expand(Matrix.hstack(*(bloch(V[i]) for i in t)).det())
A=[eye(2),rot(1,2,3),rot(2,-1,1),rot(3,1,-2),rot(2,3,-4)]
B=[eye(2),rot(2,3,1),rot(-1,3,2),rot(1,-2,4),rot(3,-4,2)]
C=[real(Q(t,11)) for t in (0,1,2,3,4)]
D=C[:3]+A[3:]
N=tuple(range(5)); T=list(combinations(N,3)); S=list(product((0,1),repeat=2))
for V in (A,B,C,D):
    assert all(simp(v*v.H)==eye(2) for v in V)
    assert all(all(x!=0 for x in edge(V,i,j)) for i,j in combinations(N,2))
    for t in T:
        for i in t:
            j,k=[j for j in t if j!=i]
            assert (endpoint(V,i,j)==endpoint(V,i,k))==(det(V,t)==0)
print('120 exact endpoint/determinant equivalences')
patterns=0
for V in (A,B,C,D):
    for roles in combinations(N,4):
        faces=list(combinations(roles,3))
        for bits in product((0,1),repeat=4):
            ok=True
            for i in roles:
                js=[j for j in roles if j!=i]; value=1
                for j,k in zip(js,js[1:]+js[:1]):
                    b=bits[faces.index(tuple(sorted((i,j,k))))]
                    value=expand(value*(endpoint(V,i,j)/endpoint(V,i,k))**b)
                ok &= value==1
            if ok and sum(bits)==2:
                assert all(det(V,t)==0 for t in faces)
            patterns+=1
print('tetrahedral bit patterns checked:',patterns)
def ratios(A,B):
    return {(i,j):simp(Matrix(2,2,lambda r,s:edge(B,i,j)[r,s]/edge(A,i,j)[r,s])) for i,j in combinations(range(len(A)),2)}
def fits(A,B,R,roles):
    ans=[]
    for e,h in S:
        g={(roles[0],0):1}; adj={(i,s):[] for i in roles for s in (0,1)}
        for i,j in combinations(roles,2):
            a,b=edge(A,i,j),edge(B,i,j)
            if e:a=a.conjugate()
            if h:b=b.conjugate()
            for r,s in product((0,1),repeat=2):
                q=expand(R[i,j][r,s]*a[r,s]/b[r,s]);assert expand(q*conjugate(q))==1
                u,v=(i,s),(j,r);adj[u].append((v,q));adj[v].append((u,conjugate(q)))
        todo=list(g);ok=True
        while todo:
            u=todo.pop()
            for v,q in adj[u]:
                w=expand(q*g[u])
                if v in g:ok &= g[v]==w
                else:g[v]=w;todo.append(v)
        if ok:ans.append((e,h))
    return ans
R=ratios(A,B); assert fits(A,B,R,N)==[(0,0)]
R2=ratios(C,B); assert fits(C,B,R2,N)==[(0,0),(1,0)]
assert all(fits(C,B,R2,t)==[(0,0),(1,0)] for t in T)
R3=ratios(D,B); assert fits(D,B,R3,N)==[(0,0)]
assert fits(D,B,R3,(0,1,2))==[(0,0),(1,0)]
for e,h in S:
    aa=[v.conjugate() if e else v for v in A]; bb=[v.conjugate() if h else v for v in B]
    assert fits(A,B,ratios(aa,bb),N)==[(e,h)]
# A scalar twist on a single edge preserves its individual class validity, but destroys cycle closure.
wrong=R.copy();wrong[0,1]=-wrong[0,1]
assert fits(A,B,wrong,N)==[]
assert fits(A,B,wrong,(0,1,2))==[]
# Recompute actual permuted data for a four-role mixed-rank control.
for p in permutations(range(4)):
    aa=[D[i] for i in p]; bb=[B[i] for i in p]
    rr={(i,j):R3[p[i],p[j]] if p[i]<p[j] else R3[p[j],p[i]].H for i,j in combinations(range(4),2)}
    assert fits(aa,bb,rr,tuple(range(4)))==[(0,0)]
# Endpoint-ratio covariance under row gauges.
W=[diag(1,(-I)**i)*v for i,v in enumerate(D)]
for i,j,k in permutations(N,3):
    assert expand(endpoint(D,i,j)/endpoint(D,i,k)-endpoint(W,i,j)/endpoint(W,i,k))==0
rho=diag(Q(1,3),Q(1,3),Q(1,6),Q(1,6))
for a,b in zip(D,B):
    v=diag(a,b);assert simp(v*rho*v.H)==rho and simp(v*v.H)==eye(4)
for v in (eye(4),diag(1,I,-1,-I)):
    assert v*rho*v.H==rho and v*v.H==eye(4)
print('five-role rank-three, rank-two and mixed controls; four orientations; rejected twist; 24 relabelings; gauges and exact density/inverse PASS')
