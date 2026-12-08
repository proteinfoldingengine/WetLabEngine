"""Trace the two #247 continuations in the archived workers and their signed transition graph."""
import ast
from collections import Counter, deque
from hashlib import sha256
import json
from pathlib import Path
import sys

prior, history = map(Path, sys.argv[1:])
assert sha256((prior / "check.py").read_bytes()).hexdigest() == "1f1f1dffe9cca942e258081dc093e0d2fc58525a9df9aa5b27cc11d3d0155ad8"
sys.path.insert(0, str(prior))
from check import bits, menu, update

def definitions(name, digest, wanted, scope):
    source = (history / name).read_bytes()
    assert sha256(source).hexdigest() == digest
    funcs = [f for f in ast.parse(source).body if isinstance(f, ast.FunctionDef) and f.name in wanted]
    assert {f.name for f in funcs} == set(wanted)
    exec(compile(ast.Module(body=funcs, type_ignores=[]), name, "exec"), scope)

scope = {"Counter": Counter}
definitions("study.py", "ededfe394f4a25e16e33525d35404adcc40c8e2f8c0c6ec00413d42ae4823a88",
            ("completions", "events", "advance"), scope)
definitions("unbounded.py", "25914db0c9fbdc23021ffa4b14800965988bcacc6b25cc70976becc6a34ca4ac",
            ("menus",), scope)
full = 31
initial = (10, 7, 3, 1, 4, 5, 14, 15, 22, 23, 11)
target = (11, 7, 3, 1, 5, 5, 15, 15, 23, 23, 11)
shared, build, depart, loss = (8, 1), (6, 1), (0, -8), (1, -2)
fork = update(initial, shared)

def archive_rows(state):
    return {i: frozenset(bits(mask)) for i, mask in enumerate((*state, full))}

def signed(events):
    return {(i, bit if gain else -bit) for i, bit, gain in events}

def options(state):
    historical = signed(scope["menus"](archive_rows(state))[1])
    assert historical == menu(state, full)
    return historical

def trace(start, path):
    state = start
    for event in path:
        assert event in options(state)
        old = archive_rows(state)
        state = update(state, event)
        assert full not in state
        new = scope["advance"](old, (event[0], abs(event[1]), event[1] > 0))
        assert new == archive_rows(state)
        assert all(not (v <= w) or new[i] <= new[j] for i, v in old.items() for j, w in old.items())
    return {"moves": path, "end": state}

def conflicts(state):
    return [(i, j) for i, v in enumerate(state) for j, w in enumerate(state)
            if v & w == v and target[i] & target[j] != target[i]]

def graph(start):
    queue = deque([start])
    parents = {start: None}
    found = {}
    conflicts_at_start = conflicts(start)
    cap = 200000
    clipped = False
    exits = 0
    ever_missing_x = set()
    def witness(state, last=()):
        rev = []
        while parents[state] is not None:
            state, edit = parents[state]
            rev.append(edit)
        return trace(start, tuple(reversed(rev)) + last)
    while queue:
        state = queue.popleft()
        moves = options(state)
        ever_missing_x.update(i for i, row in enumerate(state) if not row & 2)
        if state == target and "preparation" not in found:
            found["preparation"] = witness(state)
        if not moves and "quiet" not in found:
            found["quiet"] = witness(state)
            assert state[1] & 2
        if loss in moves and "loss" not in found:
            found["loss"] = witness(state, (loss,))
        if "quiet" in found and "loss" in found and ("preparation" in found or conflicts_at_start):
            break
        for e in sorted(moves):
            if e == loss:
                continue
            nxt = update(state, e)
            if full in nxt:
                exits += 1
                continue
            if nxt in parents:
                continue
            if len(parents) == cap:
                clipped = True
                continue
            parents[nxt] = state, e
            queue.append(nxt)
    else:
        found["exhausted_before_first_loss"] = not clipped
        if not clipped:
            found["boundary_edges_before_loss"] = exits
            found["sites_always_holding_x"] = sorted(set(range(len(start))) - ever_missing_x)
    found["seen"] = len(parents)
    found["clipped"] = clipped
    found["inclusions_incompatible_with_target"] = conflicts_at_start
    return found

prior_menu, current = options(initial), options(fork)
assert shared in prior_menu and {build, depart} <= current
trees = scope["completions"](archive_rows(fork))
tree_menus = [signed(scope["events"](archive_rows(fork), t)) for t in trees]
assert all(current <= moves for moves in tree_menus)
result = {"initial": initial, "fork": fork, "target": target,
          "initial_menu": sorted(prior_menu), "fork_menu": sorted(current),
          "new_remote": sorted(e for e in current-prior_menu if e[0] != shared[0]),
          "universal_losses": sorted(e for e in current if e[1] < 0),
          "bounded_tree_count": len(trees),
          "bounded_trees_admitting_both": sum({build, depart} <= m for m in tree_menus),
          "tree_menu_sizes": sorted(set(map(len, tree_menus))),
          "build": graph(update(fork, build)), "depart": graph(update(fork, depart))}
# Follow-up controls after observing the two successor graphs.
short_release = ((2, -2), loss)
result["release_without_either_fork_move"] = trace(fork, short_release)
assert loss not in current
both_orders = [trace(fork, path) for path in ((build, depart), (depart, build))]
assert both_orders[0]["end"] == both_orders[1]["end"]
result["commuting_pair"] = both_orders
protector_loss = (2, -2)
timing = {}
for name, first, other in (("source_first", depart, protector_loss), ("protector_first", protector_loss, depart)):
    after = update(fork, first)
    assert first in current and other in current
    available = options(after)
    timing[name] = {"other_loss_admissible": other in available, "receiver_loss_admissible": loss in available}
    if other in available:
        after_both = trace(fork, (first, other))
        timing[name]["after_both_receiver_loss_admissible"] = loss in options(after_both["end"])
result["competing_losses"] = timing
print(json.dumps(result, indent=2))
