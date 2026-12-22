"""Exact rational certificates for the impossible-label triangle. Python 3 + SymPy."""
"""Silent retention. Exact SymPy, Python 3, assertions enabled."""
import sympy as s
r=s.sqrt
n=s.Matrix([r(3),r(2),r(6)])/r(11)
v=s.Matrix([r(2),-r(3),0])/r(5)
U=s.Matrix.hstack(v,n.cross(v))
G=s.Matrix([[1,r(6)/3,1/r(2)],[r(6)/3,1,1/r(3)],[1/r(2),1/r(3),1]])
def L(A):return (U*A*U.H).multiply_elementwise(G).applyfunc(s.simplify)

I=s.eye(3)
R=s.Rational
rho=[]
for i in range(3):
    F=U[i,:].H*U[i,:]
    A=s.eye(2)-F/s.trace(F)
    assert A.rank()==1 and s.simplify(s.trace(A))==1
    B=L(A)
    assert B[i,i]==0 and B.rank()==2 and s.trace(B)==1
    rho.append(B)
A,B,C=rho[2]-rho[0],rho[2]-rho[1],rho[1]-rho[0]
assert [a.det() for a in (A,B,C)]==[R(3,100),R(1,25),0]
print('states', [x.tolist() for x in rho])
def cert(D,lo,hi):
    # Characteristic cubic t^3-qt-det. Bracket all roots, then the positive one tightly.
    q=s.trace(D*D)/2
    f=lambda t:t**3-q*t-D.det()
    for a,b in [(R(-1),R(-1,2)),(R(-1,5),R(-7,100)),(R(3,5),R(9,10))] if D.det() else [(R(-1),R(-4,5)),(R(-1,10),R(1,10)),(R(4,5),R(9,10))]:
        assert f(a)*f(b)<0
    a,b=R(lo,10**13),R(hi,10**13)
    assert f(a)<0<f(b) and b-a<=R(1,10**8)
    # Projector of a rational approximate eigenvector.
    v=(D-a*I)[:,0].cross((D-a*I)[:,1])
    P=v*v.T/v.dot(v)
    assert P.trace()==1 and P*P==P
    assert s.trace(P*(D-a*I)**2)<R(1,10**18)
    return P
P=cert(A,6267879070452,6267879070453)
Q=cert(B,7707898802565,7707898802566)
H=cert(C,8249579113843,8249579113844)
K=cert(-C,8249579113843,8249579113844)
assert R(58,100)<s.trace(P*Q)<R(59,100)
for V,b in [(H,R(6,1000)),(K,R(8,10000))]:
    M=P+Q+V-(b+R(3,10**8))*I
    assert all(M[:i,:i].det()>0 for i in [1,2,3])
eps=R(1,10**6)
p=R(1,50000)
assert R(7,100)*p>eps
assert R(2,5)*(R(6,1000)-2*p)*(R(8,10000)-2*p)>eps
print('spectral residuals, overlaps, both frame bounds and loss arithmetic PASS')
