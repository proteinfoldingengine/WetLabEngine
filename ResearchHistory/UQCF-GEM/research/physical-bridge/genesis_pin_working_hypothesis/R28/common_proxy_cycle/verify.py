"""Exact controls for shared-ray cyclic and antisymmetric scores."""
from collections import defaultdict
from itertools import permutations
import sympy as sp

Q = sp.Rational
def zero(m):
    return (0,) * m

def cyclic(basis):
    return basis[-1:] + basis[:-1]

def excitation_amplitudes(weights, m):
    amplitudes = {}
    for j, weight in enumerate(weights):
        basis = tuple(int(k == j) for k in range(m))
        amplitudes[basis] = weight
    return amplitudes

def inner(a, b):
    return sp.simplify(sum(sp.conjugate(v) * b.get(k, 0) for k, v in a.items()))

def local_deficits(v):
    return [sp.simplify(sum(sp.conjugate(x) * x for k, x in v.items() if k[i] != 0))
            for i in range(len(next(iter(v))))]

def cycle_score(v):
    return sp.simplify(sp.re(inner(v, {cyclic(k): x for k, x in v.items()})))

def parity(p):
    return (-1) ** sum(p[i] > p[j] for i in range(len(p)) for j in range(i + 1, len(p)))

def antisymmetric_score(v):
    m = len(next(iter(v)))
    projected = defaultdict(lambda: 0)
    for perm in permutations(range(m)):
        for k, x in v.items():
            projected[tuple(k[i] for i in perm)] += parity(perm) * x / sp.factorial(m)
    return inner(v, projected)

tests = [(2, [-1, 1], -1),
         (3, [1, (-1 + sp.I * sp.sqrt(3))/2, (-1 - sp.I * sp.sqrt(3))/2], Q(-1, 2)),
         (4, [1, -1, 1, -1], -1)]
for m, weights, lower in tests:
    v = {k: x/sp.sqrt(m) for k, x in excitation_amplitudes(weights, m).items()}
    a = {tuple(k): parity(k)/sp.sqrt(sp.factorial(m)) for k in permutations(range(m))}
    assert inner(v, v) == inner(a, a) == 1
    assert local_deficits(v) == [Q(1,m)] * m
    assert local_deficits(a) == [Q(m-1,m)] * m
    assert cycle_score(v) == lower
    assert antisymmetric_score(a) == 1
    ref = {zero(m): sp.Integer(1)}
    assert cycle_score(ref) == 1 and antisymmetric_score(ref) == 0
    budget = Q(1, 10)
    w_cycle = m * budget
    w_anti = m * budget / (m - 1)
    assert all(w_cycle * e == budget for e in local_deficits(v))
    assert all(w_anti * e == budget for e in local_deficits(a))
    print(m, 'cycle lower', 1 - w_cycle + w_cycle * lower, 'antisymmetry upper', w_anti)

# Distinct qubit rays give order-square-root coherent ambiguity at fixed marginals.
a0,a1 = sp.eye(2).columnspace()
b0 = sp.Matrix([1,1])/sp.sqrt(2)
b1 = sp.Matrix([1,-1])/sp.sqrt(2)
S = sp.Matrix([[1,0,0,0],[0,0,1,0],[0,1,0,0],[0,0,0,1]])
epsilon = Q(1, 100)
for phase in (-1,1):
    x = sp.sqrt(1-epsilon)*sp.kronecker_product(a0,b0)+phase*sp.sqrt(epsilon)*sp.kronecker_product(a1,b1)
    X = x.reshape(2,2)
    assert (X*X.T).applyfunc(sp.simplify) == sp.diag(1-epsilon,epsilon)
    assert (X.T*X).applyfunc(sp.simplify) == (1-epsilon)*b0*b0.T+epsilon*b1*b1.T
    z = sp.simplify((x.T*S*x)[0])
    assert z == Q(1,2)+phase*sp.sqrt(epsilon*(1-epsilon))
    print('distinct proxy', phase, z)
# An independent-slot control lies strictly above the correlated swap floor.
e = Q(1,10)
assert (1-e)**2 + e**2 == Q(41,50) > 1-4*e
print('independent matched swap', Q(41,50), 'correlated minimum', Q(3,5))
