"""Reproduce the PR 186 marker arms using the archived clone worker. Python 3.9+."""
from collections import Counter
from hashlib import sha1
from itertools import permutations
import json
from pathlib import Path
import sys

from orbits import automorphisms


def load_archive(source):
    expected = {
        "mechanisms.py": "ab3541cba29d5e1ebd4fe6c56128daf020c1a81f",
        "model.py": "a4a6407990c36084ab3b6e8e7da9022a4f9d63a8",
        "universe.py": "517ab8e20bc364c106e9a9b3ffaac23dc3a3b258",
        "verifier.py": "e19999dfd46cd134d8191a59da7b8bf2cdb74b43",
    }
    for name, digest in expected.items():
        raw = (source / name).read_bytes()
        assert sha1(b"blob " + str(len(raw)).encode() + b"\0" + raw).hexdigest() == digest
    sys.path.insert(0, str(source))


load_archive(Path(sys.argv[1]).resolve())
from mechanisms import produce
from model import tau
from universe import case
from verifier import verify_record


def initial(marker):
    holdings = dict(R=range(10), A=[0, 1, 2, 3, 4, 8, 9], B=[0, 1, 5, 6, 7, 8, 9],
                    C=[2, 4, 5, 7], D=[3, 6], E=[1, 2], F=[2, 3], H=[1, 5],
                    I=[5, 6], X=[0, 1], W=[8, 9], Y=[8], Z=[9])
    if marker is not None:
        holdings["Z"].append(marker)
    return {s: frozenset(row) for s, row in holdings.items()}


def command(rows, operations):
    labels = sorted(set().union(*rows.values()))
    encode = {label: i for i, label in enumerate(labels)}
    matrix = [[encode[j] for j in sorted(row)] for row in rows.values()]
    encoded = [[encode[j] for j in pair] for pair in operations]
    query = case("M4", "clone_sequence", len(labels), [1] * len(rows), tau(matrix),
                 matrix, {"operations": encoded})
    record = produce(query)
    if record["status"] == "REFUSED":
        assert record["facts"]["reason"] == "slot criterion"
        return None, record
    assert record["status"] == "PASS"
    errors = verify_record(query, record)
    assert not errors, errors
    end = {s: frozenset(labels[i] for i in row) for s, row in zip(rows, record["path"][-1])}
    return end, record


def strict_singleton_gains(rows):
    """All pairs selected by comparing only their two exclusive row residues."""
    selected = []
    for u, v in permutations(sorted(set().union(*rows.values())), 2):
        slots = [r for r in rows.values() if u in r and v not in r]
        donors = [r for r in rows.values() if v in r and u not in r]
        if len(slots) == len(donors) == 1 and slots[0] - {u} < donors[0] - {v}:
            selected.append([u, v])
    return selected


def fold(rows, u, v, a, b):
    assert rows[a] - {u} == rows[b] - {v}
    return {s: frozenset(v if j == u else j for j in row)
            for s, row in rows.items() if s != a}


def trees(rows, doubled=None):
    """For these inputs the full row is unique. Equal proper rows allow equality edges."""
    root, = [s for s, row in rows.items() if row == set().union(*rows.values())]
    assert doubled != root
    options = {s: sorted(p for p in rows if p != s and p != doubled and row <= rows[p])
               for s, row in rows.items() if s != root}
    order = sorted(options, key=lambda s: len(options[s]))
    out = []

    def visit(i, edges, degree):
        if i == len(order):
            if 1 not in degree.values():
                out.append(tuple(sorted(edges.items())))
            return
        site = order[i]
        units = 2 if site == doubled else 1
        for parent in options[site]:
            if degree[parent] + units > 4:
                continue
            ancestor = parent
            while ancestor in edges:
                ancestor = edges[ancestor]
            if ancestor == site:
                continue
            edges[site] = parent
            degree[parent] += units
            visit(i + 1, edges, degree)
            degree[parent] -= units
            del edges[site]

    visit(0, {}, Counter())
    return out


def all_commands(rows):
    labels = sorted(set().union(*rows.values()))
    assert len(set(rows.values())) == len(rows)
    counts = Counter()
    refined, additions, details = [], [], []
    before = set(trees(rows))
    for u, v in permutations(labels, 2):
        pair = [u, v]
        slots = [s for s, r in rows.items() if u in r and v not in r]
        donors = [s for s, r in rows.items() if v in r and u not in r]
        end, record = command(rows, [pair])
        if len(donors) > len(slots):
            assert end is None
            counts["insufficient_slots"] += 1
            continue
        assert end is not None
        again, second = command(rows, [pair, pair])
        assert again == end and second["path"] == record["path"]
        last = second["facts"]["clones"][-1]
        assert last["start"] == last["end"]
        if donors and len(slots) > 1:
            order = list(rows)
            i, j = order.index(slots[0]), order.index(slots[1])
            order[i], order[j] = order[j], order[i]
            permuted, _ = command({s: rows[s] for s in order}, [pair])
            assert permuted != end
            counts["addressed_output_depends_on_row_order"] += 1
            continue
        gains = sum(len(end[s] - rows[s]) for s in rows)
        losses = sum(len(rows[s] - end[s]) for s in rows)
        if (gains, losses) == (1, 0):
            additions.append(pair)
        if rows == end:
            counts["identity"] += 1
        elif not donors:
            assert sum(row == set(labels) for row in end.values()) >= 2
            counts["additional_universal_rows"] += 1
        else:
            after = set(trees(end))
            strict = bool(after) and after < before
            if strict:
                refined.append(pair)
            counts["changing_singleton_pair"] += 1
            clone = record["facts"]["clones"][0]
            details.append(dict(command=pair, added=gains, removed=losses, trees=len(after),
                                surviving_old=len(before & after), strict=strict,
                                cover=clone["after"], safe=clone["safe"], exact=clone["exact"]))
    assert sum(counts.values()) == len(labels) * (len(labels) - 1)
    return dict(total=sum(counts.values()), classes=dict(counts),
                strict_refinements=refined, single_additions=additions, changing_singletons=details)


