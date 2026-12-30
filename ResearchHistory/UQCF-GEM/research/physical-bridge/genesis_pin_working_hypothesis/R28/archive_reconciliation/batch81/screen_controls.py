"""Recheck selected finite controls from the archived C3 texts. Run with Python 3.10+."""
from itertools import combinations, product


def powerset(items, limit=None):
    items = tuple(items)
    for size in range((len(items) if limit is None else limit) + 1):
        for group in combinations(items, size):
            yield frozenset(group)


def tau(roots):
    """Minimum number of labels meeting every root in this family."""
    labels = set().union(*roots)
    return next(len(q) for q in powerset(sorted(labels)) if all(q & s for s in roots))


def miss(roots, query):
    return sum(not (s & query) for s in roots)


triangle = [set("ab"), set("bc"), set("ac")]
spectators = set("uvwxy")
for z in powerset(spectators):
    start = triangle + [set("de") | z]
    hypothetical = triangle + [set("e") | z]
    assert tau(start) == tau(hypothetical) == 3
    assert (len(hypothetical[3]) >= 2) == bool(z)
    assert all(r & set("abcde") == s for r, s in zip(start, triangle + [set("de")]))
    assert any(miss(start[3:], {x}) == 0 for x in spectators) == bool(z)
print("1089, 1251 | 32 spectator sets | legality = nonempty | hitting number always 3")

# The author recorded a correction to the first two favorable reviews.
src = [set(s) for s in ("a", "a", "b", "c")]
dst = [set(s) for s in ("a", "w", "b", "c")]
assert (tau(src), tau(dst)) == (3, 4)
print("1187 | source 3 | candidate 4")

# The family with safe local motion is the nonempty part of a three-cube at U.
states = set(powerset("fgh")) - {frozenset()}
edges = {(x, y) for x, y in product(states, repeat=2) if len(x ^ y) == 1}
seen = {frozenset("f")}
while True:
    new = {y for x, y in edges if x in seen} - seen
    if not new:
        break
    seen.update(new)
assert seen == states and len(states) == 7 and len(edges) == 18
print("1226 | 7 nonempty subsets | 18 directed toggles within U")

# Parity fixture. The miss field concerns the residual roots only.
residues = [[set("de") | z for z in powerset(spectators) if len(z) % 2 == p]
            for p in [0, 1]]
for side in residues:
    assert len(side) == 16 and min(map(len, side)) == 2 + (side is residues[1])
    assert tau(triangle + side) == 3
queries = [q for q in powerset("abcdeuvwxy", 4) if q]
assert len(queries) == 385
assert all(miss(residues[0], q) == miss(residues[1], q) for q in queries)
assert [miss(side, spectators) for side in residues] == [1, 0]
print("1237 | 385 nonempty queries agree | all five spectators give 1 versus 0")

# Check the four-root switching paths. Six endpoint toggles are compulsory.
source = ["ab", "bc", "ac", "de"]
target = ["bd", "bc", "cd", "ae"]
middle = [(3, "-d"), (0, "+d"), (0, "-a"), (2, "+d"), (2, "-a"), (3, "+a")]


def toggle(roots, i, edit):
    out = [s.copy() for s in roots]
    sign, x = edit
    assert (x in out[i]) == (sign == "-")
    out[i] ^= {x}
    return out


def admissible(roots):
    return min(map(len, roots)) >= 2 and 3 <= tau(roots) <= 4


assert all(not admissible(toggle(list(map(set, source)), i, e)) for i, e in middle)
for z in (set(), {"z"}):
    start, goal = list(map(set, source)), list(map(set, target))
    start[3].update(z)
    goal[3].update(z)
    path = middle if z else [(3, "+w")] + middle + [(3, "-w")]
    assert sum(len(x ^ y) for x, y in zip(start, goal)) == 6
    assert admissible(start)
    for i, event in path:
        start = toggle(start, i, event)
        assert admissible(start) and tau(start) == 3
    assert start == goal
print("1136, 1089 | 6 endpoint first moves fail at empty Z | 8 and 6 edits checked")
