"""Compare stock v16.52 recursive reads to a predictor that never executes an edit."""
from collections import Counter
from hashlib import sha1
from itertools import combinations
from pathlib import Path
import gzip
import json
import sys

from recursive_p1_packet import SOURCE, verifier
import producer


def git_blob(data):
    return sha1(b"blob " + str(len(data)).encode() + b"\0" + data).hexdigest()


def entry_predictions(tree, ranks, initial, order):
    children, _, internal = verifier.topology(tree)
    rank = dict(zip(internal, ranks))
    widths, sizes = {}, {}
    for v in reversed(children):
        sizes[v] = 1 + sum(sizes[c] for c in children[v])
        w = [widths[c] for c in children[v]]
        if not w:
            widths[v] = 1
        elif rank[v] == 1:
            widths[v] = max(w)
        elif rank[v] == len(w):
            widths[v] = sum(w)
        else:
            widths[v] = max(max(w), (sum(w) + 1) // 2)
    predictions = {}

    def visit(v, palette):
        supports = {c: tuple(z for z in palette if initial[z] >> c & 1) for c in children[v]}
        choice = None
        if len(children[v]) == 3 and rank[v] == 2:
            choice = next((x, y, z) for x, y in combinations(children[v], 2)
                          for z in palette if z in supports[x] and z in supports[y])
        # A parent can have added roles at this node. No proper descendant
        # needs any change to reconstruct the actual child's input.
        mask = (1 << sizes[v]) - 1
        raw = tuple(((initial[z] >> v) & mask) | 1 for z in palette)
        predictions[v] = (palette, raw, choice)
        for c in children[v]:
            labels = palette if rank[v] == 1 else supports[c]
            if choice and c in choice[:2] and widths[c] < len(palette):
                preferred = choice[2]
                labels = (preferred,) + tuple(z for z in labels if z != preferred)
            visit(c, labels)

    visit(0, tuple(order))
    return predictions, sizes


def observed_call(tree, ranks, initial):
    """Read frame arguments, completed trace and prefix lengths without wrapping the worker."""
    call_code = producer._normalize.__code__
    records = {}
    stack = []

    def observe(frame, event, _arg):
        if event not in ("call", "return") or frame.f_code is not call_code:
            return
        if event == "call":
            if stack:
                outer, parent, offset, parent_roles = stack[-1]
                loc = outer.f_locals
                site = parent + loc["c"]  # preorder subtree indices are contiguous
                offset += len(loc["path"]) - 1
                labels = tuple(parent_roles[z] for z in loc["labels"])
            else:
                site, offset, labels = 0, 0, tuple(range(len(initial)))
            assert site not in records
            records[site] = dict(offset=offset, labels=labels, raw=tuple(frame.f_locals["state"]))
            stack.append((frame, site, offset, labels))
        else:
            entered, site, _, labels = stack.pop()
            assert entered is frame
            loc = frame.f_locals
            anchors = [e for e in loc["trace"] if e["kind"] == "anchor"]
            choice = None
            if anchors:
                anchor, = anchors
                assert anchor["end"] == 0
                x, y = (site + loc["children"][i] for i in anchor["pair"])
                choice = (x, y, labels[anchor["label"]])
            records[site]["choice"] = choice
            records[site]["end"] = records[site]["offset"] + len(loc["path"]) - 1

    previous = sys.getprofile()
    try:
        sys.setprofile(observe)
        path = producer.normalize(initial, tree, len(initial), ranks)
    finally:
        sys.setprofile(previous)
    assert not stack
    return path, records


def moves(path):
    result = []
    for a, b in zip(path, path[1:]):
        z, = [i for i, row in enumerate(a) if row != b[i]]
        bit = a[z] ^ b[z]
        assert bit.bit_count() == 1
        result.append((bit.bit_length() - 1, z, bool(b[z] & bit)))
    return result


def campaign():
    raw = (SOURCE / "evidence/science/scientific/CERTIFICATE.json.gz").read_bytes()
    assert git_blob(raw) == "bafc28846f2e1704bafb9e6f8ead15caa6ac89f3"
    assert git_blob(Path(producer.__file__).read_bytes()) == "90108c926299ca7cb66dca6acc4530bafcdb4a7e"
    totals = Counter()
    for case in json.loads(gzip.decompress(raw))["cases"]:
        assert case["failure"] is None
        spec, start = case["spec"], case["start"]
        tree, ranks = verifier.SHAPES[spec["tree"]], spec["q"]
        predicted, sizes = entry_predictions(tree, ranks, start, range(len(start)))
        path, actual = observed_call(tree, ranks, start)
        _, canonical_start, endpoint = verifier.model(tree, ranks, len(start), spec["permutation"], spec["mode"])
        verifier.path_check(tree, len(start), ranks, path, canonical_start, endpoint)
        assert path == case["path"] and predicted.keys() == actual.keys()
        edits = moves(path)
        totals["outer_calls"] += 1
        for v, (labels, table, choice) in predicted.items():
            obs = actual[v]
            assert (obs["labels"], obs["raw"], obs["choice"]) == (labels, table, choice)
            prefix = edits[:obs["offset"]]
            totals["node_calls"] += 1
            if v:
                totals["child_calls"] += 1
            if choice is None:
                continue
            totals["anchors"] += 1
            if v:
                totals["nested_anchors"] += 1
            losses = [site for site, _, gain in prefix if not gain]
            if losses:
                totals["anchors_with_prior_global_loss"] += 1
            local_losses = [s for s in losses if v <= s < v + sizes[v]]
            totals["anchors_with_prior_loss_in_subtree"] += int(bool(local_losses))
            assert not local_losses
            if any(s == v and gain for s, _, gain in prefix):
                totals["anchors_with_prior_gain_at_subtree_root"] += 1
    return dict(sorted(totals.items()))


if __name__ == "__main__":
    print(json.dumps(campaign(), sort_keys=True, indent=2))
