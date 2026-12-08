"""Replay live packet interventions and the separate inherited support-restoration candidate."""
from collections import Counter
from hashlib import sha256
from itertools import permutations, product
from pathlib import Path
import json
import sys

M1, REPAIR = [Path(p).resolve() for p in sys.argv[1:]]
HASHES = {
    M1: {"model.py": "3c01f1f348d1d9bc4a4b4ad6b501d41db24b02e54cfe8cd394eeac80152bbee7",
         "mechanisms.py": "6a54d4fbb6d26b7f07e08e62e42afabaeb45b12995a5686ec25d13942f85dbdb"},
    REPAIR: {"producer.py": "be2e9d565127a97a5c40b8dc90b4c7e317001e738e240edfaf994f08b2adbc17",
             "verifier.py": "c470ae1fc854465d088157c2ea95e81d9a5ade25fd18122ef224e61cb314b6bc",
             "coverage.py": "af32c777264d094f044727d581fafe90d37b2888f69e68e42ad9499b18244c67"},
}
for folder, files in HASHES.items():
    for name, expected in files.items():
        assert sha256((folder / name).read_bytes()).hexdigest() == expected
sys.path[:0] = [str(REPAIR), str(M1)]
import model
import mechanisms
import producer
import verifier

PARENT = (-1, 0, 0, 1, 1, 2, 2, 2)
BASE = (15, 10, 7, 8, 10, 2, 1, 4)


def fixture(child):
    rows = list(BASE)
    if child == 3:
        rows[3],rows[4] = rows[4],rows[3]
    return rows


def row_masks(rows):
    return tuple(sum(1<<x for x in row) for row in rows)


def packet_run(initial, ordering, child, window=None, mode=None):
    site, kid = ordering.index(1), ordering.index(child)
    start = [[x for x in range(4) if initial[s] & (1<<x)] for s in ordering]
    case = {"identity":["M1",{"kind":"packet","q":None},start,[0,1]]}
    eligible = []
    child_reads = []
    calls = Counter()
    injection = []
    def monitor(frame,event,arg):
        code = frame.f_code
        if event == "call" and code.co_filename in (model.__file__,mechanisms.__file__,producer.__file__):
            if code.co_name != "<genexpr>":
                calls[code.co_name] += 1
        if code is not model.Path.toggle.__code__:
            return
        f = frame.f_locals
        route = f["self"]
        assert frame.f_back.f_code is model.Path.packet.__code__
        if event == "call" and f["i"] == kid and f["x"] == 0 and f["add"]:
            child_reads.append({"parent_support":0 in route.last[site], "new_addition":0 not in route.last[kid],
                                "live_marker":1 in route.last[kid],
                                "snapshot_marker":1 in frame.f_back.f_locals["base"][kid]})
        if event != "return" or not f["add"] or len(route.vertices)<2:
            return
        before, after = route.vertices[-2:]
        # A redundant toggle emits no vertex. Match the addressed bit flip to this return.
        if before[f["i"]] == after[f["i"]] or 0 not in after[site] or 0 in after[kid]:
            return
        eligible.append(row_masks(after))
        if len(eligible) != window:
            return
        injection.append(f["i"])
        if mode == "prune":
            route.toggle(site,0,False)
        elif mode == "marker":
            route.toggle(kid,1,False)
    previous = sys.getprofile()
    try:
        sys.setprofile(monitor)
        result = mechanisms.produce(case)
    finally:
        sys.setprofile(previous)
    if window is None:
        assert result == mechanisms.produce(case)
    else:
        assert len(injection) == 1
    assert len(child_reads) <= 1 and calls["packet"] == 1
    return [row_masks(v) for v in result["path"]], eligible, next(iter(child_reads),None), calls


def packet_test():
    counts = Counter()
    seen = set()
    examples = {}
    for tail in permutations(range(1,8)):
        order = (0,)+tail
        if any(order.index(PARENT[s]) >= order.index(s) for s in tail):
            continue
        for child in (4,3):
            initial = fixture(child)
            path, eligible, read, calls = packet_run(initial,order,child)
            seen.update(calls)
            assert read == dict(parent_support=True,new_addition=True,live_marker=True,snapshot_marker=True)
            counts["presentations"] += 1
            for num in range(1,len(eligible)+1):
                counts["eligible_windows"] += 1
                for mode in ("sham","prune","marker"):
                    observed, _, report, calls = packet_run(initial,order,child,num,mode)
                    seen.update(calls)
                    counts[mode+"_normalizer_calls"] += calls["normalize"]
                    counts[mode+"_child_additions"] += int(bool(report and report["new_addition"]))
                    counts[mode+"_parent_supported_before_child"] += int(bool(report and report["parent_support"]))
                    counts[mode+"_live_marker_before_child"] += int(bool(report and report["live_marker"]))
                    if report:
                        assert report["snapshot_marker"]
                    if mode == "sham":
                        assert observed == path
                    if mode == "prune":
                        pos = order.index(1)
                        mismatch = observed[-1][order.index(child)] & 1 and not observed[-1][pos] & 1
                        counts["prune_orphan_at_packet_return"] += bool(mismatch)
                        # Exploratory control after the first sweep. Compare the baseline
                        # entry to the same table reached during the actual live intervention.
                        idx = path.index(eligible[num-1])
                        assert observed[:idx+1] == path[:idx+1]
                        if observed[idx+1] == path[0]:
                            counts["post_prune_identical_to_fresh_input"] += 1
                            counts["same_input_different_return"] += observed[-1] != path[-1]
                    if order == tuple(range(8)) and child == 4 and num == 1:
                        examples[mode] = {"reads_before_child":report,"stock_calls":dict(calls),
                                          "path":observed}
    return {"counts":dict(counts),"stock_function_names":sorted(seen),"witnesses":examples}


