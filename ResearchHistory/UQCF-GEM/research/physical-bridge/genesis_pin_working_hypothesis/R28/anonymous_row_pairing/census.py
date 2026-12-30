"""Anonymous entries, exact triangle test. Run Python 3 with SymPy and assertions."""
from itertools import combinations, permutations, product
from functools import lru_cache
from hashlib import sha256
from pathlib import Path
from collections import Counter
from sympy import Rational as Q, sqrt, simplify, I, conjugate
import seed as s

LABELS = (0,1,2,3)
A = (Q(-1,3),Q(-1,3),Q(-3,5),Q(1,9),Q(11,15),Q(-1,3))
B = (Q(-3,5),Q(-1,3),Q(-1,3),Q(-1,3),Q(11,15),Q(1,9))
NATIVE = ((-1,-1),(-1,1),(-1,-1),(1,-1))
SEED = '956ae2852c20d7821b5df337e689b3b1bf21f145c8be3e8d89953c42499e1909'
BASE = 'b3ea369104ac2faf27e890c6382c964562770635'
BITS = tuple(product((0,1),repeat=3))


def packet(e):
    t,u,v = s.SPEC[e]
    return tuple(sorted(((1+(-1)**(r+c)*A[e])/2, (1+(-1)**(r+c)*B[e])/2,
                         s.ray(t*conjugate(v)**r*u**c)) for r,c in s.BITS))


@lru_cache(None)
def choices(e):
    out = set()
    for z in permutations(packet(e)):
        if all(z[0][b]==z[3][b] and z[1][b]==z[2][b] and
               z[0][b]+z[1][b]==1 for b in (0,1)):
            out.add((2*z[0][0]-1,2*z[0][1]-1,tuple(t[2] for t in z)))
    return sorted(out)


def determinant(k):
    a,b,c=k
    return 1+2*a*b*c-a*a-b*b-c*c


def triangle(k,vol,bits):
    x,y,z=((-1)**b for b in bits)
    return 1+k[0]*x*y+k[1]*x*z+k[2]*y*z-I*x*y*z*vol


@lru_cache(None)
def ray_or_none(value):
    x,y=map(simplify,value.expand().as_real_imag())
    assert x!=0 or y!=0
    if x==0:
        return (0, 1 if y>0 else -1)
    t=simplify(y/x)
    if t.is_Rational:
        return (int(t.q),int(t.p)) if x>0 else (-int(t.q),-int(t.p))
    from sympy import minpoly, Poly
    assert Poly(minpoly(t)).degree() > 1
    return None


@lru_cache(None)
def target(g,h,signs):
    d,e=determinant(g),determinant(h)
    assert d>0 and e>0
    p,q=signs
    return tuple(ray_or_none(triangle(h,q*sqrt(e),bits)*
                      conjugate(triangle(g,p*sqrt(d),bits))) for bits in BITS)


def cycles(phases):
    a,b,c=phases
    return tuple(s.times(a[2*j+i],c[2*k+j],s.star(b[2*k+i])) for i,j,k in BITS)


def edge_ids(omit):
    return tuple(s.EDGES.index(p) for p in combinations([i for i in LABELS if i!=omit],2))


def census(omit):
    counts=Counter()
    accepted=set()
    for row in product(*(choices(e) for e in edge_ids(omit))):
        g,h,labels=zip(*row)
        counts['placements']+=1
        dg,dh=determinant(g),determinant(h)
        if min(dg,dh)<0:
            counts['nonPSD']+=1
            continue
        assert min(dg,dh)>0
        raw=cycles(labels)
        for signs in product((1,-1), repeat=2):
            counts['orientations']+=1
            if raw==target(g,h,signs):
                accepted.add((omit,row,signs))
    return counts,accepted


def summary(item):
    omit,row,(p,q)=item
    edges=edge_ids(omit)
    flips=tuple(int(a!=A[e]) for e,(a,b,t) in zip(edges,row))
    assert all((a/A[e])==(b/B[e]) for e,(a,b,t) in zip(edges,row))
    return sum(flips)%2,p*q


if __name__=='__main__':
    assert sha256(Path(s.__file__).read_bytes()).hexdigest()==SEED
    print('Distinct admissible placements by edge', [len(choices(e)) for e in range(6)])
    for k in LABELS:
        counts,answers=census(k)
        print('F',k,sorted(counts.items()),'matches',len(answers),sorted(Counter(map(summary,answers)).items()))
