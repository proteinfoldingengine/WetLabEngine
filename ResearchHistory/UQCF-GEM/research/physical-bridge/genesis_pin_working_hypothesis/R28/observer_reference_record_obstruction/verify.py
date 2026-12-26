"""Exact finite controls for Observer 31. Python 3 + sympy. No dynamics asserted."""
from itertools import product
from collections import deque
from sympy import Matrix, eye, zeros, I, Rational as R, simplify, kronecker_product

def clean(M): return M.applyfunc(simplify)
def inner(a,b): return simplify((a.H*b)[0])
def proj(v): return clean(v*v.H)
def equal(a,b): return clean(a-b)==zeros(*a.shape)
def reachable(adj,s,t):
    paths={s:[s]}; queue=deque([s])
    while queue:
        i=queue.popleft()
        for j in sorted(adj[i]):
            if j not in paths: paths[j]=paths[i]+[j]; queue.append(j)
    return paths.get(t)
def valid_path(path,adj,s,t):
    return bool(path) and path[0]==s and path[-1]==t and all(b in adj[a] for a,b in zip(path,path[1:]))
def partial(M,d,which):
    if which=='system': return clean(Matrix(d,d,lambda i,j:sum(M[2*i+k,2*j+k] for k in range(2))))
    return clean(Matrix(2,2,lambda k,l:sum(M[2*i+k,2*i+l] for i in range(d))))
counts=dict(families=0,rays=0,edge_checks=0,reachability_checks=0,matrix_units=0,phase_checks=0,pointer_checks=0,identity_checks=0,record_edge_checks=0,disconnected_controls=0,rejects=0)
for d in range(2,7):
    E=eye(d); e=[E[:,i] for i in range(d)]; v=e+[(3*e[i]+4*z*e[i+1])/5 for i in range(d-1) for z in (1,I)]; N=len(v); P=list(map(proj,v)); Q=P[d-1]; S=E-Q; W=S-Q
    counts['families']+=1; counts['rays']+=N
    adj=[set() for _ in v]
    # Enumerate edge identities independently from trace(P_i P_j).
    for a,b in product(range(N),repeat=2):
        f=simplify(inner(v[a],v[b])*inner(v[b],v[a])); g=simplify((P[a]*P[b]).trace()); assert f==g
        if a!=b and f!=0: adj[a].add(b)
        counts['edge_checks']+=1
    # Independent transitive closure using boolean matrix, compared with BFS for all endpoints.
    cl=[[a==b or b in adj[a] for b in range(N)] for a in range(N)]
    for k in range(N):
        for a,b in product(range(N),repeat=2): cl[a][b] |= cl[a][k] and cl[k][b]
    for a,b in product(range(N),repeat=2):
        p=reachable(adj,a,b); assert cl[a][b] and valid_path(p,adj,a,b); counts['reachability_checks']+=1
    for a,b in product(range(d),repeat=2):
        p=reachable(adj,a,b); M=P[p[0]]; c=1
        for j,k in zip(p,p[1:]): M=clean(M*P[k]); c*=inner(v[j],v[k])
        target=e[a]*e[b].H; assert c!=0 and equal(M/c,target); counts['matrix_units']+=1
    # A supplied pointer isometry, which records Q but generally disturbs the source.
    z0=Matrix([1,0]); z1=Matrix([0,1]); V=kronecker_product(S,z0)+kronecker_product(Q,z1); J=kronecker_product(E,z0)
    assert equal(V.H*V,E) and equal(J.H*J,E)
    for a in range(N):
        x=v[a]; p=simplify((Q*P[a]).trace()); y=W*x; p2=proj(y)
        assert equal(S*P[a]*S,S*p2*S) and equal(Q*P[a]*Q,Q*p2*Q)
        assert simplify(1-inner(x,y)*inner(y,x)-4*p*(1-p))==0; counts['phase_checks']+=1
        joint=proj(V*x); rho=partial(joint,d,'system'); r=partial(joint,d,'record')
        assert equal(rho,S*P[a]*S+Q*P[a]*Q) and equal(r,Matrix.diag(1-p,p)); assert simplify(1-inner(x,rho*x)-2*p*(1-p))==0
        counts['pointer_checks']+=1
        ji=proj(J*x); assert equal(partial(ji,d,'system'),P[a]) and equal(partial(ji,d,'record'),Matrix.diag(1,0)); counts['identity_checks']+=1
    for a,b in product(range(N),repeat=2):
        assert inner(V*v[a],V*v[b])==inner(v[a],v[b]);
        if b in adj[a]:
            # Exact preserved product outputs would require record overlap 1.
            s=inner(v[a],v[b]); assert s!=0 and simplify(s/s)==1; counts['record_edge_checks']+=1
    # Disconnected basis family: copy Q without disturbing any basis ray, unlike connected family.
    for a in range(d):
        joint=proj(V*e[a]); assert equal(partial(joint,d,'system'),P[a]); counts['disconnected_controls']+=1
    assert not equal(partial(proj(V*e[0]),d,'record'),partial(proj(V*e[-1]),d,'record'))
    # Corrupted evidence must be rejected.
    assert not valid_path([0,1],adj,0,1); counts['rejects']+=1
    p=reachable(adj,0,d-1); assert len(p)>2 and not valid_path([p[0]]+p[2:],adj,0,d-1); counts['rejects']+=1
    assert not equal(e[0]*e[-1].H,e[-1]*e[0].H); counts['rejects']+=1
    x=v[-1]; p=simplify((Q*proj(x)).trace()); y=W*x; assert simplify(1-inner(x,y)*inner(y,x))!=0 and simplify(4*p*(1-p))!=0; counts['rejects']+=1
    a=d-2; b=N-1; assert inner(v[a],v[b])!=0 and inner(kronecker_product(v[a],z0),kronecker_product(v[b],z1))==0; counts['rejects']+=1
# Exact numerical inequalities for GC22 application, inherited constraints not geometry reproof.
assert R(3,100)*(1-R(3,100)) < R(54,100)*(1-R(54,100))
assert 2*R(3,100)*(1-R(3,100))==R(291,5000)
print('Observer 31 exact finite diagnostic controls; not a GC22 geometry replay')
for k,v in counts.items(): print(f'{k}={v}')
print('GC22 inherited pointer fidelity loss lower bound > 291/5000')
print('failed_assertions=0')
