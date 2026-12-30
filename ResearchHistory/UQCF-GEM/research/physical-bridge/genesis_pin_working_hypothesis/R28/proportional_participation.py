"""F16 [242]. Python 3 and SymPy with assertions enabled. Matrices from [238]."""
import sympy as s
import itertools
r=s.sqrt
R=s.Rational
I=s.eye(3)
n=s.Matrix([r(3),r(2),r(6)])/r(11)
v=s.Matrix([r(2),-r(3),0])/r(5)
U=s.Matrix.hstack(v,n.cross(v))
G=s.Matrix([[1,r(6)/3,1/r(2)],[r(6)/3,1,1/r(3)],[1/r(2),1/r(3),1]])
def simp(A):return A.applyfunc(lambda x:s.simplify(x.expand()))
def L(A):return simp((U*A*U.H).multiply_elementwise(G))
assert U.H*U==s.eye(2) and all(G[:j,:j].det()>0 for j in (1,2,3))
F=[U[i,:].H*U[i,:] for i in range(3)]
X,Y,Z=s.Matrix([[0,1],[1,0]]),s.Matrix([[0,-s.I],[s.I,0]]),s.diag(1,-1)
states=[s.eye(2)-a/s.trace(a) for a in F]+[(s.eye(2)+t*Y)/2 for t in [1,-1]]
assert all(a.is_hermitian and a.rank()==1 and s.simplify(a.trace())==1 for a in states)
rho=list(map(L,states))
M=L(s.eye(2)/2)
assert simp(I/2-M-(n*n.T).multiply_elementwise(G)/2)==s.zeros(3)
d2=[s.simplify(-(states[i]-states[j]).det()) for i,j in itertools.combinations(range(5),2)]
assert set(d2)=={R(11,12),R(11,20),R(11,15),R(1,2),s.S.One}
for j in [3,4]:
    assert s.Matrix.hstack(*[(states[i]-states[0]).reshape(4,1) for i in [1,2,j]]).rank()==3
print('two tetrahedra, five pure vertices, minimum squared distance',min(d2))
k,d=R(64485,100000),R(707,1000)
assert d**2<min(d2) and (1+d)*k>1
bound=d*k*((1+d)*k-1)
assert bound>R(459,10000)
print('rational lower estimate',bound)
# One exact archived example E, an orthogonal projection equal to its square root
h=s.Matrix([1,-1,0])+(1+s.I*r(7))*s.Matrix([1,1,2])/2
E=simp(I-h*h.H/14)
assert E.rank()==2 and simp(E**2)==E
terms=[simp(E*a*E) for a in rho]
assert all(a.trace()==R(6,7) for a in terms)
K=s.Matrix(5,5,lambda i,j:s.simplify(s.trace(terms[i]*terms[j]).expand()))
assert K==K.T
assert K==s.Matrix(5,5,lambda i,j:s.simplify(s.trace(E*rho[i]*E*rho[j]).expand()))
test=[K[i,i]-K[i,j] for i,j in itertools.permutations(range(5),2)]
assert min(test)>bound
print('20 ordered comparisons, example minimum',min(test))
for q in [R(1,7),R(2,7),R(4,7)]:
    for A,B in zip(terms,rho):
        assert simp((s.sqrt(q)*E)*B*(s.sqrt(q)*E)-q*A)==s.zeros(3)
print('unequal proportional terms retain every normalized matrix')
# Binary split identity. Rotate the contrast axis to z.
c,x,y,z=s.symbols('c x y z',real=True)
q=c*s.eye(2)+x*X+y*Y+z*Z
for a,b in [(q,c),(s.eye(2)-q,1-c)]:
    J=a*Z
    assert s.expand(J.trace()**2-4*J.det()-4*(b*b-x*x-y*y))==0
# Exact equality on a single axis, strict loss on a perpendicular axis
for eps in [R(1,4),R(1,1000)]:
    for D,ratio in [(Z,1),(X,s.sqrt(1-4*eps**2))]:
        A=s.diag(s.sqrt(R(1,2)+eps),s.sqrt(R(1,2)-eps))
        B=X*A*X
        def norm(H):return s.simplify(s.sqrt(H.trace()**2-4*H.det()))
        assert s.simplify(norm(A*D*A)+norm(B*D*B)-2*ratio)==0
print('symbolic trace and determinant identity, aligned and transverse controls passed')
