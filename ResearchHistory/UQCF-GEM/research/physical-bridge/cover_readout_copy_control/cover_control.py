"""Compare archived cover and response readouts on every starting completion."""
import ast
import json
import sys
from collections import Counter
from functools import cache
from hashlib import sha256
from pathlib import Path

entry = Path(sys.argv.pop(1))
assert sha256((entry / "test_entry.py").read_bytes()).hexdigest() == "e20073467e7d6ecfdc535dd1c6b2ff52a870509ca66eb5230f49342c33d48c67"
sys.path.insert(0, str(entry))
from test_entry import dispatch, left, menu, native, packed, producer, update

FULL = 31
edits = sorted((i, b) for i, b in menu(left, FULL) if b > 0 and (left[i] | b) in left)
assert edits == [(5, 2), (6, 1), (10, 4)]
states = [left] + [update(left, edit) for edit in edits]
rows = [(*state, FULL) for state in states]
columns = [[sum(1 << site for site, row in enumerate(frame) if row & (1 << label))
            for label in range(5)] for frame in rows]

@cache
def readout(children):
    result = []
    for frame, cols in zip(rows, columns):
        observed = producer.coordinate(cols, children)
        direct = min(mask.bit_count() for mask in range(1, FULL + 1)
                     if all(mask & frame[site] for site in children))
        assert observed == direct
        result.append(observed)
    return result

histogram = Counter()
witness = {}
for parents in native["completions"](packed(left)):
    groups = [tuple(i for i in sorted(parents) if parents[i] == parent)
              for parent in sorted(set(parents.values()))]
    scores = [readout(group) for group in groups]
    flags = ''.join('1' if all(vector[j] == vector[0] for vector in scores) else '0'
                    for j in range(1, len(states)))
    histogram[flags] += 1
    if flags not in witness:
        witness[flags] = {"parents": [parents[i] for i in range(len(left))],
                          "child_groups": groups, "scores_before_and_after": scores}
assert sum(histogram.values()) == 7313
# Execute the original comparison function with its own menu and advance operations.
source = (Path(sys.argv[2]) / 'unbounded.py').read_bytes()
assert sha256(source).hexdigest() == '25914db0c9fbdc23021ffa4b14800965988bcacc6b25cc70976becc6a34ca4ac'
fn, = [node for node in ast.parse(source).body if isinstance(node, ast.FunctionDef) and node.name == 'compare']
scope = dict(native)
exec(compile(ast.Module(body=[fn], type_ignores=[]), 'unbounded.py', 'exec'), scope)
initial_rows = packed(left)
initial_menu = native['menus'](initial_rows)[1]
boundary_moves = sorted(e for e in initial_menu if e[2] and left[e[0]] | e[1] == FULL)
try:
    responses = dict(scope['compare'](initial_rows, 1))
    compare_issue = None
except ValueError as exc:
    # The all-event loop also evaluates gains that duplicate the unique root.
    assert boundary_moves
    assert any(len(row) == 5 for row in initial_rows.values())
    compare_issue = str(exc)
    responses = {}
    for i, b in edits:
        key = (i, b, True)
        reached = native['advance'](initial_rows, key)
        delta = native['menus'](reached)[1] - initial_menu
        responses[key] = [e for e in delta if e[0] != i]
details = []
for edit, state in zip(edits, states[1:]):
    i, b = edit
    gained = sorted((j, k if plus else -k) for j, k, plus in responses[i, b, True])
    independent = sorted(e for e in menu(state, FULL) - menu(left, FULL) if e[0] != i)
    assert gained == independent
    details.append({"edit": edit, "new_remote_edits": gained, "loss_worker": dispatch(state)})
result = {"input": left, "edits_in_bit_order": edits, "bit_one_means_all_internal_scores_preserved": dict(sorted(histogram.items())),
          "exact_tree_counts": [sum(n for k, n in histogram.items() if k[j]=='1') for j in range(3)],
          "witness": witness, "all_event_compare_error": compare_issue, "unique_root_boundary_gains": boundary_moves, "response": details, "initial_loss_worker": dispatch(left)}
print(json.dumps(result, sort_keys=True, indent=2))
