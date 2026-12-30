"""Exact cycle-contrast checks. Python 3 and SymPy 1.14; no random search."""
from fractions import Fraction
from itertools import product
import sympy as s

I = s.I
eye = s.eye(2)
X = s.Matrix([[0, 1], [1, 0]])
Z = s.diag(1, -1)
J = X * Z
pauli = [s.kronecker_product(a, b) for a, b in product((eye, X, Z, J), repeat=2)]

def require(condition, message):
    if not condition:
        raise ValueError(message)

def rational(expr):
    numerator, denominator = s.simplify(expr).as_numer_denom()
    if not numerator.is_Integer or not denominator.is_Integer:
        raise ValueError('expected exact rational value')
    return Fraction(int(numerator), int(denominator))

def witness(vectors, weights, k):
    """Weighted squared imaginary part, including repeated labels."""
    norm2 = [(v.H * v)[0] for v in vectors]
    gram = [[s.expand((a.H*b)[0]) for b in vectors] for a in vectors]
    pair = [[(rational(s.re(g)), rational(s.im(g))) for g in row] for row in gram]
    factors = [w/rational(n)**2 for w, n in zip(weights, norm2)]
    ans = Fraction()
    nonreal = 0
    for labels in product(range(len(vectors)), repeat=k):
        re, im, weight = Fraction(1), Fraction(0), Fraction(1)
        for i, j in zip(labels, labels[1:]+labels[:1]):
            u, v = pair[i][j]
            re, im = re*u-im*v, re*v+im*u
            weight *= factors[i]
        if im:
            ans += weight*im*im
            nonreal += 1
    return ans, nonreal

def reductions(vectors, weights):
    means = [s.zeros(2), s.zeros(2)]
    purity = [0, 0]
    for v, w in zip(vectors, weights):
        n = (v.H*v)[0]
        m = s.Matrix(2, 2, list(v))
        for i, rho in enumerate((m*m.H/n, m.T*m.conjugate()/n)):
            rho = rho.applyfunc(s.simplify)
            means[i] += w*rho
            purity[i] += w*s.trace(rho*rho)
    return tuple((s.simplify(p-s.trace(rho*rho)), s.simplify(2*s.trace(rho*rho)-1))
                 for rho, p in zip(means, purity))

def test(vectors, weights, k, limit, label):
    mean = sum((w*(v*v.H)/(v.H*v)[0] for v,w in zip(vectors,weights)), s.zeros(4))
    require((limit*s.eye(4)-mean).applyfunc(s.simplify).is_positive_semidefinite, "incorrect lambda bound")
    xi, count = witness(vectors, weights, k)
    a, b = reductions(vectors, weights)
    raw = xi / (k*k*limit**(k-1))
    uniform_floor = max(0, raw-Fraction(1,2)*min(1, 4*limit-1)**2)
    for mu, b2 in (a,b):
        require(mu >= max(0, raw-b2/2) and mu >= uniform_floor, "floor failed")
    print(label, "k", k, "nonreal", count, "Xi", xi, "lambda", limit,
          "mu A,B", (a[0],b[0]), "universal floor", uniform_floor)
    return xi,count,uniform_floor

def uniform(n):
    return [Fraction(1,n)]*n

bell = [s.Matrix(v) for v in ([1,0,0,1],[1,0,0,-1],[0,1,1,0],[0,1,-1,0])]
require(test(bell, uniform(4), 3, Fraction(1,4), "Bell basis") == (0,0,0), "Bell control")
seed = s.Matrix([1+2*I,3+5*I,7+11*I,13+17*I])
rays = [(p*seed).applyfunc(s.expand) for p in pauli]
p = test(rays, uniform(16), 3, Fraction(1,4), "Pauli family")
require(p[1]==1920 and p[2]>0, "Pauli witness")
C = s.eye(4)[[2,0,3,1],:] * s.diag(1,I,-1,-I)
transformed = [(I**k*C*v).applyfunc(s.expand) for k,v in enumerate(reversed(rays))]
require(witness(transformed, uniform(16), 3)==p[:2], "unitary/phase/relabel invariance")
print("Pauli weighted loop invariant under rephase, common unitary and relabeling")

computational = [2*s.eye(4)[:,i] for i in range(4)]
fourier = [s.Matrix([I**(i*j) for i in range(4)]) for j in range(4)]
family = computational + fourier
require(witness(family,uniform(8),3)==(0,0), "unwanted triangle")
require(test(family,uniform(8),4,Fraction(1,4),"Two unbiased bases")
        == (Fraction(1,8192),128,Fraction(1,2048)), "four-cycle control")
e = Fraction(1,200)
w = [(1-e)/8]*8
w[0] += e
r = test(family,w,4,(1+3*e)/4,"Unequal weights")
require(r[2]>0, "robust witness should remain positive")
require(witness(family[::-1],w[::-1],4)==r[:2], "weighted relabel invariance")

a,b = s.sqrt(3)/2,s.Rational(1,2)
nspan = [s.Matrix([a,0,0,k*b]) for k in (1,I,-1)]
require(reductions(nspan,uniform(3))==((0,s.Rational(1,4)),)*2, "silent rank-two control")
# The only nonreal cycles of length three have all labels distinct.
g = [s.simplify((nspan[i].H*nspan[(i+1)%3])[0]) for i in range(3)]
value = s.expand(s.prod(g))
xi = Fraction(6,27)*rational(s.im(value))**2
require(xi==Fraction(1,128), "rank-two witness")
raw = xi/(9*Fraction(3,4)**2)
require(raw>0 and raw-Fraction(1,8)<0, "mean subtraction is indispensable")
print("Rank-two rejecting control", "Xi",xi,"mu A,B",(0,0),
      "wrong no-mean floor",raw,"correct floor",0)
