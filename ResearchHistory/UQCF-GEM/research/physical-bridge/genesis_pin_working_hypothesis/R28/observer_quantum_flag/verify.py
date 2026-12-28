from itertools import product
from fractions import Fraction as F
from collections import Counter

# Gaussian integers: no floating point arithmetic.
roots = ((1,0),(0,1),(-1,0),(0,-1))
def mul(a,b): return (a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0])
def conj(a): return (a[0],-a[1])
def add(a,b): return (a[0]+b[0],a[1]+b[1])
def sub(a,b): return (a[0]-b[0],a[1]-b[1])
def norm(a): return a[0]**2+a[1]**2

def evaluate(t):
    a,b,c,d = t
    assert all(norm(z)==1 for z in t)
    # XA amplitude matrix [a,b;c,d]/2. Direct conditional A
    # density difference and direct marginal offdiagonal.
    r,s = mul(a,conj(b)),mul(c,conj(d))
    D2,L2 = F(norm(sub(r,s)),4),F(norm(add(r,s)),16)
    # Independent determinant/column Gram computation.
    det = sub(mul(a,d),mul(b,c))
    col = add(mul(conj(a),b),mul(conj(c),d))
    assert D2 == F(norm(det),4)
    assert L2 == F(norm(col),16)
    assert D2+4*L2 == 1
    return D2,L2

universe = set(product(roots,repeat=4))
rows = [(t,evaluate(t)) for t in product(roots,repeat=4)]
def verify_rows(rows):
    assert len(rows)==len(universe) and {t for t,_ in rows}==universe
    assert all(value==evaluate(t) for t,value in rows)
verify_rows(rows)
counts = Counter(v for _,v in rows)
assert counts == {(F(0),F(1,4)):64,(F(1,2),F(1,8)):128,(F(1),F(0)):64}
for t,v in rows:
    a,b,c,d=t
    for u in [(c,d,a,b),(b,a,d,c),tuple(conj(z) for z in t)]:
        assert evaluate(u)==v
    # Equal computational joint probabilities: decoder success 1/2.
    assert F(norm(a)+norm(d),sum(map(norm,t)))==F(1,2)
print('phase cases',len(rows),'relabel/conjugation checks',3*len(rows))
for (d,l),n in sorted(counts.items()): print('D_squared',d,'L_squared',l,'count',n)
assert evaluate((roots[0],)*4)==(0,F(1,4))
assert evaluate((roots[0],roots[0],roots[0],roots[2]))==(1,0)
# Classical diagonal control, W0 exact and W1 uniform; all local
# quantum marginals I/2, even though joint diagonal contrast differs.
w0=(F(1,2),F(0),F(0),F(1,2)); w1=(F(1,4),)*4
for w in (w0,w1):
    assert sum(w)==1
    assert w[0]+w[1]==w[0]+w[2]==F(1,2)
assert w0[0]+w0[3]==1 and w1[0]+w1[3]==F(1,2)
# Full pure state |Psi><Psi| stays identical under identity; same
# six diagonal entries cannot fix its coherence (purity 1 vs 3/16).
p=(F(1,4),0,0,F(1,4),*(F(1,8),)*4)
assert sum(p)==1 and sum(x*x for x in p)==F(3,16)
print('original coherent branch: D=0 L=1/2; phase-only rival D=1 L=0')
print('mixed-sector marginal control passed; diagonal global purity',sum(x*x for x in p))
for damaged in (rows[:-1],rows[:-1]+rows[:1],[(rows[0][0],(F(1),F(1,4)))]+rows[1:]):
    try: verify_rows(damaged)
    except AssertionError: pass
    else: raise AssertionError('accepted corrupt certificate')
try: evaluate(((2,0),)*4)
except AssertionError: pass
else: raise AssertionError('accepted non-unit amplitude')
print('four rejecting controls passed')
