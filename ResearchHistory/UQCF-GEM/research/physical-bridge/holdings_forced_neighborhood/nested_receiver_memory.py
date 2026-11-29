"""Replay a source loss, keep its Boolean out of the worker inputs, and test receiver memory."""
from collections import Counter, deque
from dataclasses import dataclass
from functools import lru_cache
from importlib.util import module_from_spec, spec_from_file_location
from itertools import permutations, product
import json
from unittest.mock import patch

from fork_liveness import accepted_losses
from replay import DEMOS, atom_verifier, producer, verifier
from two_sided_receiver import columns, holdings
from write import case, clone_verifier, produce, tau


@dataclass(frozen=True)
class Tree:
    names: tuple
    parents: tuple
    shape: tuple
    guards: int


def tree(guards=3, order=None, tips=("S", "W", "V"), flips=()):
    """With zero guards, collapse the top root and use the three source tips."""
    groups = {"P": tips}
    for number in range(guards):
        pair = ("a", "b") if number not in flips else ("b", "a")
        groups[f"G{number}"] = tuple(f"G{number}{side}" for side in pair)
    if guards:
        groups["R"] = tuple(order or groups)
    names, parents = [], []

    def visit(name, parent):
        site = len(names)
        names.append(name)
        parents.append(parent)
        return tuple(visit(kid, site) for kid in groups.get(name, ()))

    shape = visit("R" if guards else "P", -1)
    return Tree(tuple(names), tuple(parents), shape, guards)


@lru_cache(None)
def as_set(mask):
    return frozenset(x for x in (0, 1) if mask & (1 << x))


def masks(rows):
    return tuple(sum(1 << x for x in row) for row in rows)


def views(state):
    return columns(tuple(map(as_set, state)))


def prepare(t):
    def mask(name):
        if name in ("W", "V") or name.endswith("a"):
            return 1
        if name.endswith("b"):
            return 2
        return 3
    return tuple(map(mask, t.names))


def raw(state, palette):
    return [sum(1 << i for i, row in enumerate(state) if row & (1 << x)) for x in palette]


def from_raw(frame, size, palette):
    return tuple(sum(1 << x for x, col in zip(palette, frame) if col & (1 << i))
                 for i in range(size))


def profile(t, state):
    return verifier.profile_check(t.shape, 2, raw(state, (0, 1)))


def normalize(t, state, palette=(0, 1)):
    start = raw(state, palette)
    targets = verifier.profile_check(t.shape, 2, start)
    goal = verifier.model(t.shape, targets, 2)[2]
    path = producer.normalize(start, t.shape, 2, targets)
    verifier.path_check(t.shape, 2, targets, path, start, goal)
    return [from_raw(frame, len(state), palette) for frame in path]


def withdraw(t, state):
    return accepted_losses(tuple(map(as_set, state)), t.parents)


def after(t, receipt):
    return masks(holdings(receipt["after"], len(t.names)))


def source(t, removed):
    rec = withdraw(t, prepare(t))[t.names.index("S"), removed]
    assert atom_verifier.verify_atomic(rec) == (rec["delta_h"], rec["trigger"])
    assert rec["trigger"] == (removed == 0)
    return rec


def clone(t, state, u, v):
    rows = [sorted(as_set(row)) for row in state]
    request = case("M4", "clone_sequence", 2, [1] * len(rows), tau(rows), rows,
                   {"operations": [[u, v]]})
    record = produce(request)
    if record["status"] == "REFUSED":
        assert record["path"] == [rows]
        assert not any(u in row and v not in row for row in rows)
        assert clone_verifier.verify_record(request, record) == ["unjustified sufficient-condition refusal"]
        return state, {"stationary producer refusal"}, []
    assert record["status"] == "PASS"
    assert not clone_verifier.verify_record(request, record)
    nodes, targets, _ = producer.data(t.shape, profile(t, state))
    issues = clone_verifier.verify_nested(record["path"], nodes, targets, 2)
    endpoint = masks(record["path"][-1])
    # Individual child-cover numbers remain defined on a rejected endpoint.
    changed = []
    for parent, q in targets.items():
        children = [as_set(endpoint[c]) for c in nodes[parent]]
        new = 1 if set.intersection(*map(set, children)) else 2
        if q != new:
            changed.append(t.names[parent])
    return endpoint, set(issues), changed


