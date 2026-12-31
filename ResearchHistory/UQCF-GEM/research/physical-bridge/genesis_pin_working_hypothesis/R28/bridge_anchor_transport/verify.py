import sympy as s
from itertools import product
I=s.I
X=s.Matrix([[0,1],[1,0]])
Y=s.Matrix([[0,-I],[I,0]])
Z=s.diag(1,-1)
E=s.eye(2)
K=s.kronecker_product

def clean(A): return A.applyfunc(s.simplify)
def eq(A,B): assert clean(A-B)==s.zeros(*A.shape)
def scalar(a,b): assert s.simplify(a-b)==0

def block_u(c,sign):
    a=s.sqrt((1+c)/2); b=sign*s.sqrt((1-c)/2)
    return clean((a*E-I*b*X)*(E-I*Y)/s.sqrt(2))

cs=[-s.S.One,-s.Rational(3,5),s.S.Zero,s.Rational(1,3),s.Rational(3,5),s.S.One]
rotations=0
for c,sign in product(cs,[-1,1]):
    U=block_u(c,sign); q=sign*s.sqrt(1-c*c)
    eq(U*U.H,E); eq(U*Z*U.H,X)
    eq(U*X*U.H,-c*Z+q*Y); eq(U*Y*U.H,c*Y+q*Z)
    A=(E+Y)/2; B=(E+(Z+X)/s.sqrt(2))/2
    a=clean((U*A*U.H-A)**2); b=clean((U*B*U.H-B)**2)
    eq(a,(1-c)*E/2); eq(b,(1+c)*E/4); eq(a+2*b,E)
    assert max((1-c)/2,(1+c)/4)>=s.Rational(1,3)
    rotations+=1
# independent direct-sum construction, with arbitrary independent choices in the two copies
# coordinate order: multiplicity first, then Pauli coordinate
A=K(E,(E+Y)/2); B=K(E,(E+(Z+X)/s.sqrt(2))/2); ZZ=K(E,Z); XX=K(E,X)
pairs=0
for c,d in product(cs,repeat=2):
    # exact displacement matrices assembled from direct independently verified blocks
    a=s.diag((1-c)/2*E,(1-d)/2*E); b=s.diag((1+c)/4*E,(1+d)/4*E)
    for p in [s.Rational(1,4),s.Rational(1,2),s.Rational(3,4)]:
        rho=K(s.diag(p,1-p),E/2); av=s.trace(rho*a); bv=s.trace(rho*b)
        scalar(av+2*bv,1); assert max(av,bv)>=s.Rational(1,3)
        pairs+=1
# full matrix controls at optimum, with a genuinely mixed multiplicity rotation at degeneracy
U=K(E,block_u(s.Rational(1,3),1)); rho=K(s.diag(s.Rational(3,4),s.Rational(1,4)),E/2)
eq(U*rho*U.H,rho); eq(U*ZZ*U.H,XX)
eq((clean(U*A*U.H-A))**2,s.eye(4)/3); eq((clean(U*B*U.H-B))**2,s.eye(4)/3)
J=K(s.Matrix([[1,1],[1,-1]])/s.sqrt(2),E); V=clean(J*U)
eq(V*V.H,s.eye(4)); eq(V*ZZ*V.H,XX); eq(V*(s.eye(4)/4)*V.H,s.eye(4)/4)
eq(clean(V*A*V.H-A)**2,s.eye(4)/3); eq(clean(V*B*V.H-B)**2,s.eye(4)/3)
# arbitrary simultaneous conjugation (not independent relabeling): exact invariance
L=s.eye(4); L.row_swap(0,3)
eq((L*V*L.H)*(L*ZZ*L.H)*(L*V*L.H).H,L*XX*L.H)
eq(clean((L*V*L.H)*(L*A*L.H)*(L*V*L.H).H-L*A*L.H)**2,s.eye(4)/3)
# identity preserves every matrix unit; nontrivial comparison preserves it only after inverse
units=0
for i,j in product(range(4),repeat=2):
    M=s.zeros(4); M[i,j]=1
    eq(s.eye(4)*M*s.eye(4),M); eq(U.H*clean(U*M*U.H)*U,M); units+=1
assert clean(U*ZZ*U.H-ZZ)!=s.zeros(4)
# silent multiplicity phase on native operators; not pointwise identity on full algebra
F=K(s.diag(1,-1),E)
eq(F*rho*F.H,rho)
for M in [A,B,ZZ,XX]: eq(F*M*F.H,M)
M=s.zeros(4); M[0,2]=1; eq(F*M*F.H,-M)
# release controls: c=1 fixes A, c=-1 fixes B; joint bound is nonzero
for c,expected in [(s.S.One,(0,s.Rational(1,2))),(-s.S.One,(1,0))]:
    scalar((1-c)/2,expected[0]); scalar((1+c)/4,expected[1])
print('exact single-block rotations:',rotations)
print('exact independent block/weight comparisons:',pairs)
print('optimal squared displacements: 1/3, 1/3; separate-anchor controls: pass')
print('degenerate multiplicity, conjugation, silent phase controls: pass')
print('identity and inverse recovery on matrix units:',units)
