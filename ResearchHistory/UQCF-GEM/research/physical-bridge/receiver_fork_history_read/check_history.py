"""Check whether different signed histories with a common endpoint enter different native dispatches."""
import ast
from collections import Counter
from hashlib import sha256
import json
from pathlib import Path
import sys

prior, archive = map(Path, sys.argv[1:])
assert sha256((prior / "check.py").read_bytes()).hexdigest() == "1f1f1dffe9cca942e258081dc093e0d2fc58525a9df9aa5b27cc11d3d0155ad8"
sys.path.insert(0, str(prior))
from check import bits, menu, update

def module(name, digest):
    source = (archive / name).read_bytes()
    assert sha256(source).hexdigest() == digest
    return {f.name: f for f in ast.parse(source).body if isinstance(f, ast.FunctionDef)}

study = module("study.py", "ededfe394f4a25e16e33525d35404adcc40c8e2f8c0c6ec00413d42ae4823a88")
unbounded = module("unbounded.py", "25914db0c9fbdc23021ffa4b14800965988bcacc6b25cc70976becc6a34ca4ac")

def original(nodes, namespace):
    exec(compile(ast.Module(body=nodes, type_ignores=[]), "pinned-archive", "exec"), namespace)

native = {"Counter": Counter}
original([study[key] for key in ("completions", "advance", "events")] + [unbounded["menus"]], native)
start = (10, 7, 3, 1, 4, 5, 14, 15, 22, 23, 11)
fork = update(start, (8, 1))
full = 31
source_loss, protector_loss, receiver_loss = (0, -8), (2, -2), (1, -2)

def native_rows(state):
    return {i: frozenset(bits(v)) for i, v in enumerate((*state, full))}

def event(e):
    return e[0], abs(e[1]), e[1] > 0

def signed(events):
    return sorted((i, v if gain else -v) for i, v, gain in events)

def find_histories(strict):
    excluded = {receiver_loss, source_loss, protector_loss} if strict else {receiver_loss}
    summary = []
    for length in range(1, 6):
        by_last = Counter()
        example = {}
        def walk(state, path, visited):
            left = length - len(path)
            distance = sum((a ^ b).bit_count() for a, b in zip(state, fork))
            if distance > left or (left-distance) % 2:
                return
            if state == fork:
                if left == 0:
                    by_last[path[-1]] += 1
                    example.setdefault(path[-1], path)
                return
            if not left:
                return
            for move in sorted(menu(state, full) - excluded):
                nxt = update(state, move)
                if full not in nxt and nxt not in visited:
                    walk(nxt, path + (move,), visited | {nxt})
        walk(start, (), {start})
        summary.append({"length": length, "count":sum(by_last.values()),
                        "ending_counts":[[k, v] for k, v in sorted(by_last.items())]})
        if len(example) >= 2:
            return summary, [example[k] for k in sorted(example)[:2]]
    return summary, []

def replay(path):
    rows = native_rows(start)
    frames = [rows]
    for move in path:
        _, available = native["menus"](rows)
        assert event(move) in available
        rows = native["advance"](rows, event(move))
        frames.append(rows)
    assert rows == native_rows(fork)
    return frames

def digest_menu(events):
    return sha256(json.dumps(signed(events)).encode()).hexdigest()

def dispatch(rows):
    calls = []
    def traced(name, fn):
        def inner(*args):
            calls.append(name)
            return fn(*args)
        return inner
    def unexpected(*args):
        raise AssertionError("Unexpected execution")
    ns = {"fixture":traced("fixture", lambda depth: rows),
          "completions":traced("completions", native["completions"]),
          "events":traced("events", native["events"]),
          "receipt":traced("receipt", unexpected),
          "advance":traced("advance", native["advance"])}
    original([study["path"]], ns)
    try:
        ns["path"](3)
    except ValueError as ex:
        assert "too many values to unpack" in str(ex)
    else:
        raise AssertionError("bounded worker unexpectedly continued")
    bounded_calls = calls[:]
    assert bounded_calls == ["fixture","completions"]
    calls.clear()
    # Execute the entire original while body; omit fixture setup, outer depth sweep and file output.
    loop, = [n for n in ast.walk(unbounded["main"]) if isinstance(n, ast.While)]
    u = {"menus":traced("menus", native["menus"]), "advance":traced("advance", native["advance"]),
         "rows":rows, "trace":[], "depth":3}
    original([loop], u)
    assert calls == ["menus"] and len(u["trace"]) == 1 and u["rows"] is rows
    return {"bounded_calls": bounded_calls, "unbounded_calls": calls,
            "unbounded_frame": u["trace"][0]}

def log_access(fn):
    return sorted({ast.unparse(n) for n in ast.walk(fn) if isinstance(n, ast.stmt)
                   and not isinstance(n, (ast.FunctionDef, ast.If, ast.For, ast.While))
                   and any(isinstance(t,ast.Name) and t.id=="trace" for t in ast.walk(n))})

loose, paths = find_histories(False)
strict, strict_paths = find_histories(True)
out = {"inclusive":loose, "strict":strict}
chosen = strict_paths or paths
if chosen:
    left, right = map(replay, chosen)
    assert len(left) == len(right) and chosen[0][-1] != chosen[1][-1]
    comparisons = []
    # Keep the same admissible initial tree on both paths. Check every initial bounded completion.
    trees = native["completions"](left[0])
    assert trees
    for tree in trees:
        for history, moves in ((left, chosen[0]), (right, chosen[1])):
            for rows, move in zip(history,moves):
                assert event(move) in native["events"](rows, tree)
            assert all(all(rows[s] <= rows[p] for s,p in tree.items()) for rows in history)
        a, b = (native["events"](history[-1], tree) for history in (left,right))
        assert a == b and {event(source_loss), event(protector_loss)} <= a
    for history in (left,right):
        rows = history[-1]
        available = native["menus"](rows)[1]
        comparisons.append({"menu":signed(available), "sha256":digest_menu(available),
                            "dispatch":dispatch(rows)})
    assert comparisons[0] == comparisons[1]
    out.update({"witnesses":chosen, "strict_witness":bool(strict_paths), "matched":comparisons,
                "initial_bounded_trees_carried":len(trees)})
else:
    out["matched_witness_unresolved"] = True
if chosen:
    def classify(frames):
        birth = {}
        summaries = []
        previous = set()
        for index, rows in enumerate(frames):
            keys = {tuple(sorted(t.items())) for t in native["completions"](rows)}
            assert previous <= keys
            for t in keys - previous:
                birth[t] = index
            previous = keys
            _, choices = native["menus"](rows)
            losses = sorted(e for e in choices if not e[2])
            summaries.append({"tree_count":len(keys), "unique_tree":len(keys)==1,
                              "unique_loss":len(losses)==1, "signed_loss_menu":signed(losses),
                              "signed_menu_size":len(choices),
                              "source_loss":event(source_loss) in choices,
                              "protector_loss":event(protector_loss) in choices})
        return summaries, birth
    lf, lb = classify(left)
    rf, rb = classify(right)
    assert lb.keys() == rb.keys()
    table = Counter((lb[t], rb[t]) for t in lb)
    out["frames"] = [lf, rf]
    out["birth_frame_counts"] = [[i, j, n] for (i, j), n in sorted(table.items())]
    out["unequal_first_frame"] = sum(n for (i, j), n in table.items() if i != j)

out["bounded_trace_operations"] = log_access(study["path"])
out["unbounded_trace_operations"] = log_access(unbounded["main"])
print(json.dumps(out,indent=2))
