"""Selected algebra and controls for ten conditional R28 handoffs. Run python handoff_checks.py with SymPy. No physical interpretation."""
from itertools import product, combinations
import sympy as s

if not __debug__:
    raise RuntimeError('Assertions required')
I = s.eye
# 27. Sizes and intersections determine the entire piecewise linear norm curve.
def sets(t):
    return list(map(set, ['ga','gb','g12','g13',t,'gc']))
A,B = map(sets,['g23','g14'])
def stats(a):
    return [(len(x),len(y),len(x&y)) for x,y in combinations(a,2)]
assert stats(A)==stats(B) and [len(set.union(*a)) for a in (A,B)]==[7,8]
# 28. Commutant dimensions via vectorization. Hermitian generators.
P=s.diag(1,1,0,0)
def ray(v):
    u=s.Matrix(v)
    return u*u.T/u.dot(u)
Q=ray([3,0,4,0])+ray([0,5,0,12])
R=ray([1,1,1,0])+ray([0,0,0,1])
k=s.kronecker_product
def comm(*ops):
    return 16-s.Matrix.vstack(*(k(a,I(4))-k(I(4),a.T) for a in ops)).rank()
assert comm(P,Q)==2 and comm(P,Q,R)==1
assert (P*Q*P).diagonal()==s.Matrix([[s.Rational(9,25),s.Rational(25,169),0,0]])
# 33 and 41. On-plane no/no product and exact angular cutoff via Chebyshev polynomials.
r=s.symbols('r',positive=True)
M=s.Matrix([[r*r,0,0],[r*s.sqrt(1-r*r),0,0],[0,0,1]])
C=s.diag(0,0,1)
assert (M*M-r*r*M-(1-r*r)*C).is_zero_matrix
assert s.simplify(M.T*M-C-s.diag(r*r,0,0)).is_zero_matrix
for a,n in [(4770,6),(3490,3)]:
    c=2*s.Rational(a,5184)-1
    # sin(m phi)/sin(phi), 0 < phi < pi
    assert all(s.chebyshevu(m-1,c)>0 for m in range(1,n))
    assert s.chebyshevu(n-1,c)<0
# 34–36. Orientation reversal and collective receiver capacity.
pauli=[s.Matrix([[0,1],[1,0]]),s.Matrix([[0,-s.I],[s.I,0]]),s.diag(1,-1)]
pairs=[[k(*(p if i in ij else I(2) for i in range(3))) for p in pauli] for ij in combinations(range(3),2)]
H=sum(sum(pairs,[]),s.zeros(8))
assert H**2==9*I(8) and H.trace()==0
for sign in [-1,1]:
    rho=(I(8)+sign*H/4)/8
    assert all((rho*p).trace()==s.Rational(sign,4) for p in sum(pairs,[]))
T=[k(p,p,p) for p in pauli]
for j in [1,2,3]:
    h=sum(T[:j],s.zeros(8))*3/(4*s.sqrt(j))
    assert h**2==s.Rational(9,16)*I(8) and h.trace()==0
    assert all((h*p).trace()==0 for p in sum(pairs,[]))
    assert s.Matrix.hstack(*(k(p,p).reshape(16,1) for p in pauli[:j])).rank()==j
v=s.Matrix([20,20,199])/268
assert v.dot(v)==s.Rational(9,16) and sum(v)<1
bell=[q for q in product([-1,1],repeat=3) if s.prod(q)==-1]
assert sum(abs(sum(q)) for q in bell)==6 # joint 6/4 vs local 1 for balanced z, before scaling
# 43–44. Assume the pinned invisible plane and original-ray coefficients.
x,y,t,g=s.symbols('x y t g',real=True)
rows=s.Matrix([-2*s.re(h*s.conjugate(w))/72**2 for h,w in
               [(-69-3*s.I*t,s.I*y),(59+3*s.I*t,s.I*(x+y))]])
assert rows==6*t*s.Matrix([y,-x-y])/72**2
assert s.simplify(((1-g)*rows).jacobian([x,y]).det()-(6*t*(1-g)/72**2)**2)==0
# 45. Exact same-occurrence versus independent side bit, with binary noise.
e,d=s.symbols('e d')
p=q=other=0
for a,b,B,f in product(range(2),repeat=4):
    h=a^b
    w=(e if B else 1-e)*(d if f else 1-d)/4
    if h==(h^B^f):
        p+=w
        q+=B*w
    other+=w/2
assert s.expand(p-((1-e)*(1-d)+e*d))==s.expand(q-e*d)==s.expand(other-s.Rational(1,2))==0
print('PASS 27 28 33 34 35 36 41 43 44 45 (scoped checks)')
