"""Exact controls for the order of the seven restrictions. Run with assertions."""
from itertools import combinations, product
from sympy import Matrix, eye, zeros, sqrt, I, S, diag, simplify, kronecker_product as kron
if not __debug__:
    raise RuntimeError("Enable assertions")
q=S.One
ids=range(3)
views=["".join(c) for d in (1,2,3) for c in combinations("ABC",d)]
basis=eye(8)
def ket(i): return basis[:,i]
def proj(v): return v*v.H/(v.H*v)[0]
def red(M,s):
    n=len(s)
    def idx(i,j):
        a=iter(format(int(i),"0%db"%n))
        b=iter(format(j,"0%db"%(3-n)))
        return int("".join(next(a) if k in s else next(b) for k in "ABC"),2)
    return Matrix(2**n,2**n,lambda i,j:sum(M[idx(i,t),idx(j,t)] for t in range(2**(3-n)))).applyfunc(simplify)
def spec(M):
    e=M.eigenvals()
    return sorted([simplify(a) for a in e for _ in range(e[a])],reverse=True)
def tables(R):
    assert (R*R-R).applyfunc(simplify)==zeros(8) and (R-R.H).applyfunc(simplify)==zeros(8) and R.trace()==2
    data={}
    for s in views:
        d=2**(3-len(s))
        A=red(R/2,s)
        e=spec(A)
        f=[v/d for v in e for _ in range(d)]
        assert sum(f)==1 and min(f)>=0 and max(f)<=q/2
        data[s]=f
    return data
def D(f):return sum(abs(8*v-1) for v in f)/12
def maj(f,g):return all(sum(f[:j])>=sum(g[:j]) for j in range(1,9))
def order(T,levels):
    assert sorted(sum(levels,[]))==sorted(views)
    for i,g in enumerate(levels):
        for j,h in enumerate(levels):
            for s,t in product(g,h):
                assert maj(T[s],T[t])==(i<=j)
def pur(f): return sum(v*v for v in f)
X=Matrix([[0,1],[1,0]])
Y=I*X*diag(1,-1)
Z=diag(1,-1)
flip=kron(X,X,X)
T=tables(kron(proj(Matrix([1,0,0,1])),eye(2)))
order(T,[["ABC","AB"],["A","B","C","AC","BC"]])
U=tables(kron(proj(Matrix([2,0,0,1])),eye(2)))
order(U,[["ABC","AB"],["A","B","AC","BC"],["C"]])
assert pur(U["A"])-pur(U["C"])==9*q/200
T=tables(proj(ket(0))+proj(ket(7)))
order(T,[["ABC"],["AB","AC","BC"],["A","B","C"]])
print("exception: 2 levels | unequal Schmidt and repetition: 3 each")
w=(-1+I*sqrt(3))/2
u=(ket(1)+w*ket(2)+w.conjugate()*ket(4))
T=tables((proj(u)+proj(flip*u)).applyfunc(simplify))
for p in ["AB","AC","BC"]:
    assert T[p]==[q/4]*2+[q/12]*6
    assert all(pur(T[p])-pur(T[i])==q/24 for i in p)
print("equal two-body weights: all six embedded purity gains = 1/24")
u=3*ket(0)+2*ket(3)+ket(5)
T=tables(proj(u)+proj(flip*u))
assert all(T[s]==[q/8]*8 for s in "ABC")
for s,row,d in zip(["AB","AC","BC"],[[9,9,9,1],[16,4,4,4],[25,1,1,1]],[2,3,6]):
    assert T[s]==[v*q/56 for v in row for _ in range(2)] and D(T[s])==q*d/7
assert maj(T["BC"],T["AB"]) and maj(T["BC"],T["AC"])
assert not maj(T["AB"],T["AC"]) and not maj(T["AC"],T["AB"])
print("crossing: D = 2/7, 3/7, 6/7 | BC dominates AB and AC | AB and AC incomparable")
T=tables(proj(3*ket(0)+ket(7))+proj(sqrt(7)*ket(2)+sqrt(3)*ket(5)))
assert D(T["AB"])==D(T["A"])==2*q/5
assert maj(T["AB"],T["A"]) and not maj(T["A"],T["AB"])
print("equal-weight tie: D_AB = D_A = 2/5 with AB strictly above A")
P=kron(Matrix([[1,1],[0,0],[0,0],[1,-1]])/sqrt(2),eye(2))
def model(c,u,v):
    J=(3*kron(Z,eye(2))+kron(eye(2),c)+kron(X,u)+kron(Y,v))/5
    return tables((P*(eye(4)+J)*P.H/2).applyfunc(simplify))
top=[["ABC"],["AB"]]
order(model(zeros(2),zeros(2),4*Z),top+[["AC","BC","A","B","C"]])
order(model(zeros(2),4*Z,zeros(2)),top+[["AC","BC"],["A","B","C"]])
T=model(Z,sqrt(3)*X,3*X+sqrt(3)*Y)
order(T,top+[["AC","BC"],["C"],["A","B"]])
assert [D(T[s]) for s in ("ABC","AB","AC","C","A")]==[1,11*q/15,4*q/15,2*q/15,0]
print("fixed AB: 3, 4, 5 levels | five distances = 1, 11/15, 4/15, 2/15, 0")
Z3=kron(Z,Z,Z)
assert all(red(Z3,s)==zeros(2**len(s)) for s in views if s!="ABC")
assert ((eye(8)+Z3)/2).rank()==4
print("rank-four parity: every proper reduction silent")
