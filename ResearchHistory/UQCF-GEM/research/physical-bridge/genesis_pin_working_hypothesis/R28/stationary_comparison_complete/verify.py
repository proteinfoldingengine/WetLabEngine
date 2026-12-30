from itertools import combinations, permutations, product
from sympy import Matrix, eye, zeros, I, Rational as R, expand, conjugate

n=4
units={(i,j):eye(n)[:,i]*eye(n)[j,:] for i,j in product(range(n),repeat=2)}
keys=[(i,j) for i,j in units if i//2==j//2]
N=[units[k] for k in keys]
edge=[(j,k) for j in range(2) for k in range(2,4)]
def clean(z): return expand(z)
def beta(V,A): return (V.H*A*V).applyfunc(clean)
def diag(*xs): return Matrix.diag(*xs)
def rot(i,j,c,s):
    M=eye(4); M[i,i]=M[j,j]=c; M[i,j]=s; M[j,i]=-s
    return M

def fingerprint(V):
    Bs=[beta(V,A) for A in N]
    local=tuple(B[i,j] for B in Bs for i,j in keys)
    z=[B[j,k] for B in Bs for j,k in edge]
    G=tuple(clean(x*conjugate(y)) for x in z for y in z)
    return local,G

def double_coset(V,W):
    # Independently solve W=C V D, C,D scalar on native sectors.
    adj=[[] for _ in range(4)]
    for i,j in product(range(4),repeat=2):
        x,y=V[i,j],W[i,j]
        if x==0:
            if y!=0: return False
            continue
        if y==0: return False
        r=clean(y/x)
        if clean(r*conjugate(r))!=1: return False
        u,v=i//2,2+j//2
        adj[u].append((v,r)); adj[v].append((u,r))
    val={}
    for u in range(4):
        if u in val: continue
        val[u]=1; todo=[u]
        while todo:
            a=todo.pop()
            for b,r in adj[a]:
                q=clean(r/val[a])
                if b in val:
                    if clean(q-val[b])!=0: return False
                else: val[b]=q; todo.append(b)
    return True

rho=diag(R(3,8),R(1,8),R(1,8),R(3,8))
U=eye(4); U.row_swap(1,2)
T=rot(0,3,R(3,5),R(4,5))*rot(1,2,R(5,13),R(12,13))
C=diag(1,1,I,I); D=diag(-I,-I,1,1)
vs=[eye(4),C,U,U*diag(I,1,1,1),U*diag(-1,1,1,1),T,C*T*D,T*diag(I,1,1,1),rot(0,3,0,1),rot(1,2,R(3,5),R(4,5)),C*U*D]
for V in vs:
    assert V.H*V==eye(4) and V*rho*V.H==rho
fps=[fingerprint(V) for V in vs]
pairs=0; equal=0
for i,j in combinations(range(len(vs)),2):
    b=fps[i]==fps[j]
    assert b==double_coset(vs[i],vs[j]); pairs+=1; equal+=b
assert fps[0]==fps[1] and fps[2]==fps[-1] and fps[5]==fps[6]
assert fps[2][0]==fps[3][0] and fps[2][1]!=fps[3][1]
print(f'balanced: {len(vs)} exact stationary unitaries, {pairs} pair tests, {equal} equal double cosets')
# Direct matrix products, independent of the fingerprint formula.
V=T*diag(I,1,1,1); Bs=[beta(V,A) for A in N]
for B in Bs:
    for i,j in keys:
        assert clean((rho*units[i,j]*B).trace())==clean(rho[i,i]*B[j,i])
count=0
for B,F in product(Bs,repeat=2):
    for (j,k),(i,l) in product(edge,repeat=2):
        actual=clean((rho*units[i,j]*B*units[k,l]*F.H).trace())
        assert actual==clean(rho[i,i]*B[j,k]*conjugate(F[i,l])); count+=1
print(f'direct alternating probes: {count} exact products; 64 diagonal-block probes')
# Unequal full rank: all stationary diagonal maps stay in N; Gram zero.
rho2=diag(R(7,16),R(1,16),R(3,16),R(5,16))
ws=[eye(4),C,diag(I,1,1,1),diag(1,-1,I,1),C*diag(I,1,1,1)]
for W in ws: assert W*rho2*W.H==rho2
assert U*rho2*U.H!=rho2
for V,W in combinations(ws,2):
    f,g=fingerprint(V),fingerprint(W)
    assert not any(f[1]) and not any(g[1])
    assert (f[0]==g[0])==double_coset(V,W)
print('unequal: 10 pairs; cross length two sufficient; swap rejected')
# Covariance of original quartet labels and a witness, no additional state.
X=Matrix([[0,1],[1,0]]); Y=Matrix([[0,-I],[I,0]]); Z=diag(1,-1)
H=-(2*X+3*Y+6*Z)/7
Ss=[Matrix.diag(M,-M) for M in [X,Y,Z,H]]
for perm in permutations(Ss):
    hub=next(a for a in perm if all((a*b).trace()!=0 for b in perm if b!=a))
    leaves=sorted([a for a in perm if a!=hub],key=lambda a:abs((a*hub).trace()))
    assert hub==Ss[3] and leaves==Ss[:3]
A=units[0,1]+units[1,0]; B=units[2,3]+units[3,2]
V=U*diag(I,1,1,1)
word=[A,beta(V,B),B,beta(V,A)]
def moment(rho,word):
    M=rho
    for F in word: M=M*F
    return clean(M.trace())
Q=rot(0,2,R(3,5),R(4,5))
assert moment(rho,word)==3*I/8
assert moment(Q*rho*Q.H,[Q*F*Q.H for F in word])==moment(rho,word)
assert moment(rho,[A,B,B,A])==0
for S in Ss: assert beta(C,S)==S
assert beta(C,units[0,2])!=units[0,2]
print('24 relabelings; simultaneous conjugation; exact identity and ambient active-silent controls passed')
print('classification is conditional on cross-role data; no occurrence inferred')
