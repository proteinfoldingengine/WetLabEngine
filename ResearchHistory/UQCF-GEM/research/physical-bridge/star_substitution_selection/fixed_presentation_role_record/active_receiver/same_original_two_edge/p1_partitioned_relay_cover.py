"""Exhaustive small-state replay of the inherited cover rank at the P1 relay."""
import importlib.util
import itertools
import json
import sys
from pathlib import Path

def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod

def partitions(xs):
    if not xs:
        yield ()
        return
    for blocks in partitions(xs[1:]):
        yield ((xs[0],),) + blocks
        for i, block in enumerate(blocks):
            yield blocks[:i] + ((xs[0],) + block,) + blocks[i+1:]

def fixture(n, blocks, cut):
    xs = tuple(range(2, n+2))
    p = (-1, 0) + (1,)*n + xs
    source = (0, 1) + tuple(x for x in xs if x not in cut)
    refs = tuple((0, 1) + b + tuple(x+n for x in b) for b in blocks)
    return p, (source,) + refs

def get_event(engine, p, state, i, x):
    try:
        return engine.atomic(p, state, i, x)
    except ValueError as exc:
        assert str(exc) in ("non-leaf", "same union")
        return None

def run(base):
    e = load("pruning", base/"v16.26-consistency-increment-law"/"engine.py")
    v = load("verifier", base/"v16.26-consistency-increment-law"/"verify.py")
    a = load("p1", base/"v16.25-pruning-refinement-closure"/"engine.py")
    counters = dict(partitions=0, prefixes=0, first_hits=0, repeated_or_saturated=0,
                    source_edges=0, forwarding_edges=0, rejected_edges=0)
    first = {}
    for n in range(2,6):
        xs = tuple(range(2,n+2))
        for blocks in partitions(xs):
            counters["partitions"] += 1
            m = len(blocks)
            for k in range(n+1):
                for cut in itertools.combinations(xs,k):
                    counters["prefixes"] += 1
                    p, Y = fixture(n, blocks, cut)
                    touched = [bool(set(b).intersection(cut)) for b in blocks]
                    q = sum(touched)
                    H = min(m,q+1)
                    assert v.hv(p,Y) == H
                    remaining = set(xs)-set(cut)
                    targets = remaining or {1}
                    found = set()
                    for i, y in enumerate(Y):
                        for x in y[1:]:
                            d = get_event(e,p,Y,i,x)
                            if d is None:
                                counters["rejected_edges"] += 1
                                continue
                            found.add((i,x))
                            assert i == 0 and x in targets
                            actual = tuple(d["after"][i])
                            b = (x in remaining and not next(t for t,B in
                                zip(touched,blocks) if x in B) and q < m-1)
                            assert v.verify_atomic(d) == (int(b), bool(b))
                            assert (d["h_before"], d["h_after"]) == (H,H+int(b))
                            if x in remaining:
                                counters["source_edges"] += 1
                                counters["first_hits" if b else "repeated_or_saturated"] += 1
                                assert d["parent"]==1
                                assert (d["tau_before"],d["tau_after"],d["trigger"])==(H,H+int(b),bool(b))
                                prior = tuple(int(z==x) for z in y)
                                grade = a.push_between(p,y,actual,prior)
                                blank = a.push_between(p,y,actual,(0,)*len(y))
                                assert grade == tuple(int(z==1) for z in actual)
                                assert blank == (0,)*len(actual)
                            else:
                                counters["forwarding_edges"] += 1
                                assert actual == (0,) and d["parent"]==0
                                assert (d["tau_before"],d["tau_after"],d["trigger"])==(1,1,False)
                                assert a.push_between(p,y,actual,(0,1)) == (1,)
                            if n==2 and not cut and x==2:
                                first[str(m)] = dict(S=list(y), S_after=list(actual), tree=list(p),
                                    union=list(range(len(p))), delta=d["delta_h"], trigger=d["trigger"])
                    assert found == {(0,x) for x in targets}
    assert first["1"]["delta"] == 0 and first["2"]["delta"] == 1
    assert {k:v for k,v in first["1"].items() if k not in ("delta","trigger")} == {
           k:v for k,v in first["2"].items() if k not in ("delta","trigger")}
    return dict(checks=counters, matched_two_branch_first_events=first,
                counting_unit="reachable distinct support states, not histories")

if __name__ == "__main__":
    print(json.dumps(run(Path(sys.argv[1])),indent=2,sort_keys=True))
