"""Second implementation. No imports from the tile code or the archive."""
from collections import Counter, defaultdict
from fractions import Fraction
from itertools import combinations, permutations

if not __debug__:
    raise RuntimeError("Run without -O")
N = range(3)
L = frozenset("abcde")

def orbit_key(r):
    # Multiset of neighborhoods of leaves, minimizing over row names.
    # This is the auditor's grouping, never read by the interaction.
    return min(tuple(sorted(sum(2**i for i in N if x in t[i]) for x in L))
               for t in permutations(r))

def kernel(r):
    # Enumerate induced paths j--x--i--y using only present edges.
    out = Counter()
    for i, j in permutations(N, 2):
        for x in r[i] & r[j]:
            for y in r[i] - r[j]:
                for k, drop in enumerate([y, x]):
                    z = list(r)
                    z[i] = r[i] - {drop}
                    z[j] = r[j] | {y}
                    out[tuple(z), k] += 1
    return out

def sector():
    coordinates = [(i, x) for i in N for x in sorted(L)]
    for ones in combinations(coordinates, 9):
        r = tuple(frozenset(x for j, x in ones if i == j) for i in N)
        if r[0] | r[1] | r[2] == L:
            yield r

def main():
    K = {}
    keys = {}
    sizes = Counter()
    totals = Counter()
    for r in sector():
        K[r] = kernel(r)
        keys[r] = orbit_key(r)
        sizes[keys[r]] += 1
    assert sum(sizes.values()) == 5005 - 5*220 + 10
    grouped = {}
    for r, terms in K.items():
        column = Counter()
        for (z, k), weight in terms.items():
            assert z in K and r != z
            assert K[z][r, k] == weight
            assert sum(a != b for a, b in zip(r, z)) == 2
            diffs = sorted(sum(int(x in b)-int(x in a) for a,b in zip(r,z)) for x in L)
            assert diffs == ([-1,0,0,0,1] if k else [0]*5)
            totals[k] += weight
            column[keys[z], k] += weight
        assert grouped.setdefault(keys[r], column) == column
    print("full-support nine-incidence sector", len(K), "orbits", len(grouped))
    print("directed local terms u", totals[0], "v", totals[1], "reverse mismatches 0")
    S = orbit_key(list(map(frozenset, ["a", "abcd", "bcde"])))
    T = orbit_key(list(map(frozenset, ["abe", "bcd", "cde"])))
    assert not (grouped[S][T,0] or grouped[S][T,1])
    forward, reverse = Counter(), Counter()
    for a,b,c in [(S,T,forward),(T,S,reverse)]:
        for (m,k), w in grouped[a].items():
            for j in (0,1):
                c[k+j] += w * grouped[m][b,j]
    assert forward == {0:9, 1:3, 2:3}
    assert reverse == {0:6, 1:2, 2:2}
    for j in range(3):
        assert forward[j]*sizes[S] == reverse[j]*sizes[T]
    print("second power forward and reverse sums", list(map(forward.get, range(3))),
          list(map(reverse.get, range(3))))
    # Independent exact check of signed interference for each pair of couplings.
    # The diagonal term is deliberately nonconstant across the anonymous states.
    def act(vec, u, v):
        w = Counter()
        for a, val in vec.items():
            w[a] += val * sum(h.bit_count()**2 for h in a)
            for (b,k), multiplicity in grouped[a].items():
                w[b] += val * multiplicity * (v if k else u)
        return w
    for u in range(-6, 7):
        for v in range(-6, 7):
            first = act({S:1}, u, v)
            second = act(first, u, v)
            assert first[T] == 0
            assert second[T] == 3*(3*u*u+u*v+v*v)
            assert (second[T] == 0) == (u == v == 0)
            square = Fraction(sizes[S], sizes[T]) * second[T]**2
            assert square == 6*(3*u*u+u*v+v*v)**2
    print("169 signed weight pairs with nonconstant diagonal, sole zero (0,0)")
    # Distinguish 'any fixed lawful coupling' from the assumed support rule.
    # Alternative rule reacts only to pairs sharing exactly two leaves.
    def alt(r):
        return any(len(r[i] & r[j]) == 2 and r[i] - r[j]
                   for i,j in permutations(N, 2))
    s = tuple(map(frozenset, ["a", "abcd", "bcde"]))
    assert not alt(s)
    print("spectator-dependent u-only control frozen at S, active elsewhere on",
          sum(alt(r) for r in K), "states")

if __name__ == "__main__":
    main()
