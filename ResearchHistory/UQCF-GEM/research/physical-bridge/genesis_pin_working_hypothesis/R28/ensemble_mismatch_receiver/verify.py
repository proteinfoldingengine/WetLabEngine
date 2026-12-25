"""Finite exact controls for the ensemble-mismatch receiver certificate."""
from fractions import Fraction as F
from itertools import product

def vector(n, index):
    return tuple(F(i == index) for i in range(n))

def dot(a, b):
    return sum(x*y for x, y in zip(a, b, strict=True))

def readout(state, response):
    return tuple(dot(state, a) for a in response)

def score(states, response):
    a, b, p, m = [readout(s, response) for s in states]
    # Ordered categories: ++, +-, -+, --, failure.
    g = a[0]+a[1]+b[2]+b[3]+p[0]+p[3]+m[0]+m[3]
    mismatch = tuple(p+m-a-b for a,b,p,m in zip(*states, strict=True))
    M = sum(map(abs, mismatch))/2
    h = tuple(x+y for x,y in zip(response[0],response[3],strict=True))
    zeta = dot(h, mismatch)
    s0,s1 = 1-a[4],1-b[4]
    D = abs((a[0]+a[2])/s0-(b[0]+b[2])/s1) if s0 and s1 else F(0)
    assert abs(zeta)<=M
    C = s0+s1+max(s0,s1)+min(s0,s1)*D
    assert g<=min(4,C+zeta)
    return g,M,zeta,D,C

def response(*cats):
    return tuple(tuple(F(cat==i) for cat in cats) for i in range(5))

def mix(a, b, w):
    return tuple((1-w)*x+w*y for x,y in zip(a,b,strict=True))

# Attaining family on four outcomes of a retained classical basis.
a,b,c,d = [vector(4,i) for i in range(4)]
for D in map(F, ("0","1/4","1/2","3/4","1")):
    for M in map(F, ("0","1/4","1/2","3/4","1","3/2","2")):
        z = mix(b,c,D)
        kill = min(M,1-D)
        excess = M-kill
        # Move mismatch up to the total bad mass, then from parity-positive support.
        remove_a = min(F(1), excess)
        remove_c = excess-remove_a
        target = (1-remove_a, 1-D-kill, D-remove_c, M)
        probe = tuple(x/2 for x in target)
        states = a,z,probe,probe
        result=score(states,response(0,2,3,0))
        assert result[0]==min(4,3+D+M) and result[1]==M and result[3]==D
        # Full record map |j> -> |category(j),j> is injective, including same categories.
        assert len(set(zip((0,2,3,0),range(4),strict=True)))==4
print("35 sharp fixed-gap/mismatch cases, including saturation at score four")

a,b = vector(2,0),vector(2,1)
p = (F(4,5),F(1,5))
ra = score((a,b,p,p),response(0,2))
rb = score((b,a,p[::-1],p[::-1]),response(2,0))
assert ra==rb==(F(18,5),F(3,5),F(3,5),F(0),F(3))
# Both probes can be distinct pure preparations: off-diagonal entries are ±2/5.
assert p[0]*p[1]-(F(2,5))**2==0
assert all(2*p[i]-1+2*p[1-i]-1==0 for i in range(2))
# Changes of common basis and four-label renamings within the pair types.
for swap_probe,swap_state,swap_wire in product((False,True),repeat=3):
    s=(a,b,p,p)
    r=response(0,2)
    if swap_state:
        s=(b,a,p,p)
        r=tuple(r[i] for i in (2,3,0,1,4))
        r=tuple(r[i] for i in (1,0,3,2,4))
    if swap_wire:
        s=tuple(x[::-1] for x in s)
        r=tuple(x[::-1] for x in r)
    if swap_probe:
        s=s[:2]+s[2:][::-1]
    assert score(s,r)==ra
print("pure-probe silent pair and eight common relabelings pass; averaged mismatch zero but average signed defect 3/5")

# Two inputs survive at different rates; balanced preparations (M=0).
a,b,f=[vector(3,i) for i in range(3)]
state0 = mix(a,f,F(1,4))
state1 = mix(b,f,F(1,2))
probe = mix(state0,state1,F(1,2))
g,M,z,D,C=score((state0,state1,probe,probe),response(0,2,4))
assert (g,M,z,D,C)==(F(2),0,0,0,F(2))
print("unequal success 3/4 and 1/2 attains the refined bound 2")

# Uniform randomized all-win illustration under a 1/5 budget, cap 1/2, alpha 1/20.
# Fixed factor 2 has null denominator 1 + (3 + 1/2 + 1/5)/4 = 77/40.
beta=F(77,40)
n=next(n for n in range(1,1000) if F(2)**n>20*beta**n)
assert F(2)**(n-1)<=20*beta**(n-1)
print(f"mismatch budget 1/5, proposed gap cap 1/2: first strict all-win crossing {n}")
