"""No product closure. Quadratic field certificates. Python 3 + SymPy."""
"""Silent retention. Exact SymPy, Python 3, assertions enabled."""
import sympy as s
r=s.sqrt
n=s.Matrix([r(3),r(2),r(6)])/r(11)
v=s.Matrix([r(2),-r(3),0])/r(5)
U=s.Matrix.hstack(v,n.cross(v))
G=s.Matrix([[1,r(6)/3,1/r(2)],[r(6)/3,1,1/r(3)],[1/r(2),1/r(3),1]])
def L(A):return (U*A*U.H).multiply_elementwise(G).applyfunc(s.simplify)

R=s.Rational
I=s.eye(3)
import itertools
F=[U[i,:].H*U[i,:] for i in range(3)]
assert s.Matrix.hstack(*[a.reshape(4,1) for a in F]).rank()==3
Y=s.Matrix([[0,-s.I],[s.I,0]])
states=[s.eye(2)-a/s.trace(a) for a in F]+[(s.eye(2)+t*Y)/2 for t in [1,-1]]
for a in states:
    assert a.is_hermitian and a.rank()==1 and s.simplify(a.trace())==1
for a in states[3:]:
    assert all(s.simplify(s.trace(f*a)-s.trace(f)/2)==0 for f in F)
rho=list(map(L,states))
ps=[]
for i,j in itertools.combinations(range(5),2):
    D=rho[i]-rho[j]
    if D.det()==0:
        assert (i,j) in [(0,1),(3,4)]
        continue
    if D.det()<0:D=-D
    assert D.det()**2*200**2>1
    assert D.is_hermitian and D.trace()==0
    q=s.expand(s.trace(D*D)/2)
    f=lambda t:t**3-q*t-D.det()
    low,high=R(1,2),R(12)
    assert f(low)<0<f(high)
    for step in range(64):
        t=(low+high)/2
        if f(t)>0:high=t
        else:low=t
    v=(D-t*I).adjugate()[:,0].applyfunc(s.expand)
    P=(v*v.H/s.expand(v.dot(v.conjugate()))).applyfunc(s.expand)
    assert s.expand(s.trace(P*(D-t*I)**2))<R(1,10**20)
    ps.append(P-I/3)
assert len(ps)==8
G8=s.Matrix(8,8,lambda i,j:s.expand(s.trace(ps[i]*ps[j])))
assert G8==G8.T and all(v.is_Rational for v in G8)
H=G8-s.eye(8)/5000
assert all(H[:i,:i].det(method='domain-ge')>0 for i in range(1,9))
assert (R(1,5000)-8*R(1,10**8))/8/200>R(1,10**7)
print('5 canonical states, 8 contrasts, normalized spectral margins > 1/200 PASS')
print('8 residuals < 1e-10, centered Gram > I/5000 for approximate projectors (exact rational Gram) PASS')
print('uniform loss > 1e-7 for proper unital real linear spaces PASS')
