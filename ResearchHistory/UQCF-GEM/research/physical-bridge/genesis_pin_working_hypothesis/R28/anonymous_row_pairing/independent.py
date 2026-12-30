"""An independent test by explicit lifts and a spanning tree on six row phases.
Exact integer radical arithmetic. Only the final comparison calls the other tests.
"""
from collections import Counter
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations, permutations, product
from math import gcd, isqrt, lcm
from hashlib import sha256

L=tuple(range(4))
EDGES=list(combinations(L,2))
COORD=(((0,0),(1,1),(1,-1),(0,2)),((0,0),(2,0),(-1,1),(1,1)))
PHASES=(((1,0),(1,0),(1,0)),((1,0),(1,-1),(1,0)),((1,0),(1,0),(1,0)),
        ((3,-4),(2,1),(13,-9)),((1,0),(1,-1),(1,-1)),((3,4),(13,-9),(2,1)))


def dot(group,i,j):
    def vec(k):
        x,y=group[k]
        n=x*x+y*y
        return [F(v,n+1) for v in (2*x,-2*y,1-n)]
    return sum(a*b for a,b in zip(vec(i),vec(j)))


def times(p,q):
    a,b=p
    c,d=q
    return a*c-b*d,a*d+b*c


def star(p):
    return p[0],-p[1]


def unitray(p):
    d=gcd(*p)
    return p[0]//d,p[1]//d


def raw(e):
    t,u,v=PHASES[e]
    return tuple(map(unitray,[t,times(t,u),times(t,star(v)),times(times(t,star(v)),u)]))


def phases(e):
    return sorted({p for p in permutations(raw(e))
                   if unitray(times(p[0],p[3]))==unitray(times(p[1],p[2]))})


# A radical sum maps square-free positive radicands to Gaussian integers.
def mul(p,q):
    ans={}
    for r,z in p.items():
        for s,w in q.items():
            d=gcd(r,s)
            n=r*s//(d*d)
            a,b=times(z,w)
            x,y=ans.get(n,(0,0))
            ans[n]=(x+a*d,y+b*d)
    return {n:z for n,z in ans.items() if z!=(0,0)}


def conj(p):
    return {k:star(v) for k,v in p.items()}


def positive(p):
    # Distinct square-free radicals are linearly independent over Q.
    if any(y for x,y in p.values()):
        return False
    scale=10**24
    low=high=0
    for n,(x,_) in p.items():
        t=isqrt(n*scale*scale)
        low+=x*t+min(x,0)
        high+=x*t+max(x,0)
    assert low>0 or high<0
    return low>0


