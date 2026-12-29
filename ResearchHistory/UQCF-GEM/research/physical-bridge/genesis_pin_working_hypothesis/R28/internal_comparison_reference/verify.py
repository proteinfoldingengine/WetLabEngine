"""Exact tests of the comparison reference. Python 3.12 and SymPy 1.14."""
from itertools import combinations, permutations, product
from sympy import I, Matrix, Rational as Q, diag, eye, sqrt, zeros, kronecker_product as tp

X = Matrix([[0,1],[1,0]])
Y = Matrix([[0,-I],[I,0]])
Z = diag(1,-1)
H = -(2*X+3*Y+6*Z)/7
J = eye(4)
CNOT = diag(eye(2),X)
D = CNOT * tp((X+Z)/sqrt(2),diag(1,I))
assert D.H*D==J

def conjugate(u,a):
    return (u*a*u.H).applyfunc(lambda x:x.expand().simplify())

def dot(a,b):
    return (a*b).trace().expand()

def reference(triple):
    # Only the three actual density matrices enter. No target or labels.
    a = [4*t-J for t in triple]
    zeros_at = [(i,j) for i,j in combinations(range(3),2) if dot(a[i],a[j])==0]
    assert len(zeros_at)==1
    i,j = zeros_at[0]
    h = a[3-i-j]
    d = dot(h,h)
    assert all(dot(t,t)==d for t in a) and d>0
    c = h - sum((dot(h,a[k])*a[k]/d for k in (i,j)),zeros(4))
    assert dot(c,c)>0
    return (sqrt(d/dot(c,c))*c).applyfunc(lambda x:x.simplify())

def reject(name,action):
    try:
        action()
    except AssertionError:
        print("Rejected",name)
    else:
        raise ValueError(name)

rows = []
for case,q in enumerate((Q(7,10),Q(3,4))):
    p = Q(3,4)
    T = diag(p,-q)
    b = [tp(a,T) for a in (X,Y,Z,H)]
    R = [(J+a)/4 for a in b]
    assert all(t.is_positive_definite and t.trace()==1 for t in R)
    assert all(conjugate(J,a)==a for a in b)
    norm = 2*(p*p+q*q)
    # Build a second representation without preserving the displayed factors.
    for basis,u in enumerate((J,D)):
        rotated = [conjugate(u,a) for a in b]
        for target in range(3):
            for sign in (-1,1):
                data = list(rotated)
                data[target] *= sign
                for order in permutations(range(4)):
                    presented = [data[k] for k in order]
                    # Find hub and rank leaves by absolute overlap.
                    hubs = [i for i,a in enumerate(presented)
                            if all(dot(a,t)!=0 for t in presented)]
                    assert len(hubs)==1 and order[hubs[0]]==3
                    h = presented[hubs[0]]
                    leaves = sorted((i for i in range(4) if i!=hubs[0]),
                                    key=lambda i:abs(dot(h,presented[i])))
                    assert [order[i] for i in leaves]==[0,1,2]
                    k = leaves[target]
                    triple = [(J+t)/4 for j,t in enumerate(presented) if j!=k]
                    ref = reference(triple)
                    assert ref == -rotated[target]
                    score = dot(ref,presented[k])/norm
                    rows.append(((case,basis,target,sign,order),score))
    # All three unordered pairs fail to fix Y, regardless of sector balance.
    for i,j in combinations((0,2,3),2):
        a = [X,Y,Z,H][i]+[X,Y,Z,H][j]
        V = tp(a/sqrt((a*a)[0,0]),eye(2))
        assert (V.H*V).applyfunc(lambda x:x.simplify())==J
        assert conjugate(V,b[i])==b[j] and conjugate(V,b[j])==b[i]
        assert conjugate(V,b[1])!=b[1]
    if p==q:
        V=tp(Y,X)
        assert all(conjugate(V,b[i])==b[i] for i in (0,2))
        assert conjugate(V,b[1])==-b[1]
    else:
        F=(b[0]**2-q**2*J)/(p**2-q**2)
        E=p*F-q*(J-F)
        assert I*(b[0]*b[2]-b[2]*b[0])*E.inv()/2==b[1]
    # The comparison used in section 5.10.14.10 moves the reference too.
    U=tp(X,Z)
    ref=reference([R[i] for i in (0,2,3)])
    moved=reference([conjugate(U,R[i]) for i in (0,2,3)])
    assert moved==conjugate(U,ref)==-ref
    assert dot(moved,conjugate(U,b[1]))==dot(ref,b[1])==-norm
    assert dot(ref,conjugate(U,b[1]))==norm
    assert dot(b[3],b[1])/norm==-Q(3,7)
    assert dot(b[3],-b[1])/norm==Q(3,7)
    print("p,q =",p,q,"interchanged pairs: 3, joint score -1, target-only score +1")

# Independent vector calculation on all keys. Use integer Gram coefficients.
expected={}
for case,basis,target,sign,order in product(range(2),range(2),range(3),
                                           (-1,1),permutations(range(4))):
    residual=[(-2,-3,-6)[j] if j==target else 0 for j in range(3)]
    expected[case,basis,target,sign,order]=sign*residual[target]//abs(residual[target])
def audit(records):
    assert len(records)==len(dict(records))==len(expected)==576
    assert dict(records)==expected
audit(rows)
print("Exact reference tests:",len(rows),"all pass")
reject("ambiguous triple",lambda:reference(R[:3]))
reject("wrong sign",lambda:audit([(rows[0][0],-rows[0][1])]+rows[1:]))
reject("missing record",lambda:audit(rows[1:]))
reject("duplicate record",lambda:audit(rows+[rows[0]]))
reject("substituted record",lambda:audit([("invalid",1)]+rows[1:]))
# Given three interchangeable commuting signs, exchanging two sign coordinates
# fixes their unordered set and joint positive projector but swaps the two.
labels=list(product((1,-1),repeat=3))
G=[diag(*(a[k] for a in labels)) for k in range(3)]
U=zeros(8)
for i,(x,y,z) in enumerate(labels):
    U[labels.index((y,x,z)),i]=1
assert U.H*U==eye(8)
assert [conjugate(U,g) for g in G]==[G[1],G[0],G[2]]
P=diag(1,*([0]*7))
assert conjugate(U,P)==P and all(g*P==P for g in G)
print("Commuting signs interchangeable on the same state. Identity admissible.")
