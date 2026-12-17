"""Run with python3 -B check.py. No packages required."""
from itertools import combinations
from pathlib import Path
import subprocess, sys

if not __debug__:
    raise RuntimeError("Assertions required")
prior = Path(__file__).resolve().parents[1] / "combination"
assert subprocess.check_output([sys.executable, "-B", str(prior/"check.py")]) == (prior/"results.txt").read_bytes()
print("Previous combination replay matched")

def audit(n):
    vertices = range(n)
    pairs = list(combinations(vertices,2))
    full = (1 << len(pairs))-1
    def rows(mask):
        r = [0]*n
        for k,(a,b) in enumerate(pairs):
            if mask >> k & 1:
                r[a] |= 1 << b
                r[b] |= 1 << a
        return r
    def lift(r):
        return sum(1 << k for k,(i,j) in enumerate(pairs) if r[i] != r[j])
    def apart(r):
        return all((r[a] | r[b]) == full_vertices
                   for a,b in pairs if r[a] >> b & 1)
    full_vertices = (1 << n)-1
    valid = [m for m in range(full+1) if apart(rows(m))]
    # Intersection of all valid supersets via a Boolean lattice transform.
    intersection = [full]*(full+1)
    for m in valid:
        intersection[m] = m
    for k in range(len(pairs)):
        for m in range(full+1):
            if not (m >> k & 1):
                intersection[m] &= intersection[m | (1 << k)]
    unchanged = partial = discrete = 0
    for m in range(full+1):
        r = rows(m)
        p = lift(r)
        assert p & m == m and lift(rows(p)) == p and apart(rows(p))
        assert (p == m) == apart(r)
        assert intersection[m] == m
        if p == m:
            unchanged += 1
        elif p == full:
            discrete += 1
        else:
            partial += 1
    assert unchanged == len(valid)
    print(n, full+1, unchanged, partial, discrete)
print("items graphs exact changed_with_ties changed_all_distinct")
for n in range(3,7):
    audit(n)
# A single edge between 0 and 2 admits two incomparable minimal repairs.
# Scores from unnormalized quantum vectors. Zero inner product is exact.
states = [(1,0),(1,1),(0,1)]
assert [sum(a*b for a,b in zip(x,y)) == 0 for x,y in combinations(states,2)] == [False, True, False]
print("PASS")
