"""Read timing and uninstrumented matched inputs for the pinned recursive normalizer."""
from collections import Counter
from hashlib import sha256
from itertools import permutations, product
import json
from pathlib import Path
import sys

archive = Path(sys.argv[1]).resolve()
for name, digest in {
    "producer.py": "be2e9d565127a97a5c40b8dc90b4c7e317001e738e240edfaf994f08b2adbc17",
    "verifier.py": "c470ae1fc854465d088157c2ea95e81d9a5ade25fd18122ef224e61cb314b6bc",
    "coverage.py": "af32c777264d094f044727d581fafe90d37b2888f69e68e42ad9499b18244c67",
}.items():
    assert sha256((archive / name).read_bytes()).hexdigest() == digest
sys.path.insert(0, str(archive))
import producer
import verifier


def presentations():
    for outer, binary, triple in product(permutations((1, 2)), permutations((3, 4)), permutations((5, 6, 7))):
        children = {0: outer, 1: binary, 2: triple}
        physical = []
        def walk(s):
            physical.append(s)
            return tuple(walk(c) for c in children.get(s, ()))
        tree = walk(0)
        yield tree, physical


def prepare(physical, child, disjoint, present):
    rows = [15, 10, 7, 8, 10, 2, 1, 4]
    if child == 3:
        rows[3], rows[4] = rows[4], rows[3]
    if disjoint:
        for s in (2, 5, 6, 7):
            rows[s] = 4
    if present:
        rows[1] |= 1
    return [sum(1 << i for i, s in enumerate(physical) if rows[s] & (1 << x)) for x in range(4)]


def run(tree, parent, child, priority, start, target, endpoint, mode):
    observation, trace = {}, []
    def monitor(frame, event, value):
        if frame.f_code.co_name != "support" or frame.f_code.co_filename != producer.__file__:
            return
        caller = frame.f_back
        if caller.f_code is not producer._normalize.__code__ or caller.f_locals["t"] is not tree:
            return
        if frame.f_locals["c"] != parent:
            return
        outer = caller.f_locals
        current = outer["current"]
        if event == "call":
            assert not observation and current == outer["path"][-1]
            assert current[0] & (1 << parent) and not current[0] & (1 << child)
            observation.update(prefix=len(outer["path"]), before=current[:])
        if event == "return":
            observation["captured"] = list(value)
        if (mode, event) in (("early", "call"), ("late", "return")):
            current[0] &= ~(1 << parent)
            observation["imposed"] = current[:]
    prior = sys.getprofile()
    if mode != "ordinary":
        sys.setprofile(monitor)
    try:
        try:
            path = producer.normalize(start, tree, 4, target, order=priority, trace=trace)
            construction = None
        except producer.ConstructionFailure as exc:
            path, construction = exc.path, str(exc)
    finally:
        if mode != "ordinary":
            sys.setprofile(prior)
    if mode != "ordinary":
        assert "captured" in observation
    start_index, end_index = 0, None
    for mark in trace:
        if mark["kind"] == "child_normalization" and mark["child"] == parent:
            end_index = mark["end"]
            break
        if mark["kind"] in ("root_expansion", "child_normalization"):
            start_index = mark["end"]
    if observation:
        assert observation["prefix"] == start_index + 1
    if "imposed" in observation:
        i = observation["prefix"]
        path = path[:i] + [observation["imposed"]] + path[i:]
        start_index += 1
        if end_index is not None:
            end_index += 1
    try:
        verifier.path_check(tree, 4, target, path, start, endpoint)
        verification = None
    except ValueError as exc:
        verification = str(exc)
    first_gain = next((i for i in range(1,len(path)) if
                       (path[i][0] & (1 << child)) and not (path[i-1][0] & (1 << child))), None)
    gains = [i for i in range(start_index + 1, (end_index if end_index is not None else start_index) + 1)
             if (path[i][0] & (1 << child)) and not (path[i-1][0] & (1 << child))]
    repairs = [i for i in range(start_index+1,len(path)) if
               (path[i][0] & (1 << parent)) and not (path[i-1][0] & (1 << parent))]
    return dict(path=path, obs=observation, end=end_index, begin=start_index, gains=gains, first_gain=first_gain,
                repairs=repairs, construction=construction, verification=verification)


