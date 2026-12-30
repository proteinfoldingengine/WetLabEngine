"""F16 [236]. Run with Python 3, SymPy, assertions enabled."""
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


P=U*U.H
assert U.H*U==s.eye(2) and all(G[:j,:j].det()>0 for j in (1,2,3))
C=G.cholesky().T
assert C.H*C==G
def adj(E):return (U.H*E.multiply_elementwise(G)*U).applyfunc(s.simplify)
def T(E):return (C*E.T.multiply_elementwise(P)*C.H).applyfunc(s.simplify)
center=L(s.eye(2)/2)
assert center==(rho[3]+rho[4])/2
assert sum([s.trace(f)*a/2 for f,a in zip(F,rho)],s.zeros(3))==center
for i,j in itertools.product(range(3),repeat=2):
    E=I[:,i]*I[:,j].T
    assert s.simplify(T(E).trace()-adj(E).trace())==0
    for A in states:
        assert s.simplify(s.trace(E*L(A))-s.trace(adj(E)*A))==0
t=s.symbols('t')
p=s.Poly(T(I).charpoly(t).as_expr(),t)
assert p.as_expr()==t**3-2*t**2+R(74,121)*t-R(60,1331)
lo,hi=R(164485,100000),R(164486,100000)
assert p.eval(lo)<0<p.eval(hi) and T(I).trace()==2
print('largest eigenvalue in (1.64485,1.64486), tail or contrast > 0.64485')

# Finite four-state conversion, both conjugate choices
pauli=[s.Matrix([[0,1],[1,0]]),Y,s.diag(1,-1)]
for j in (3,4):
    rs=[s.Matrix([s.trace(f*a) for a in pauli]) for f in states[:3]+[states[j]]]
    diffs=[rs[m]-rs[n] for m,n in itertools.combinations(range(4),2)]
    assert s.Matrix.hstack(*diffs).rank()==3
    tests=[]
    for a,b in itertools.combinations(diffs,2):
        w=a.cross(b)
        assert w.dot(w)>0
        tests.append(s.simplify(sum(abs(w.dot(d)) for d in diffs)**2/w.dot(w)))
    assert len(tests)==15 and min(tests)==9
    print('endpoint',j,'pair-plane intersections checked',len(tests),'minimum squared sum',min(tests))
assert (lo-1)/4>R(16121,100000)

u=s.Matrix([1,-1,0])
v=s.Matrix([1,1,-1])
k=s.Matrix([1,1,2])
hs=[u+(1+sign*s.I*r(7))*k/2 for sign in (1,-1)]+[u+v/6+(-13+s.I*r(119))*k/12]
assert s.Matrix.hstack(*hs).rank()==3
S=s.zeros(3)
for h,mass in zip(hs,[2,2,R(5,2)]):
    E=h*h.H
    M=C*s.diag(*h.conjugate())*U
    assert (M.H*M-adj(E)).applyfunc(s.simplify)==s.zeros(2)
    assert (M*M.H-T(E)).applyfunc(s.simplify)==s.zeros(3)
    assert adj(E)==mass*s.eye(2)
    S+=E/48
assert s.trace(S).simplify()==R(505,576)
assert adj(I-S)==R(83,96)*s.eye(2)
assert all(s.simplify((hs[i].H*hs[j])[0])!=0 for i,j in itertools.combinations(range(3),2))
print('three independent nonorthogonal blind rays, normalized probabilities 1/24 1/24 5/96 83/96')
print('trace of rank-one sum 505/576, strictly positive blind remainder')
