"""Exact tests of the inherited state. Run python3 -B verify.py."""
from fractions import Fraction as F
from itertools import combinations
from math import comb
from sympy import Matrix, diag, eye, kronecker_product as tensor, zeros, Rational

if not __debug__:
    raise RuntimeError("assertions required")


def subs(m):
    s = m
    while True:
        yield s
        if not s:
            return
        s = (s-1) & m


def bits(m):
    return [1 << i for i in range(m.bit_length()) if m & (1 << i)]


def sparse_state(n,linked):
    # A,B,R,T in increasing order, little endian. Integers scaled by 2^(2n).
    a = (1 << n)-1
    b = a << n
    r,t = 1 << (2*n), 1 << (2*n+1)
    out = {}
    for j in range(2*t):
        if (j & b).bit_count()%2 or (j & a).bit_count()%2 != int(linked and bool(j&t)):
            continue
        out[j,j] = 1
        out[j,j^a] = -1 if linked and j&r else 1
    assert sum(v for (i,j),v in out.items() if i==j)==2**(2*n)
    assert all(out[j,i]==v for (i,j),v in out.items())
    return out


def conjugate(state, perm):
    # A signed permutation is unitary. Check the given map on all basis states.
    assert sorted(x for x,w in perm)==list(range(len(perm)))
    assert all(w in (1,-1) for x,w in perm)
    return {(perm[i][0],perm[j][0]):v*perm[i][1]*perm[j][1]
            for (i,j),v in state.items()}


def fair_factor(state,q):
    # Whole matrix equals I_q/d times the complementary state.
    return all(not ((i^j)&q) and all(state.get((i^x,j^x))==v for x in bits(q))
               for (i,j),v in state.items())


def reduce_to(state,keep):
    result = {}
    for (i,j),v in state.items():
        if (i^j)&~keep:
            continue
        ij = (i&keep,j&keep)
        result[ij] = result.get(ij,0)+v
    return {ij:v for ij,v in result.items() if v}


def matrix_check(state,ranks):
    X = Matrix([[0,1],[1,0]])
    Z = diag(1,-1)
    I = eye(2)
    # Reverse tensor order T,R,B2,B1,A2,A1.
    g = [tensor(I,Z,I,I,X,X),tensor(Z,I,I,I,Z,Z),tensor(I,I,Z,Z,I,I)]
    rho = eye(64)
    for m in g:
        rho = rho*(eye(64)+m)
    rho = rho/64
    assert rho.trace()==1 and rho.rank()==8 and rho*rho*8==rho
    assert rho.todok()=={ij:Rational(v,16) for ij,v in state.items()}
    for u in range(64):
        indices = sorted(subs(u))
        ix = {v:j for j,v in enumerate(indices)}
        red = zeros(len(ix))
        for (i,j),z in rho.todok().items():
            if not ((i^j)&~u):
                red[ix[i&u],ix[j&u]] += z
        assert red.rank()==2**ranks[u] and red*red*red.rank()==red


