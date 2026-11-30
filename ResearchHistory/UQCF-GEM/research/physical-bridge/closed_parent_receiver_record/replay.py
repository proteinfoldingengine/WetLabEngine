"""Check lifted M6 parent paths and test the v16.53 reader on returned stars."""
from collections import Counter, defaultdict
from itertools import permutations
from math import comb
from pathlib import Path
import json
import sys

DEMOS = Path(__file__).resolve().parents[3] / "demos"
sys.path.insert(0, str(DEMOS / "v16.54-parent-support-connectivity"))
import mechanisms
import universe
import verifier

sys.path.insert(0, str(DEMOS / "v16.53-four-child-boundary"))
import producer as recursive


def local_read(parent, children, order=None):
    """Preserve each incident site, using the parent's own labels as coordinates."""
    palette = tuple(sorted(parent) if order is None else order)
    assert set(palette) == set(parent)
    tree = tuple(() for _ in children)
    rows = (parent, *children)
    masks = [sum(1 << i for i, row in enumerate(rows) if x in row) for x in palette]
    rank = verifier.covering_number(children)
    path = recursive.normalize(masks, tree, len(palette), [rank])
    decoded = [[sorted(palette[j] for j, mask in enumerate(frame) if mask & (1 << i))
                for i in range(len(rows))] for frame in path]
    # Independently check single additions/deletions in the local coordinate system,
    # including nonconsecutive physical labels.
    indexed = [[[j for j, mask in enumerate(frame) if mask & (1 << i)]
                for i in range(len(rows))] for frame in path]
    assert not verifier.verify_nested(indexed, [list(range(1, len(rows)))] + [[] for _ in children],
                                      {0: rank}, len(palette))
    assert decoded[0] == [sorted(row) for row in rows]
    assert decoded[-1] == [sorted(parent)] + [[x] for x in palette[:len(children)]]
    return decoded


def star_assignment(frame, leaves):
    assert all(len(frame[i]) == 1 for i in leaves)
    values = tuple(frame[i][0] for i in leaves)
    assert len(set(values)) == len(values)
    return values


def verify_and_extract(case):
    """Predict all nested frames directly from the parent's membership edits."""
    record = mechanisms.produce(case)
    assert not verifier.verify_record(case, record)
    parent_case = {"identity": ["M6", dict(case["identity"][1], kind="guards"),
                                *case["identity"][2:]]}
    assert record["facts"]["parent_record"] == mechanisms.produce(parent_case)
    assert not verifier.verify_record(parent_case, record["facts"]["parent_record"])
    path, frames, nodes = record["path"], record["nested_path"], record["nodes"]
    bounds = record["facts"]["parent_boundaries"]
    local = [[] for _ in nodes[0]]
    state = [set(row) for row in frames[0]]
    t = 0

    def check():
        nonlocal t
        t += 1
        assert state == [set(row) for row in frames[t]]

    for step, (pre, post) in enumerate(zip(path, path[1:]), 1):
        changed = [(i, x) for i, (u, v) in enumerate(zip(pre, post)) for x in set(u) ^ set(v)]
        (i, x), = changed
        node = nodes[0][i]
        leaves = nodes[node]
        current = tuple(next(iter(state[leaf])) for leaf in leaves)
        assert len(set(current)) == len(leaves) and set(current) <= state[node]
        remove = x in state[node]
        spare, location = None, None
        available = sorted(state[node] - set(current))
        if remove and x in current:
            spare = available[0]
            location = leaves[current.index(x)]
            state[location].add(spare)
            check()
            state[location].remove(x)
            check()
        state[node].symmetric_difference_update({x})
        check()
        assert t == bounds[step]
        local[i].append(dict(step=step, before=pre[i], after=post[i], children=list(current),
                             label=x, remove=remove, available=available, spare=spare, location=location))
    assert t == len(frames)-1
    return record, local


def perm_controls(record, parent_index):
    """Count branch activity for every local presentation of the same physical states."""
    node = record["nodes"][0][parent_index]
    leaves = record["nodes"][node]
    start, end = record["nested_path"][0], record["nested_path"][-1]
    assert start[node] == end[node]
    counts = Counter()
    for ordered in permutations(leaves):
        for palette in permutations(start[node]):
            cold, warm = (local_read(frame[node], [frame[v] for v in ordered], palette)
                          for frame in (start, end))
            assert cold[-1] == warm[-1]
            flags = tuple(len(p) > 1 for p in (cold, warm))
            counts[["both_idle", "warm_only", "cold_only", "both_active"][2 * flags[0] + flags[1]]] += 1
    return dict(sorted(counts.items()))