def readout(t, state):
    return {
        "P_width": state[t.names.index("P")].bit_count(),
        "S": sorted(as_set(state[t.names.index("S")])),
        "W": sorted(as_set(state[t.names.index("W")])),
        "V": sorted(as_set(state[t.names.index("V")])),
    }


def transitions(t, state, require_nested=True):
    edges = {"normalize": normalize(t, state)[-1]}
    for (i, x), receipt in withdraw(t, state).items():
        edges[f"withdraw {x} at {t.names[i]}"] = after(t, receipt)
    for u, v in ((0, 1), (1, 0)):
        endpoint, issues, changed = clone(t, state, u, v)
        if t.guards == 3 and require_nested:
            assert len([name for name in changed if name.startswith("G")]) >= 2
            assert "global native deviation exceeds one" in issues
        if "stationary producer refusal" not in issues and (not require_nested or not issues):
            edges[f"clone {u} toward {v}"] = endpoint
    return edges


def graph(t, start):
    paths = {start: []}
    queue = deque([start])
    while queue:
        state = queue.popleft()
        for command, end in transitions(t, state).items():
            if end not in paths:
                paths[end] = paths[state] + [command]
                queue.append(end)
    return paths


def fixed_presentation():
    t = tree()
    arms = []
    reachable = []
    for removed in (1, 0):
        rec = source(t, removed)
        start = after(t, rec)
        seen = graph(t, start)
        reachable.append(set(seen))
        end = normalize(t, start)[-1]
        assert {start, end} == set(seen)
        assert set(transitions(t, start).values()) == {end}
        assert set(transitions(t, end).values()) == {end}
        assert readout(t, end)["P_width"] == 1 + int(rec["trigger"])
        assert readout(t, end)["S"] == [0] and readout(t, end)["V"] == [0]
        assert readout(t, end)["W"] == [int(rec["trigger"])]
        arms.append(dict(removed=removed, trigger=rec["trigger"], global_height_change=rec["delta_h"],
                         parent_cover=[rec["tau_before"], rec["tau_after"]],
                         before_next_call=readout(t, start), after_next_call=readout(t, end),
                         admitted_first_requests=sorted(transitions(t, start)),
                         admitted_later_requests=sorted(transitions(t, end)),
                         reachable_boundary_tables=len(seen)))
    assert not (reachable[0] & reachable[1])
    assert all(a["global_height_change"] == 0 for a in arms)
    return arms


def common_prior(t):
    initial = prepare(t)
    choices = transitions(t, initial)
    assert set(choices) == {"normalize", "withdraw 0 at S", "withdraw 1 at S"}
    common_sites = set(t.names)
    results = []
    for command, state in choices.items():
        changed = {name for name, x, y in zip(t.names, initial, state) if x != y}
        common_sites &= changed
        assert readout(t, state)["S"] in ([0], [1])
        bit = command == "withdraw 0 at S"
        seconds = transitions(t, state)
        later = {readout(t, row)["P_width"] for row in seconds.values()}
        assert later == {1 + int(bit)}
        for row in seconds.values():
            assert all(readout(t, z)["P_width"] == 1 + int(bit) for z in graph(t, row))
        results.append(dict(first=command, source_after=readout(t, state)["S"],
                            parent_width_after_first=readout(t, state)["P_width"],
                            any_second_parent_width=later.pop(), second_choices=sorted(seconds)))
    assert common_sites == {"S"}
    return results


