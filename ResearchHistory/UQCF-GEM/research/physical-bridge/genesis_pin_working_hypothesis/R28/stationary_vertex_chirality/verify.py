from itertools import combinations, product, permutations
from sympy import Matrix, Rational as Q, I, eye, diag, expand, conjugate

def rot(x,y,z):
    d=1+x*x+y*y+z*z
    a,b,c,f=[Q(v,d) for v in (2*x,2*y,2*z,1-x*x-y*y-z*z)]
    return Matrix([[a+b*I,c+f*I],[-c+f*I,a-b*I]])
def simp(M): return M.applyfunc(expand)
def edge(V,i,j): return simp(V[j]*V[i].H)
def sqphase(z): return expand(z/conjugate(z))
def endpoint(V,i,j):
    m=edge(V,i,j);return sqphase(expand(m[0,1]/m[0,0]))
def factors(V,i):
    js=[j for j in range(4) if j!=i]
    return [expand(endpoint(V,i,j)/endpoint(V,i,k)) for j,k in zip(js,js[1:]+js[:1])]
def regular(A,B,i):
    a,b=factors(A,i),factors(B,i)
    return all(x!=1 for x in a+b) and all(expand(x-y)!=0 and expand(x*y)!=1 for x,y in product(a,b))
A=[eye(2),rot(1,2,3),rot(2,-1,1),rot(3,1,-2)]
B=[eye(2),rot(2,3,1),rot(-1,3,2),rot(1,-2,4)]
N=tuple(range(4));E=list(combinations(N,2));T=list(combinations(N,3));S=list(product((0,1),repeat=2))
for V in (A,B):
    assert all(simp(v*v.H)==eye(2) for v in V)
    assert all(all(x!=0 for x in edge(V,i,j)) for i,j in E)
    G=Matrix(4,4,lambda i,j:expand(2*edge(V,i,j)[0,0]*conjugate(edge(V,i,j)[0,0])-1))
    assert G.rank()==3
assert regular(A,B,0)
assert not regular(A,A,0)
# Exhaust all sign patterns on three incident faces: signed products of squared phase factors.
for i in N:
    if not regular(A,B,i): continue
    a,b=factors(A,i),factors(B,i)
    for e,h in product(product((0,1),repeat=3),repeat=2):
        x=y=1
        for k in range(3): x=expand(x*a[k]**e[k]);y=expand(y*b[k]**h[k])
        assert (expand(x-y)==0)==(len(set(e))==len(set(h))==1)
R={(i,j):simp(Matrix(2,2,lambda r,s:edge(B,i,j)[r,s]/edge(A,i,j)[r,s])) for i,j in E}
def fits(A,B,R,roles):
    ans=[]
    for e,h in S:
        graph={(i,s):[] for i in roles for s in (0,1)}
        for i,j in combinations(sorted(roles),2):
            a,b=edge(A,i,j),edge(B,i,j)
            if e:a=a.conjugate()
            if h:b=b.conjugate()
            for r,s in product((0,1),repeat=2):
                q=expand(R[i,j][r,s]*a[r,s]/b[r,s]);assert expand(q*conjugate(q))==1
                u,v=(i,s),(j,r);graph[u].append((v,q));graph[v].append((u,conjugate(q)))
        root=next(iter(graph));g={root:1};todo=[root];ok=True
        while todo:
            u=todo.pop()
            for v,q in graph[u]:
                w=expand(q*g[u])
                if v in g:ok &= expand(g[v]-w)==0
                else:g[v]=w;todo.append(v)
        if ok:ans.append((e,h))
    return ans
assert fits(A,B,R,N)==[(0,0)]
for t in T:assert fits(A,B,R,t)==[(0,0)]
# Genuine relabeling of the data, including reversal of edges by conjugate transpose.
for p in permutations(N):
    aa,bb=[A[i] for i in p],[B[i] for i in p]
    rr={(i,j):R[p[i],p[j]] if p[i]<p[j] else R[p[j],p[i]].H for i,j in E}
    assert regular(aa,bb,p.index(0))
    assert fits(aa,bb,rr,N)==[(0,0)]
# Independent row gauge on separate lifts leaves endpoint factors unchanged.
D=[diag(1,I),diag(-1,1),diag(I,-I),diag(1,-1)]
for V in (A,B):
    W=[d*v for d,v in zip(D,V)]
    assert all(factors(V,i)==factors(W,i) for i in N)
# State equality and invertibility are distinct checks.
rho=diag(Q(1,3),Q(1,3),Q(1,6),Q(1,6))
for a,b in zip(A,B):
    v=diag(a,b);assert simp(v*rho*v.H)==rho and simp(v*v.H)==eye(4)
for v in (eye(4),diag(1,I,-1,-I)):
    assert v*rho*v.H==rho and v*v.H==eye(4)
print('regular vertices:',[i for i in N if regular(A,B,i)])
print('all 64 local bit patterns per regular vertex; 24 true relabelings; gauge and density controls pass')
print('good triple sets:',[fits(A,B,R,t) for t in T],'; global:',fits(A,B,R,N))
print('replica degeneracy rejected by regularity test; identity/silent controls pass')
