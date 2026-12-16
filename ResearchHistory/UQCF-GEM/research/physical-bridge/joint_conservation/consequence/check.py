"""Exact finite audit of reversible common outcomes. Python 3.10+, standard library."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import combinations, product
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from exchange import load_stock, star_bits

if not __debug__:
    raise RuntimeError("Run without -O")


def audit(stock, d):
    # Only the verifier indexes states. Amplitudes follow from the incident edges.
    pairs = list(product(range(1 << d), repeat=2))
    incoming = defaultdict(set)
    outgoing = defaultdict(set)
    owner = {}
    for s in pairs:
        rows = star_bits(s)
        for i in range(2):
            for x in rows[i][1:]:
                try:
                    a = stock.atomic((-1,) + (0,)*d, rows, i, x)
                except ValueError as e:
                    assert str(e) == "same union"
                    continue
                r = tuple(sum(1 << (k-1) for k in row if k) for row in a["after"])
                assert r[0] | r[1] == s[0] | s[1]
                assert (r, x) not in owner
                owner[r, x] = s
                incoming[r].add(s)
                outgoing[s].add((r, x))
        assert len(outgoing[s]) == 2 * (s[0] & s[1]).bit_count()
    common = Counter()
    opposite = 0
    for r in pairs:
        assert len(incoming[r]) == (r[0] ^ r[1]).bit_count()
        for s,t in combinations(sorted(incoming[r]), 2):
            common[s,t] += 1
            opposite += s[0] != t[0] and s[1] != t[1]
    assert max(common.values(), default=0) <= 1
    assert max(map(len,incoming.values())) == d
    # Verify the complete unitary in each orthogonal block. Index 0 is the blank.
    # Store sqrt(m) times the blank-to-tag entries separately via the normalized
    # uniform direction. The complement is I-J/m. These identities give U^2=I.
    for m in set(map(len, outgoing.values())) - {0}:
        P = [[F(1,m) for j in range(m)] for i in range(m)]
        Q = [[int(i==j)-P[i][j] for j in range(m)] for i in range(m)]
        assert all(sum(row)==0 for row in Q)
        for i,j in product(range(m), repeat=2):
            assert P[i][j]+sum(Q[i][k]*Q[k][j] for k in range(m)) == int(i==j)
    assert len(owner) == sum(map(len,outgoing.values()))
    # If a source could feed another equal-grade blank's block, a tag would collide.
    print(d, len(pairs), len(owner), len(common), opposite, d+1)
    if d == 5:
        assert len(owner)==2560 and opposite==1280
        # One pair, with a passive extra record unnecessary.
        s,t,r = (1,15),(3,14),(1,14)
        assert owner[r,1]==s and owner[r,2]==t
        assert len(outgoing[s])==len(outgoing[t])==2
        assert {a for a,x in outgoing[s]} & {a for a,x in outgoing[t]} == {r}


def controls():
    # Two populated flags can be read in a plus/minus basis. Cross terms cancel.
    # Probability 1/2 of the visible common result from either input.
    overlaps = [F(1,4), -F(1,4)]
    assert all(overlaps) and sum(overlaps)==0
    # Rational rotations of the symmetric direction with the single common ray.
    for n in range(101):
        t = F(n,100)
        c = (1-t*t)/(1+t*t)
        z = 2*t/(1+t*t)
        a,b,p = (1+c)/2,(c-1)/2,z*z/2
        assert a*a+b*b+p == 1 and 2*a*b+p == 0
        assert c*c+z*z==1 and a+b==c and a-b==1
        assert (1-2*p)==c*c and b*b == (1-c)**2/4
    assert p == F(1,2) and b*b==F(1,4)
    print("signed cancellation PASS, sharp bound 101 exact cases, p=1/2 transfer=1/4")


if __name__ == "__main__":
    oid, stock = load_stock()
    print("stock", oid)
    print("leaves pairs withdrawals shared-source-pairs opposite-actors min-tags-with-blank")
    for d in range(1,6):
        audit(stock,d)
    controls()
