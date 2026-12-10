"""Reproduce existing Genesis signed-menu results with pinned function bodies.

This executes source excerpts without their import-time dependencies. It does
not claim whole-module replay, a new scientific result, or native launch.
"""
import ast
import hashlib
import itertools
import json
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
PINS = {
    'unbounded_source.py': 'e00df2e301952f1e07b303c213a014abc2d641fd',
    'study_source.py': '883ef02cb68d3b6bd87bff4248cee7b146cc242b',
}
ns = {'itertools': itertools, 'json': json, 'Counter': Counter}
for filename, functions in (
    ('study_source.py', {'fixture', 'events', 'advance'}),
    ('unbounded_source.py', {'menus', 'compare', 'direct_start', 'main'}),
):
    data = (HERE / filename).read_bytes()
    assert hashlib.sha1(b'blob ' + str(len(data)).encode() + b'\0' + data).hexdigest() == PINS[filename]
    for node in ast.parse(data.decode()).body:
        if isinstance(node, ast.FunctionDef) and node.name in functions:
            exec(compile(ast.Module(body=[node], type_ignores=[]), filename, 'exec'), ns)

def menu(rows):
    return ns['menus'](rows)[1]

def advance(rows, edit):
    return ns['advance'](rows, edit)

def loss_policy(rows):
    """Exact stock main loop policy, with externally provided input table."""
    trace = []
    while True:
        losses = sorted(e for e in menu(rows) if not e[2])
        if len(losses) != 1:
            return trace, rows
        trace.append(losses[0])
        rows = advance(rows, losses[0])

rows = ns['fixture'](2)
first, second = ('C2', 'x', False), ('C1', 'x', False)
assert first in menu(rows) and second not in menu(rows)
assert second in menu(advance(rows, first))
assert loss_policy(rows)[0] == [first, second]
blocked = rows.copy()
blocked['L2.0'] |= frozenset('x')
assert loss_policy(blocked)[0] == []

def tenrow(aux):
    return {i: frozenset(s) for i, s in enumerate(
        ['abxu', 'ab', 'a', 'abx', 'abx', aux, aux, 'b', 'b', 'b'])}

passed, blocked = tenrow('ax'), tenrow('au')
gain, next_gain = (1, 'x', True), (2, 'x', True)
assert menu(passed) == menu(blocked) == {gain}
assert menu(advance(passed, gain)) == {next_gain}
assert menu(advance(blocked, gain)) == set()
assert menu(advance(advance(passed, gain), next_gain)) == set()
assert loss_policy(passed)[0] == loss_policy(blocked)[0] == []

masks = (8, 7, 2, 1, 4, 5, 14, 15, 23, 23, 15, 31, 4, 5, 8, 11, 11)
labels = 'axbzw'
rows = {i: frozenset(labels[k] for k in range(5) if m & (1 << k))
        for i, m in enumerate(masks)}
edits = [(6, 'a', True), (2, 'a', True), (2, 'x', False), (1, 'x', False)]
responses = []
for edit in edits:
    before = rows.copy()
    response = ns['compare'](rows, 1)
    assert rows == before
    assert menu(rows) == {edit}
    responses.append(response)
    rows = advance(rows, edit)  # supplied test driver
assert responses[1] == [[edits[1], []]]
assert menu(rows) == set()

# Execute unchanged main function with exact functions and standard dependencies.
folder = HERE / 'stock_main'
folder.mkdir(exist_ok=True)
ns['main'](folder)
data = json.loads((folder / 'unbounded.json').read_text())
assert [[q['universal_losses'] for q in row['trace']] for row in data['runs']] == [
    [[[f'C{i}', 'x', False]] for i in range(d, 0, -1)] + [[]]
    for d in range(2, 9)
]
result = {
    'source_commit': '57f1af8cd95c878d4102c103eddef7e4411045cd',
    'source_blob_pins': PINS,
    'depth2_loss_sequence': [first, second],
    'matched_added_x_source_child_loss_sequence': [],
    'tenrow_pass_menus': [[gain], [next_gain], []],
    'tenrow_block_menus': [[gain], []],
    'stock_initial_loss_policy_on_tenrow_both': [[], []],
    'seventeen_row_compare_responses': responses,
    'stock_main_depths_checked': list(range(2, 9)),
    'verification': 'PASS',
    'scope': 'existing results replicated by hash-pinned source excerpts',
}
(HERE / 'recheck_results.json').write_text(json.dumps(result, indent=2) + '\n')
print(json.dumps(result, indent=2))
