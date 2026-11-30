"""Replay stock v16.43 writes and test common presentations of two singleton states."""
from collections import Counter
from functools import lru_cache
from itertools import combinations, permutations, product
from pathlib import Path
import hashlib
import json
import sys

HERE = Path(__file__).resolve().parent
STOCK = HERE.parents[2] / "demos" / "v16.43-star-fiber-classification"
sys.path.insert(0, str(STOCK))
from producer import normalize


@lru_cache(None)
def hitting_rank(rows, k):
    return min(mask.bit_count() for mask in range(1, 1 << k)
               if all(row & mask for row in rows))


@lru_cache(maxsize=25000)
def run(ordered_rows, k, q):
    """Score actual primitive frames and the stock protective branch in encoded coordinates."""
    m = len(ordered_rows)
    initial = [1 + sum(1 << (i + 1) for i, r in enumerate(ordered_rows) if r & (1 << j))
               for j in range(k)]
    marks = []
    spare = []
    def observe(frame, event, arg):
        if frame.f_code is normalize.__code__ and event == "line":
            if frame.f_lineno == 25:
                marks.append(len(frame.f_locals["path"]) - 1)
            elif frame.f_lineno == 30:
                spare.append(frame.f_locals["i"])
        return observe
    sys.settrace(observe)
    try:
        path = normalize(initial, m, k, q)
    finally:
        sys.settrace(None)
    mark, = marks
    def to_rows(state):
        return tuple(sum(1 << j for j, col in enumerate(state) if col & (1 << (i + 1)))
                     for i in range(m))
    frames = [to_rows(state) for state in path]
    assert frames[0] == ordered_rows
    assert all(hitting_rank(tuple(sorted(rs)), k) == q for rs in frames)
    changes = [0] * m
    for index, (before, after) in enumerate(zip(frames, frames[1:])):
        assert sum((a ^ b).bit_count() for a,b in zip(before, after)) == 1
        if index >= mark:
            site, = (i for i,(a,b) in enumerate(zip(before,after)) if a != b)
            changes[site] += 1
    # Each stock recoloring actually performed adds the new color and removes the old one.
    assert all(n % 2 == 0 for n in changes)
    return frames[mark], frames[-1], tuple(n // 2 for n in changes), tuple(spare)


def paired_order(a, b, q):
    """Return one common leaf order and goal-color order; a,b are singleton color names."""
    left, right = list(a), list(b)
    sites = []
    goals = []
    for _ in range(q):
        site = next(i for i,v in enumerate(left) if i not in sites
                    and (v in goals or left.count(v) >= 2))
        current = right[site]
        goal = current if current not in goals else next(v for v in range(q) if v not in goals)
        assert right[site] == goal or right.count(right[site]) >= 2
        sites.append(site)
        goals.append(goal)
        left[site] = right[site] = goal
    return tuple(sites + [i for i in range(len(a)) if i not in sites]), tuple(goals)


def singleton_run(state, order, goals):
    return run(tuple(1 << goals.index(state[i]) for i in order), len(goals), len(goals))


def general_test():
    output = []
    for m,q in ((3,2),(4,2),(5,2),(6,2),(4,3),(5,3),(5,4)):
        states = [s for s in product(range(q), repeat=m) if len(set(s)) == q]
        fixed_checks = 0
        # Verify the exact fixed-palette predicate for every ordered two-color state.
        if q == 2:
            for s in states:
                spares = singleton_run(s, tuple(range(m)), (0,1))[3]
                assert spares == ((0,) if s[0] == 1 and s.count(1) == 1 else ())
        for a,b in product(states, repeat=2):
            order, goals = paired_order(a,b,q)
            assert not singleton_run(a,order,goals)[3] and not singleton_run(b,order,goals)[3]
            if q == 2:
                first = next(i for i in range(m) if all(s[i] != 1 or s.count(1) > 1 for s in (a,b)))
                sites = (first, *(i for i in range(m) if i != first))
                assert not singleton_run(a,sites,(0,1))[3] and not singleton_run(b,sites,(0,1))[3]
                fixed_checks += 1
        output.append({"leaves":m, "colors":q, "ordered_state_pairs":len(states)**2,
                       "fixed_palette_two_color_checks":fixed_checks})
    fixed = Counter()
    a,b = (1,2,0,0), (0,0,1,2)
    for order in permutations(range(4)):
        pair = tuple(bool(singleton_run(s,order,(0,1,2))[3]) for s in (a,b))
        fixed[str(pair)] += 1
        assert any(pair)
    return output, dict(fixed)


def encode(rows, sites, labels):
    return tuple(sum(1 << j for j,v in enumerate(labels) if rows[i] & (1 << v)) for i in sites)


def physical_order(values, sites):
    return tuple(values[sites.index(i)] for i in range(len(sites)))


def focal():
    starts = ((2,5,5,9,10,9),(4,5,5,9,10,9))
    names = ("S","AC1","AC2","AD1","BD","AD2")
    watched = list(combinations(range(1,6),2))
    parity = Counter()
    per_site = Counter()
    footprints = Counter()
    total = 0
    same_entry_sites = 0
    one_arm_only = 0
    all_parity = 0
    for sites,labels in product(permutations(range(6)),permutations(range(4))):
        trials = [run(encode(s,sites,labels),4,2) for s in starts]
        assert trials[0][1] == trials[1][1]
        assert all(not spares for entry,terminal,writes,spares in trials)
        entries = [physical_order(t[0],sites) for t in trials]
        hits = [physical_order(t[2],sites) for t in trials]
        assert all(Counter(entry).most_common()[0][1] == n for entry,n in zip(entries,(4,3)))
        for j,(entry,terminal,writes,spares) in enumerate(trials):
            assert tuple(int(old != new) for old,new in zip(entry,terminal)) == writes
        changed = tuple(i for i in range(6) if hits[0][i] != hits[1][i])
        assert set(changed) in ({0,3,5},{1,2,4})
        footprints[",".join(names[i] for i in changed)] += 1
        for i in changed:
            per_site[names[i]] += 1
        for i in range(6):
            if entries[0][i] == entries[1][i]:
                same_entry_sites += 1
                assert hits[0][i] == hits[1][i]
        for i,j in watched:
            flip = ((entries[0][i] == entries[0][j]) != (entries[1][i] == entries[1][j]))
            opposite = (hits[0][i]+hits[0][j]-hits[1][i]-hits[1][j]) % 2
            assert opposite == flip
            parity[names[i]+"/"+names[j]] += opposite
        total += 1
        one_arm_only += any(i != 0 for i in changed)
        all_parity += (sum(hits[0])-sum(hits[1])) % 2
    assert total == one_arm_only == all_parity == 17280
    # Choose bijection a<->c, b<->d between the two unique covers.
    left = (1,0,0,0,1,0)
    right = (0,0,0,1,1,1)
    order, goals = paired_order(left,right,2)
    labels = (*goals,*(2+g for g in goals))
    for s, predicted in zip(starts,(left,right)):
        entry,term,writes,spares = run(encode(s,order,labels),4,2)
        assert entry == tuple(1 << goals.index(predicted[i]) for i in order)
        assert not spares
    return {"presentations":total,"distinct_exterior_rewrite_in_some_arm":one_arm_only,
            "opposite_total_parity":all_parity,"site_rewrite_difference_counts":dict(per_site),
            "physical_sets_with_different_activity":dict(footprints),
            "compared_equal_entry_site_instances":same_entry_sites,"differential_writes_at_equal_entry":0,
            "spare_writes":0,"opposite_parity_by_exterior_pair":dict(parity),
            "lift_example":{"sites":[names[i] for i in order],"palette":["abcd"[i] for i in labels]}}


if __name__ == "__main__":
    domain, fixed = general_test()
    print(json.dumps({"normalizer_sha256":hashlib.sha256((STOCK / "producer.py").read_bytes()).hexdigest(),
                      "focal":focal(),"paired_order_census":domain,"rank_three_fixed_order":fixed},
                     indent=2, sort_keys=True))