def tally(counter, outcome, parent):
    counter["runs"] += 1
    counter["completed_branch"] += outcome["end"] is not None
    counter["verified_paths"] += outcome["verification"] is None and outcome["construction"] is None
    counter["gain_during_branch"] += bool(outcome["gains"])
    counter["gain_anywhere"] += outcome["first_gain"] is not None
    counter["parent_gains_after_visit_start"] += bool(outcome["repairs"])
    counter["restored_before_branch_gain"] += bool(outcome["gains"] and outcome["repairs"] and
                                                    outcome["repairs"][0] < outcome["gains"][0])
    counter["branch_gain_while_parent_lacks_label"] += any(
        not outcome["path"][i][0] & (1 << parent) for i in outcome["gains"])
    for field in ("construction", "verification"):
        if outcome[field] is not None:
            counter[field + ": " + outcome[field]] += 1
    if outcome["obs"]:
        counter["captured_label"] += 0 in outcome["obs"]["captured"]


def main():
    counts, pairs, examples = {}, {}, {}
    for tree, physical in presentations():
        parent = physical.index(1)
        for marked, disjoint in product((4,3),(False,True)):
            child = physical.index(marked)
            domain = "disjoint" if disjoint else "original"
            counter = pairs.setdefault(domain,Counter())
            missing, intact = (prepare(physical,marked,disjoint,flag) for flag in (False,True))
            assert (intact[0] ^ missing[0]) == 1 << parent and intact[1:] == missing[1:]
            target = verifier.profile_check(tree,4,missing)
            assert target == verifier.profile_check(tree,4,intact)
            canonical = verifier.model(tree,target,4)[2]
            for priority in permutations(range(4)):
                endpoint = [canonical[priority.index(j)] for j in range(4)]
                results = {}
                for name, start, mode in [("absent",missing,"ordinary"), ("present",intact,"ordinary")]:
                    results[name] = run(tree,parent,child,priority,start,target,endpoint,mode)
                if not disjoint:
                    for mode in ("sham","early","late"):
                        results[mode] = run(tree,parent,child,priority,intact,target,endpoint,mode)
                    assert results["sham"]["path"] == results["present"]["path"]
                    arms = [results[name] for name in ("early","late")]
                    cut = arms[0]["obs"]["prefix"]
                    assert all(a["obs"]["prefix"] == cut for a in arms)
                    assert arms[0]["path"][:cut+1] == arms[1]["path"][:cut+1]
                    assert arms[0]["path"][:cut] == results["sham"]["path"][:cut]
                    assert arms[0]["obs"]["imposed"] == arms[1]["obs"]["imposed"]
                    diff = arms[0]["obs"]["before"][0] ^ arms[0]["obs"]["imposed"][0]
                    assert diff == 1 << parent and arms[0]["obs"]["before"][1:] == arms[0]["obs"]["imposed"][1:]
                    counter["early_late_same_postloss_table"] += 1
                counter["pairs"] += 1
                a,b = results["absent"],results["present"]
                counter["both_unhooked_verified"] += all(r["verification"] is None and r["construction"] is None for r in (a,b))
                counter["unhooked_same_endpoint"] += a["path"][-1] == b["path"][-1]
                counter["gain_in_visit_only_with_parent_initially_present"] += bool(b["gains"]) and not bool(a["gains"])
                counter["full_path_gain_only_with_parent_initially_present"] += b["first_gain"] is not None and a["first_gain"] is None
                for name, result in results.items():
                    tally(counts.setdefault(domain+"_"+name,Counter()),result,parent)
                typical = priority == (0,1,2,3)
                early_valid = not disjoint and priority == (1,0,2,3) and results["early"]["verification"] is None
                if physical == [0,1,3,4,2,5,6,7] and marked == 4 and (typical or early_valid):
                    key = domain if typical else domain + "_verified_early_loss"
                    examples[key] = dict(physical_at_local_index=physical, target=target, priority=priority,
                        marked_physical=marked, columns_by_label=True, outcomes=results)
    print(json.dumps(dict(counts=counts, paired_controls=pairs, witnesses=examples), sort_keys=True,indent=2))


if __name__ == "__main__":
    main()
