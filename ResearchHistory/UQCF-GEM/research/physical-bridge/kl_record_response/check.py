"""Python 3.10+ and SymPy. Exact chart and isometry checks, no simulation."""
from pathlib import Path
import sys
from itertools import product
from collections import Counter
from fractions import Fraction as F
import sympy as sp
if not __debug__:
    raise RuntimeError("Use assertions")
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'kl_branch_origin'))
from scan import a, children, replay, show

def owners(r,leaves):
    return tuple(tuple(i for i,row in enumerate(r) if v in row) for v in leaves)

def reach(p,r):
    reached={r}
    todo=[r]
    while todo:
        for z in replay(p,todo.pop()):
            if z not in reached:
                reached.add(z)
                todo.append(z)
    return reached

def doubled():
    # Two identical subroots 1,2. The four arms have tips 7,8,9,10.
    tree=(-1,0,0,1,1,2,2,3,4,5,6)
    tips=(7,8,9,10)
    blocks={}
    for x,y in product(range(2),repeat=2):
        ls=(7+x,9+y)
        r=tuple(tuple(range(7))+tuple(j for j in tips if (j in ls)==(i==0))
                for i in range(2))
        domain=reach(tree,r)
        assert len(domain)==16
        assert all(owners(z,tips)==owners(r,tips) for z in domain)
        assert not any(domain & b for b in blocks.values())
        blocks[x,y]=domain
    for s in (1,-1):
        psi={(x,y):F(s**(x+y),2) for x,y in blocks}
        assert sum(w*w for w in psi.values())==1
        assert all(psi[1-x,y]==psi[x,1-y]==s*w for (x,y),w in psi.items())
        assert all(psi[y,x]==psi[1-x,1-y]==w for (x,y),w in psi.items())
    assert sum((-1)**(x+y) for x,y in blocks)==0
    print("two copies, 11 vertices, disjoint reachable sets",list(map(len,blocks.values())))

p=(-1,0,0,1,2)
tips=(3,4)
charts=[r for r in product(a['legal'](p),repeat=2) if set().union(*r)==set(range(5))]
n=len(charts)
moves={r:replay(p,r) for r in charts}
assert n==25 and sum(map(len,moves.values()))==40
def flip(r):
    g=(0,2,1,4,3)
    return tuple(tuple(sorted(g[j] for j in row)) for row in r)

def perm(fn):
    W=sp.zeros(n)
    for i,r in enumerate(charts):
        W[charts.index(fn(r)),i]=1
    return W

row=perm(lambda r:r[::-1])
branch=perm(flip)
A=((0,1,2,3),(0,1,2,4))
B=flip(A)
assert B==A[::-1]
M=reach(p,A)
N=reach(p,B)
assert M.isdisjoint(N) and len(M)==len(N)==4
assert all(owners(z,tips)==owners(r,tips) for r in [A,B] for z in reach(p,r))
assert {len(moves[z]) for z in M}=={0,1,2}
print("charts",n,"withdrawals",sum(map(len,moves.values())))
print("unique-leaf carrier",show(A),show(B),"disjoint owner sectors",len(M),len(N))
def contained(r,s):
    return all(set(x)<=set(y) for x,y in zip(r,s))
comparables=[{z for z in charts if contained(r,z) or contained(z,r)}
             for r in (A,B)]
patterns=[{owners(z,tips) for z in group} for group in comparables]
common=patterns[0]&patterns[1]
assert common=={((0,1),(0,1))}
shared=[z for z in charts if owners(z,tips) in common]
assert shared==[((0,1,2,3,4),)*2]
print("comparable outputs",list(map(len,comparables)),
      "sole chart on a shared owner pattern",show(shared[0]))
doubled()

def ket(r):
    return sp.eye(n)[:,charts.index(r)]

def clean(z):
    return sp.expand(z)
def eq(a,b):
    return all(clean(x)==0 for x in a-b)
def prob(z,pred):
    return clean(sum(z[i]**2 for i,r in enumerate(charts) if pred(r)))
def normalized_sum(vecs):
    return sum(vecs,sp.zeros(n,1))/sp.sqrt(len(vecs))

root2=sp.sqrt(2)
f,g=ket(A),ket(B)
u,v=(f+g)/root2,(f-g)/root2
wa=normalized_sum([ket(r) for r in moves[A]])
wb=normalized_sum([ket(r) for r in moves[B]])
even,odd=(wa+wb)/root2,(wa-wb)/root2
C=((0,1,2,3,4),(0,1,2))
D=moves[C][0]
t=(ket(C)+ket(C[::-1]))/root2
h=(ket(D)-ket(flip(D))-ket(D[::-1])+ket(flip(D)[::-1]))/2
basis=sp.Matrix.hstack(u,v,even,odd,t,h)
assert eq(basis.T*basis,sp.eye(6))
for W in (row,branch):
    assert eq(W*basis,basis*sp.diag(1,-1,1,-1,1,-1))
assert all(not z or moves[r] for i,r in enumerate(charts) for z in basis.row(i))
for vec,k in [(u,2),(v,2),(even,1),(odd,1),(t,2),(h,1)]:
    assert prob(vec,lambda r:len(moves[r])==k)==1
    assert prob(vec,lambda r:sum(x in y for x in (1,2) for y in r)==k+2)==1
print("six orthonormal symmetry modes checked, all outside terminal sector")

def rotation(a,b,c,s):
    # Map a to c*a+s*b, b to -s*a+c*b.
    return sp.eye(n)+(c-1)*(a*a.T+b*b.T)+s*(b*a.T-a*b.T)

