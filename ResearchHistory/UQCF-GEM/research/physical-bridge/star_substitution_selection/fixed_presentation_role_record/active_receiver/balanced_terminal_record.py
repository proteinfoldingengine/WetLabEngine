"""Cross two equally numerous roles between branches, retaining a fixed reference."""
from collections import Counter
from itertools import permutations, product
import json

from descendant_delivery import EXACT, producer, verifier
from persistent_view import project


def fixture(k, outer, order_a, order_b, palette, swapped):
    names = []
    holdings = {}

    def add(name, roles):
        names.append(name)
        holdings[name] = roles

    def part(branch, indices):
        first, last = indices[0], indices[-1]
        if len(indices) == 1:
            # At k=1, index 1 is the extra plain leaf in each branch.
            tag = (int(branch == "B") + int(swapped)) % 2
            add(f"{branch}{first}", (2, tag) if first < k else (2,))
            return ()
        add(f"{branch}{first}-{last}", (0, 1, 2))
        m = len(indices) // 2
        return (part(branch, indices[:m]), part(branch, indices[m:]))

    add("R", (0, 1, 2, 3))
    root = []
    for branch in outer:
        if branch == "C":
            add("C", (3,))
            root.append(())
            continue
        add(branch, (0, 1, 2))
        children = []
        for pos in order_a if branch == "A" else order_b:
            if pos == 2:
                add("reference", (0, 2))
                children.append(())
            else:
                half = max(1, k // 2)
                children.append(part(branch, list(range(pos*half, (pos+1)*half))))
        root.append(tuple(children))
    start = [sum(1 << n for n, name in enumerate(names) if z in holdings[name]) for z in palette]
    return tuple(root), names, start


def execute(tree, names, start):
    ch, parents, _ = verifier.topology(tree)
    ancestry = tuple(parents.get(i, -1) for i in ch)
    q = verifier.profile_check(tree, 4, start)
    _, _, goal = verifier.model(tree, q, 4)
    trace = []
    path = producer.normalize(start, tree, 4, q, trace=trace)
    peaks = verifier.path_check(tree, 4, q, path, start, goal)
    owners = [[1 << i if z >> i & 1 else 0 for i in ch] for z in start]
    persistent = start.copy()
    profiles, surface, site_amounts = [], [], []
    surface_mask = 1 + sum(1 << names.index(n) for n in ("A", "B", "C"))
    for t, state in enumerate(path):
        profiles.append(verifier.profile_check(tree, 4, state))
        surface.append(tuple(row & surface_mask for row in state))
        site_amounts.append(tuple(sum(row >> i & 1 for row in state) for i in ch))
        if not t:
            continue
        before = path[t-1]
        z, = [j for j in range(4) if before[j] != state[j]]
        bit = before[z] ^ state[z]
        v = bit.bit_length()-1
        persistent[z] &= state[z]
        if state[z] & bit:
            assert owners[z][v] == 0
            continue
        fine = tuple(i for i in ch if before[z] >> i & 1)
        coarse = tuple(i for i in ch if state[z] >> i & 1)
        exact = EXACT.push_between(ancestry, fine, coarse, [owners[z][i] for i in fine])
        assert not owners[z][parents[v]] & owners[z][v]
        owners[z][parents[v]] |= owners[z][v]
        owners[z][v] = 0
        assert tuple(owners[z][i] for i in coarse) == tuple(exact)
    for z in range(4):
        assert project(start[z], persistent[z], ancestry) == owners[z]
        assert sum(x.bit_count() for x in owners[z]) == start[z].bit_count()
    return dict(trace=trace, steps_peaks=(len(path)-1, peaks), profiles=profiles, surface=surface,
                site_amounts=site_amounts, goal=goal, q=q, actual_path=path, persistent=persistent,
                root_total=sum(row[0].bit_count() for row in owners),
                initial_role_totals=[z.bit_count() for z in start])


def experiment(k, all_inner):
    counts = Counter()
    examples = {}
    cases = product(permutations("ABC"), permutations(range(2)) if all_inner else [(0,1)],
                    permutations(range(3)) if all_inner else [(0,1,2)], permutations(range(4)))
    for outer, a, b, roles in cases:
        runs = []
        for swapped in (False, True):
            tree, names, start = fixture(k, outer, a, b, roles, swapped)
            runs.append(execute(tree, names, start))
        left, right = runs
        for key in ("trace", "steps_peaks", "profiles", "surface", "site_amounts",
                    "q", "goal", "initial_role_totals"):
            assert left[key] == right[key], (key, k, outer, a, b, roles)
        assert left["actual_path"] != right["actual_path"]
        anchor = left["trace"][0]
        assert anchor["kind"] == "anchor" and {outer[i] for i in anchor["pair"]} == {"A","B"}
        h = roles[anchor["label"]]
        assert h == next(z for z in roles if z in (0,1,2))
        def stays(site, z):
            return (left["persistent"][roles.index(z)] >> names.index(site)) & 1
        predicted = k * (stays("B",0) - stays("A",0) + stays("A",1) - stays("B",1))
        gap = left["root_total"] - right["root_total"]
        assert gap == predicted
        assert bool(gap) == (outer[1] != "C" and h != 2)
        counts[gap] += 1
        if gap not in examples:
            examples[gap] = dict(outer=outer, roles=roles, inner_A=a, inner_B=b, anchor=h,
                                 total_per_role=left["initial_role_totals"], verifier=left["steps_peaks"],
                                 terminal=left["goal"], trace=left["trace"],
                                 root_units=(left["root_total"],right["root_total"]))
    return dict(moved_pairs=k, pairs=sum(counts.values()), gap_counts=dict(sorted(counts.items())),
                witnesses=examples)


if __name__ == "__main__":
    print(json.dumps([experiment(k, k == 1) for k in (1, 2, 4, 8)], sort_keys=True, indent=2))
