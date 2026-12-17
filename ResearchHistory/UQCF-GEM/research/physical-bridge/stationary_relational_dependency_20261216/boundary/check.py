"""Boundary audit. Python 3.10+ standard library. All comparisons exact."""
from itertools import product, combinations
from fractions import Fraction as Q
from random import Random

if not __debug__:
    raise RuntimeError("Run with assertions enabled")


def blocks(vertices, edges):
    groups = {frozenset([v]) for v in vertices}
    for i, j in edges:
        touched = {s for s in groups if i in s or j in s}
        groups.difference_update(touched)
        groups.add(frozenset.union(*touched))
    return groups


def splice_check():
    cases = checks = 0
    for size in range(2, 6):
        vertices = range(size)
        pairs = list(combinations(vertices, 2))
        for bits in product((0, 1), repeat=len(pairs)):
            edges = [e for b, e in zip(bits, pairs) if b]
            part = blocks(vertices, edges)
            valid = {s for s in range(1 << size)
                     if all((s >> i ^ s >> j) & 1 == 0 for i, j in edges)}
            assert len(valid) == 2**len(part)
            cases += 1
            found = 0
            # Fix the first vertex in the selected half to avoid double counts.
            for mask in range(1, (1 << size)-1, 2):
                free = all(((s & mask) | (t & ~mask)) in valid
                           for s in valid for t in valid)
                predicted = all(len({(mask >> i) & 1 for i in group}) == 1
                                for group in part)
                assert free == predicted
                found += int(free)
                checks += 1
            assert found == 2**(len(part)-1)-1
    print('Exhaustive equality systems, unordered cuts checked:', cases, checks)


def recover():
    ids = list(range(1, 34))
    edges = [(i, i+1) for i in range(1, 33) if i != 16]
    # Identification consumes no names, group assignment or weights.
    groups = blocks(ids, edges)
    l, r = sorted(groups, key=len)
    assert sorted(map(len, groups)) == [16, 17]
    rng = Random(161227)
    for _ in range(1000):
        pi = dict(zip(ids, rng.sample(ids, len(ids))))
        shuffled = [(pi[i], pi[j]) for i, j in edges]
        rng.shuffle(shuffled)
        output = blocks(pi.values(), shuffled)
        assert output == {frozenset(pi[i] for i in g) for g in groups}
    bridges = [(i,j) for i in l for j in r]
    for edge in bridges:
        assert len(blocks(ids, edges+[edge])) == 1
    assert all(len(blocks(ids, [e for e in edges if e != drop])) == 3
               for drop in edges)
    print('Sites, equalities, recovered sizes, free unordered cuts:',
          len(ids), len(edges), (len(l), len(r)), 2**(len(groups)-1)-1)
    print('Relabelings, single joins, further single deletions:', 1000, len(bridges), len(edges))
    return ids, l, r, bridges


def masks(group):
    return [(1 << i, i) for i in group]


def support(l, r):
    # Unnormalized integer coefficients of the four occupied support rays.
    out = []
    for x, y in product(range(2), repeat=2):
        left = masks(l) if x else [(0, 1)]
        right = masks(r) if y else [(0, 1)]
        out.append({p | q: a*b for (p,a),(q,b) in product(left,right)})
    return out


def sparse_dot(vec, other):
    return sum(x*other.get(i, 0) for i, x in vec.items())


def audit33():
    ids, l, r, bridges = recover()
    rays = support(l, r)
    norms = [sparse_dot(v, v) for v in rays]
    L = sum(1 << i for i in l)
    u, v = sum(i*i for i in l), sum(i*i for i in r)
    a, b = Q(u, u+v), Q(v, u+v)
    assert (a,b) == (Q(8,67), Q(59,67))
    assert norms == [1, v, u, u*v]
    print('Group weights:', a, b)
    action_checks=0
    for name, delta, twist in [('independent',a*b,False), ('correlated',a*b/2,False),
                               ('changed operators',a*b,True)]:
        weights = [delta,b-delta,a-delta,delta]
        assert min(weights)>0 and sum(weights)==1
        assert weights[2]+delta==a and weights[1]+delta==b
        def sign(i,m):
            return -1 if twist and i in r and (m & L).bit_count()%2 else 1
        def lower(i,ket):
            return {m ^ (1<<i): z*sign(i,m) for m,z in ket.items() if (m>>i)&1}
        def flip(i,ket):
            return {m ^ (1<<i): z*sign(i,m) for m,z in ket.items()}
        images = {i:[lower(i,x) for x in rays] for i in ids}
        for i,j in product(ids, repeat=2):
            gram = sum(w*Q(sparse_dot(y,z),n)
                       for w,n,y,z in zip(weights,norms,images[i],images[j]))
            assert gram == (Q(i*j, u+v) if (i in l)==(j in l) else 0)
        dependent = 0
        for i,j in bridges:
            mask=(1<<i)|(1<<j)
            joint=sum(w*Q(sum(z*z for m,z in x.items() if m & mask == mask),n)
                      for x,w,n in zip(rays,weights,norms))
            independent=Q(i*i*j*j,(u+v)**2)
            assert joint==independent*delta/(a*b)
            dependent+=int(joint!=independent)
            # Compare the two orders as algebraic products of original lowerings.
            # This computes their overlap and squared commutator on rho.
            xy=[lower(i,y) for y in images[j]]
            yx=[lower(j,y) for y in images[i]]
            def inner(left,right):
                return sum(w*Q(sparse_dot(y,z),n)
                           for w,n,y,z in zip(weights,norms,left,right))
            assert inner(xy,xy)==inner(yx,yx)==joint
            overlap=inner(xy,yx)
            assert overlap==(-joint if twist else joint)
            assert inner(xy,xy)+inner(yx,yx)-2*overlap==(4*joint if twist else 0)
            action_checks+=1
            for x in rays:
                y=flip(i,flip(j,flip(i,flip(j,x))))
                assert y=={m:(-z if twist else z) for m,z in x.items()}
        print(name, '| Gram entries checked 1089 | nonzero occupation covariance pairs',
              dependent, '| flip word sign on 272 pairs', '-' if twist else '+')
    # In the full model all flips commute across the cut in the ordinary case.
    # Each left flip toggles left parity in the changed realization on any bit string.
    assert action_checks==816
    print('Two lowering orders, exact overlaps and commutator norms checked:', action_checks)


def word_audit():
    # Exact restriction to the two support vectors of each group.
    # Every matrix unit is encoded by (side, output, input).
    a,b=Q(8,67),Q(59,67)
    weights={(0,0):a*b,(0,1):b*b,(1,0):a*a,(1,1):a*b}
    def mean(word,twist):
        ans=0
        for start,w in weights.items():
            pair=list(start)
            for side,out,idx in reversed(word):
                if pair[side]!=idx:
                    break
                if twist and side==1 and pair[0] and out!=idx:
                    w=-w
                pair[side]=out
            else:
                if tuple(pair)==start:
                    ans+=w
        return ans
    for k in range(1,5):
        changes=0
        for first in (0,1):
            for units in product(list(product((0,1),repeat=2)),repeat=k):
                word=[((i+first)%2,o,j) for i,(o,j) in enumerate(units)]
                changes+=int(mean(word,True)!=mean(word,False))
        assert (changes>0)==(k==4)
        print('Alternating blocks, differing matrix-unit words, tested:',k,changes,2*4**k)


if __name__=='__main__':
    splice_check()
    audit33()
    word_audit()
    print('PASS')