def order_controls():
    branches = ("P", "G0", "G1", "G2")
    counts = {False: Counter(), True: Counter()}
    flips = [tuple(i for i in range(3) if mask & (1 << i)) for mask in range(8)]
    settings = list(product(permutations(branches), permutations(("S", "W", "V")),
                            ((0, 1), (1, 0)), flips))
    local_differences = Counter()
    for order, tips, palette, flips in settings:
        t = tree(3, order, tips, flips)
        ends = []
        for removed in (1, 0):
            rec = source(t, removed)
            start = after(t, rec)
            end = normalize(t, start, palette)[-1]
            info = readout(t, end)
            ends.append(info)
            assert info["P_width"] == int(rec["trigger"]) + 1
            assert not withdraw(t, end)
            for u, v in ((0, 1), (1, 0)):
                _, issues, changed = clone(t, end, u, v)
                assert len([name for name in changed if name.startswith("G")]) >= 2
                assert "global native deviation exceeds one" in issues
            counts[rec["trigger"]][str(info["P_width"])] += 1
        local_differences.update([next(name for name in ("S", "W", "V") if ends[0][name] != ends[1][name])])
        assert sum(ends[0][site] != ends[1][site] for site in ("S", "W", "V")) == 1
    return dict(presentations=len(settings), physical_singleton_that_differs=dict(local_differences),
                parent_width_counts={str(bit): dict(c) for bit, c in counts.items()})


def fewer_forks():
    out = []
    for guards in range(4):
        t = tree(guards)
        for removed in (0, 1):
            start = after(t, source(t, removed))
            for when, state in (("post-cut", start), ("canonical", normalize(t, start)[-1])):
                for u, v in ((0, 1), (1, 0)):
                    end, issues, changed = clone(t, state, u, v)
                    out.append(dict(guards=guards, removed=removed, at=when, u=u,
                                    missing_nested_checks=sorted(issues), ranks_changed=changed,
                                    changed_holdings=end != state))
    return out


def interruption():
    t = tree()
    checked = []
    for removed in (1, 0):
        path = normalize(t, after(t, source(t, removed)))
        assert path[1] == prepare(t)
        changed, = [i for i, (a, b) in enumerate(zip(path[1], path[2])) if a != b]
        assert t.names[changed] == ("W" if removed == 1 else "S")
        fresh = normalize(t, path[1])
        later = normalize(t, path[-1])
        seen_widths = sorted({readout(t, state)["P_width"] for state in later})
        checked.append(dict(removed=removed, edits=len(path) - 1,
                            common_complete_frame_at=1, common_frame_equals_uncut_prior=True,
                            next_edit_site=t.names[changed], next_edit_before=sorted(as_set(path[1][changed])),
                            next_edit_after=sorted(as_set(path[2][changed])),
                            uninterrupted=readout(t, path[-1]), restarted=readout(t, fresh[-1]),
                            widths_during_repeat=seen_widths))
    assert checked[0]["restarted"] == checked[1]["restarted"] == checked[0]["uninterrupted"]
    assert checked[1]["uninterrupted"] != checked[1]["restarted"]
    assert checked[0]["widths_during_repeat"] == [1, 2]
    return checked


def unknown_topology():
    t = tree()
    state = prepare(t)
    source_index = t.names.index("S")
    candidates = []
    for destination, mask in enumerate(state):
        if destination == 0 or mask != 3:
            continue
        relabel = list(range(len(state)))
        relabel[destination], relabel[source_index] = relabel[source_index], relabel[destination]
        parents = [-1] * len(state)
        for site, parent in enumerate(t.parents[1:], 1):
            parents[relabel[site]] = relabel[parent]
        assert tuple(state[j] for j in relabel) == state
        choices = accepted_losses(tuple(map(as_set, state)), tuple(parents))
        assert set(choices) == {(destination, 0), (destination, 1)}
        candidates.append(t.names[destination])
    assert len(candidates) == 5
    return dict(same_physical_holdings=True, root_unchanged=True, possible_sole_withdrawal_sites=candidates)


def transport(state, old, new):
    return tuple(state[old.names.index(name)] for name in new.names)