def complex_ray(x,d,sign):
    # x + i sign sqrt(d), up to a positive real scale
    n=d.numerator*d.denominator
    r=1
    for t in range(2,isqrt(n)+1):
        while n%(t*t)==0:
            n//=t*t
            r*=t
    C=lcm(x.denominator,d.denominator)
    a=int(C*x)
    b=sign*r*(C//d.denominator)
    return {1:(a,b)} if n==1 else {1:(a,0),n:(0,b)}


@lru_cache(None)
def lifts(values,sign):
    a,b,c=values
    # First vector north, second on the positive x meridian.
    d=(1-a*a)*(1-b*b)-(c-a*b)**2
    if d<0:
        return None
    assert d>0
    one={1:(1,0)}
    def block(u,v):
        return (u,v,{k:(-x,y) for k,(x,y) in v.items()},conj(u))
    return (block(one,one),
            block(one,complex_ray(c-a*b,d,-sign)),
            block(complex_ray(1+a+b+c,d,-sign),complex_ray(-1+a-b+c,d,-sign)))


def adjusted(block1,block2,table):
    return tuple(mul({1:p},mul(x,conj(y))) for x,y,p in zip(block1,block2,table))


def fit(first,second,third):
    # Fix vertex a0. Use a0-b0,a0-b1,a0-c0,a0-c1,a1-b0 as a tree.
    roots=({1:(1,0)},mul(first[0],conj(first[1])))
    rhs=((first[0],first[2]),(second[0],second[2]))
    for edge,source,dest in ((first,roots,rhs[0]),(second,roots,rhs[1]),(third,rhs[0],rhs[1])):
        for r,c in product([0,1],repeat=2):
            if not positive(mul(mul(edge[2*r+c],source[c]),conj(dest[r]))):
                return False
    return True


def rebuild(omit):
    edges=[z for z,e in enumerate(EDGES) if omit not in e]
    unsigned=[[abs(dot(group,*EDGES[e])) for e in edges] for group in COORD]
    options=[phases(e) for e in edges]
    result=set()
    for signs in product((1,-1),repeat=6):
        g,h=[tuple(a*b for a,b in zip(t,signs[3*k:])) for k,t in enumerate(unsigned)]
        for p,q in product((1,-1),repeat=2):
            X,Y=lifts(g,p),lifts(h,q)
            if X is None or Y is None:
                continue
            tables=[[(t,adjusted(x,y,t)) for t in choices] for x,y,choices in zip(X,Y,options)]
            for triple in product(*tables):
                rawph,edges3=zip(*triple)
                if fit(*edges3):
                    result.add((omit,tuple(zip(g,h,rawph)),(p,q)))
    return result


def original_orbit(omit):
    ids=[z for z,e in enumerate(EDGES) if omit not in e]
    vertices=[i for i in L if i!=omit]
    accepted=set()
    for bits in product((0,1),repeat=3):
        swap=dict(zip(vertices,bits))
        rows=[]
        for e in ids:
            i,j=EDGES[e]
            a,b=[dot(group,i,j)*(-1)**(swap[i]+swap[j]) for group in COORD]
            t=raw(e)
            new=tuple(t[2*(r^swap[j])+(c^swap[i])] for r,c in product((0,1),repeat=2))
            rows.append((a,b,new))
        # Actual volume signs obtained from the native vectors and face orientations.
        orient=((0,0),(1,0),(1,1),(0,1))[omit]
        signed=[]
        for group,reflection in zip(COORD,orient):
            (a,b,c),(d,e,f),(g,h,i)=[(2*x,-2*y,1-x*x-y*y) for x,y in
                                     (group[k] for k in vertices)]
            det=a*(e*i-f*h)-b*(d*i-f*g)+c*(d*h-e*g)
            assert det
            signed.append((1 if det>0 else -1)*(-1)**(reflection+sum(bits)))
        accepted.add((omit,tuple(rows),tuple(signed)))
    return accepted


def recheck_labels(results):
    from census import cycles,target
    n=0
    for order in permutations(L):
        for omit,row,vol in results:
            vertices=[i for i in order if i!=omit]
            pairs=[e for e in EDGES if omit not in e]
            edges=dict(zip(pairs,row))
            seq=[]
            for i,j in combinations(vertices,2):
                if i<j:
                    seq.append(edges[i,j])
                else:
                    g,h,t=edges[j,i]
                    seq.append((g,h,tuple(star(t[i]) for i in (0,2,1,3))))
            g,h,t=zip(*seq)
            parity=(-1)**sum(i>j for i,j in combinations(vertices,2))
            assert cycles(t)==target(g,h,tuple(parity*x for x in vol))
            n+=1
    return n


def canonical(rows):
    return sorted((k,tuple((str(a),str(b),tuple(t)) for a,b,t in row),signs) for k,row,signs in rows)


def main():
    from separate import weak
    from census import census, summary
    total=set()
    for k in L:
        independent=rebuild(k)
        _,candidate=weak(k)
        _,matched=census(k)
        orbit=original_orbit(k)
        assert canonical(independent)==canonical(candidate)
        assert canonical(matched)==canonical(orbit)
        assert len(orbit)==8 and len(independent)==(16 if k==0 else 8)
        assert {summary(item) for item in candidate}=={(0,1)}
        assert {(g,h) for j,row,s in candidate for g,h,t in row} == {
            (g,h) for j,row,s in matched for g,h,t in row}
        total |= candidate
        print('F',k,'independent row fits',len(independent),'matched orbit',len(orbit))
    print('Feasible keys SHA256',sha256(repr(canonical(total)).encode()).hexdigest())
    print('Relabeled cycle checks',recheck_labels(total))


if __name__=='__main__':
    main()
