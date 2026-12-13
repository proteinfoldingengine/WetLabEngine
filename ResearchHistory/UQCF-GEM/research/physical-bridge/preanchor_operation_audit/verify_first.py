"""Replay v16.52 and count physical pair/label choices, independently of scan order."""
import gzip
import hashlib
import json
import sys
from collections import Counter
from itertools import combinations
from pathlib import Path

HERE = Path(__file__).resolve().parent
STOCK = HERE / "stock/v52"
sys.path.insert(0, str(STOCK))
import producer
import verifier


def candidates(rows):
    return {(a, b, label) for a, b in combinations(range(3), 2)
            for label in rows[a] & rows[b]}


def child_rows(state, children):
    return [{z for z, mask in enumerate(state) if mask & (1 << c)} for c in children]


def audit():
    cert = (STOCK / "CERTIFICATE.json.gz").read_bytes()
    digest = hashlib.sha256(cert).hexdigest()
    assert digest == "374769815047dbfeebf14cc73b628ca4510dc385075cfb67e440b5a20533f0b9"
    cases = json.loads(gzip.decompress(cert))["cases"]
    assert [case["spec"] for case in cases] == list(verifier.expected_specs())
    counts = {name: Counter() for name in ("compact", "inflated")}
    for case in cases:
        spec = case["spec"]
        tree = producer.TREES[spec["tree"]]
        k, q, perm, mode = (spec[name] for name in ("k", "q", "permutation", "mode"))
        start = producer.initial(tree, k, q, perm, mode)
        _, independent_start, end = verifier.model(tree, q, k, perm, mode)
        assert case["failure"] is None and start == independent_start == case["start"]
        assert case["path"] == producer.normalize(start, tree, k, q)
        assert case["path"][-1] == end
        compact = producer.initial(tree, k, q, perm, "compact")
        assert all(a & b == a for a, b in zip(compact, start))
        nodes, _, internal = verifier.topology(tree)
        totals = counts[mode]
        totals["archived_paths"] += 1
        for v, rank in zip(internal, q):
            if len(nodes[v]) != 3 or rank != 2:
                continue
            rows = child_rows(start, nodes[v])
            options = candidates(rows)
            assert options and not set.intersection(*rows)
            totals["ternary_rank_two_sites"] += 1
            totals["unique_pair_and_label"] += int(len(options) == 1)
            totals["two_or_more_physical_pairs"] += int(len({(a,b) for a,b,_ in options}) >= 2)
            if mode == "inflated":
                labels = {z for z, mask in enumerate(start) if mask & (1 << v)}
                assert len(labels) >= 2
                assert all(sum(z in row for row in rows) == 2 for z in labels)
                assert len(options) == len(labels)
                assert len({(a,b) for a,b,_ in options}) >= 2

    # Strict F control and G comparator, independently of the campaign modes.
    fixtures = [
        ("F", [2,2,3], [99,163,289,23,11,513], (1,0)),
        ("G", [2,1,3,3], [99,161,291,1537,31,2561,4609], (0,2)),
    ]
    controls = {}
    for name, q, precursor, cuts in fixtures:
        tree = producer.TREES[name]
        nodes = producer.layout(tree)
        children = nodes[0]
        prior = candidates(child_rows(precursor, children))
        arms = []
        for label in cuts:
            post = precursor[:]
            post[label] &= ~(1 << 1)
            assert not any(precursor[label] & (1 << c) for c in nodes[1])
            assert verifier.profile_check(tree, len(post), precursor) == q
            assert verifier.profile_check(tree, len(post), post) == q
            current = candidates(child_rows(post, children))
            assert len(current) == 1 and current < prior
            a, b, survivor = next(iter(current))
            path_trace = []
            path = producer.normalize(post, tree, len(post), q, trace=path_trace)
            assert path_trace[0] == {"kind":"anchor","pair":[a,b],"label":survivor,"end":0}
            assert label != survivor
            verifier.path_check(tree, len(post), q, path, post, producer.canonical(tree, len(post), q))
            source_row = child_rows(post, [1])[0]
            compact_source_width = producer.data(tree,q)[2][1]
            assert len(source_row) == compact_source_width + 1
            arms.append(dict(contracted=label, anchor=survivor,
                             source_size=len(source_row), compact_source_width=compact_source_width))
        controls[name] = arms
    # Archived positive controls for later vacancy consumers.
    vacancy = []
    for case_id, cut, read, donor, incoming, first_leaf in [
        (266,10,10,2,0,6), (266,16,16,1,2,7), (813,16,21,1,2,7)
    ]:
        case = cases[case_id]
        path = case["path"]
        tree = producer.TREES[case["spec"]["tree"]]
        nodes = producer.layout(tree)
        region = sum(1 << u for u in producer.vertices(nodes,5))
        bit = 1 << 5
        before = path[cut-1]
        after = before[:]
        after[incoming] &= ~bit
        assert before[incoming] & region == bit and after == path[cut]
        assert all(not state[incoming] & region for state in path[cut:read+1])
        real = path[read][:]
        writes = []
        producer.replace_role(real,nodes,5,donor,incoming,writes)
        assert writes == path[read+1:read+1+len(writes)] and writes
        assert all(s[incoming] & (1 << first_leaf) for s in path[read+len(writes):])
        restored = path[read][:]
        restored[incoming] |= bit
        rejected = []
        try:
            producer.replace_role(restored,nodes,5,donor,incoming,rejected)
        except ValueError as e:
            assert str(e) == "role destination occupied" and not rejected
        else:
            raise AssertionError("restored guard should reject")
        vacancy.append(dict(case=case_id, cut_frame=cut, guard_frame=read, label=incoming,
                            retained_leaf=first_leaf, stock_edits=len(writes)))
    return dict(certificate_sha256=digest, modes=counts, prepared_controls=controls,
                later_vacancy_controls=vacancy)


if __name__ == "__main__":
    print(json.dumps(audit(), indent=2, sort_keys=True))
