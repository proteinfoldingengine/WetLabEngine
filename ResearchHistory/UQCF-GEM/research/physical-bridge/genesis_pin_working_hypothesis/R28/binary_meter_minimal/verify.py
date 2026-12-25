"""Deterministic exact replay: measure the displayed binary witnesses directly."""
import sympy as s

Q = s.Rational
I = s.eye(2)
Z = s.diag(1,-1)
X = s.Matrix([[0,1],[1,0]])
C = s.Matrix([[0,Q(1,2)],[Q(1,2),1]])
J = s.Matrix([[-1,-Q(1,2)],[-Q(1,2),0]])


def require(test, msg):
    if not test:
        raise ValueError(msg)


def eq(a, b):
    values = list(a-b) if isinstance(a,s.MatrixBase) else [a-b]
    return all(s.simplify(v) == 0 for v in values)


def factor(g):
    a,b,d = g[0,0],g[0,1],g[1,1]
    if a == 0:
        require(b == 0, "zero pivot")
        return s.diag(0,s.sqrt(d))
    return s.Matrix([[s.sqrt(a), b/s.sqrt(a)],
                     [0,s.sqrt(s.simplify(d-b*b/a))]])


def eigen_rows(m):
    a,b,d = m[0,0],m[0,1],m[1,1]
    if b == 0:
        return I if a >= d else X
    high = s.simplify((a+d+s.sqrt((a-d)**2+4*b*b))/2)
    v = s.Matrix([b,high-a])
    v /= s.sqrt(s.simplify(v.dot(v)))
    return s.Matrix([[v[0],v[1]],[-v[1],v[0]]])


def meter(e,f,x):
    g=s.Matrix([[1-e,x],[x,f]])
    a,b=factor(g),factor(I-g)
    a=(eigen_rows(a*C*a.T)*a).applyfunc(s.simplify)
    b=(eigen_rows(b*J*b.T)*b).applyfunc(s.simplify)
    return a.col_join(b)


def read(w,y):
    v0,v1=w[:,0],w[:,1]
    vp=(v0+v1)/s.sqrt(2)
    yy=s.kronecker_product(I,y)
    k=(vp.H*s.kronecker_product(Z,y)*vp)[0]
    d=((v0.H*yy*v0)[0]-(v1.H*yy*v1)[0])/2
    e=(v0.H*s.diag(0,0,1,1)*v0)[0]
    f=(v1.H*s.diag(1,1,0,0)*v1)[0]
    return tuple(s.simplify(t) for t in (e,f,k,d))


cases=[
 ("balanced",Q(9,100),Q(9,100),0,Q(3,5)),
 ("unclipped",Q(1,16),Q(3,4),Q(33,416),s.sqrt(26)/4),
 ("clipped",Q(1,100),Q(3,4),Q(1,20),Q(1,25)+s.sqrt(138)/10),
 ("one-zero",0,Q(1,2),0,s.sqrt(3)/2),
 ("perfect",0,0,0,0),
 ("full-flip",1,1,0,2)]
for label,e,f,x,cap in cases:
    e,f,x,cap=map(s.sympify,(e,f,x,cap))
    w=meter(e,f,x)
    require(eq(w.H*w,I),"global isometry")
    e1,f1,k,d=read(w,Z)
    require(eq(e1,e) and eq(f1,f) and eq(k-d,cap),"wrong measured optimum")
    _,_,kr,dr=read(s.kronecker_product(I,X)*w,Z)
    require(eq(kr-dr,-cap),"wrong opposite sign")
    er,fr,ks,ds=read(s.kronecker_product(X,I)*w*X,Z)
    require(eq(er,f) and eq(fr,e) and eq(ks-ds,-cap),"label covariance")
    h=s.sqrt(min((1-e)*f,e*(1-f)))
    scalar=abs(f-e)+2*h
    x_edge=h if f>=e else -h
    _,_,k0,d0=read(meter(e,f,x_edge),I)
    require(d0 == 0 and eq(abs(k0),scalar),"scalar saturation")
    require((scalar<cap) if (e!=0 or f!=0) else eq(scalar,cap),"strict obstruction")
    print(label,"binary",cap,"scalar",s.simplify(scalar))

# Complete one witness on the same physical input/output dimensions.
w=meter(Q(9,100),Q(9,100),s.S.Zero)
perp=s.GramSchmidt(w.H.nullspace(),True)
u=w.row_join(s.Matrix.hstack(*perp))
require(eq(u.H*u,s.eye(4)) and eq(u*u.H,s.eye(4)),"unitary completion")
e,f,k,d=read(s.eye(4)[:,[0,2]],Z)
require(eq(e,0) and eq(f,0) and eq(k-d,0),"idle identity")
print("2x2 output, unitary completion and identity controls passed")
