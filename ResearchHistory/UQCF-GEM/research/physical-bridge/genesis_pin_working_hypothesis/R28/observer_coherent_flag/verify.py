from itertools import product, permutations
import sympy as s

dims = (2,2,2,3)
basis = list(product(*(range(d) for d in dims)))
cells = [(0,0,0,0),(0,1,1,1),(1,0,0,1),(1,0,1,2),(1,1,0,2),(1,1,1,0)]
amps = [s.Rational(1,2)]*2+[s.sqrt(2)/4]*4
def simp(m):
    return m.applyfunc(s.simplify)
def reduced(v, keep):
    keys = list(product(*(range(dims[i]) for i in keep)))
    idx = {k:i for i,k in enumerate(keys)}
    rest = [i for i in range(4) if i not in keep]
    m = s.zeros(len(keys))
    for a,va in v.items():
        for b,vb in v.items():
            if all(a[i]==b[i] for i in rest):
                m[idx[tuple(a[i] for i in keep)],idx[tuple(b[i] for i in keep)]] += va*s.conjugate(vb)
    return simp(m)
def independent(v, keep):
    rest = [i for i in range(4) if i not in keep]
    rows = list(product(*(range(dims[i]) for i in keep)))
    cols = list(product(*(range(dims[i]) for i in rest)))
    def entry(r,c):
        z = dict(zip(keep,r)); z.update(zip(rest,c))
        return v.get(tuple(z[i] for i in range(4)),0)
    m = s.Matrix([[entry(r,c) for c in cols] for r in rows])
    return simp(m*m.H)
def check(v, exact_w=0, flip=0):
    assert simp(reduced(v, (0,1,2,3))).trace()==1
    for k in [(0,),(1,),(2,),(3,),(0,1),(0,2),(0,3),(0,1,2)]:
        assert reduced(v,k)==independent(v,k)
    w = reduced(v,(0,))
    assert w==s.eye(2)/2
    for j in (1,2):
        assert reduced(v,(0,j))==s.eye(4)/4
    assert reduced(v,(0,3))!=s.kronecker_product(w,reduced(v,(3,)))
    law = reduced(v,(0,1,2))
    for c in (0,1):
        blocks = [2*law[4*c+2*x:4*c+2*x+2,4*c+2*x:4*c+2*x+2] for x in (0,1)]
        assert all(b.trace()==s.Rational(1,2) for b in blocks)
        states = [2*b for b in blocks]
        if c==exact_w:
            assert states[0]*states[1]==s.zeros(2)
            assert states[0][flip,flip]==1
        else:
            assert states[0]==states[1]==s.eye(2)/2
    return law
v = dict(zip(cells,amps))
law = check(v)
for signs in product((-1,1),repeat=6):
    check({k:a*b for k,a,b in zip(cells,amps,signs)})
print("exact sign cases 64")
n=0
for w,x,a in product((0,1),repeat=3):
    for p in permutations(range(3)):
        check({(k[0]^w,k[1]^x,k[2]^a,p[k[3]]):v[k] for k in cells},w,x^a)
        n+=1
print("covariant relabel cases",n)
rho = reduced(v,(0,1,2,3))
diag = s.diag(*rho.diagonal())
assert rho*rho==rho and rho!=diag and rho.trace()==diag.trace()==1
assert diag.trace()==1 and (diag*diag).trace()==s.Rational(3,16)
assert rho==rho.copy()
print("stationary identical full state; classical diagonal purity 3/16")
bad = [dict(list(v.items())[1:]), dict(v, **{})]
bad[1][cells[0]]=s.Rational(3,4)
dup = {(0,0,0,0):s.Rational(1,2),(0,1,1,1):s.Rational(1,2),(1,0,0,1):s.Rational(1,2),(1,1,1,0):s.Rational(1,2)}
bad.append(dup)
bad.append({(w,x,a,e if e<2 else 0):amp for (w,x,a,e),amp in v.items()})
for b in bad:
    try:
        check(b)
    except AssertionError:
        pass
    else:
        raise AssertionError("corruption accepted")
print("rejecting controls",len(bad))
print("W-X and W-A product; W-E nonproduct; exact D0=1 D1=0")
