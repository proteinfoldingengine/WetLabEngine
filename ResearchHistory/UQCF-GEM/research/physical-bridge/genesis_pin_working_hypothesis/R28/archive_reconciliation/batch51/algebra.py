"""Exact orbit checks. Python 3.10+, standard library, no inputs."""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations_with_replacement as cwr, product
from json import dumps


def orbit(n, i, j):
    return {(a*s % n, b*t % n) for a,b in [(i,j), (j,i)] for s,t in product((-1,1),repeat=2)}


def conv(n, a, b):
    out = Counter()
    for (i,j), x in a.items():
        for (k,l), y in b.items():
            out[(i+k)%n,(j+l)%n] += x*y
    return {key:v for key,v in out.items() if v}


def mix(*terms):
    z = Counter()
    for c, a in terms:
        z.update({k:c*x for k,x in a.items()})
    return {k:v for k,v in z.items() if v}


def radius(n, kernel):
    return max(min(i,n-i)+min(j,n-j) for i,j in kernel)


def rank(cols):
    pivots = {}
    for col in cols:
        v = {k:Q(x) for k,x in col.items() if x}
        while v:
            k = min(v)
            if k not in pivots:
                pivots[k] = {j:x/v[k] for j,x in v.items()}
                break
            v = mix((1,v),(-v[k],pivots[k]))
    return len(pivots)


I = {(0,0):1}
sizes = {}
for n in (5,7,9):
    A = dict.fromkeys(orbit(n,0,1),1)
    P = [I]
    for _ in range(10):
        P.append(conv(n,P[-1],A))
    controls = [A,mix((1,I),(1,P[2])),mix((16,A),(-1,P[3]))]
    assert rank(controls)==3  # third formula scaled by 16
    assert all(all(T.get(d)==v for d in orbit(n,*x))
               for T in controls for x,v in T.items())
    sizes[n] = dict(cycle_dimension=n*n+1,rank_of_three_controls=3)
    if n!=7:
        continue
    rep = list(cwr(range(4),2))
    orb = [orbit(n,*q) for q in rep]
    assert sum(map(len,orb))==49 and len(set().union(*orb))==49
    assert rank(P[:10])==10
    factors = [[-4,1],[-1,6,-5,1],[-8,-8,2,1],[-1,-1,2,1]]
    def apply(f):
        return mix(*zip(f,P))
    def evaluate(skip):
        t = I
        for j,f in enumerate(factors):
            if j!=skip:
                t = conv(n,t,apply(f))
        return t
    assert not evaluate(None) and all(evaluate(i) for i in range(4))
    for f in factors[1:]:
        assert all(sum(c*x**i for i,c in enumerate(f))!=0 for x in range(-8,9))
    macro = [[0],[1,2,3],[4,7,9],[5,6,8]]
    for block in macro:
        target = set().union(*(orb[j] for j in block))
        a,b = rep[block[0]]
        assert set().union(*(orbit(n,u*a,u*b) for u in range(1,7)))==target
    real, rational, vanishing = 0, 0, 0
    for bits in product((0,1),repeat=10):
        real += 1
        rational += int(all(len({bits[j] for j in block})==1 for block in macro))
        if not any(bits) or bits[0]:
            continue
        counts = Counter(3*(a+b)%n for j,o in enumerate(orb) if bits[j] for a,b in o)
        vanishing += int(len({counts[j] for j in range(n)})==1)
    assert (real,rational,vanishing)==(1024,16,0)
    far = [p.get((3,3),0) for p in P[:10]]
    assert far[:7]==[0]*6+[20]
    laws = [mix((Q(d,d+4),I),(Q(1,d+4),A)) for d in (4,6)]
    assert rank(laws)==2
    for T in laws:
        assert min(T.values())>0 and sum(T.values())==1
        B=[I]
        for _ in range(8):
            B.append(conv(n,T,B[-1]))
        assert all(conv(n,B[i],B[j])==B[i+j] for i,j in product(range(5),repeat=2))
        assert [radius(n,v) for v in B[:7]]==list(range(7))
    main = dict(minimal_factors_constant_first=factors,rank_powers_0_to_9=10,
                rational_block_dimensions=[2]+[sum(len(orb[j]) for j in m) for m in macro[1:]],
                idempotents_including_zero=dict(real=real,rational=rational),
                tested_nonempty_sector_unions_without_origin=511,zero_far_coefficients=vanishing,
                corner_3_3_of_powers_0_to_9=far,normalized_positive_laws=2)

H = {x:Q(1,9) for x in product(range(0,9,3),repeat=2)}
assert rank([I,H])==2 and conv(9,H,H)==H and radius(9,H)==6
assert all(orbit(9,*x)<=H.keys() for x in H)
print(dumps(dict(grid_7=main,three_laws=sizes,grid_9_nonscalar_idempotent_radius=6),indent=2))