def test(U,q,gap,single):
    assert eq(U.T*U,sp.eye(n))
    for W in (row,branch):
        assert eq(W*U,U*W)
    for r in charts:
        if not moves[r]:
            assert eq(U*ket(r),ket(r))
    for src in (A,B):
        def changed(dst):
            return sum(x!=y for x,y in zip(owners(src,tips),owners(dst,tips)))
        z=U*ket(src)
        assert clean(prob(z,lambda r:changed(r)>0)-q)==0
        assert prob(z,lambda r:any(len(x)!=1 for x in owners(r,tips)))==0
        if single:
            assert prob(z,lambda r:changed(r)>1)==0
    event=lambda r:sum(x in y for x in (1,2) for y in r)==4
    diff=clean(prob(U*u,event)-prob(U*v,event))
    assert clean(diff-gap)==0

# Actual support for a nonidle partial map on the two source columns.
# Its reversible extension on other columns uses reverse directions.
active=rotation(u,even,0,1)*rotation(v,odd,0,1)
test(active,0,0,True)
assert eq(active*f,wa) and eq(active*g,wb)
blind=sp.eye(n)-2*v*v.T
test(blind,1,0,False)
assert eq(blind*f,g) and eq(blind*g,f)
print("strict withdrawal on both source columns at q=0 and blind owner swap at q=1 passed")

for j in range(11):
    x=sp.Rational(j,10)
    c,s=(1-x*x)/(1+x*x),2*x/(1+x*x)
    # One changed leaf at most per input-output term on the two source columns.
    single=rotation(u,t,c,s)*rotation(v,h,c,s)
    test(single,s*s,s*s,True)
    # Complementary rotations: q=(1-s)/2, gap=c.
    alpha=1/sp.sqrt(1+x*x)
    beta=x*alpha
    low=rotation(u,even,alpha,beta)*rotation(v,odd,beta,alpha)
    test(low,(1-s)/2,c,False)
    # Perfect contrast, q between 1/2 and 1.
    high=rotation(u,t,c,s)*rotation(odd,h,c,s)*rotation(v,odd,0,1)
    test(high,(1+s*s)/2,1,False)
print("33 exact full 25x25 controls passed: orthogonality, both symmetries, four fixed terminals, costs and exterior contrast")

# Exact distinction forced by branch covariance under one-leaf support.
# Exterior basis consists of the two rows restricted to vertices 0,1,2.
def changes(x,y):
    return sum(l!=r for l,r in zip(owners(x,tips),owners(y,tips)))
near=[{owners(z,tips) for z in charts if changes(z,x)<=1} for x in (A,B)]
tog={((0,),(0,)),((1,),(1,))}
assert near[0]&near[1]==tog
parents=sorted({tuple(tuple(j for j in y if j<=2) for y in z) for z in charts})
def reduced(vv):
    cols={}
    for i,z in enumerate(charts):
        dz=owners(z,tips)
        b=tuple(tuple(j for j in y if j<=2) for y in z)
        cols.setdefault(dz,sp.zeros(len(parents),1))[parents.index(b)]=vv[i]
    def outer(keys):
        return sum((cols[k]*cols[k].T for k in keys),sp.zeros(len(parents)))
    return outer(tog),outer(set(cols)-tog)
def verify_forced(U):
    assert eq(U.T*U,sp.eye(n))
    for W in (row,branch):
        assert eq(W*U,U*W)
    for r in charts:
        if not moves[r]:
            assert eq(U*ket(r),ket(r))
    for x in (A,B):
        assert prob(U*ket(x),lambda z:changes(z,x)>1)==0
    a1,a2=reduced(U*u)
    b1,b2=reduced(U*v)
    assert eq(a2,b2) and eq(a1*b1,sp.zeros(len(parents)))
    result=clean((a1.trace()+b1.trace())/2)
    expected=clean(sum(prob(U*src,lambda z:owners(z,tips) in tog)
                       for src in (f,g))/2)
    assert result==expected
    return result

# Plus and minus reach different exterior states with identical basis probabilities.
together_even=(ket(D)+ket(flip(D))+ket(D[::-1])+ket(flip(D)[::-1]))/2
dupA=normalized_sum([ket(z) for z in charts if contained(A,z) and
                     sum(map(len,z))==sum(map(len,A))+1])
dupB=row*dupA
dupE,dupO=(dupA+dupB)/root2,(dupA-dupB)/root2
for j in range(11):
    x=sp.Rational(j,10)
    c,s=(1-x*x)/(1+x*x),2*x/(1+x*x)
    hidden=rotation(u,together_even,c,s)*rotation(v,h,c,s)
    assert verify_forced(hidden)==s*s
    assert all(clean(left**2-right**2)==0 for left,right in zip(hidden*u,hidden*v))
    direct=rotation(u,t,c,s)*rotation(v,h,c,s)
    assert verify_forced(direct)==s*s
    # At total change weight 1, vary exclusive transfer against duplication.
    varied=rotation(dupE,t,c,s)*rotation(dupO,h,c,s)*rotation(u,dupE,0,1)*rotation(v,dupO,0,1)
    assert verify_forced(varied)==s*s
    assert all(prob(varied*ket(src),lambda z:changes(z,src)==1)==1 for src in (A,B))
print("33 further one-leaf controls: exact exterior contrast = exclusive transfer weight")
print("at unit cost: visible, phase-only, and duplication-only exterior contrasts 1, 1, 0")