def native_orders():
    for outer,binary,ternary in product(permutations((1,2)),permutations((3,4)),permutations((5,6,7))):
        kids = {0:outer,1:binary,2:ternary}
        physical = []
        def visit(site):
            physical.append(site)
            return tuple(visit(c) for c in kids.get(site,()))
        tree = visit(0)
        yield tree,physical


def as_columns(rows,physical):
    return [sum(1<<i for i,s in enumerate(physical) if rows[s] & (1<<x)) for x in range(4)]


def trajectory(tree,physical,rows,priority,target):
    start = as_columns(rows,physical)
    trace = []
    try:
        path = producer.normalize(start,tree,4,target,order=priority,trace=trace)
    except producer.ConstructionFailure as error:
        return None, "construction: " + str(error), trace
    canonical = verifier.model(tree,target,4)[2]
    endpoint = [canonical[priority.index(x)] for x in range(4)]
    try:
        verifier.path_check(tree,4,target,path,start,endpoint)
    except ValueError as error:
        return None, "verification: " + str(error), trace
    return path, None, trace


def edits(path,physical):
    result = []
    for a,b in zip(path,path[1:]):
        label, = [k for k in range(4) if a[k] != b[k]]
        bit = a[label]^b[label]
        assert bit.bit_count() == 1
        result.append((physical[bit.bit_length()-1],label,bool(b[label]&bit)))
    return result


def spontaneous(sequence,child):
    # Count a restoration only when followed by a genuine gain at the marked leaf.
    dropped = restored = False
    for edit in sequence:
        if edit == (1,0,False):
            dropped, restored = True, False
        elif edit == (1,0,True) and dropped:
            restored = True
        elif edit == (child,0,True) and restored:
            return True
    return False


def candidate_test():
    counts = Counter()
    failures = Counter()
    physical_profiles = set()
    witnesses = {}
    for tree,physical in native_orders():
        for child,offsite in product((4,3),(False,True)):
            missing = fixture(child)
            if offsite:
                missing[5] |= 1
            intact = missing.copy()
            intact[1] |= 1
            target = verifier.profile_check(tree,4,as_columns(missing,physical))
            assert target == verifier.profile_check(tree,4,as_columns(intact,physical))
            internal = [physical[i] for i in verifier.topology(tree)[2]]
            physical_profiles.add(tuple(dict(zip(internal,target))[s] for s in (0,1,2)))
            for priority in permutations(range(4)):
                counts["paired_presentations"] += 1
                a, aerr, ta = trajectory(tree,physical,missing,priority,target)
                b, berr, tb = trajectory(tree,physical,intact,priority,target)
                if aerr or berr:
                    failures[str((aerr,berr))] += 1
                    continue
                counts["verified_pairs"] += 1
                left,right = edits(a,physical),edits(b,physical)
                restore = (1,0,True)
                child_gain = (child,0,True)
                pos = left.index(restore) if restore in left else None
                gain = left.index(child_gain) if child_gain in left else None
                counts["missing_arm_actual_child_gain"] += gain is not None
                counts["missing_arm_parent_restored_before_child_gain"] += pos is not None and gain is not None and pos < gain
                phase = next(e for e in ta if e["kind"] == "root_expansion")
                counts["first_restoration_in_root_expansion"] += pos is not None and pos < phase["end"]
                equal_after = pos is not None and left[:pos]+left[pos+1:] == right and a[pos+1:] == b[pos:]
                counts["paired_paths_differ_only_by_restoration_edit"] += equal_after
                counts["intact_arm_later_loss_restore_child_gain"] += spontaneous(right,child)
                if not witnesses or (spontaneous(right,child) and "internal_sequence" not in witnesses):
                    name = "comparison" if not witnesses else "internal_sequence"
                    witnesses[name] = {"marked_child":child,"offsite_written":offsite,"physical":physical,
                                       "priority":priority,"target":target,"missing_start":missing,
                                       "intact_start":intact,"missing_steps":left,"intact_steps":right,
                                       "restoration_edit_one_based":None if pos is None else pos+1,
                                       "first_child_gain_one_based":None if gain is None else gain+1,
                                       "root_expansion_end":phase["end"]}
    return {"counts":dict(counts),"failures":dict(failures),"profiles_by_physical_parent":sorted(physical_profiles),
            "witnesses":witnesses}


if __name__ == "__main__":
    print(json.dumps({"m1":packet_test(),"v1652":candidate_test()},indent=2,sort_keys=True))
