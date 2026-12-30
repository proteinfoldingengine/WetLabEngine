"""Batch 43 retrospective controls. Run python3 records43.py > actual.json.

Use bit masks for sums of labelled final atoms. Enumerate each rooted laminar
hierarchy on 2 to 4 labels once, without ranking splits or ordering siblings.
For each tree take every ordered tuple of 1 to 4 record vertices with repeats.
A transition replaces one entry in a covering tuple by any strict descendant.
These finite checks assume a tree and a refinement. They simulate no acquisition.
"""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from functools import reduce
from operator import and_, or_
import json


def check(ok, message):
    if not ok:
        raise ValueError(message)


def subsets(items):
    for size in range(len(items) + 1):
        yield from combinations(items, size)


def trees(n):
    root = (1 << n) - 1
    leaves = {1 << i for i in range(n)}
    candidates = sorted(set(range(1, root)) - leaves)
    for extra in subsets(candidates):
        if all(a & b in (0, a, b) for a, b in combinations(extra, 2)):
            yield leaves, root, leaves.union(extra, {root})


def children(tree, root, leaves):
    edges = {x: set() for x in tree}
    for x in tree - {root}:
        supersets = {p for p in tree if p != x and p & x == x}
        parents = {p for p in supersets if all(p & y == p for y in supersets)}
        check(len(parents) == 1, "ambiguous parent")
        edges[parents.pop()].add(x)
    for p, kids in edges.items():
        check(bool(kids) == (p not in leaves), "wrong leaves")
        if kids:
            check(len(kids) >= 2 and sum(kids) == reduce(or_, kids) == p,
                  "children do not partition parent")
    return {x: c for x, c in edges.items() if c}


def view(tree, p):
    return frozenset(x for x in tree if x & p)


def minimum(kids, views):
    # Brute-force subsets of the labelled views, independent of the formula.
    return next(len(group) for group in subsets(views)
                if kids <= frozenset().union(*group))


def survey(n):
    counts = dict(trees=0, tuples=0, covers=0, common_covers=0,
                  strict_refinements_from_covers=0, preserving=0,
                  common_to_common_cover=0, changed_h_among_preserving=0)
    ambiguities = Counter()
    for leaves, root, tree in trees(n):
        counts["trees"] += 1
        kids = children(tree, root, leaves)
        V = {p: view(tree, p) for p in tree}
        H = {p: {x for x in tree if x & p == p} for p in tree}
        bits = {p: {x for x in kids if kids[x] <= V[p]} for p in tree}
        steps = {p: [q for q in tree if q != p and p & q == q] for p in tree}
        for p in tree:
            check(V[p] == set().union(*(H[x] for x in leaves if p & x)),
                  "view is not the ancestry of retained leaves")
            check(bits[p] == {x for x in kids if x & p == x}, "singleton formula")
            for q in steps[p]:
                check(H[p] < H[q] and V[p] > V[q], "refinement orientation")
                check(V[p] - V[q] == {x for x in tree if x & p and not x & q},
                      "lost membership")
                check(bits[p] > bits[q] and p in bits[p] - bits[q],
                      "strict refinement did not flip its old singleton bit")
        # Compute profiles for all covers before checking indexed transitions.
        profiles = {}
        common = set()
        for size in range(1, 5):
            for records in product(tree, repeat=size):
                counts["tuples"] += 1
                views = [V[p] for p in records]
                covered = frozenset().union(*views) == tree
                check(covered == (reduce(or_, records) == root), "join test")
                if not covered:
                    continue
                h = tuple(minimum(kids[x], views) for x in kids)
                expected = tuple(1 if any(x & p == x for p in records)
                                 else len(kids[x]) for x in kids)
                check(h == expected, "profile classification")
                profiles[records] = h
                if reduce(and_, records):
                    common.add(records)
                    check(root in records and all(k == 1 for k in h),
                          "common cover lacks universal view or has nonzero deficit")
        # Compute the entire labelled cover-query table from raw views.
        # Group by tuple length and answers, holding this tree fixed.
        groups = {}
        for records in common:
            inds = range(len(records))
            answers = []
            for group in subsets(inds):
                if not group:
                    continue
                union = frozenset().union(*(V[records[i]] for i in group))
                table = frozenset(x for x in kids if kids[x] <= union)
                check(table == set().union(*(bits[records[i]] for i in group)),
                      "joint answers not determined by singleton answers")
                answers.append(table)
            groups.setdefault((len(records), tuple(answers)), set()).add(records)
        for cls in groups.values():
            records = next(iter(cls))
            internal = [p for p in records if p not in leaves]
            if len(internal) == len(records):
                expected_class = {records}
            else:
                smallest = reduce(and_, internal)  # includes a universal record
                expected_class = {tuple(t if p in leaves else p for p in records)
                                  for t in leaves if t & smallest}
            check(cls == expected_class, "wrong indistinguishable leaf choices")
            ambiguities[len(cls)] += 1
        counts["covers"] += len(profiles)
        counts["common_covers"] += len(common)
        for records, h in profiles.items():
            for i, p in enumerate(records):
                others = reduce(or_, records[:i] + records[i+1:], 0)
                for q in steps[p]:
                    target = records[:i] + (q,) + records[i+1:]
                    counts["strict_refinements_from_covers"] += 1
                    safe = target in profiles
                    check(safe == ((p & ~q) & ~others == 0), "redundancy criterion")
                    if safe:
                        counts["preserving"] += 1
                        counts["changed_h_among_preserving"] += h != profiles[target]
                        if records in common and target in common:
                            counts["common_to_common_cover"] += 1
                            check(h == profiles[target] and p in bits[p] - bits[q],
                                  "expected fixed profile and changed singleton")
    counts["answer_classes_by_size"] = dict(sorted(ambiguities.items()))
    return counts


