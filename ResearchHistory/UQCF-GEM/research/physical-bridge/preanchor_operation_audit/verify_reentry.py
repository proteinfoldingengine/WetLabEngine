"""Uninstrumented stock replay; recover its two calls by exact composition."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent / "stock/v53"))
import producer as p
import verifier as v

TREE = (p.T, p.L, p.L, p.L)
Q = [2, 2]
K = 3
NODES = p.layout(TREE)
SITES = p.vertices(NODES, 1)


def holding(state, site):
    return {j for j, mask in enumerate(state) if mask & (1 << site)}


def child_run(state):
    labels = sorted(holding(state, 1))
    raw = [sum(1 << i for i, site in enumerate(SITES) if state[j] & (1 << site)) for j in labels]
    # The stock trace is a return-side cross-check; it supplies no decision.
    trace = []
    path = p.normalize(raw, p.T, len(labels), [2], trace=trace)
    assert path == p.normalize(raw, p.T, len(labels), [2])
    physical = []
    region = sum(1 << site for site in SITES)
    for step in path:
        full = [mask & ~region for mask in state]
        for mask, label in zip(step, labels):
            full[label] |= sum(1 << site for i, site in enumerate(SITES) if mask & (1 << i))
        physical.append(full)
    anchor = trace[0]
    return physical, dict(label=labels[anchor["label"]],
                          pair=[NODES[1][i] for i in anchor["pair"]], palette=labels)


def intermediate_lift(state):
    order = list(range(K))
    _, _, widths = p.data(TREE, Q)
    children = NODES[0]
    roots = [holding(state, c) for c in children]
    goals = p.palettes(order, [widths[c] for c in children], Q[0])
    steps = [[row.copy() for row in roots]]
    for add in (True, False):
        for i, row in enumerate(roots):
            for label in order:
                if add and label not in row:
                    row.add(label)
                elif not add and label not in goals[i]:
                    row.remove(label)
                else:
                    continue
                steps.append([s.copy() for s in roots])
    return p.lift_root_path(state, TREE, Q, steps, order, [])


def run(start, site):
    whole = p.normalize(start, TREE, K, Q)
    endpoint = v.model(TREE, Q, K)[2]
    peak = v.path_check(TREE, K, Q, whole, start, endpoint)
    first, first_anchor = child_run(start)
    lift = intermediate_lift(first[-1])
    second, second_anchor = child_run(lift[-1])
    assert whole == first + lift[1:] + second[1:]
    entry_index = len(first) + len(lift) - 2
    before, after = whole[1:3]
    label = 1
    bit = 1 << site
    assert site in NODES[1] and not NODES[site]
    assert before[label] & bit and after[label] == before[label] & ~bit
    assert all(a == b for j, (a,b) in enumerate(zip(before,after)) if j != label)
    assert all(not s[label] & bit for s in whole[2:entry_index+1])
    actual = second[0]
    restored = actual[:]
    restored[label] |= bit
    restored_ranks = v.profile_check(TREE, K, restored)
    out = dict(start=start, end=whole[-1], total_edits=len(whole)-1, verified_peak=peak,
               cut=dict(frame=2, site=site, label=label, before=before, after=after),
               first_anchor=first_anchor, second_anchor=second_anchor,
               second_entry_frame=entry_index, second_entry=actual,
               actual_second_edits=len(second)-1, restoration=restored,
               restored_rank=restored_ranks)
    if restored_ranks == Q:
        control, choice = child_run(restored)
        assert v.path_check(TREE, K, Q, control, restored, endpoint) <= 1
        assert second == [endpoint] and len(control) == 4
        assert choice["pair"] != second_anchor["pair"]
        assert choice["label"] == label and second_anchor["label"] != label
        assert control[-1] == whole[-1]
        out.update(restored_anchor=choice, restored_path=control)
    else:
        try:
            child_run(restored)
        except p.ConstructionFailure as e:
            assert len(e.path) == 1 and str(e) == "recursive call requires exact parent"
            out.update(restoration_error=str(e))
        else:
            raise AssertionError("restored inexact start went through")
    return out


if __name__ == "__main__":
    print(json.dumps({"published":run([1,111,147],3),
                      "matched_exact_stop":run([19,111,131],2)}, indent=2, sort_keys=True))
