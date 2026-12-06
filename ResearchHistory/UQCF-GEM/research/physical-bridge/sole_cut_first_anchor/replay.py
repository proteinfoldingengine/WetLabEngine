"""Replay two historical workers on the 24 frozen presentations."""
from itertools import permutations, product
import json
from pathlib import Path
import sys

here = Path(__file__).resolve().parent
demos = here.parents[2] / "demos"
if not demos.is_dir():
    demos = here.parent / "demos"
sys.path[:0] = [str(demos / "v16.26-consistency-increment-law"),
                str(demos / "v16.52-recursive-ternary-composition")]
import engine
import verify
import producer
import verifier


def presentation(root_order, tips, labels):
    names = ["R"]
    tree = []
    for site in root_order:
        names.append(site)
        if site == "C":
            names.extend(tips)
            tree.append(((), ()))
        else:
            tree.append(())
    parents = [-1 if x == "R" else names.index("C") if x in "DE" else 0 for x in names]
    before = [tuple(i for i, x in enumerate(names) if x in sites)
              for sites in ({"a": "RUVC", "b": "RCDE"}[j] for j in labels)]
    return tuple(tree), names, parents, before


def encode(views):
    return [sum(1 << i for i in view) for view in views]


def run_case(root_order, tips, labels):
    tree, sites, parents, before = presentation(root_order, tips, labels)
    receipts = []
    for index, leaf in product(range(2), range(6)):
        try:
            receipt = engine.atomic(parents, before, index, leaf)
        except ValueError:
            continue
        receipts.append(receipt)
    [receipt] = receipts
    for role, site, reason in (("b", "C", "non-leaf"), ("a", "U", "same union")):
        try:
            engine.atomic(parents, before, labels.index(role), sites.index(site))
        except ValueError as exc:
            assert str(exc) == reason
        else:
            raise AssertionError("protected source or uncovered singleton admitted")
    assert verify.verify_atomic(receipt) == (1, True)
    assert (labels[receipt["index"]], sites[receipt["leaf"]]) == ("a", "C")
    runs = {}
    for arm, views in (("cut", receipt["after"]), ("direct", before)):
        state = encode(views)
        target = verifier.profile_check(tree, 2, state)
        trace = []
        path = producer.normalize(state, tree, 2, target, trace=trace)
        assert path == producer.normalize(state, tree, 2, target)
        _, compact, end = verifier.model(tree, target, 2)
        peaks = verifier.path_check(tree, 2, target, path, state, end)
        anchors = [item for item in trace if item["kind"] == "anchor"]
        anchor = None
        if anchors:
            [item] = anchors
            anchor = [sorted(root_order[i] for i in item["pair"]), labels[item["label"]]]
        assert anchor == ([["U", "V"], "a"] if arm == "cut" else None)
        runs[arm] = dict(path=path, target=target, anchor=anchor, peaks=peaks,
                         equals_compact=(compact == state))
    # Secondary, post-prediction test of historical identifiability.
    aliases = []
    target = runs["cut"]["target"]
    for encoding in ("identity", "reversal", "cyclic"):
        for mode in ("compact", "inflated"):
            generated = producer.initial(tree, 2, target, encoding, mode)
            if generated == runs["cut"]["path"][0]:
                assert producer.normalize(generated, tree, 2, target) == runs["cut"]["path"]
                aliases.append([encoding, mode])
    return dict(order=root_order, tips=tips, labels=labels, sites=sites, receipt=receipt,
                initializer_aliases=aliases, **runs)


def main():
    cases = [run_case("".join(order), tips, labels)
             for order in permutations("UVC") for tips in ("DE", "ED") for labels in ("ab", "ba")]
    print(json.dumps(cases, sort_keys=True, separators=(",", ":")))


if __name__ == "__main__":
    main()
