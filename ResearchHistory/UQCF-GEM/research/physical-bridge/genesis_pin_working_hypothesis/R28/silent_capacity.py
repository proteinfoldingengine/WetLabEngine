"""Occupied silent directions. Python 3, SymPy, assertions on. Adapted from carrier_associations.py [225]."""
import sympy as s
r=s.sqrt
R=s.Rational
def clean(A): return A.applyfunc(s.simplify)
def eq(A,B):
    if isinstance(A,s.MatrixBase):assert clean(A-B)==s.zeros(*A.shape)
    else: assert s.simplify(A-B)==0
P=lambda x:x*x.H
unit=lambda x:x/r((x.H*x)[0])
k=s.kronecker_product
I=s.eye(3)
z,x,u=I.columnspace()
a,b=unit(z+x),unit(z+x+u)
tags=[a,b,z]
G=s.Matrix.hstack(*tags).H*s.Matrix.hstack(*tags)
eq(G.det(),R(1,6))
n=s.Matrix([r(3),r(2),r(6)])/r(11)
v=unit(s.Matrix([r(2),-r(3),0]))
U=s.Matrix.hstack(v,n.cross(v))
eq(U.H*U,s.eye(2));eq(U*U.H,I-P(n))
assert all(U.extract(ij,[0,1]).det()!=0 for ij in [[0,1],[1,2],[0,2]])
# U is the archived encoding up to a logical change of basis.
Q=I-P(z)
W=s.Matrix.vstack(a.H*Q,b.H*(I-P(a))*Q,z.H*(I-P(b))*(I-P(a))*Q)*s.Matrix.hstack(x,u)
eq(W*(W.H*W).inv()*W.H,U*U.H)
pauli=[s.diag(1,-1),s.Matrix([[0,1],[1,0]]),s.Matrix([[0,-s.I],[s.I,0]])]
V=[sum((c*M for c,M in zip(t,pauli)),s.zeros(2)) for t in tags]
for m in V:eq(m.H*m,s.eye(2))
# Rectangular isometries from a common seed to silent coordinates.
for sizes in [[2],[3],[2,2],[2,3],[3,3],[2,2,3],[3,3,3]]:
    d=sum(sizes)
    T=[s.diag(*[V[i] if h==2 else tags[i] for h in sizes]) for i in range(3)]
    q=T[0].cols
    C=s.diag(*T)
    eq(C.H*C,s.eye(3*q))
    # Embed first silent coordinate on z and the rest beyond z,x,u.
    F=s.eye(d+2)[:,[0]+list(range(3,d+2))]
    eq(F.H*F,s.eye(d))
    eq(F.H*s.diag(0,1,1,*([0]*(d-1)))*F,s.zeros(d))
    for a0 in range(2):
        for b0 in range(2):
            A=s.eye(2)[:,a0]*s.eye(2)[:,b0].H
            B=U*A*U.H
            Y=clean(C*k(B,s.eye(q)/q)*C.H)
            def tr2(Y,h):return s.Matrix(3,3,lambda i,j:s.trace(Y[i*h:(i+1)*h,j*h:(j+1)*h]))
            eq(tr2(Y,d),B.multiply_elementwise(G))
            eq(U.H*tr2(clean(C.H*Y*C),q)*U,A)
    # last input is [e_2] with all three labels
    assert all(B[i,i]!=0 for i in range(3))
    M=clean(sum((Y[i*d:(i+1)*d,i*d:(i+1)*d] for i in range(3)),s.zeros(d)))
    assert M.rank()==d and B.rank()==1 and d<=3*q
    print('sizes',sizes,'occupied',d,'joint rank',q,'all four matrix units PASS')
