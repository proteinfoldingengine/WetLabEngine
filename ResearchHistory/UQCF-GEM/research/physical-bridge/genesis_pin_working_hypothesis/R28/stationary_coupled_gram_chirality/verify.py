from sympy import Matrix, Rational as Q, I, eye, diag, expand, conjugate
from itertools import combinations, product, permutations

def rot(c,s): return Matrix([[c,-s],[s,c]])
def d(z): return diag(z,1)
def simp(M): return M.applyfunc(expand)
def e(V,i,j): return simp(V[j]*V[i].H)
def nz(z): return expand(z)!=0
z=[(-5+12*I)/13,(3+4*I)/5,-1]
x=[(Q(7,25),Q(24,25)),(Q(20,29),Q(21,29)),(Q(5,13),Q(12,13))]
y=[x[2],x[0],x[1]]
A=[eye(2)]+[simp(rot(*r)*d(w)) for r,w in zip(x,z)]
B=[eye(2)]+[simp(rot(*r)*d(w*q)) for r,w,q in zip(y,z,[1,-1,-1])]
N=range(4); E=list(combinations(N,2)); T=list(combinations(N,3)); S=list(product(range(2),repeat=2))
AA={e0:e(A,*e0) for e0 in E}; BB={e0:e(B,*e0) for e0 in E}
R={k:Matrix(2,2,lambda r,s:expand(BB[k][r,s]/AA[k][r,s])) for k in E}
# Exact candidate tables: both blocks same moduli; flip both blocks on edge 23.
bad=R.copy();bad[2,3]=R[2,3].conjugate()

def candidates(roles,ratios):
    ans=[]
    for sa,sb in S:
        graph={ (i,r):[] for i in roles for r in range(2) }
        for i,j in combinations(sorted(roles),2):
            a=AA[i,j].conjugate() if sa else AA[i,j]
            b=BB[i,j].conjugate() if sb else BB[i,j]
            for r,s in product(range(2),repeat=2):
                q=expand(ratios[i,j][r,s]*a[r,s]/b[r,s]);assert expand(q*conjugate(q))==1
                u,v=(i,s),(j,r);graph[u].append((v,q));graph[v].append((u,conjugate(q)))
        root=(roles[0],0); g={root:1}; todo=[root]; good=True
        while todo:
            u=todo.pop()
            for v,q in graph[u]:
                value=expand(q*g[u])
                if v in g: good &= expand(g[v]-value)==0
                else: g[v]=value;todo.append(v)
        if good:ans.append((sa,sb))
    return ans
for V in (A,B):
    for U in V: assert simp(U*U.H)==eye(2)
    for k in E: assert all(nz(v) for v in e(V,*k))
    G=Matrix(4,4,lambda i,j:expand(2*e(V,i,j)[0,0]*conjugate(e(V,i,j)[0,0])-1))
    assert G.rank()==3 and G.det()==0
rho=diag(Q(1,3),Q(1,3),Q(1,6),Q(1,6))
for a,b in zip(A,B):
    V=diag(a,b);assert simp(V*rho*V.H)==rho;assert simp(V*V.H)==eye(4)
for k in E:
    # The supplied bad edge is actual conjugate of both blocks, so separate moduli unchanged.
    assert all(expand(v*conjugate(v)-w*conjugate(w))==0 for X in (AA[k],BB[k]) for v,w in zip(X,X.conjugate()))
assert candidates(tuple(N),R)==[(0,0)]
fits=[candidates(t,bad) for t in T];assert fits==[[(0,0)],[(0,0)],[(1,1)],[]]
assert candidates(tuple(N),bad)==[]
for p in permutations(N): assert candidates(p,R)==[(0,0)] and candidates(p,bad)==[]
assert eye(4)*rho*eye(4)==rho
silent=diag(I,-1,I,-1);assert silent*rho*silent.H==rho
print('Both separate Bloch Grams rank 3, full support; selected density exactly preserved.')
print('Good orientations:',candidates(tuple(N),R))
print('Bad triple orientations:',fits,'; global:',candidates(tuple(N),bad))
print('24 role orders, identity and silent-phase controls pass.')
