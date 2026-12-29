"""Exact checks for R28 §5.10.14.8. Python >=3.10, standard library only."""
from collections import Counter
from hashlib import sha256
from itertools import product
from json import dumps
from pathlib import Path

# Site j has integer bit j-1. R=9, T=10. A monomial acts by
# |b> -> sign * (-1)^parity(z & b) |b xor x>.
def mask(s):
    return sum(1 << (j-1) for j in s)

P = [(15, 0), (0, 15), (0, 240)]
Q = [(51, 0), (204, 0), (0, 240)]
assert mask([1,2,5,6]) == 51 and mask([3,4,7,8]) == 204

def phase(z, b):
    return (-1)**((z & b).bit_count() % 2)

def apply(g, b):
    x, z = g
    return b ^ x, phase(z, b)

def cx(b, i, j):
    return b ^ (((b >> (i-1)) & 1) << (j-1))

def twice_U(b, broken=False):
    for i, j in [(1,5), (1,6), (3,7), (3,8)]:
        if not (broken and j == 8):
            b = cx(b, i, j)
    out = {}
    for a in range(4):
        v = (b & ~12) | (a << 2)
        out[cx(cx(v, 1, 3), 2, 4)] = phase(b, a << 2)
    return out

def intertwine(broken=False):
    cols = [twice_U(i, broken) for i in range(256)]
    for i, col in enumerate(cols):
        for j in range(i+1):
            assert sum(s*cols[j].get(k,0) for k,s in col.items()) == 4*(i==j)
        for p,q in zip(P,Q):
            k,s = apply(q,i)
            lhs = {v:s*t for v,t in cols[k].items()}
            rhs = {apply(p,u)[0]:apply(p,u)[1]*t for u,t in col.items()}
            assert lhs == rhs

def words(exterior):
    # Check independence BEFORE adding distinct record tags.
    signatures={(0,0)}
    for x,z in exterior:
        signatures |= {(a^x,b^z) for a,b in signatures}
    assert len(signatures)==8
    gens = [(x, z | tag) for (x,z),tag in zip(exterior,(256,512,0))]
    assert all(phase(x,b)==phase(a,z) for x,z in gens for a,b in gens)
    out = []
    for bits in product(range(2),repeat=3):
        x=z=0
        s=1
        for flag,(a,b) in zip(bits,gens):
            if flag:
                s *= phase(z,a)
                x,z = x^a,z^b
        assert phase(x,z)==1
        out.append((x,z,s))
    assert len({(x,z) for x,z,_ in out})==8
    return sorted(out)

def reductions(exterior):
    w=words(exterior)
    return [tuple(g for g in w if (g[0]|g[1]) & ~m == 0) for m in range(1024)]

def entropy(m, red):
    r=len(red[m])
    assert r in (1,2,4,8)
    return m.bit_count()-(r.bit_length()-1)

# An independent reconstruction uses the actual binary Pauli restrictions
# on the omitted sites. Each independent equation removes one generator.
def linear_entropy(m, exterior):
    cols = []
    for (x,z),tag in zip(exterior,(256,512,0)):
        cols.append((x & ~m) | (((z | tag) & ~m) << 10))
    pivots={}
    for v in cols:
        while v:
            j=v.bit_length()
            if j not in pivots:
                pivots[j]=v
                break
            v ^= pivots[j]
    return m.bit_count() - 3 + len(pivots)

def info(r, m, h):
    return h[r] + h[m] - h[r|m]

def least(j,h):
    sites = [m for m in range(1024) if not m&j and
             info(j,m,h) == info(j,1023^j,h)]
    a = min(sites,key=int.bit_count)
    assert all(a&m==a for m in sites)
    return a

def reject(f):
    try: f()
    except AssertionError: return
    raise ValueError("undetected corruption")

assert __debug__
intertwine()
reject(lambda:intertwine(True))
print("2U: 256 orthogonal columns, squared norm 4. All 768 intertwining checks passed.")
print("Deleting CX(3,8) rejected.")
candidates = [P, Q] + [[P[0],g,P[2]] for g in
                         [(4,19),(48,3),(49,64),(240,0)]]
base=reductions(P)
cert=[]
for name,G,k in zip(("original","split","five","six","seven","eight"),
                    candidates,(4,8,5,6,7,8)):
    red=reductions(G)
    h=[entropy(m,red) for m in range(1024)]
    assert h==[linear_entropy(m,G) for m in range(1024)]
    assert all(red[m]==base[m] for m in range(1024) if m.bit_count()<=4)
    assert sum(m.bit_count()<=4 for m in range(1024))==386
    assert h[1023]==7 and h[768]==2 and h[240]==3
    scores=[info(768,m,h) for m in range(256)]
    assert min(m.bit_count() for m,v in enumerate(scores) if v==2)==k
    if name in ("original","split"):
        a,b=(15,15) if name=="original" else (51,204)
        assert scores==[int((m&a)==a)+int((m&b)==b) for m in range(256)]
        mins=[least(1<<j,h) for j in range(10)]
        assert mins[-2:]==[a,b] and len(set(mins))==(9 if a==b else 10)
        assert least(768,h)==a|b
        print(name, "least sets as masks",mins)
    print(name,"min",k,"joint bits across 256 subsets",sorted(Counter(scores).items()))
    for m in range(1024):
        cert.append((name,m,h[m],red[m],scores[m] if m<256 else None))

def validate(rows):
    assert len(rows)==6144
    seen=set()
    for name,m,h,red,v in rows:
        assert name in models and 0<=m<1024 and (name,m) not in seen
        seen.add((name,m))
        g,expected=models[name]
        assert h==linear_entropy(m,g)
        assert red==expected[m]
        if m<256:
            assert v==2+h-linear_entropy(768|m,g)
        else:
            assert v is None

models={n:(g,reductions(g)) for n,g in zip(
    ("original","split","five","six","seven","eight"),candidates)}
validate(cert)
reject(lambda:validate(cert[:-1]))
reject(lambda:validate([cert[1]]+cert[1:]))
reject(lambda:validate([("foreign",)+cert[0][1:]]+cert[1:]))
reject(lambda:validate([cert[0][:2]+(1,)+cert[0][3:]]+cert[1:]))
reject(lambda:validate([cert[0][:3]+(cert[-1][3],None)]+cert[1:]))
reject(lambda:words([P[0],P[0],P[2]]))
print("Missing, duplicate, wrong model, wrong entropy, substituted reduction and dependent generator rejected.")
print("Certificate rows",len(cert),"SHA256",sha256(dumps(cert,separators=(',',':')).encode()).hexdigest())