def fork_threshold():
    """Construct explicit collisions when either branch multiplicity or the verifier changes."""
    checks = []
    for guards in (0, 1, 2, 3):
        t = tree(guards)
        low, high = [normalize(t, after(t, source(t, x)))[-1] for x in (1, 0)]
        reachable = [graph(t, state) for state in (low, high)]
        common = set(reachable[0]) & set(reachable[1])
        row = dict(guards=guards, fixed_order_reachable=list(map(len, reachable)),
                   fixed_order_shared_tables=len(common),
                   reachable_parent_widths=[sorted({readout(t, state)["P_width"] for state in side})
                                            for side in reachable],
                   reachable_W_masks=[sorted({state[t.names.index("W")] for state in side})
                                      for side in reachable])
        if guards == 0:
            meet = min(common, key=lambda x: (sum(len(side[x]) for side in reachable), x))
            row["merging_sequences"] = [side[meet] for side in reachable]
            checks.append(row)
            continue
        order = tuple(f"G{i}" for i in range(guards)) + ("P",)
        alternate = tree(guards, order=order)
        start, wanted = (high, low) if guards == 1 else (low, high)
        state, errors, changes = clone(alternate, transport(start, t, alternate), 0, 1)
        assert errors == ({"global native deviation exceeds one"} if guards == 3 else set())
        state = transport(state, alternate, t)
        commands = ["clone 0 toward 1 with P last"]
        losses = [] if guards == 1 else [("S", 0), ("W", 1)] + [(f"G{i}a", 1) for i in range(1, guards)]
        for name, x in losses:
            receipt = withdraw(t, state)[t.names.index(name), x]
            state = after(t, receipt)
            commands.append(f"withdraw {x} at {name}")
        assert normalize(t, state)[-1] == wanted
        commands.append("normalize with P first")
        row.update(merging_sequence=commands, from_trigger=guards == 1,
                   clone_nested_violations=sorted(errors), clone_changed_ranks=changes)
        if guards == 1:
            # A genuinely active loop while the parent and W retain the source distinction.
            up = transitions(t, high)["clone 1 toward 0"]
            assert up != high and readout(t, up) == readout(t, high)
            assert transitions(t, up)["withdraw 0 at G0b"] == high
            row["active_return_cycle"] = ["clone 1 toward 0", "withdraw 0 at G0b"]
        checks.append(row)
    return checks


def metadata_control():
    t = tree()
    receipts = [source(t, x) for x in (1, 0)]
    tests = []
    for rec in receipts:
        changed = dict(rec, trigger=not rec["trigger"])
        try:
            atom_verifier.verify_atomic(changed)
        except ValueError:
            pass
        else:
            raise AssertionError("altered trigger certified")
        baseline = normalize(t, after(t, rec))
        assert normalize(t, after(t, changed)) == baseline
        assert normalize(t, after(t, {"after": rec["after"]})) == baseline
        tests.append(dict(restored_original=rec["trigger"], edited_or_omitted_metadata_same_trace=True,
                          tampered_certificate_rejected=True))

    # v16.27 actually calls v16.26. Flip the returned bit while preserving every
    # field that supplies the next path. Compare the genuine archival path enumerator.
    path = DEMOS / "v16.27-increment-attribution-closure" / "engine.py"
    spec = spec_from_file_location("receipt_consumer_v1627", path)
    legacy = module_from_spec(spec)
    spec.loader.exec_module(legacy)
    parent = (-1, 0, 0)
    before = ((0, 1), (0, 2), (0, 1, 2))
    target = ((0, 1), (0, 2), (0,))
    correct = legacy.paths(parent, before, target)
    atomic = legacy.v26.atomic

    def flip(*args):
        record = atomic(*args)
        return dict(record, trigger=not record["trigger"])

    with patch.object(legacy.v26, "atomic", side_effect=flip):
        altered = legacy.paths(parent, before, target)
    assert len(correct) == len(altered) == 2
    for a, b in zip(correct, altered):
        assert len(a) == len(b) == 2
        assert all(dict(left, trigger=not left["trigger"]) == right for left, right in zip(a, b))
        assert legacy.event_map(a) == legacy.event_map(b)
    return dict(nested_runs=tests, v1627_paths=2, v1627_receipts_per_path=2,
                changing_trigger_only_preserves_all_next_steps=True)


if __name__ == "__main__":
    print(json.dumps(dict(fixed=fixed_presentation(), first_from_common_prior=common_prior(tree()),
                          orders=order_controls(), fewer_forks=fewer_forks(), collisions=fork_threshold(),
                          interruption=interruption(), receipt=metadata_control(),
                          unknown_topology=unknown_topology()), indent=2, sort_keys=True))
