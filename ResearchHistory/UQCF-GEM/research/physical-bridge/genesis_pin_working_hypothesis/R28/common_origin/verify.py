"""Exact endpoint tests. Run python3 -B verify.py with SymPy 1.14.0."""
from fractions import Fraction as F
from itertools import combinations
from math import comb
from sympy import Matrix, diag, eye, kronecker_product as tensor, zeros

if not __debug__:
    raise RuntimeError("assertions required")


def subsets(mask):
    sub = mask
    while True:
        yield sub
        if sub == 0:
            break
        sub = (sub-1) & mask


def pauli_supports(n, with_B):
    # Binary X,Z exponents. Phases do not affect support.
    a = (1 << n)-1
    b = a << n
    r = 1 << (2*n)
    t = 2*r
    group = [(0,0)]
    for x,z in [(a,r),(0,a|t)] + ([(0,b)] if with_B else []):
        assert all(((x & v).bit_count() + (z & u).bit_count())%2 == 0 for u,v in group)
        group += [(x^u,z^v) for u,v in group]
    assert len(set(group)) == (8 if with_B else 4)
    return [x|z for x,z in group]


def matrix_ranks(with_B):
    # Independent six-site construction. Restrict the two A sites to
    # the Bell vector labelled by the two computational outcomes.
    # Basis index uses little-endian A1 A2 B1 B2 R T.
    rho = zeros(64)
    for x in (0,1):
        for y in (0,1):
            for b in range(4):
                if with_B and b not in (0,3):
                    continue
                i = (x << 4) | (y << 5) | (b << 2) | (y << 1)
                v = eye(64)[:,i] + (-1)**x * eye(64)[:,i^3]
                rho += v*v.T
    rho = rho/rho.trace()
    assert rho == rho.T and rho.trace() == 1 and rho*rho*rho.rank() == rho
    ranks = {}
    for u in range(64):
        sites = [i for i in range(6) if u & (1 << i)]
        index = [sum(((v >> p)&1) << j for j,p in enumerate(sites)) for v in range(64)]
        red = zeros(2**len(sites))
        for (i,j),c in rho.todok().items():
            if ((i^j) & ~u) == 0:
                red[index[i],index[j]] += c
        rank = red.rank()
        assert red.trace() == 1 and rank*red*red == red
        ranks[u] = rank
    return ranks


def run(n,with_B):
    N = 2*n+2
    allq = (1 << N)-1
    A = (1 << n)-1
    B = A << n
    R,T = 1 << (2*n), 2 << (2*n)
    blocks = (A|R,A|T,B) if with_B else (A|R,A|T)
    supports = pauli_supports(n,with_B)
    mat = matrix_ranks(with_B) if n==2 else {}
    ranks = {}
    for u in range(allq+1):
        rank = (1 << u.bit_count()) // sum((s & ~u)==0 for s in supports)
        k = sum((block & ~u)==0 for block in blocks)
        assert rank == 1 << (u.bit_count()-k)
        if u.bit_count() < n:
            assert rank == 1 << u.bit_count()
        if n==2:
            assert rank == mat[u]
        ranks[u] = rank
    counts, least_pairs, costs = [0,0], {}, {}
    for q in [1,2]:
        for entries in combinations(range(N),q):
            J = sum(1 << i for i in entries)
            rest = allq ^ J
            scores = {}
            # Independent coverage rule for feasibility based on target unions.
            covers = set()
            for pick in combinations(blocks,q):
                u = 0
                for mask in pick:
                    u |= mask
                covers.add(u & rest)
            for s in subsets(rest):
                counts[q-1] += 1
                u = s|J
                score = min(F(1),F(1 << s.bit_count(),ranks[u]))
                assert (score==1) == any(c & ~s == 0 for c in covers)
                scores[s] = score
                for t in (F(0),F(1,2),F(1)):
                    # Flat nonzero eigenvalues, then uniform noise on all entries.
                    r,d,l = ranks[u],1 << u.bit_count(),1 << s.bit_count()
                    got = min(l,r)*(t/r+(1-t)/d)+max(0,l-r)*(1-t)/d
                    assert got == (1-t)/2**q + t*score
            good = [s for s in scores if scores[s]==1]
            core = rest
            for s in good:
                core &= s
            if q==1:
                if J in (R,T):
                    assert scores[A]==1 and scores[B]==(1 if with_B else F(1,2))
                    assert core==(0 if with_B else A)
                continue
            costs[J] = min(s.bit_count() for s in good)
            if core in good:
                least_pairs[J] = core
            if with_B:
                assert core==(A & rest)
                # By monotonicity the strongest rival avoiding i may use all other sites.
                omitted = {1 << i:scores[rest ^ (1 << i)] for i in range(N) if rest & (1 << i)}
                margins = {s:f-max(v for i,v in omitted.items() if i & s)
                           for s,f in scores.items() if s}
                gap = max(margins.values())
                assert gap == (F(1,2) if J==R|T else 0)
                if J==R|T:
                    assert [s for s in margins if margins[s]==gap]==[A]
                    assert scores[B]==F(1,2) and scores[0]==F(1,4)
                    assert all((s & A)==A for s in good)
                if n==2 and J==A:
                    assert scores[R|T]==1 and core not in good
    assert counts==[N*2**(N-1),comb(N,2)*2**(N-2)]
    assert len(least_pairs)==(1 if with_B else comb(N,2))
    assert least_pairs[R|T]==A
    best = min(costs.values())
    winners = [j for j in costs if costs[j]==best]
    assert best==n and len(winners)==comb(n+2,2)
    assert all(j & B == 0 for j in winners)
    print('n',n,'B parity',with_B,'single cases',counts[0],'pair cases',counts[1],
          'pairs',len(costs),'least-source pairs',len(least_pairs),'size ties',len(winners))
    return sum(counts)


total = 0
for n in (2,4):
    total += run(n,True)
    assert run(n,False) > 0
print("PASS.",total,"original assignments and",total,"controls. Exact matrices for n=2.")
print("Three noise weights. Pair margin 1/2 at RT and 0 elsewhere before noise.")
print("No physical history inferred.")
