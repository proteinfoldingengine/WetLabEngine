"""Exact controls in SymPy 1.14 (python3 -B verify.py)."""
from sympy import Matrix, Rational as Q, eye, simplify, sqrt, zeros


def make_isometry(effects):
    """Put each positive effect's Cholesky rows on distinct global flags."""
    assert (sum(effects, zeros(2)) - eye(2)).applyfunc(simplify) == zeros(2)
    rows = []
    for effect in effects:
        p, z, q = map(simplify, [effect[0, 0], effect[0, 1], effect[1, 1]])
        assert p >= 0 and q >= 0 and simplify(p*q-z*z) >= 0
        if p:
            rows.extend([[sqrt(p), z/sqrt(p)], [0, sqrt(simplify(q-z*z/p))]])
        else:
            assert z == 0
            rows.extend([[0, 0], [0, sqrt(q)]])
    w = Matrix(rows)
    assert (w.T * w - eye(2)).applyfunc(simplify) == zeros(2)
    return w


def probe(w):
    def expect(vec, weights):
        out = w * vec
        return simplify(sum(weight * out[i]**2 for i, weight in enumerate(weights)))
    i, j = eye(2).columnspace()
    plus, minus = (i+j)/sqrt(2), (i-j)/sqrt(2)
    error = expect(i,[0]*4+[1]*4), expect(j,[1]*4+[0]*4)
    receiver = [1,1,-1,-1,1,1,-1,-1]
    parity = [1,1,-1,-1,-1,-1,1,1]
    d = simplify((expect(i,receiver)-expect(j,receiver))/2)
    k, h = expect(plus,parity), expect(minus,parity)
    return *error, d, simplify((k+h)/2), simplify((k-h)/2)


def effects(e,f,a,b,c,d,z):
    pops = [(1-e,a,f,c),(e,b,1-f,d)]
    diags = [(simplify((p+y*x)/2),simplify((q+y*v)/2))
             for p,x,q,v in pops for y in [1,-1]]
    return [Matrix([[p,w],[w,q]]) for (p,q),w in zip(diags,z)]


z = [Q(1,5),-Q(1,5),0,0]
e,f,m,l = Q(0),Q(1,2),Q(2,5),Q(2,5)
d0 = Q(1,2)-sqrt(5)/5
coeff = lambda r: (r-Q(1,10),Q(0),m-r,-Q(1,2))
e0 = effects(e,f,*coeff(d0),z)
w = make_isometry(e0)
assert probe(w) == (e,f,d0,m,l)
flip = w * Matrix.diag(1,-1)
assert probe(flip) == (e,f,d0,m,-l)
# Orthogonal flags make output receiver diagonal; check the two probabilities.
p0 = (w[0:2,0].T*w[0:2,0])[0]+(w[4:6,0].T*w[4:6,0])[0]
p1 = (w[0:2,1].T*w[0:2,1])[0]+(w[4:6,1].T*w[4:6,1])[0]
assert simplify(p0-p1) == d0
assert simplify((Q(11,10)-d0)*(Q(1,10)+d0)-l*l) == 0
assert e0[1].det().simplify() == 0
wrong = effects(e,f,*coeff(0),z)
assert wrong[1].det() == -Q(1,80)
assert probe(make_isometry(effects(e,f,*coeff(0),[0]*4))) == (e,f,0,m,0)
identity = zeros(8,2)
identity[0,0] = identity[4,1] = 1
assert probe(identity) == (0,0,0,0,0)
rot = zeros(8,2)
rot[0,0],rot[0,1],rot[4,0],rot[4,1] = Q(4,5),Q(3,5),Q(3,5),-Q(4,5)
assert rot.T*rot == eye(2)
assert probe(rot) == (Q(9,25),Q(9,25),0,0,Q(24,25))
print("root witness:", d0, "; receiver trace distance equals D")
print("phase reversal, orthogonality and singular saturation verified")
print("D=0 adverse effect determinant -1/80; aggregated point feasible at L=0")
print("identity quiet; source-only rotation L=24/25 with D=0")
