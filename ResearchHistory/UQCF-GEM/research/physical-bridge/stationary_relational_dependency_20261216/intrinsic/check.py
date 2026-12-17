"""Reproduce the family and test every equality direction, not just one pair.
Python 3.10+ standard library. Exact arithmetic. Run with assertions on.
"""
from contextlib import redirect_stdout
from fractions import Fraction as Q
from hashlib import sha256
from io import StringIO
from itertools import product
from pathlib import Path
import runpy

if not __debug__:
    raise RuntimeError("Enable assertions")
base = Path(__file__).resolve().parents[1]
prior = base / "redistribution" / "check.py"
assert sha256(prior.read_bytes()).hexdigest() == "69e68ad05da5ccd6d4de8e755f6731cab4b95844c8659fdd34cd05f3f26b5e9b"
capture = StringIO()
with redirect_stdout(capture):
    data = runpy.run_path(str(prior))
assert capture.getvalue() == prior.with_name("results.txt").read_text()
print("Prior redistribution replay matched")
old = data["old"]
L, R, rays, a, b, rank = [old[k] for k in ("L", "R", "rays", "a", "b", "lower_rank")]
assert (len(L), len(R), a, b) == (16, 17, Q(8, 67), Q(59, 67))
v0, vr, vl, vd = rays
assert set(v0) == {0} and sum(map(len, rays)) == 306
print("Cut", len(L), len(R), "| a b", a, b)

# On the logical support use order 00,01,10,11. Matrix of coefficients
# M for a pure state obeys alpha M = M beta^T. Test this entry by entry.
allowed = [2*i+j for i, j in product(range(2), repeat=2) if (b,a)[i] == (a,b)[j]]
assert allowed == [1, 2]
P = tuple(int(i not in allowed) for i in range(4))
assert P == (1, 0, 0, 1)
print("Support dimension", len(P), "| pure span indices", allowed, "| projector", P)

def diagonal(d):
    return (d, b-d, a-d, d)

def dot(z, w):
    return sum(x*y for x, y in zip(z, w))

def sub(v, w):
    return tuple(x-y for x, y in zip(v, w))

for d in (0, a*b, a):
    t = diagonal(d)
    assert min(t) >= 0 and sum(t) == 1
    assert (t[0]+t[1], t[2]+t[3]) == (b,a)
    assert (t[0]+t[2], t[1]+t[3]) == (a,b)
    assert dot(P,t) == 2*d == dot((1,0,0,1), t)
assert diagonal(a*b) == (a*b, b*b, a*a, a*b)
assert min(diagonal(a*b)) == a*a
# Exact endpoint bound for invariant responses. Diagonal entries lie
# in [0,1]. A linear functional reaches its extrema at cube vertices.
delta = sub(diagonal(a), diagonal(0))
assert all(delta)
cube = list(product((0,1), repeat=4))
scores = {e:dot(e,delta) for e in cube}
assert max(scores.values()) == 2*a and min(scores.values()) == -2*a
assert {e for e,s in scores.items() if abs(s)==2*a} == {P, sub((1,1,1,1), P)}
print("Range", 2*a, "| independent state", 2*a*b, "| endpoint optimizers", 2)
# The closest point to I/4 on the affine diagonal line has d=1/4.
# This is allowed to be a nonphysical point of the affine hull.
center = sub(diagonal(Q(1,4)), (Q(1,4),)*4)
assert dot(center,delta)==0
assert center == (0,(b-a)/2,(a-b)/2,0)
assert tuple(int(x==0) for x in center)==P
# Fixing the logical exchange entry to zero removes all pure states.
# Rank-two members at d=0 and d=a span S. At d=a take either sign
# of the 00,11 coherence so the 00,11 block has rank one.
assert a*b>0 and b-a>0 and diagonal(a)==(a,b-a,0,a)
assert rank([{1:1}, {2:1}, {0:1,3:1}, {0:1,3:-1}],41)==4
print("Fixed zero cross overlaps | minimum rank 2 | minimum span 4 | affine projector",P)
# Support of sign-related pure states, trace distance squared and identical p.
assert 4*a*b > (2*a)**2 and dot(P,diagonal(0)) == 0
print("Opposite pure states | squared trace distance", 4*a*b, "| p values 0 0")

# Qubit Pauli labels (x,z) represented by bits, with scalar phases removed.
# Products are XOR. A nonzero symplectic product means anticommutation.
paulis = set(product(range(2),repeat=4))
def anti(u,v):
    return sum(u[i]*v[i^1] for i in range(4)) % 2

def commutant(labels):
    return {q for q in paulis if all(not anti(q,w) for w in labels)}