def compare(h, q, shift, reverse):
    r = 2 * comb(h + q - 2, h)
    case = universe.guard_case(h, q, r, shift, reverse, "M9")
    record, words = verify_and_extract(case)
    nodes = record["nodes"]
    start, end = record["nested_path"][0], record["nested_path"][-1]
    closed = record["path"][0] == record["path"][-1]
    counts = Counter(cases=1, global_parent_closed=int(closed))
    contacts, branch_changes, inside = [], [], []
    for i, node in enumerate(nodes[0]):
        leaves = nodes[node]
        initial = star_assignment(start, leaves)
        final = star_assignment(end, leaves)
        cold = local_read(start[node], [start[v] for v in leaves])
        warm = local_read(end[node], [end[v] for v in leaves])
        assert len(cold) == 1
        assert len(local_read(warm[-1][0], warm[-1][1:])) == 1
        counts["initial_stars_idle"] += 1
        counts["returned_stars_active"] += len(warm) > 1
        if start[node] == end[node] and initial != final:
            counts["returned_parent_changed_children"] += 1
            counts["returned_tight_parent_changed_children"] += len(start[node]) == h
            counts["returned_parent_child_set_changed"] += set(initial) != set(final)
            if closed:
                branch_changes.append(dict(row=i, node=node, leaves=leaves, parent=end[node],
                                           initial=initial, final=final, reader_edits=len(warm)-1))
        # Compare true returns to the same tight local support within an uninterrupted caller.
        seen = {}
        for event in words[i]:
            parent = tuple(event["before"])
            if len(parent) == h:
                previous = seen.get(parent)
                if previous is not None and previous["children"] != event["children"]:
                    inside.append(dict(row=i, earlier=previous, later=event))
                seen[parent] = event
            if event["spare"] is not None and len(event["available"]) == 1:
                contacts.append((i, tuple(initial), event))
    counts["tight_internal_revisits_with_permutation"] = len(inside)
    label = [h, q, shift, reverse]
    closed_witness = None
    if closed:
        counts["global_closed_changed_children"] = bool(branch_changes)
        closed_witness = dict(case=label, changed=branch_changes,
                              parent_steps=len(record["path"])-1, nested_steps=len(record["nested_path"])-1)
    details = None
    if label == [2, 3, 0, 0]:
        node = nodes[0][4]
        leaves = nodes[node]
        details = dict(row=4, node=node, leaves=leaves, local_steps=words[4],
                       cold=local_read(start[node], [start[v] for v in leaves]),
                       warm=local_read(end[node], [end[v] for v in leaves]),
                       order_controls=perm_controls(record, 4))
        fresh = mechanisms.produce(case)
        assert fresh == record
        details["fresh_entry_restarts_at_initial_children"] = True
    return counts, closed_witness, details, contacts, inside


def main():
    panel, registered, closed = Counter(), Counter(), []
    candidates = defaultdict(list)
    representative = None
    internal_witness = None
    best = None
    for h, q in ((2, 3), (2, 4), (3, 3), (3, 4)):
        r = 2 * comb(h + q - 2, h)
        for shift in range(r):
            for rev in (0, 1):
                counts, loop, detail, contacts, inside = compare(h, q, shift, rev)
                panel.update(counts)
                if (shift, rev) == (1, 1):
                    registered.update(counts)
                    if inside and internal_witness is None:
                        internal_witness = dict(case=[h,q,shift,rev], **inside[0])
                if detail:
                    representative = detail
                if loop:
                    closed.append(loop)
                for row, initial, event in contacts:
                    # Same physical receiving leaf, same removed label and equal prior assignment.
                    key = (h, q, row, initial, event["label"], event["location"], tuple(event["children"]))
                    for old_shift, old_rev, other in candidates[key]:
                        if (shift, rev) == (old_shift, old_rev) or other["spare"] == event["spare"]:
                            continue
                        pair = sorted([(old_shift, old_rev, other), (shift, rev, event)],
                                      key=lambda a: (a[:2] != (1,1), a[:2]))
                        score = (pair[0][:2] != (1,1), pair[0][0] != pair[1][0],
                                 max(x[2]["step"] for x in pair), h, q, row)
                        if best is None or score < best[0]:
                            best = (score, dict(h=h, q=q, row=row, initial_children=initial,
                                               arms=[dict(shift=s, reversal=v, **e) for s,v,e in pair]))
                    candidates[key].append((shift, rev, event))
    assert len(closed) == 4
    return dict(panel=dict(panel), registered_m9=dict(registered), globally_closed_actions=closed,
                width_two_reader=representative, differing_sole_spares=best[1] if best else None,
                registered_internal_tight_revisit=internal_witness)


if __name__ == "__main__":
    print(json.dumps(main(), sort_keys=True, indent=2))
