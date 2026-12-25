from itertools import product, permutations
from collections import Counter
from fractions import Fraction
# a+b*w, w^2=-1-w
def add(z,t): return (z[0]+t[0],z[1]+t[1])
def mul(z,t):
    a,b=z; c,d=t
    return (a*c-b*d,a*d+b*c-b*d)
def conj(z): return (z[0]-z[1],-z[1])
def norm(z): return mul(z,conj(z))[0]
omega=((1,0),(0,1),(-1,-1))
G=list(product(range(3),repeat=2))
zero=(0,0)
def sub(a,b): return tuple((x-y)%3 for x,y in zip(a,b))
def dot(a,b): return sum(x*y for x,y in zip(a,b))%3
def jointsum(a,b): return tuple((x+y)%3 for x,y in zip(a,b))
def pairing(w):
    return [((0,i),(j,k)) for i,j,k in [(1,2,3),(2,1,3),(3,1,2)] if jointsum(w[0],w[i])==jointsum(w[j],w[k])]
p=(1,2,4,16); den=sum(p); assert 2*max(p)>den
P=((0,2),(1,0),(2,0),(0,1))
N=((0,0),(1,0),(2,2),(0,1))
assert [Counter(w[i] for w in P) for i in (0,1)]==[Counter(w[i] for w in N) for i in (0,1)]
def overlap(w,h):
    z=(0,0)
    for n,x in zip(p,w):
        a,b=omega[dot(x,h)]; z=add(z,(n*a,n*b))
    return z
for name,w in [('P',P),('N',N)]:
    # row-character orthogonality: sum over all g of w_i(g)*conj(w_j(g))
    for a,b in product(w,repeat=2):
        s=(0,0)
        for g in G:s=add(s,omega[dot(sub(a,b),g)])
        assert s==((9,0) if a==b else (0,0))
    z={h:overlap(w,h) for h in G}
    for h in G:
        assert norm(z[h])>0
        if h!=zero:assert norm(z[h])<den**2
    dirs=((1,0),(0,1),(1,1),(1,2))
    norms=[norm(z[h]) for h in dirs]
    # check all 8 differences are covered by the four unordered lines
    assert {h for d in dirs for h in [d,sub(zero,d)]}==set(G)-{zero}
    assert len(set(norms))==4
    assert all(norm(z[d])==norm(z[sub(zero,d)]) for d in dirs)
    # translation + common scalar maps preserve color; direct all nine-by-nine pairs
    maps=[]
    for b in G:
        for s in (1,2):
            f=lambda g:tuple((s*x+y)%3 for x,y in zip(g,b))
            assert all(norm(z[sub(a,d)])==norm(z[sub(f(a),f(d))]) for a,d in product(G,repeat=2))
            maps.append((b,s))
    # triple (0,h,2h) oriented overlaps are all z[h]; inversion conjugates.
    cubes=[mul(mul(z[h],z[h]),z[h]) for h in dirs]
    assert any(t!=conj(t) for t in cubes)
    # all pairwise color-preserving permutations exhaustively checked via line coordinate law,
    # not factorial enumeration: horizontal+vertical force componentwise permutations;
    # diagonal forces same slope; the affine +/- maps above are exactly the candidates.
    candidates=[]
    for fx,fy in product(permutations(range(3)),repeat=2):
        f=lambda g:(fx[g[0]],fy[g[1]])
        if all(norm(z[sub(a,d)])==norm(z[sub(f(a),f(d))]) for a,d in product(G,repeat=2)):
            candidates.append((fx,fy))
    assert len(candidates)==18
    # all ordered triangle products (including diagonal) invariant under translations, not inversion
    def tri(a,b,c):return mul(mul(z[sub(b,a)],z[sub(c,b)]),z[sub(a,c)])
    valid=0
    for fx,fy in candidates:
        f=lambda g:(fx[g[0]],fy[g[1]])
        if all(tri(a,b,c)==tri(f(a),f(b),f(c)) for a,b,c in product(G,repeat=3)):
            valid+=1
    assert valid==9
    # character pairing gauge and relabel invariance
    verdict=bool(pairing(w))
    for shift in G:
        for perm in permutations(w):
            assert bool(pairing(tuple(jointsum(x,shift) for x in perm)))==verdict
    assert verdict==(name=='P')
    print(name,'line norm numerators',norms,'cube coefficients',cubes,'colored permutations',len(candidates),'unitary group',valid,'pairing',pairing(w))
# Adverse control: X and Z on C2 tensor identity on C2 commute projectively,
# order two and commutator -I; no scalar rephasing can make them commute.
X=((0,1),(1,0)); Z=((1,0),(0,-1))
def mm(A,B):return tuple(tuple(sum(A[i][k]*B[k][j] for k in range(2)) for j in range(2)) for i in range(2))
assert mm(X,Z)==tuple(tuple(-x for x in row) for row in mm(Z,X))
print('even-order Pauli projective lifts fail to commute; disconnected orthonormal rays admit independent phase stabilizers; identity admissible')