corr = {w for w in paulis if any(w[:2]) and any(w[2:])}
phase_signs = [(0,1,0,0),(0,0,0,1)]
inv = corr & commutant(phase_signs)
assert len(corr) == 9 and inv == {(0,1,0,1)}
assert commutant(corr) == {(0,0,0,0)}
# Removing both-flip matrices leaves five sufficient Pauli products,
# all respecting zero exchange coherence. Two additional real linear
# combinations of the both-flip matrices preserve zero exchange.
five = {w for w in corr if not (w[0] and w[2])}
assert len(five)==5 and commutant(five) == {(0,0,0,0)}
# Each pair pi +/- eps W is positive as eps is below pi's least eigenvalue.
eps = a*a/2
assert 0 < eps < min(diagonal(a*b))
assert all(sum(anti(q,w) for q in paulis)==8 for w in corr)
assert not corr & commutant(phase_signs + [(1,0,0,0)])
print("Contrast dimensions | full", len(corr), "| symmetry invariant", len(inv),
      "| one maximally mixed marginal 0")
print("Channel test | Pauli pairs", len(corr), "| epsilon", eps,
      "| simultaneous commutant dimension", len(commutant(corr)))

# Three points of a nonconvex family. Central 2x2 block gains x^2
# off diagonal, lost by logical dephasing. Check all trace distances.
xs = [-eps, Q(0), eps]
for x in xs:
    t = diagonal(a*b+x)
    assert min(t)>0 and t[1]*t[2]>x**4
for x,y in product(xs, repeat=2):
    eigen = [x-y, x-y, -(x-y)+(x*x-y*y), -(x-y)-(x*x-y*y)]
    assert sum(map(abs,eigen))/2 == 2*abs(x-y)
assert xs[0]*xs[2]**2 - xs[2]*xs[0]**2 != 0
print("Three-point control | distances identical | affine dimensions 2 -> 1")

# For each logical singleton and the double ray, compute the complete
# lowering images on the original 33 sites. Right twist is a common
# phase on the double-sector right outputs. Use roots modulo primes
# solely for nonzero-minor certificates, never for a positivity test.
def restricted_rank(kind, k):
    if kind == "matched":
        prime, root, twist = 41, 3, 1
        pairs = list(zip(L,R))[:k]
        assert pow(root,4,prime) == prime-1
        def phase(m):
            return sum((1-2*((m>>i)&1))*(1-2*((m>>j)&1)) for i,j in pairs)
    else:
        prime, root, twist = 103, 27, 0
        assert pow(root,17,prime) == prime-1 and pow(root,2,prime) != 1
        def phase(m):
            return k * sum(i for i in L+R if (m>>i)&1)**2
    # A common nullspace on the span of the pure members.
    cols = {i:{} for i in L+R}
    for h,ray in enumerate(rays):
        for m,c in ray.items():
            for i in L+R:
                if (m>>i)&1:
                    e = phase(m) + (twist if i in R and h == 3 else 0)
                    cols[i][h,m^(1<<i)] = c*pow(root,e,prime) % prime
    single = {i:next(v for (h,m),v in x.items() if m==0) for i,x in cols.items()}
    assert all(single.values())
    # Build 31 normalized differences and restrict them to the double ray.
    basis, restricted = [], []
    for group in (L,R):
        for i,j in zip(group,group[1:]):
            u = {i:pow(single[i],-1,prime), j:-pow(single[j],-1,prime)}
            basis.append(u)
            v = {}
            for site, factor in u.items():
                for key, entry in cols[site].items():
                    v[key] = (v.get(key,0)+factor*entry)%prime
            assert all(h==3 and m.bit_count()==1 for (h,m),x in v.items() if x)
            restricted.append({key:x for key,x in v.items() if x})
    assert rank(basis,prime) == len(basis) == 31
    res = rank(restricted, prime)
    assert rank(list(cols.values()), prime) == 2 + res
    if (kind,k) in {("matched",16),("weighted",1)}:
        # Equations on the singleton inputs before and after the control.
        # Each group supplies at most two, and just one if the phase is constant.
        constraints = []
        for g in (L,R):
            constraints += [{i:i for i in g}, {i:single[i] for i in g}]
        common = 33 - rank(constraints,prime)
        expected = 30 if kind=="matched" else 29
        assert common == expected
        print(kind, "| fixed comparisons in both pure-span kernels",common)
    return res

ranks = [restricted_rank("matched",k) for k in range(17)]
assert ranks == [min(15,k)+min(16,k) for k in range(17)]
print("Matched words 0..16 | rank on the 31 directions", *ranks)
control = [restricted_rank("weighted",k) for k in [0,1]]
assert control == [0,31]
print("Quadratic phases | rank on the 31 directions", *control)
print("Independent scalar responses on those directions | 0 -> 1 in both controls")
print("PASS")