def controls():
    # The selected atoms can omit the added identity root.
    initial, final, root = {3, 4}, {1, 2, 4}, 7
    ancestry = {x for x in initial | final | {root} if x & 1}
    selected = {x for x in initial | final if x & 1}
    check(selected == {3, 1} and ancestry == selected | {root}, "root control")
    # Four coordinates. New central atom intersects both old blocks.
    a, b, q = 0b0011, 0b1100, 0b0101
    check(q & a and q & b and q & a != q and q & b != q, "crossing blocks")
    # Two leaves. Identical local edit, different redundancy.
    tree = {1, 2, 3}
    whole, left, right = (view(tree, p) for p in (3, 1, 2))
    check(whole | left == tree and left | left != tree, "two-view control")
    check(minimum({1, 2}, [whole, whole]) == minimum({1, 2}, [left, whole]) == 1
          and 2 in whole - left, "fixed h with lost membership")
    check(minimum({1, 2}, [left, right]) == 2 and not (1 & 2), "incompatible cover")
    # Three leaves. Overlapping sums are outside the sector-vertex model.
    kids = {1, 2, 4}
    tree = kids | {7}
    a, b = 3, 6
    views = [view(tree, a), view(tree, b)]
    check(a not in tree and b not in tree and a & b == 2 and a | b == 7
          and minimum(kids, views) == 2, "overlapping sums")
    fixed = [view(tree, i) for i in (1, 2, 4)]
    first = [view(tree, 7), view(tree, 5), view(tree, 1)]
    path = [minimum(kids, [v] + fixed) for v in first]
    check(path == [1, 2, 3] and first[1] not in [view(tree, p) for p in tree],
          "one record step can span two incidence deletions")
    return dict(cover_after_local_edit_with_other_I=True,
                cover_after_local_edit_with_other_p=False,
                crossing_atom_unique_parent=False, incompatible_pair_h=2,
                overlapping_sums_h=2, atomic_deletion_h=path)


def state_controls():
    # Same supplied selection p = diag(1,0) for every input, with r < 1.
    # For a 2x2 traceless Hermitian difference, squared trace distance is
    # minus the determinant. Coherence is measured before any pinching.
    cases = []
    for r in (F(0), F(1, 4), F(1, 2), F(3, 4)):
        weight = 1 - r
        after = (weight / weight, F(0))
        distance = sum(abs(a-b) for a, b in zip((weight, r), after)) / 2
        check(distance == r and after == (1, 0), "diagonal conditioning")
        # A pure input with those populations has |rho_01|^2 = r(1-r).
        diag_det = (weight - after[0]) * (r - after[1])
        pure_det = diag_det - r * weight
        check(-diag_det == distance**2 and -pure_det == r, "coherence control")
        cases.append(dict(removed=str(r), selected_probability=str(weight),
                          diagonal_distance=str(distance),
                          pure_distance_squared=str(-pure_det)))
    return cases


if __name__ == "__main__":
    print(json.dumps(dict(survey_by_leaf_count={n: survey(n) for n in (2, 3, 4)},
                          controls=controls(), qubit=state_controls()), indent=2))
