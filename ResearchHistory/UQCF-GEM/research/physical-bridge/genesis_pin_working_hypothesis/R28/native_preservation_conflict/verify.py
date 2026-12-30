"""Exact native retention tests. Python 3, SymPy, assertions on."""
from itertools import combinations
import sympy as s
from sympy import I, Matrix as M, Rational as Q, diag, eye, sqrt, zeros
if not __debug__:
    raise RuntimeError("assertions required")
PARENT = "1284c54311bfa4fcd32574878ae8baf82ab633da"
X,Y,Z = [eye(3)[:,i] for i in range(3)]
vs = (X,Y,Z,-(2*X+3*Y+6*Z)/7)
edges = ((0,1),(0,2),(1,2))
k,n,m = [(vs[i]-vs[j])/sqrt(2) for i,j in edges]
def sq(x):
    return x.dot(x)
def sigma(v):
    x,y,z = v
    return M([[z,x-I*y],[x+I*y,-z]])
def simp(x):
    return x.applyfunc(lambda e:s.simplify(s.expand(e)))
def iso(V):
    assert simp(V.H*V) == eye(4)
def states(t):
    p,q=(1+t)/2,(1-t)/2
    assert p>=q>0 and p<1
    return [(eye(4)+diag(p*sigma(v),-q*sigma(v)))/4 for v in vs]
def reduced(W,b,first):
    if first:
        return simp(M(2,2,lambda i,j:W[b*i:b*i+b,b*j:b*j+b].trace()))
    return simp(W[:b,:b]+W[b:,b:])
def qubit_sq(H):
    assert simp(H-H.H)==zeros(2) and s.simplify(H.trace())==0
    return s.simplify(s.expand((H*H).trace()/2))
def check(V,rho):
    iso(V)
    images = [simp(V*R*V.H) for R in rho]
    for W,R in zip(images,rho):
        assert simp(V.H*W*V-R)==zeros(4)
    return images
def ratio2(W,edge,b,first,p=None,q=None):
    i,j = edges[edge]
    D = reduced(W[i]-W[j],b,first)
    if D.rows==2:
        return s.simplify(8*qubit_sq(D))
    assert D[:2,2:]==D[2:,:2]==zeros(2)
    l=qubit_sq(D[:2,:2])
    r=qubit_sq(D[2:,2:])
    assert s.simplify(l*q*q-r*p*p)==0
    return s.simplify(8*l/(p*p)) # D_global^2=1/8 and p+q=1
def flag(a):
    S=diag(sigma(k),-sigma(k))
    P=(eye(4)+S)/2
    return s.kronecker_product(M([1,0]),P)+s.kronecker_product(M([sqrt(1-a*a),a]),eye(4)-P)

A,B,C,u=s.symbols("A B C u",real=True)
a=A*k+B*(n+m)/sqrt(3)+C*k.cross(n+m)/sqrt(3)
assert n-m==k and n.dot(m)==Q(1,2)
assert s.expand((sq(n.cross(a))+sq(m.cross(a)))/2-3*A*A/4-B*B/4-C*C)==0
assert s.simplify((1+u)/2+3*u/4-1-(5*u-2)/4)==0
assert s.cancel((4/(2+5*u))*((1+u)/2+3*u/4))==1
root=(5+3*sqrt(2))/14
assert s.simplify(28*root**2-20*root+1)==0 and 5*root-2>0
assert s.expand((5*u-2)**2-3*(1-u*u))==28*u*u-20*u+1
print("Projection identity and thresholds verified. Triple 2/5. Mixed pair (5+3*sqrt(2))/14.")

U=diag(eye(2),sigma(Z))
ts=(s.S.Zero,Q(1,2),sqrt(Q(2,5)),Q(2,3),Q(7,10),Q(3,4),Q(9,10))
for t in ts:
    p,q=(1+t)/2,(1-t)/2
    rho=states(t)
    second=check(U,rho)
    g=[t*t,(1+t*t)/2,(1+t*t)/2]
    native=[ratio2(rho,0,2,False)]+[ratio2(second,j,2,False) for j in (1,2)]
    assert all(s.simplify(x-y)==0 for x,y in zip(native,g))
    L=2/sqrt(2+5*t*t)
    W=check(flag(L*t),rho)
    got=[ratio2(W,j,4,j==0,p,q) for j in range(3)]
    assert all(s.simplify(x-L*L*y)==0 for x,y in zip(got,g))
    print("t =",t,"native and flag triples match, common scale squared =",s.simplify(L*L))

def spin(v):
    # Columns respectively diagonalize the +1 and -1 lines.
    x,y,z=v
    return M([[1+z,-x+I*y],[x+I*y,1+z]])/sqrt(2*(1+z))
def crossed(j):
    d,h=(n,k) if j==1 else (m,-k)
    assert d.dot(h)==Q(1,2)
    F=spin((2*d+h)/sqrt(7))
    G=spin(d-h)
    W=diag(F.H,G.H)
    # Columns of the inverse are strong +, weak +, weak -, strong -.
    return W.extract([0,2,3,1],range(4))

t=Q(7,10)
rho=states(t)
floors=[t*t,(1+t*t)/2,(1+t*t)/2]
assert s.simplify(floors[1]+3*floors[0]/4-1)==Q(9,80)
assert Q(2,5)<t*t<root
pairs={}
for j in [1,2]:
    W=check(crossed(j),rho)
    aa=ratio2(W,0,2,True)
    bb=ratio2(W,j,2,False)
    assert s.simplify(aa-(Q(17,20)*2/sqrt(7)+Q(3,40))**2)==0
    assert s.simplify(bb-(Q(17,20)*5/(2*sqrt(7))+Q(3,40))**2)==0
    assert aa>floors[0] and bb>floors[j]
    pairs[j]=W
rows=[]
for mask in range(8):
    idx=tuple(j for j in range(3) if (mask>>j)&1)
    if len(idx)==3:
        assert 3*floors[0]/4+min(floors[1:])>1
        rows.append((idx,False))
        continue
    W=pairs[2 if 2 in idx else 1] if 0 in idx else check(U,rho)
    assert all(s.simplify(ratio2(W,j,2,j==0)-floors[j])>=0 for j in idx)
    rows.append((idx,True))
expected={idx:size<3 for size in range(4) for idx in combinations((0,1,2),size)}
def verify(data,parent=PARENT,count=8):
    assert parent==PARENT and len(data)==count==len(expected)
    assert len(dict(data))==len(data) and dict(data)==expected
def reject(f,*args):
    try:
        f(*args)
    except AssertionError:
        return
    raise ValueError("mutation accepted")
verify(rows)
reject(verify,rows[1:])
reject(verify,rows+rows[:1])
reject(verify,rows[1:]+[rows[1]])
reject(verify,rows[:-1]+[((0,1,2),True)])
reject(iso,2*U)
reject(verify,rows,PARENT,7)
reject(verify,rows,"0"*40)
print("t=7/10: all seven proper subsets have 2 by 2 witnesses. Full set exceeds bound by 9/80.")
print("Full set requires loss of at least 1-sqrt(80/89) in one native distance. Seven mutations rejected.")
