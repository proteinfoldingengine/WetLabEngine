"""Coordinator corroboration; no import from author verifier or reviewer code.
Exact Gaussian integer arithmetic, finite fixed stocks; explicit exceptions.
Checks the reported color collision/permutation group and extra reducible control.
"""
from collections import Counter
from itertools import product
import sympy as s
def require(condition, detail):
    if not condition:
        raise RuntimeError(detail)
# Pauli representatives on bits: X shifts the index, Z signs it.
# Labels x,z for the two coordinates are concatenated as 4 bits.
v = [(1,2),(3,5),(7,11),(13,17)]
def stock(g):
    x,z = g>>2, g&3
    return [tuple((-1)**((z & (k^x)).bit_count()) * n for n in v[k^x]) for k in range(4)]
def numerator(u,v):
    r=sum(a*c+b*d for (a,b),(c,d) in zip(u,v))
    i=sum(a*d-b*c for (a,b),(c,d) in zip(u,v))
    return r*r+i*i
rays=[stock(i) for i in range(16)]
norm=sum(a*a+b*b for a,b in v)
colors=[[numerator(u,v) for v in rays] for u in rays]
require(norm==667,"norm")
require(all(colors[i][j]==colors[0][i^j] for i,j in product(range(16),repeat=2)),"translation identity")
off=colors[0][1:]
count=Counter(off)
singletons=[i for i in range(1,16) if count[colors[0][i]]==1]
span={0}
for i in singletons: span |= {i^j for j in span}
require(len(count)==14 and len(singletons)==13 and len(span)==16,"color multiplicity/span")
require(min(off)==196 and max(off)==346921 and count[484]==2,"color extrema/collision")
# Full color-preserving bijections: recursively map each vertex to unused vertices
# and require preservation of each known edge. No presumed translation action.
found=[]
def walk(mapping,unused):
    i=len(mapping)
    if not unused: found.append(tuple(mapping));return
    for j in sorted(unused):
        if all(colors[i][k]==colors[j][mapped] for k,mapped in enumerate(mapping)):
            walk(mapping+[j],unused-{j})
walk([],set(range(16)))
require(set(found)=={tuple(x^a for x in range(16)) for a in range(16)},"full color automorphism group")
print("seed norm",norm,"overlap denominator",norm**2,"range",min(off),max(off))
print("colors",len(count),"collision",[(k,n) for k,n in count.items() if n>1],"strict 15-color test",len(count)==15)
print("singleton labels",len(singletons),"span",len(span),"full color permutations",len(found))
# Extra review control: reducible projective 2+2, X and Z act on first bit.
X=s.Matrix([[0,1],[1,0]]); Z=s.diag(1,-1); ident=s.eye(2)
G=[s.kronecker_product(A,ident) for A in (X,Z)]
B=[]
for i in range(4):
    for j in range(i,4):
        m=s.zeros(4);m[i,j]=m[j,i]=1;B.append(m)
def vec(m): return s.Matrix(list(m))
def common(signs):
    cols=[s.Matrix.vstack(*(vec(U.T*q*U-e*q) for U,e in zip(G,signs))) for q in B]
    return s.Matrix.hstack(*cols).nullspace()
dims=[]
for signs in product((1,-1),repeat=2):
    kernel=common(signs)
    q=sum((s.Symbol('t'+str(i))*sum((c*b for c,b in zip(k,B)),s.zeros(4)) for i,k in enumerate(kernel)),s.zeros(4))
    det=s.expand(q.det())
    dims.append((signs,len(kernel),det!=0))
require(sorted(n for _,n,_ in dims)==[1,3,3,3] and all(d for _,_,d in dims),"reducible 2+2")
print("reducible 2+2",dims)
# Tensor basis and gauge check independent of common nullspace basis.
U=s.kronecker_product(s.Matrix([[1,1],[1,-1]])/s.sqrt(2),s.eye(2))*s.Matrix([[1,0,0,0],[0,1,0,0],[0,0,0,1],[0,0,1,0]])
require(s.simplify(U.H*U)==s.eye(4),"unitary gauge")
pauli=[s.kronecker_product(a,b) for a,b in product((ident,X,Z,X*Z),repeat=2)]
forms=[q for q in pauli if q==q.T]
gens=[s.kronecker_product(X,ident),s.kronecker_product(Z,ident),s.kronecker_product(ident,X),s.kronecker_product(ident,Z)]
G2=[s.simplify(l*U*g*U.H) for g,l in zip(gens,(s.I,(3+4*s.I)/5,-1,(5-12*s.I)/13))]
signatures=set()
for q in forms:
    q2=s.simplify(U.conjugate()*q*U.H)
    require(q2==q2.T and s.simplify(q2.H*q2)==s.eye(4),"gauge transported form")
    sig=[]
    for g in G2:
        a=s.simplify(g.T*q2*g)
        i,j=next((i,j) for i,j in product(range(4),repeat=2) if q2[i,j]!=0)
        c=s.simplify(a[i,j]/q2[i,j])
        require(s.simplify(a-c*q2)==s.zeros(4),"gauge eigenline")
        sig.append(c)
    signatures.add(tuple(sig))
require(len(signatures)==10,"gauge signatures")
print("entangling/phase gauge exact common signatures",len(signatures))
print("Scope: synthetic relations only; no empirical occurrence, receiver or event.")
