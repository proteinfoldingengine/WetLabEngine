"""Exploratory operand audit of the original writes, translated to physical names."""
from collections import Counter
from itertools import permutations
import json
import sys
import sweep

prod = sweep.nine.producer
change_code, = [c for c in prod._normalize.__code__.co_consts if getattr(c,"co_name",None) == "change"]


def probe(start, order, physical):
    writes = []
    def watch(frame, event, arg):
        if event != "call" or frame.f_code not in (change_code, prod.replace_role.__code__):
            return
        workers = []
        up = frame.f_back
        while up:
            if up.f_code is prod._normalize.__code__:
                workers.append(up)
            up = up.f_back
        def name(site, label):
            for worker in workers[1:]:
                args = worker.f_locals
                site, label = args["vs"][site], args["labels"][label]
            return physical[site], label
        v = frame.f_locals
        if frame.f_code is change_code:
            site, label = name(v["c"], v["j"])
            writes.append((site,label,v["add"],None))
        else:
            donor, incoming = v["x"], v["y"]
            region = prod.vertices(v["nodes"], v["child"])
            held = [site for site in region if v["current"][donor] & (1 << site)]
            for site in held:
                s, lab = name(site, incoming)
                writes.append((s,lab,True,name(site,donor)[1]))
            for site in reversed(held):
                s, lab = name(site, donor)
                writes.append((s,lab,False,None))
    previous = sys.getprofile()
    try:
        sys.setprofile(watch)
        path = prod.normalize(start, sweep.nine.tree, sweep.K, sweep.target, order=order)
    finally:
        sys.setprofile(previous)
    assert len(path) == len(writes)+1
    assert path == prod.normalize(start, sweep.nine.tree, sweep.K, sweep.target, order=order)
    receipt = None
    for index, ((site,label,add,donor), a, b) in enumerate(zip(writes,path,path[1:])):
        assert b == sweep.old.toggle(a, physical.index(site),label)
        assert bool(b[label] & (1 << physical.index(site))) == add
        if receipt is None and site in sweep.LEAVES and label == sweep.PAYLOAD and add:
            bit = 1 << physical.index(site)
            receipt = dict(frame=index+1,site=site,donor=donor,
                           marker_present=bool(a[sweep.MARKER] & bit),
                           retained_since_start=all(f[sweep.MARKER] & bit for f in path[:index+1]))
    return receipt


def run():
    frames = sweep.preparations()
    freq, examples = Counter(), {}
    continuous = 0
    # Every priority and both physical placements in the original traversal.
    # The primary sweep covers both traversals.
    physical = sweep.TRAVERSALS[0]
    for order in permutations(range(sweep.K)):
        arms = [probe(frame, order, physical) for frame in frames]
        assert len({r["site"] if r else 0 for r in arms}) == 1
        for mark,r in zip(sweep.LEAVES, arms[1:]):
            if r is None:
                code = "no_receipt"
            elif r["donor"] == sweep.MARKER:
                code = "marker_used_as_donor"
                continuous += int(r["site"] == mark and r["retained_since_start"])
            elif r["marker_present"]:
                code = "marker_present_other_operand"
            else:
                code = "marker_absent_at_receiving_leaf"
            freq[code] += 1
            examples.setdefault(code,dict(priority=list(order),mark=mark,
                                          neutral=arms[0],mark3=arms[1],mark4=arms[2]))
    return dict(marked_runs=2*5040,counts=dict(freq),examples=examples,
                original_mark_continuously_held_and_used=continuous)


if __name__ == "__main__":
    print(json.dumps(run(),indent=2,sort_keys=True))
