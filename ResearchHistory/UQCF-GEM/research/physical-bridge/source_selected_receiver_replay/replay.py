"""Check a source-selected receiver write against the v16.52 archived cases."""
from collections import Counter
import gzip
import hashlib
import inspect
from itertools import combinations, groupby, permutations
import json
from pathlib import Path
import sys

STOCK = Path(__file__).resolve().parents[3] / "demos" / "v16.52-recursive-ternary-composition"
sys.path.insert(0, str(STOCK))
import producer
import verifier

CERT_HASH = "374769815047dbfeebf14cc73b628ca4510dc385075cfb67e440b5a20533f0b9"


def holdings(state, sites):
    return [[label for label, mask in enumerate(state) if mask >> site & 1] for site in sites]


def edits(path, sites):
    result = []
    for a, b in zip(path, path[1:]):
        changes = [(z, old ^ new) for z, (old, new) in enumerate(zip(a, b)) if old != new]
        (label, bit), = changes
        assert bit.bit_count() == 1
        site = bit.bit_length() - 1
        if site in sites:
            result.append([site, label, "+" if b[label] & bit else "-"])
    return result


def accepted_preparations(spec, tree):
    # Observe the stock initializer at its loop header, after it has either
    # accepted the previous tentative edit or rolled it back.
    lines, first = inspect.getsourcelines(producer.initial)
    headers = {first + i for i, line in enumerate(lines)
               if line.strip() in ("for j in range(k):", "return state")}
    accepted = []

    def observe(frame, event, arg):
        if frame.f_code is producer.initial.__code__:
            if event == "line" and frame.f_lineno in headers:
                state = frame.f_locals["state"][:]
                if not accepted or accepted[-1] != state:
                    accepted.append(state)
            return observe
        return None

    previous = sys.gettrace()
    try:
        sys.settrace(observe)
        result = producer.initial(tree, spec["k"], spec["q"], spec["permutation"], spec["mode"])
    finally:
        sys.settrace(previous)
    assert result == accepted[-1]
    return accepted


def observe_call(start, tree, q, recipient):
    # Map the local recursive argument back to the enclosing site/label names.
    # The observer never writes to a frame and hands no address to normalize.
    k = len(start)
    nodes = producer.layout(tree)
    region = producer.vertices(nodes, recipient)
    trace = []
    call = {}
    def profile(frame, event, arg):
        if frame.f_code is not producer.normalize.__code__ or event != "call":
            return
        outer = frame.f_back
        if outer.f_code is not producer._normalize.__code__:
            return
        env = outer.f_locals
        if env["t"] == tree and env["c"] == recipient:
            assert not call
            labels = env["labels"]
            local = frame.f_locals["state"]
            restored = [sorted(labels[j] for j, mask in enumerate(local) if mask >> i & 1)
                        for i in range(len(region))]
            call.update(palette=labels[:], prior=restored)
    previous = sys.getprofile()
    try:
        sys.setprofile(profile)
        path = producer.normalize(start, tree, k, q, trace=trace)
    finally:
        sys.setprofile(previous)
    endpoint = verifier.model(tree, q, k)[2]
    peaks = verifier.path_check(tree, k, q, path, start, endpoint)
    boundary = next(row["end"] for row in trace
                    if row["kind"] == "child_normalization" and row["child"] == recipient)
    assert call["prior"] == holdings(start, region)
    later = []
    for row in trace:
        if row["kind"] == "child_normalization" and row["end"] >= boundary:
            later.append(holdings(path[row["end"]], region))
    receipt = holdings(path[boundary], region)
    details = dict(first=edits(path[:boundary + 1], region)[:1], receipt=receipt,
                   through_all_child_returns=all(record == receipt for record in later),
                   endpoint=holdings(path[-1], region), boundary=boundary,
                   outer_edits=len(path) - 1, peak_total_excursion=peaks[0],
                   anchor=trace[0], recursive_input=call,
                   local_word=edits(path, region))
    return path, details


def reindex(start, old_sites, old_labels):
    return [sum(1 << i for i, site in enumerate(old_sites) if start[z] >> site & 1)
            for z in old_labels]


def order_panel(tree, q, compact, intermediate, inflated, old_shared):
    counts = Counter()
    for branches in permutations(range(3)):
        subtrees = [producer.vertices(producer.layout(tree), c) for c in producer.layout(tree)[0]]
        sites = [0] + [v for index in branches for v in subtrees[index]]
        t = tuple(tree[i] for i in branches)
        ranks = [q[0]] + [q[i + 1] for i in branches if tree[i]]
        # In these shapes the two nontrivial children each have a single rank.
        for labels in permutations(range(len(compact))):
            receiver = sites.index(5)
            observed = []
            for state in (compact, intermediate, inflated):
                _, detail = observe_call(reindex(state, sites, labels), t, ranks, receiver)
                observed.append(detail)
            low, mid, high = observed
            assert low["recursive_input"]["prior"] == high["recursive_input"]["prior"]
            assert mid["local_word"] == high["local_word"]
            assert mid["receipt"] == high["receipt"] and low["endpoint"] == high["endpoint"]
            pairs = [set(pair) for pair in combinations(branches, 2)]
            prediction = (pairs.index({0, 1}) < pairs.index({0, 2})
                          and all(labels.index(0) < labels.index(z) for z in old_shared))
            assert prediction == (low["receipt"] != high["receipt"])
            assert prediction == (low["anchor"]["label"] != high["anchor"]["label"])
            counts["presentations"] += 1
            counts["different_child_return"] += prediction
            counts["different_first_site_both_wrote"] += bool(low["first"] and high["first"]
                                                 and low["first"][0][0] != high["first"][0][0])
    assert counts["different_child_return"] == 24 and counts["presentations"] == 144
    return dict(counts)


