"""One missing incidence at the A11.X1 trap. Standard library, Python 3.10+."""
from collections import Counter, defaultdict
from itertools import combinations, product
import json

if not __debug__:
    raise RuntimeError("Keep assertions enabled")

I = range(15)
ALL = (1 << 15) - 1
W = (8, 4, 1, 2, 3, 5, 6, 7, 9, 10, 11, 12, 13, 14, 15)
classes = {(True, True): (1, 2, 3, 15), (True, False): (4, 5, 6, 7),
           (False, True): (8, 9, 10, 11), (False, False): (12, 13, 14)}
groups = defaultdict(list)
for code in combinations(I, 8):
    for copy in (0, 1):
        groups[0 in code, 1 in code].append((sum(1 << i for i in code), copy))
normal = {}
for category, labels in groups.items():
    assert len(labels) == len(classes[category]) * 858
    for j, x in enumerate(labels):
        normal[x] = classes[category][j // 858]
assert len(normal) == 12870
R = sum(1 << i for i in range(7, 15))
assert normal[R, 0] == normal[R, 1] == 14

def profile(r):
    """Delete x at completed r. Which destination additions reappear elsewhere?"""
    counts, near, certificates = Counter(), Counter(), 0
    for x, v in normal.items():
        S, _ = x
        if S & (1 << r):
            continue
        expanded = S | (1 << r)  # roots missing x after deletion
        support = [i for i in I if S & (1 << i)]
        assert len(support) == 8 and expanded.bit_count() == 9
        # After adding x at ANY one i in S, its 8 misses still intersect
        # every unchanged 8-code. Two together leave an exact complementary mate.
        for i in support:
            assert (expanded ^ (1 << i)).bit_count() == 8
        for i, j in combinations(support, 2):
            rest = expanded ^ (1 << i) ^ (1 << j)
            mate = ALL ^ rest
            assert (mate, 0) in normal and mate != S and not (mate & rest)
            certificates += 1
        # Restore at r instead? This is the original trap. For y != x and
        # i in code(y), at least one of its two private mates is unchanged.
        # Such y cannot be added. Check all mate pairs independently below.
        options = sum(i >= 2 and (v & W[i]).bit_count() % 2 for i in support)
        counts[options] += 1
        if x != (R, r):  # common singleton incidence cannot be omitted in a prefix
            near[options] += 1
    assert sum(counts.values()) == 6006 and sum(near.values()) == 6005
    return dict(native_exit_options=dict(counts), penultimate_prefix_options=dict(near),
                two_addition_obstructions=certificates)

private = 0
for (S, c), i in product(normal, I):
    if S & (1 << i):
        T = (ALL ^ S) | (1 << i)
        assert T & S == (1 << i) and T != S
        assert (T, 0) in normal and (T, 1) in normal
        private += 1
assert private == 102960
print(json.dumps(dict(private_pairs_of_mates=private, by_deleted_root=[profile(0), profile(1)]),
                 indent=2, sort_keys=True))
