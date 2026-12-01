"""Run the stock v16.53 normalizer and decode its own root path and tip writes."""
import hashlib
import itertools
import json
import sys
from collections import Counter, defaultdict
from pathlib import Path

src = Path(sys.argv[1]).resolve()
digests = {
    "producer": "c134d1de7b9e16495a07ab2dc1e7a1ed3b4e7bc4661776ca20961e606732d4a8",
    "cover": "f670588f01946b0d7ed8b00ada88a3f490c929128187b8ecd6f6ae712d3f8d81",
    "feasibility": "18c4757d7c01e610966f6f38babf1c555efd3d8b0579e655092d1eb9ad5fe015",
    "verifier": "846cf7d286d48634ed869aef9ca94631b5c1ae54d62a6e5412e07add2be4e54a",
    "coverage": "fc3b98a3ca9d2932bc08597bc200ad2aa2f0aea15da2a4f247683342f4827068",
}
for name, sha in digests.items():
    assert hashlib.sha256((src / (name + ".py")).read_bytes()).hexdigest() == sha
sys.path.insert(0, str(src))
import producer as stock
import verifier

B, C, D, E = range(4)
TREE = ((), (), ())
TARGET = [3, 1]


def support(table, v):
    return frozenset(j for j, z in enumerate(table) if z >> v & 1)


def encoded(rows):
    return [sum(1 << v for v, row in enumerate(rows) if j in row) for j in range(4)]


def edit(a, b):
    changes = [(j, (x ^ y).bit_length() - 1, "+" if y > x else "-")
               for j, (x, y) in enumerate(zip(a,b)) if x != y]
    assert len(changes) == 1
    return changes[0]


def observe(raw, tree, order):
    capture = {}
    def profile(frame, event, arg):
        if event == "call" and frame.f_code is stock.lift_root_path.__code__:
            assert not capture
            caller = frame.f_back.f_locals
            capture.update(start=len(caller["path"])-1, roots=frame.f_locals["root_path"])
    prior = sys.getprofile()
    try:
        sys.setprofile(profile)
        path = stock.normalize(raw, tree, 4, TARGET, order)
    finally:
        sys.setprofile(prior)
    return path, capture


def analyzed_steps(path, capture, children):
    cursor = capture["start"]
    roots = capture["roots"]
    assert [support(path[cursor], v) for v in children] == roots[0]
    for a, b in zip(roots, roots[1:]):
        start = cursor
        while True:
            cursor += 1
            role, v, sign = edit(path[cursor-1], path[cursor])
            if v in children:
                break
        assert [support(path[cursor], v) for v in children] == b
        assert b != a
        yield start, cursor, role, v, sign


counts = Counter()
firsts, ends, details = Counter(), Counter(), Counter()
examples, raw_pairs, sibling_pairs = {}, defaultdict(dict), defaultdict(dict)
CONTROL = ("spare drop", "used drop")
for layout in itertools.permutations("RSDE"):
    tree = tuple(TREE if tag == "R" else () for tag in layout)
    nodes, _, _ = verifier.topology(tree)
    children = nodes[0]
    r = children[layout.index("R")]
    tips = nodes[r]
    locked_rows = [set(range(4))] + [set() for _ in range(7)]
    for v, tag in zip(children, layout):
        locked_rows[v] = {"R": {B,C}, "S": {B}, "D": {D}, "E": {E}}[tag]
    for v in tips:
        locked_rows[v] = {C}
    lock = encoded(locked_rows)
    for order in itertools.permutations(range(4)):
        for prep in (None, *tips):
            raw = lock[:]
            if prep is not None:
                raw[B] |= 1 << prep
            path, capture = observe(raw, tree, order)
            end = encoded([set(order[j] for j in support(verifier.model(tree,TARGET,4)[2], v))
                           for v in range(8)])
            verifier.path_check(tree,4,TARGET,path,raw,end)
            counts["verified_calls"] += 1
            steps = list(analyzed_steps(path,capture,children))
            hits = [i for i,x in enumerate(path) if x == lock]
            counts["lock_visits"] += len(hits)
            counts["returns_after_an_edit"] += sum(i > 0 for i in hits)
            if not hits:
                counts["never_reaches_lock"] += 1
                continue
            counts["calls_reaching_lock"] += 1
            counts["calls_first_reaching_from_nonlocked_input"] += prep is not None
            t = hits[0]
            final = next(iter(support(end,tips[0])))
            assert all(support(end,v) == {final} for v in tips)
            ends[str(final)] += 1
            later = [s for s in steps if s[0] >= t and s[3] == r and s[4] == "-"]
            if not later:
                firsts["no subsequent drop"] += 1
                continue
            start, stop, x, _, _ = later[0]
            initial = path[start]
            before = support(initial,r)
            tip_rows = [support(initial,v) for v in tips]
            assert all(row == tip_rows[0] and len(row)==1 for row in tip_rows)
            prev, = tip_rows[0]
            writes = [edit(a,b) for a,b in zip(path[start:stop-1],path[start+1:stop])]
            if x == prev:
                additions = [(j,v) for j,v,sign in writes if sign == "+"]
                removals = [(j,v) for j,v,sign in writes if sign == "-"]
                assert len(writes) == 6 and {v for _,v in additions} == set(tips)
                assert set(removals) == {(prev,v) for v in tips}
                new, = {j for j,_ in additions}
                assert new in before - {prev}
                assert [z[2] for z in writes] == ["+"]*3 + ["-"]*3
                kind = "used drop"
            else:
                assert not writes
                new, kind = prev, "spare drop"
            exact = (before == {B,C} and prev == C)
            firsts[kind] += 1
            details[f"{kind} | dropped {x} | root size {len(before)} | prior {prev} | new {new}"] += 1
            if not exact:
                continue
            counts["first_drop_at_exact_local_lock"] += 1
            counts["first_drop_at_exact_complete_lock"] += initial == lock
            stable = all(support(state,v) == {new} for state in path[stop:] for v in tips)
            tag = f"{kind};whole={initial==lock};proper={prep is not None};stable={stable}"
            counts[tag] += 1
            example = dict(layout="".join(layout), order=order, extra_b_tip=prep,
                           start_table=raw, first_lock=t, step_start=start, step_end=stop,
                           lock_table=lock, before=initial, tip_sites=tips, dropped=x,
                           tip_edits=writes, after=path[stop], final=end,
                           final_tip_role=final, stable_after_step=stable)
            examples.setdefault(tag,example)
            key = (tuple(raw),tuple(layout))
            raw_pairs[key].setdefault(kind,example)
            key = (tuple(order),r,prep)
            sibling_pairs[key].setdefault(kind,example)

def contrast(groups):
    matched = [v for v in groups.values() if all(k in v for k in CONTROL)]
    return dict(groups_with_both=len(matched),example=matched[0] if matched else None)

print(json.dumps(dict(digests=digests,counts=counts,first_drops=firsts,
                      first_drop_details=details,final_tip_roles_for_lock_hits=ends,
                      witnesses=examples,same_table_and_tree=contrast(raw_pairs),
                      same_order_receiver_and_tree_shape=contrast(sibling_pairs)),
                 indent=2,sort_keys=True))
