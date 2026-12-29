"""Exact fixed-density comparison checks. Python 3.12, SymPy 1.14."""
from itertools import product
import sympy as s

def check(R, U):
    I = s.eye(R.rows)
    assert R.is_hermitian and R.trace() == 1 and R.is_positive_semidefinite
    assert U.H*U == I and U*R*U.H == R

def signal(R, U, W):
    V = U*W*U.H
    D = V - W
    d = s.expand((R*D.H*D).trace())
    baseline = (R*W.H*W).trace()
    assert (R*V.H*V).trace().expand() == baseline.expand()
    assert d == s.expand(2*(baseline-s.re((R*W.H*V).trace())))
    return d

def reject(label, fn):
    try:
        fn()
    except AssertionError:
        print("Rejected", label)
    else:
        raise RuntimeError("accepted " + label)

def edge(n, j):
    E = s.zeros(n)
    E[j,j+1] = E[j+1,j] = 1
    return E

# Direct enumeration. Words act right to left.
R, U = s.diag(1,0,0), s.diag(1,1,-1)
A, B = edge(3,0), edge(3,1)
check(R,U)
rows = []
for length in range(7):
    for w in product("AB",repeat=length):
        W = s.eye(3)
        for x in w:
            W = W * {"A":A,"B":B}[x]
        rows.append(("".join(w),signal(R,U,W)))
        assert signal(R,s.eye(3),W) == 0

# Independent certificate. Enumerate addresses recursively, propagating
# a vertex from the rightmost letter. None denotes the zero vector.
expected = {}
def visit(w, vertex):
    expected[w] = 4 if vertex == 2 else 0
    if len(w)<6:
        visit("A"+w, {0:1,1:0}.get(vertex))
        visit("B"+w, {1:2,2:1}.get(vertex))
visit("",0)
def audit(records):
    assert len(records) == len(dict(records)) == 127
    assert dict(records) == expected
audit(rows)
assert next(t for t in rows if t[1]) == ("BA",4)
assert signal(R,U,A*B+B*A) == 4
print("Binary words:",len(rows),"positive by length:",
      [sum(1 for w,d in rows if len(w)==k and d>0) for k in range(7)])
print("First witness BA has defect 4. Hermitian AB+BA also has defect 4.")
reject("missing",lambda:audit(rows[1:]))
reject("duplicate",lambda:audit(rows+[rows[-1]]))
reject("substitution",lambda:audit([("C",0)]+rows[1:]))
reject("wrong value",lambda:audit([("",4)]+rows[1:]))
reject("nonstationary unitary",lambda:check(R,s.eye(3).elementary_row_op("n<->m",row1=0,row2=1)))
reject("wrong state",lambda:check(2*R,U))

# Sharpness using powers of a single path adjacency and isolated spectators.
cases = 0
for n in range(2,10):
    for r in range(1,n+1):
        d = max(1,n-r)
        R = s.diag(*([1]*r+[0]*(n-r)))/r
        U = s.diag(*([1]*(n-1)+[-1]))
        check(R,U)
        A = sum((edge(n,j) for j in range(n-1-d,n-1)),s.zeros(n))
        values = [signal(R,U,A**k) for k in range(d+1)]
        assert values == [0]*d+[s.Rational(4 if r<n else 8,r)]
        cases += 1
print("Sharp path tests:",cases,"dimension/rank pairs through n=9.")

# The Section 5.10.14.9 example has 128 identical copies of these sectors.
labels = list(product((1,-1),repeat=3))
G = [s.diag(*(t[j] for t in labels)) for j in range(3)]
P = s.eye(8)
for g in G:
    P = P*(s.eye(8)+g)/2
assert P == s.diag(1,*([0]*7))
U = s.eye(8).elementary_row_op("n<->m",row1=1,row2=2)
check(P,U)
assert any(U*g != g*U for g in G)
for exponents in product((0,1),repeat=3):
    W = s.eye(8)
    for g,z in zip(G,exponents):
        W = W*g**z
    assert W*P == P and signal(P,U,W) == 0
print("All 8 reduced sign words blind despite a noncommuting sector exchange.")

# Section 4.11, analytic and literal matrices.
X = s.Matrix([[0,1],[1,0]])
Y = s.Matrix([[0,-s.I],[s.I,0]])
Z = s.diag(1,-1)
p,q = s.Rational(3,4),s.Rational(7,10)
T = s.diag(p,-q)
kron = s.kronecker_product
R = (s.eye(4)+kron(X,T))/4
B = kron(Y,T)
RY = (s.eye(4)+B)/4
U = kron(X,Z)
check(R,U)
check(RY,s.eye(4))
assert U*(4*R-s.eye(4)) == kron(s.eye(2),s.diag(p,q))
assert U*B*U.H == -B and R*B != B*R
d = signal(R,U,B)
assert d == 2*(p*p+q*q) == s.Rational(421,200)
assert signal(R,U,RY) == d/16 and signal(R,s.eye(4),B) == 0
def wrong_anchor():
    assert (R*(U*B*U.H).H*(U*B*U.H)).trace() == (R*B.H*(U*B*U.H)).trace()
reject("substituting a moving reference for the fixed one",wrong_anchor)
print("Pauli defect",d,"for B and",d/16,"for rho_Y. Co-moving moments unchanged.")
