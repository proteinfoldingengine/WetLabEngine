from itertools import combinations, permutations
import sympy as S

Q=S.Rational
labels=tuple("haybz")
w={frozenset((i,j)):Q(1,3) for i,j in combinations(labels,2)}
w.update({frozenset("ha"):Q(4,5),frozenset("hy"):Q(1,2),
          frozenset("ay"):Q(2,5),frozenset("bz"):Q(1,9)})
def W(i,j): return S.Integer(1) if i==j else w[frozenset((i,j))]
def split(L):
    out=[]
    for A in combinations(L,3):
        B=tuple(i for i in L if i not in A)
        if all(W(i,k)*W(j,l)==W(i,l)*W(j,k)
               for i,j in combinations(A,2) for k,l in combinations(B,2)):
            out.append(frozenset(A))
    return set(out)
def root_splits(L):
    out=[]
    for u in L:
        rest=tuple(i for i in L if i!=u)
        for A in combinations(rest,2):
            B=tuple(i for i in rest if i not in A)
            if all(W(i,j)==W(i,u)*W(u,j) for i in A for j in B):
                out.append((u,frozenset(A),frozenset(B)))
    return out
for L in permutations(labels):
    assert split(L)=={frozenset("hay")} and not root_splits(L)
print("120 label orders: unique 3+2 cross-factor split hay|bz; no listed-root split")
det4=[]
for A in combinations(labels,4):
    d=S.Matrix([[2*W(i,j)-1 for j in A] for i in A]).det()
    assert d!=0
    det4.append(d)
print("four-ray Bloch determinants:", *det4)
G=S.Matrix([[2*W(i,j)-1 for j in "hay"] for i in "hay"])
assert G.det()>0
x=S.ones(3,1)
f=(x.T*G.inv()*x)[0]
assert f==Q(13,5)
k=S.sqrt(Q(5,13))
r=(1+k)/2
q=S.simplify(1/(3*r))
# Negative sign root population excluded by q<=1; compare by squares.
assert Q(5,13)>Q(1,9)
assert S.simplify(r*q-Q(1,3))==0
assert S.simplify(q-(13-S.sqrt(65))/12)==0
print("root populations unique:", r, q)
# For each triple factor traces; both-varying product spans two intersecting planes.
def t(A):
    n=sum(i in "hay" for i in A)
    if n==3: return (sum(W(i,j) for i,j in combinations(A,2))-1)/2
    group=[i for i in A if i in ("hay" if n==2 else "bz")]
    assert len(group)==2
    local,other=(r,q) if n==2 else (q,r)
    return S.simplify(other*(W(*group)+2*local-1)/2)
cs=S.simplify(5+6*sum(w.values())+6*sum(t(A) for A in combinations(labels,3)))
target=Q(194,5)
expected=Q(2131,60)+89*S.sqrt(65)/260
assert S.simplify(cs-expected)==0
# Compare positive deficit via squares (not floats).
a=target-Q(2131,60); b=Q(89,260)
assert a>0 and b>0 and a*a>65*b*b
print("cubic:", cs)
print("strict original deficit:", S.simplify(target-cs))
print("quadratic trace:", 5+2*sum(w.values()))
# Removing original cubic retains known product witness, not native transformation.
# Cross-split and root tests use only W, not calibrated phase or moment.
print("PASS: reducible product branch only; irreducible conic and physical initiation not tested.")
