"""F16/Q02-R28-UNSPLIT-SPECTRUM. Python 3 and SymPy, assertions required.
Standalone, reusing the original [242] construction. See the proof for uniformity.
"""
if not __debug__:
    raise RuntimeError("Enable assertions")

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

eye = s.eye


def tr(a):
    return s.simplify(a.trace().expand())


def adj(a):
    return simp(a.adjugate())


def minors(a):
    assert a.is_hermitian
    return tuple(s.simplify(a[:j, :j].det()) for j in (1, 2, 3))


A = list(map(adj, rho))
assert A[:3] == [s.diag(R(1, 8), 0, 0), s.diag(0, R(1, 9), 0), s.diag(0, 0, R(2, 25))]
assert M == (8*rho[0]+9*rho[1]+5*rho[2])/22
w = s.Matrix([1, 1, 2])
V = w*w.T/11
avg = (A[0]+A[1]+A[2])/3
k = R(64485, 100000)
gap = k*k/4-R(1, 12)
assert gap == R(98997827, 4800000000) and gap > R(206, 10000)
for j in (3, 4):
    delta = 2*(rho[j]-M)
    assert -adj(delta) == V and delta.rank() == 2
    W = simp(A[j]-avg-V/8)
    leading = minors(W+eye(3)/24)
    assert leading == (R(49, 968), R(14569, 25299648), R(303049, 204083827200))
    assert min(leading) > 0 and tr(W) == -R(13499, 653400) > -R(1, 24)
    print("endpoint", j, "minors", leading, "trace W", tr(W))
    for i, logical, pointer, floor in (
        (0, R(11, 12), R(303, 968), R(6816, 100000)),
        (2, R(11, 15), R(918, 3025), R(1472, 1000000)),
    ):
        assert tr((states[1]-states[i])**2)/2 == logical
        assert tr((rho[j]-rho[i])**2)/2 == pointer
        assert k**2*logical-pointer > floor
print("strict second-moment lower estimate", gap)
print("both distance comparisons passed for each sign")

h = s.Matrix([1, -1, 0]) + (1+s.I*r(7))*w/2
H = simp(h*h.H)
J = H.conjugate()
bad = s.Matrix([[4, 1-s.I, 2-s.I], [1+s.I, 2, s.I], [2+s.I, -s.I, 2]])/6
examples = (("whole", eye(3), 1), ("rank3", eye(3)-H/28, R(13, 14)),
            ("rank2", eye(3)-H/14, R(6, 7)),
            ("nonprojector", eye(3)-H/28-J/22, R(129, 154)),
            ("bad+", bad, R(1, 3)), ("bad-", bad.conjugate(), R(1, 3)))
for name, B, mass in examples:
    assert B.is_hermitian
    for T in (B, eye(3)-B):
        for d in (1, 2, 3):
            for ix in itertools.combinations(range(3), d):
                assert s.simplify(T.extract(ix, ix).det()) >= 0
    assert all(tr(B*x) == mass for x in rho)
    Z = adj(B)
    b2 = tr(Z*V)
    assert b2 == tr((B*(rho[3]-rho[4]))**2)/2
    p = [tr((B*x)**2) for x in rho]
    assert p == [s.simplify(mass**2-2*tr(Z*a)) for a in A]
    means = [s.simplify(sum(p[:3])/3 - pj) for pj in p[3:]]
    assert min(means) > b2/4-R(1, 12)
    for c in (R(1, 10), R(3, 7)):
        assert all(s.simplify(tr((c*B*x)**2)/(c*mass)**2-pi/mass**2) == 0
                   for x, pi in zip(rho, p))
    if name.startswith("bad"):
        j = 3 if name == "bad+" else 4
        assert B.rank() == 2 and b2 == R(2, 33) and p[j] > max(p[:3]) == R(5, 54)
        assert s.simplify(p[j]-R(379, 4356)-r(11)/484) == 0
    else:
        assert b2 > k**2 and min(means) > gap
        assert max(p[:3])-max(p[3:]) > gap
        for j in (3, 4):
            for i in (0, 2):
                assert tr((B*(rho[1]-rho[i]))**2) > tr((B*(rho[j]-rho[i]))**2)
    print(name, "mass", mass, "b^2", b2, "mean gaps", means)
assert all(tr(x**2) == 1 for x in states)
print("undistorted logical qubit: all pure second moments equal 1")