def converging_histories(prior, after, marker, two):
    # Apply the combined site/label exchange to the prior. The fine endpoint is fixed.
    sites = {"Y": "Z", "Z": "Y"}
    labels = {8: 9, 9: 8}
    reflected = {s: frozenset(labels.get(j, j) for j in prior[sites.get(s, s)]) for s in prior}
    assert reflected != prior and strict_singleton_gains(reflected) == [[9, 8]]
    left, first = command(prior, [(8, 9)])
    right, mirror = command(reflected, [(9, 8)])
    assert left == right == after
    edits = []
    for rows, rec, expected_site in [(prior, first, "Y"), (reflected, mirror, "Z")]:
        site, = [s for s in rows if rows[s] != after[s]]
        assert site == expected_site and after[site] - rows[site] == {marker}
        assert len(rec["path"]) == 2
        edits.append(site)
    assert first["facts"]["clones"][0] != mirror["facts"]["clones"][0]
    # The original worker reads the common state in both histories with an identical next command.
    end, continued = command(reflected, [(9, 8), (8, 9)])
    second = two["facts"]["clones"][-1]
    assert end == after and continued["facts"]["clones"][-1] == second
    assert second["start"] == second["end"] == 1
    direct, empty = command(after, [])
    assert direct == after and empty["facts"]["clones"] == [] and len(empty["path"]) == 1
    def added_incidences(source, target):
        return sorted([site, j] for site in source for j in target[site] - source[site])

    tags = [added_incidences(start, after) for start in (after, prior, reflected)]
    assert tags == [[], [["Y", marker]], [["Z", marker]]]
    return dict(sites_edited=edits, label_added=marker, delta_tags=tags, same_named_endpoint=True,
                same_second_clone_fact=True, second_clone_edits=0, direct_preparation_edits=0)


def study(marker):
    rows = initial(marker)
    after, one = command(rows, [(8, 9)])
    again, two = command(rows, [(8, 9), (8, 9)])
    assert after == again and one["path"] == two["path"] and after["Y"] == {8, marker}
    fine = trees(after)
    assert len(trees(rows)) == 3 and len(fine) == 1
    coarse = fold(after, 8, 9, "Y", "Z")
    candidates = trees(coarse)
    cur = dict(fine[0])
    assert cur["Y"] == cur["Z"] and cur["X"] == {2: "B", 5: "A"}[marker]
    image = tuple((s, p) for s, p in fine[0] if s != "Y")
    weighted = trees(coarse, doubled="Z")
    assert len(candidates) == 3 and image in candidates and weighted == [image]
    physical_child_counts = []
    for tree in candidates:
        links = dict(tree)
        assert "Z" not in links.values()
        physical_child_counts.append(1 + Counter(links.values())[links["Z"]])
    assert sorted(physical_child_counts) == [4, 5, 5]
    stages = [rows, after, coarse]
    scan = [all_commands(r) for r in stages]
    for r, expected, panel in zip(stages, [[[8, 9]], [], []], scan):
        assert panel["strict_refinements"] == panel["single_additions"] == strict_singleton_gains(r) == expected
    orbit = [automorphisms(r) for r in stages]
    assert [o["group_order"] for o in orbit] == [1, 2, 1]
    assert orbit[1]["moved_label_orbits"] == [(8, 9)] and orbit[1]["moved_site_orbits"] == [("Y", "Z")]
    history = converging_histories(rows, after, marker, two)
    return dict(marker=marker, converging_histories=history, start_trees=3, fine_trees=len(fine), fine_parent_X=cur["X"],
                orbit_groups=orbit, all_commands=scan, one_command_edits=len(one["path"]) - 1,
                two_command_edits=len(two["path"]) - 1, coarse_trees=len(candidates),
                coarse_parent_X=dict(Counter(dict(t)["X"] for t in candidates)),
                lifted_child_counts=sorted(physical_child_counts), weighted_trees=len(weighted),
                weighted_parent_X=dict(weighted[0])["X"], coarse_cover=tau(tuple(coarse.values())))


def controls():
    rows = initial(None)
    scan = all_commands(rows)
    assert scan["single_additions"] == strict_singleton_gains(rows) == []
    same, one = command(rows, [(8, 9)])
    assert same == rows and len(one["path"]) == 1
    # Only one coarse child can be legal when its orbit has two physical members.
    fan = {"R": frozenset("uvwt"), "a": frozenset("uw"), "b": frozenset("vw")}
    q = fold(fan, "u", "v", "a", "b")
    assert len(trees(fan)) == 1 and trees(q) == [] and trees(q, doubled="b") == [(("b", "R"),)]
    return dict(neutral_scan=scan, neutral_clone_edits=0,
                doubled_only_child=dict(fine_trees=1, unweighted_trees=0, weighted_trees=1))


if __name__ == "__main__":
    print(json.dumps(dict(marker_arms=[study(2), study(5)], controls=controls()),
                     indent=2, sort_keys=True))
