"""R27 qutrit writer. Exact slot sums, candidate strengths and Gram witnesses."""
import sympy as s

if not __debug__:
    raise RuntimeError("Run with assertions enabled")

R = s.Rational
I = s.I
root = s.sqrt
Id = s.eye(3)

def check_zero(a):
    assert all(s.simplify(s.expand(x)) == 0 for x in a)

# Hermitian Hilbert-Schmidt basis from R25/four_arm.py, sorted by sector.
S = [Id/root(3)]
A = []
B = [s.diag(1,-1,0)/root(2), s.diag(1,1,-2)/root(6)]
for i,j in ((0,1),(0,2),(1,2)):
    e = Id[:,i]*Id[:,j].T
    A.append(I*(e-e.T)/root(2))
    B.append((e+e.T)/root(2))
basis = S+A+B
check_zero(s.Matrix(9,9,lambda i,j:(basis[i].H*basis[j]).trace())-s.eye(9))
for slots,n in zip((S,A,B),(1,3,5)):
    check_zero(sum((f.H*f for f in slots),s.zeros(3))-n*Id/3)

# k = 24*kappa. Scaled populations are 72 times their probabilities.
eta,k = s.symbols('eta k',real=True)
K = 2*(root(1+2*eta)-root(1-eta))**2
assert [s.simplify(K.subs(eta,t)) for t in (0,R(1,2),1)] == [0,1,6]
assert s.simplify(K.diff(eta).subs(eta,R(1,2))) == 4
weights = (72-8*k,3*k,5*k)
for w,n,c2 in zip(weights,(1,3,5),(3-8*k/24,k/24,k/24)):
    assert s.expand(72*n*c2/3-w)==0
assert sum(weights)==72

# Distinct sign choices represent the four columns in their original order.
a = root(R(3,2))
def columns(x,y,z):
    return s.Matrix.hstack(x-y+z,x-y-z,x+y+z,x+y-z)
Q = columns(s.Matrix([8,a,0]), s.Matrix([0,I*a,0]), s.Matrix([0,0,root(5)]))
original = s.Matrix([[8]*4,[root(3),root(3),I*root(3),I*root(3)],
                      [root(5),-root(5),root(5),-root(5)]])
G = original.H*original
check_zero(Q.H*Q-G)
X,Y,Z = R(131,2),R(3,2),R(5)
overlap2 = R(9,4)
singleton = (Z,Y+overlap2/Y,X+overlap2/X)
assert singleton == (5,3,R(8585,131))
options = set()
for c in singleton:
    for w in weights:
        val, = s.solve(w-c,k)
        if 0<=val<=6:
            options.add(val)
assert options == {1,R(3,5),R(5,3),R(847,1048)}
# k=3/5 would put 9/5 in one of the two rows of the 64,5 compression.
assert 3*R(3,5)<min(X-overlap2/Y,Z)

def witness(t,M):
    check_zero(M.H*M-G)
    for i,w in enumerate(weights):
        for v in M.row(i):
            assert s.simplify(s.expand(v*s.conjugate(v)-w.subs(k,t))) == 0
    print("k =",t,"  kappa =",t/24,"  weights x72 =",tuple(w.subs(k,t) for w in weights))

witness(R(1),Q)
# B receives the rotated combination t*S + A. A receives the previous B.
t = (4*root(221)-24*a)/167
assert s.simplify(167*t**2+48*a*t-16)==0
c = 1/root(1+t*t)
U = s.Matrix([[c,-t*c,0],[0,0,1],[t*c,c,0]])
check_zero(U.H*U-Id)
witness(R(5,3),U*Q)

# x is supported on S. The two-row remainder has squared norms 192/131 and 5.
p = X
d = Y-overlap2/p
k3 = R(847,1048)
b2 = (3*k3-d)/(5-d)
assert d==R(192,131) and b2==R(1005,3704) and 0<b2<1
b,c = root(b2),root(1-b2)
x = s.Matrix([root(p),0,0])
y = I*s.Matrix([Y/root(p),root(d)*c,root(d)*b])
z = root(5)*s.Matrix([0,-b,c])
witness(k3,columns(x,y,z))
print("All three reference Gram realizations verified.")