def paired(cases, index):
    compact_case, inflated_case = cases[index:index + 2]
    spec = compact_case["spec"]
    assert {**spec, "mode":"inflated"} == inflated_case["spec"]
    tree = producer.TREES[spec["tree"]]
    q, k = spec["q"], spec["k"]
    histories = accepted_preparations(inflated_case["spec"], tree)
    compact, intermediate, inflated = histories
    assert compact == compact_case["start"] and inflated == inflated_case["start"]
    assert edits(histories, range(10)) == [[1, 0, "+"], [2, 0, "+"]]
    assert all(verifier.profile_check(tree, k, state) == q for state in histories)
    results = []
    for state, original in zip(histories, (compact_case, None, inflated_case)):
        path, details = observe_call(state, tree, q, 5)
        if original:
            assert original["failure"] is None and path == original["path"]
            assert verifier.model(tree, q, k, original["spec"]["permutation"],
                                  original["spec"]["mode"])[1] == state
        results.append(details)
    low, mid, high = results
    assert low["recursive_input"]["prior"] == mid["recursive_input"]["prior"] == high["recursive_input"]["prior"]
    assert low["receipt"] != mid["receipt"] == high["receipt"]
    assert mid["local_word"] == high["local_word"] and low["local_word"] != high["local_word"]
    assert all(r["through_all_child_returns"] for r in results)
    assert low["endpoint"] == mid["endpoint"] == high["endpoint"]
    old_shared = set(holdings(compact, [1])[0]) & set(holdings(compact, [5])[0])
    panel = order_panel(tree, q, compact, intermediate, inflated, old_shared)
    return dict(registered_cases=[index, index + 1], preparation_states=histories,
                stock_preparation_edits=edits(histories, range(10)), compact=low,
                intermediate=mid, inflated=high, order_panel=panel)


def screen(cases, on_match=None):
    counts = Counter()
    distances = Counter()
    def key(item):
        _, case = item
        s = case["spec"]
        return s["tree"], tuple(s["q"]), s["k"]
    for (name, ranks, k), group in groupby(enumerate(cases), key):
        q = list(ranks)
        tree = producer.TREES[name]
        if len(tree) != 3 or q[0] != 2:
            continue
        nodes = producer.layout(tree)
        entries = []
        for index, case in group:
            trace = []
            start = case["start"]
            path = producer.normalize(start, tree, k, q, trace=trace)
            assert case["failure"] is None and path == case["path"]
            ends = {x["child"]:path[x["end"]] for x in trace if x["kind"] == "child_normalization"}
            entries.append((index, start, trace[0], ends))
            counts["registered_paths_reproduced"] += 1
        for (left, a, x, ar), (right, b, y, br) in combinations(entries, 2):
            if x == y:
                continue
            for c in nodes[0]:
                region = producer.vertices(nodes, c)
                if holdings(a, region) != holdings(b, region):
                    continue
                if holdings(ar[c], region) == holdings(br[c], region):
                    continue
                distance = sum((old ^ new).bit_count() for old, new in zip(a, b))
                distances[distance] += 1
                counts["matched_pair_and_receiving_branch"] += 1
                if on_match is not None:
                    on_match(left, right, c)
    assert min(distances) == 2 and distances[2] == 6
    return dict(counts=counts, initial_membership_distance=distances)


def timing_control(case):
    s = case["spec"]
    tree = producer.TREES[s["tree"]]
    q = s["q"]
    trace = []
    historic = producer.normalize(case["start"], tree, s["k"], q, trace=trace)
    assert historic == case["path"]
    assert edits(historic[29:31], range(len(producer.layout(tree)))) == [[5, 1, "-"]]
    actual_reads = [row for row in trace if row["kind"] == "anchor"]
    assert len(actual_reads) == 1 and actual_reads[0]["end"] == 0
    prior, before = observe_call(historic[29], tree, q, 1)
    after, following = observe_call(historic[30], tree, q, 1)
    assert prior != historic[29:] and after == historic[30:]
    assert before["recursive_input"]["prior"] == following["recursive_input"]["prior"]
    assert before["receipt"] != following["receipt"]
    return dict(case=884, deletion=[5, 1], actual_root_anchor=actual_reads,
                restarted_anchors=[before["anchor"], following["anchor"]],
                reproduced_remaining_edits=len(after)-1, second_original_anchor_read=False)


def archive():
    data = (STOCK / "evidence/science/scientific/CERTIFICATE.json.gz").read_bytes()
    assert hashlib.sha256(data).hexdigest() == CERT_HASH
    return json.loads(gzip.decompress(data))["cases"]


def main():
    cases = archive()
    report = dict(certificate_sha256=CERT_HASH, cases=len(cases), screen=screen(cases),
                  pairs=[paired(cases, i) for i in (314, 316)], timing_control=timing_control(cases[884]))
    print(json.dumps(report, sort_keys=True, indent=2))


if __name__ == "__main__":
    main()
