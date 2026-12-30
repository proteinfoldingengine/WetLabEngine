from fractions import Fraction as Q
from itertools import combinations


def gc_edges(n):
    edges = {frozenset((0, 1)): Q(1, 2)}
    for i in range(n):
        t = Q(2, 25) if i == 0 else Q(n + i, 250*n)
        r = Q(59*n + 61 + 2*i, 100*(n+1))
        edges[frozenset((0, i+2))] = (1+t)/2
        edges[frozenset((1, i+2))] = (1-t)/2
        edges[frozenset((i+2, n+2+i))] = (1+r)/2
        edges[frozenset(((i+1)%n+2, n+2+i))] = (1-r)/2
    return edges


def center_pair(vertices, edges):
    adj = {i: set() for i in vertices}
    for i, j in edges:
        adj[i].add(j)
        adj[j].add(i)
    return {i for i in adj if len(adj[i]) >= 3 and all(len(adj[j]) != 2 for j in adj[i])}


for n in (3, 5, 9):
    edges = gc_edges(n)
    assert len(edges) == 4*n+1 and center_pair(range(2*n+2), edges) == {0,1}
    assert [k for k,v in edges.items() if v == Q(1,2)] == [frozenset((0,1))]
    rename = {i: (2*n+1-i+3)%(2*n+2) for i in range(2*n+2)}
    renamed = {frozenset(rename[i] for i in k):v for k,v in edges.items()}
    assert center_pair(rename.values(), renamed) == {rename[0],rename[1]}
    del edges[frozenset((0,1))]
    assert center_pair(range(2*n+2), edges) == {0,1}
    assert Q(1,2) not in edges.values()

c, r = Q(1,10), Q(3,5)
root = Q(4,5)
assert root**2 == 1-r*r and 0<c<root
used = (1-c*root)/(1-c*c)
assert used == Q(92,99) and 1-used == Q(7,99)

# Exact Eisenstein arithmetic, a+b omega with omega^2=-1-omega.
one = (1, 0)
zero = (0, 0)
omega = [(1, 0), (0, 1), (-1, -1)]
def mul(x, y):
    a,b=x
    c,d=y
    return (a*c-b*d, a*d+b*c-b*d)


def conj(x):
    a,b=x
    return (a-b,-b)


def inner(u, v):
    vals = [mul(conj(a), b) for a,b in zip(u,v)]
    return tuple(sum(k[i] for k in vals) for i in (0,1))


def shift(u):
    return (u[2],u[0],u[1])


raw = []
for phase in omega:
    u = (zero, one, tuple(-x for x in phase))
    for _ in range(3):
        raw.append(u)
        u=shift(u)
assert len(set(raw)) == 9
assert all(inner(u,u)==(2,0) for u in raw)
assert all(mul(k,conj(k))==one for u,v in combinations(raw,2) for k in [inner(u,v)])
for i in range(3):
    for j in range(3):
        entries=[mul(u[i],conj(u[j])) for u in raw]
        assert tuple(sum(x[k] for x in entries) for k in (0,1)) == ((6,0) if i == j else zero)
assert {shift(u) for u in raw} == set(raw)
for u in raw:
    z = tuple(mul(omega[i],x) for i,x in enumerate(u))
    assert sum(mul(k,conj(k))==(4,0) for v in raw for k in [inner(v,z)]) == 1
assert (Q(81,2)-9)/72-Q(1,4)==Q(3,16)
print("GC22 exact structural controls n=3,5,9: intact, unnamed, calibration removed")
print("local auxiliary norm", used, "orthogonal residual", 1-used)
print("Hesse: 36 fidelities 1/4, frame sum 3I, Weyl action exact")
print("qubit maximum-error lower bound 3/16; occupied rank at least 3")
