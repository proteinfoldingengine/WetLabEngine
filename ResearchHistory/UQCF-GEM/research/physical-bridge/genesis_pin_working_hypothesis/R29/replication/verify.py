"""R29 comparison. Python 3 with SymPy. Run without optimization."""
from itertools import product, combinations
from sympy import I, eye, diag, Matrix, zeros, kronecker_product as kron, expand, im
if not __debug__:
    raise RuntimeError("Assertions required")

def tr(a,w):
    m=eye(a[0].rows)
    for j in w:
        m=m*a[j]
    return expand(m.trace())

def short(a,b,k):
    n=0
    for l in range(1,k+1):
        for w in product(range(len(a)), repeat=l):
            assert tr(a,w)==tr(b,w)
            n+=1
    return n

def rays(v):
    return [x*x.H/(x.H*x)[0] for x in v]

def ring(z):
    e=eye(4).columnspace()
    return [e[j]+z[j].conjugate()*e[(j+1)%4] for j in range(4)]

# Circle dance and projective equivalence. Avoid singular all-plus frame.
a,b,c=[ring(z) for z in [(1,1,1,-1),(1,1,1,I),(I,I,1,1)]]
for v in (a,b,c):
    assert Matrix.hstack(*v).rank()==4
    assert all(bool((v[i].H*v[j])[0])==(abs(i-j)!=2) for i,j in combinations(range(4),2))
p,q,t=map(rays,(a,b,c))
assert short(p,q,3)==84
assert tr(p,range(4))*16==-1
assert tr(q,range(4))*16==I
# z'_j = z_j d_j / d_(j+1)
D=diag(1,-I,-1,-1)
assert all(D*x*D.H==y for x,y in zip(p,t))
print("Circle 84 equal, products",tr(p,range(4)),tr(q,range(4)),"gauge OK")

# R29 comparison, normalized effects
def effects(v):
    out=[]
    for x in v:
        m=x*x.H
        h=m-diag(*m.diagonal())
        out.extend([(eye(4)+s*h)/4 for s in (1,-1)])
    return out

def gap(x,y):
    g=tr([x,y],(0,0,1,1))-tr([x,y],(0,1,0,1))
    h=x*y-y*x
    assert 2*g==(h.H*h).trace()
    return g

u,v=effects(a),effects(b)
assert short(u,v,3)==584
for x in [u,v]:
    assert sum(gap(h,k)!=0 for h,k in combinations(x,2))==16
    print("Effects 16/28 noncommuting, loop",tr(x,(0,2,4,6)))
assert tr(u,(0,2,4,6))!=tr(v,(0,2,4,6))

# Yan-Ling Wang Prop 2 and Thm 3
r=diag(1,1,0,0)/2
s=diag(1,0,1,0)/2
e,f,g,h=eye(4).columnspace()
t=sum(rays([e+g,f+h]),zeros(4))/2
assert short([r,s],[r,t],3)==14 and gap(r,s)==0 and gap(r,t)>0
print("Wang 14 equal, gaps",gap(r,s),gap(r,t))

# Wang and Guo Thm 2 sharpness at d=3, alternative witness
e,f,g=eye(3).columnspace()
A=rays([e,e+f,f+g,e-f+I*g])
assert all(im(tr(A,w))==0 for l in range(1,4) for w in product(range(4),repeat=l))
assert im(tr(A,range(4)))!=0
print("Pure 84 real, fourth",tr(A,range(4)))

# Wang and Guo supplemental Prop 7 at d=4 with scaled cosine samples 3,-4,-3,4
K=zeros(4)
for i in range(3):
    K[i,i+1]=K[i+1,i]=1
K[3,0],K[0,3]=I,-I
B=[(6*eye(4)+x)/24 for x in [diag(3,-4,-3,4),K]]
assert all(x.is_positive_definite and x.trace()==1 for x in B)
assert all(im(tr(B,w))==0 for l in range(1,8) for w in product(range(2),repeat=l))
z=tr(B,[0,0,0,1,0,1,1,1])
assert im(z)!=0
print("Mixed 254 real, eighth",z)

# Wang and Guo supplemental Prop 13, Eqs 52-55
X=Matrix([[0,1],[1,0]])
Y=Matrix([[0,-I],[I,0]])
Z=diag(1,-1)
G=[kron(X,eye(2)),kron(Z,X),kron(Z,Z),kron(Y,eye(2))]
S=G[0]*G[1]*G[2]
assert S*S.conjugate()==-eye(4) and S.H*S==eye(4)
for x in G:
    assert x.H==x and x*x==eye(4) and x.trace()==0
    assert S*x.conjugate()*S.H==x
assert all(x*y==-y*x for x,y in combinations(G,2))
M=[]
for mask in product([0,1],repeat=4):
    m=eye(4)
    for bit,x in zip(mask,G):
        if bit: m=m*x
    assert m.trace()==(0 if any(mask) else 4)
    M.append(m.reshape(16,1))
assert Matrix.hstack(*M).rank()==16
print("Clifford 16 monomials span M4, antiunitary square -I")

# Post-review checks, including the authors' exact angles
from sympy import Rational, cos, sin, pi, simplify
assert len(B[0].eigenvals())==4
for x in G:
    state=(2*eye(4)+x)/8
    assert state.trace()==1 and state.is_positive_definite
    assert state.eigenvals()=={Rational(1,8):2,Rational(3,8):2}
print("All four state spectra 1/8 twice, 3/8 twice")
for d in (3,4):
    H=diag(*(cos(pi/(2*d)+2*pi*j/d) for j in range(d)))
    L=zeros(d)
    for j in range(d-1):
        L[j,j+1]=L[j+1,j]=1
    L[d-1,0],L[0,d-1]=I,-I
    pair=[(eye(d)+x/4)/d for x in (H,L)]
    assert len(pair[0].eigenvals())==d
    assert all(simplify(x.trace())==1 and x.is_positive_definite for x in pair)
    for l in range(1,2*d):
        for w in product(range(2),repeat=l):
            assert simplify(im(tr(pair,w)))==0
    value=simplify(im(tr(pair,[0]*(d-1)+[1,0]+[1]*(d-1))))
    assert simplify(value+d*sin(2*pi/d)/(2**(d-2)*(4*d)**(2*d)))==0
    print("Original Prop 7",d,2**(2*d)-2,"real, imaginary part",value)