def run(n):
    N = 2*n+2
    full = (1 << N)-1
    A = (1 << n)-1
    B = A << n
    R,T = 1 << (2*n), 1 << (2*n+1)
    D = A|R|T
    sites = bits(full)
    pairs = [i|j for i,j in combinations(sites,2)]
    blocks = {A|R,A|T,B}
    # Support via the X and Z labels of all generator products.
    group = [(0,0)]
    for x,z in [(A,R),(0,A|T),(0,B)]:
        group += [(x^u,z^v) for u,v in group]
    H = {}
    for u in subs(full):
        order = sum(((x|z)&~u)==0 for x,z in group)
        assert order==1 << sum((v&~u)==0 for v in blocks)
        H[u] = u.bit_count()-(order.bit_length()-1)
    state = sparse_state(n,True)
    base = sparse_state(n,False)
    assert state!=base and fair_factor(base,R|T) and not fair_factor(state,R|T)
    if n==2:
        matrix_check(state,H)
    # Detect minimal departures from the maximally mixed state without naming targets.
    for t in [F(0),F(1,2),F(1)]:
        beta = {u:t*(1-F(2**h,2**u.bit_count())) for u,h in H.items()}
        gain = {u:beta[u]-max(beta[u^i] for i in bits(u)) for u in H if u}
        if not t:
            assert set(gain.values())=={0}
            continue
        vals = sorted(gain.values())
        gaps = sorted((y-x,x) for x,y in zip(vals,vals[1:]))
        assert gaps[-1][0]==t/4 and gaps[-2][0]==t/8
        chosen = {u for u,z in gain.items() if z>gaps[-1][1]}
        assert chosen==blocks
        assert {u for u in gain if beta[u]>0 and all(beta[u^i]==0 for i in bits(u))}==blocks
    def mutual(j,s):
        return H[j]+H[s]-H[j|s]
    screens = {}
    counts = [0,0]
    least = [[],[],[]]
    for j in sites+pairs:
        rest = full^j
        q = j.bit_count()
        whole = mutual(j,rest)
        suff = []
        families = [[],[],[]]
        for s in subs(rest):
            counts[q-1] += 1
            lost = whole-mutual(j,s)
            assert lost==sum(bool(g&j) and bool(g&(rest^s)) for g in blocks)
            if not lost:
                suff.append(s)
            h = max(0,H[s|j]-s.bit_count())
            assert h==max(0,q-sum((g&~(s|j))==0 for g in blocks))
            if j==R|T:
                assert mutual(j,s)==(2 if s&A==A else 0)
                if s&A!=A:
                    assert h==(1 if s&B==B else 2)
            if q==2:
                for budget in range(3):
                    if h<=budget:
                        families[budget].append(s)
        screen = rest
        for s in suff:
            screen &= s
        assert screen in suff
        screens[j] = screen
        if q==2:
            for budget,fam in enumerate(families):
                core = rest
                for s in fam:
                    core &= s
                assert core==(A&rest if budget==0 else 0)
                if core in fam:
                    least[budget].append((j,core))
    assert [(i,j) for i,j in combinations(sites,2) if screens[i]==screens[j]]==[(R,T)]
    assert screens[R]==screens[T]==screens[R|T]==A
    assert least[0]==[(R|T,A)] and least[1]==([(B,0)] if n==2 else [])
    assert len(least[2])==len(pairs)
    assert counts==[N*2**(N-1),comb(N,2)*2**(N-2)]
    # Exact matched full input, controlled X then Z at every possible A site.
    def ctrl(i,rx,tx):
        data = []
        for j in range(full+1):
            val = j^i if j&tx else j
            data.append((val,-1 if val&i and j&rx else 1))
        return data
    for i in bits(A):
        forward = ctrl(i,R,T)
        assert conjugate(base,forward)==state
        assert reduce_to(state,i|R|T)==reduce_to(base,i|R|T)
        assert reduce_to(state,full^(i|R|T))==reduce_to(base,full^(i|R|T))
    # Compress B's parity into its last wire. Its first n-1 wires are fair.
    b = bits(B)
    def decode(x):
        return (x&~b[-1]) | (b[-1] if (x&B).bit_count()%2 else 0)
    def swap(x,i,j):
        return x^(i|j) if bool(x&i)!=bool(x&j) else x
    for q in ([1,2] if n>=4 else [1]):
        second = b[-1] if q==1 else b[1]
        perm = [(swap(swap(decode(x),R,b[0]),T,second),1) for x in range(full+1)]
        earlier = conjugate(state,perm)
        assert fair_factor(earlier,R if q==1 else R|T)
        if q==1:
            assert all(not (i&T or j&T) for i,j in earlier)
        assert all(bool(i&second)==bool((i&A).bit_count()%2)
                   and earlier.get((i,j^A))==v*(-1 if j&b[0] else 1)
                   for (i,j),v in earlier.items())
    # Omit any outsider. Two free wires can be routed to any other two positions.
    tested = 0
    for omit in sites:
        k = bits(A&~omit)[0]
        if omit in (R,T):
            perm = ctrl(k,R&~omit,T&~omit)
            perm = [(decode(x),z) for x,z in perm]
            free = b[0] | ((R|T)^omit)
        else:
            forward = ctrl(k,R,T)
            perm = [None]*(full+1)
            for x,(y,z) in enumerate(forward):
                perm[y] = (x,z)
            free = R|T
        assert all((x&omit)==(y&omit) for x,(y,z) in enumerate(perm))
        assert all(perm[x^omit]==(y^omit,z) for x,(y,z) in enumerate(perm))
        pre = conjugate(state,perm)
        assert fair_factor(pre,free)
        for j in pairs:
            if j&omit:
                continue
            swaps = list(zip(bits(free&~j),bits(j&~free)))
            def route(x):
                for u,v in swaps:
                    x = swap(x,u,v)
                return x
            assert route(free)==j and route(omit)==omit
            assert fair_factor({(route(x),route(y)):z for (x,y),z in pre.items()},j)
            tested += 1
    assert tested==len(pairs)*(N-2)
    print('n',n,'nonempty subsets',full,'single/pair assignments',*counts)
    print('equal singleton screens RT only. Least nonempty pair sources by entropy budget',
          [sum(bool(g) for j,g in l) for l in least])
    print('matched input alternatives',n,'B-only entropy cases',([1,2] if n>=4 else [1]),
          'fair independent pair/outsider bypasses',tested)
    return sum(counts),tested


checks = [run(n) for n in (2,4)]
print('PASS. Assignments and independent pair/outsider bypasses',tuple(map(sum,zip(*checks))))
print('Exact matrices for n=2. Static gains at signal 0, 1/2, 1. No realized event inferred.')
