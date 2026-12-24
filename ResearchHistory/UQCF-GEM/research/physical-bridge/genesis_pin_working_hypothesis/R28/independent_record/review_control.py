"""Recompute the three-factor control in Grok's #284 review using exact arithmetic."""
from sympy import Matrix, Rational, I, eye, sqrt, kronecker_product as tensor, zeros
from itertools import product
from verify import cross, pr, dist, eq

# Columns are three Bell vectors, each with an orthogonal label in C.
phi = Matrix([1,0,0,1])/sqrt(2)
basis = eye(3)
basis_maps = (eye(2), I*Matrix([[0,1],[1,0]]), I*Matrix.diag(1,-1))
J = Matrix.hstack(*(tensor(tensor(U,eye(2))*phi,basis[:,i])
                    for i,U in enumerate(basis_maps)))
eq(J.H*J,eye(3))
dims = (2,2,3)
strings = list(product(*(range(d) for d in dims)))


def marginal(T,keep):
    rest = [i for i in range(3) if i not in keep]
    states = list(product(*(range(dims[i]) for i in keep)))
    def index(row):
        return states.index(tuple(row[i] for i in keep))
    M = zeros(len(states))
    X = J*T*J.H
    for i,x in enumerate(strings):
        for j,y in enumerate(strings):
            if all(x[r]==y[r] for r in rest):
                M[index(x),index(y)] += X[i,j]
    return M


target = {"A":(0,0,0,0),"B":(0,0,0,0),"C":(0,0,1,Rational(1,2)),
          "AB":(0,0,1,Rational(1,2)),"AC":(1,1,1,sqrt(3)/2),"BC":(1,1,1,sqrt(3)/2)}
rays = [(Matrix([1,1,1])-basis[:,i])/sqrt(2) for i in range(3)]
for name,expected in target.items():
    keep = ["ABC".index(c) for c in name]
    for i,x in enumerate(rays):
        t = basis[:,i]
        tests = (cross(x,t),I*(t*x.H-x*t.H),pr(x)-pr(t),pr(x)-pr(rays[(i+1)%3]))
        gaps = tuple(dist(marginal(T,keep)) for T in tests)
        assert gaps==expected,(name,i,gaps)
    print(name,expected)
