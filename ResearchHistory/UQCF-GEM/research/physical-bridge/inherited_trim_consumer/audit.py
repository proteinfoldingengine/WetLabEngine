"""Observe the unmodified v16.52 calls and compare every replay with its original record."""
from collections import Counter
import gzip
import hashlib
import json
from pathlib import Path
import sys

STOCK = Path(__file__).resolve().parents[3] / "demos/v16.52-recursive-ternary-composition"
sys.path.insert(0, str(STOCK))
import producer as p
import verifier as v


def ancestors(frame):
    chain = []
    while frame:
        if frame.f_code is p._normalize.__code__:
            chain.append(frame)
        frame = frame.f_back
    return chain


def capture(case, totals, prepared=None):
    spec = case["spec"]
    tree = p.TREES[spec["tree"]]
    k, q = spec["k"], spec["q"]
    start = p.initial(tree, k, q, spec["permutation"], spec["mode"])
    order = None
    if prepared is not None:
        tree, start, order = prepared
    assert start == case["start"]
    trims, calls = [], []

    def observe(frame, event, ignored):
        if event != "call":
            return
        code = frame.f_code
        if code is p._normalize.__code__:
            f = frame.f_locals
            t = f["t"]
            if len(t) != 3 or f["q"][0] != 2:
                return
            sites, labels = list(range(len(p.layout(tree)))), list(range(k))
            parents = ancestors(frame.f_back)
            for parent in reversed(parents):
                ctx = parent.f_locals
                sites = [sites[i] for i in ctx["vs"]]
                labels = [labels[i] for i in ctx["labels"]]
            for c in p.layout(t)[0]:
                local = {labels[i] for i, mask in enumerate(f["state"]) if mask >> c & 1}
                original = {j for j, mask in enumerate(start) if mask >> sites[c] & 1}
                assert local == original, (spec, sites[c], local, original)
                totals["child_memberships_compared"] += 1
            totals["anchor_reads"] += 1
            totals["nested_anchor_reads"] += bool(parents)
            totals["nonascending_local_palettes"] += labels != sorted(labels)
        elif code.co_name == "change" and code.co_filename == p.__file__:
            f = frame.f_locals
            parents = ancestors(frame.f_back)
            if len(parents) == 1 and not f["add"]:
                trims.append((len(f["path"]), f["j"], f["c"]))
        elif code is p.replace_role.__code__:
            parents = ancestors(frame.f_back)
            if len(parents) != 1:
                return
            f = frame.f_locals
            outer = parents[0].f_locals["path"]
            local = f["path"]
            index = len(outer) - 1 + (0 if local is outer else len(local) - 1)
            assert f["current"] == case["path"][index]
            calls.append((index, f["child"], f["x"], f["y"]))
    sys.setprofile(observe)
    try:
        try:
            path = p.normalize(start, tree, k, q, order=order)
            assert case["failure"] is None
        except p.ConstructionFailure as err:
            path = err.path
            assert case["failure"] and str(err.original) == case["failure"]["message"]
    finally:
        sys.setprofile(None)
    assert path == case["path"]
    return trims, calls


def test_call(state, nodes, child, x, y):
    state = state[:]
    path = [state[:]]
    try:
        p.replace_role(state, nodes, child, x, y, path)
    except ValueError as err:
        assert str(err) == "role destination occupied" and path == [state]
        return None
    return path


def main():
    cert = (STOCK / "evidence/science/scientific/CERTIFICATE.json.gz").read_bytes()
    sha = hashlib.sha256(cert).hexdigest()
    assert sha == "374769815047dbfeebf14cc73b628ca4510dc385075cfb67e440b5a20533f0b9"
    cases = json.loads(gzip.decompress(cert))["cases"]
    assert [c["spec"] for c in cases] == p.specs()
    totals, witness, exterior = Counter(), None, None
    by_tree = Counter()
    for index, case in enumerate(cases):
        trims, calls = capture(case, totals)
        path, s = case["path"], case["spec"]
        tree = p.TREES[s["tree"]]
        nodes = p.layout(tree)
        totals["cases"] += 1
        totals["top_level_trims"] += len(trims)
        hits = 0
        for begin, child, x, y in calls:
            region = p.vertices(nodes, child)
            footprint = sum(1 << a for a in region)
            for end, label, site in trims:
                if site != child or label != y or end > begin:
                    continue
                if any(state[y] & footprint for state in path[end:begin+1]):
                    continue
                bit = 1 << child
                assert path[end-1][y] & footprint == bit
                base = path[end-1][:]
                base[y] ^= bit
                assert base == path[end]
                used = [a for a in region if path[begin][x] >> a & 1]
                if not set(used) - {child}:
                    continue
                actual = test_call(path[begin], nodes, child, x, y)
                assert actual == path[begin:begin+len(actual)]
                before = path[begin][:]
                before[y] |= bit
                assert test_call(before, nodes, child, x, y) is None
                kept = [a for a in used if a != child and path[-1][y] >> a & 1]
                if case["failure"] is None and kept:
                    totals["calls_with_descendant_present_at_return"] += 1
                hits += 1
                if witness is None and kept and case["failure"] is None:
                    peaks = v.path_check(tree, s["k"], s["q"], path, case["start"], v.model(tree,s["q"],s["k"])[2])
                    witness = dict(case=index,spec=s,trim_end=end,call_begin=begin,trim_before=path[end-1],
                                   trim_after=path[end],call_input=path[begin],call_path=actual,
                                   child=child,donor=x,label=y,used=used,at_return=kept,peaks=peaks,
                                   continuously_held=[a for a in kept if all(st[y] >> a & 1 for st in path[begin+len(actual)-1:])])
                if exterior is None:
                    for z in range(1,len(nodes)):
                        # Add a legal source bit outside the read footprint without changing helper output there.
                        parent = next(i for i, kids in enumerate(nodes) if z in kids)
                        if z in region or path[begin][y] >> z & 1 or not path[begin][y] >> parent & 1:
                            continue
                        other = path[begin][:]
                        other[y] |= 1 << z
                        alt = test_call(other, nodes, child, x, y)
                        expected = [st[:] for st in actual]
                        for st in expected:
                            st[y] |= 1 << z
                        assert alt == expected
                        exterior = dict(case=index,frame=begin,label=y,restored_site=z,receiver=child)
                        break
        totals["qualifying_calls"] += hits
        totals["cases_with_calls"] += bool(hits)
        if hits:
            by_tree[s["tree"]] += hits
    return dict(archive_sha256=sha,counts=totals,calls_by_tree=by_tree,witness=witness,
                outside_footprint_control=exterior)


if __name__ == "__main__":
    print(json.dumps(main(), indent=2, sort_keys=True))
