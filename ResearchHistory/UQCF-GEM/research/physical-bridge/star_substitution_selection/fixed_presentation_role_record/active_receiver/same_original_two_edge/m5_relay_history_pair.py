"""Run from a checkout containing the archived M5 implementation."""
from hashlib import sha1
from pathlib import Path
import json
import sys

archive = next(p for p in (Path.cwd(), *Path(__file__).resolve().parents)
               if (p / "ResearchHistory/UQCF-GEM/demos").is_dir())
archive /= "ResearchHistory/UQCF-GEM/demos/v16.54-parent-support-connectivity"
for name, expected in [("mechanisms.py", "ab3541cba29d5e1ebd4fe6c56128daf020c1a81f"),
                       ("model.py", "a4a6407990c36084ab3b6e8e7da9022a4f9d63a8")]:
    data = (archive / name).read_bytes()
    assert sha1(b"blob " + str(len(data)).encode() + b"\0" + data).hexdigest() == expected
sys.path.insert(0, str(archive))
from mechanisms import balance_route, group_parts, group_core

sizes = [7, 5, 3, 5]
groups = group_parts(sizes)
rows = group_core(groups, 3, False)
params = dict(form="module", sizes=sizes, h=3, k=20)
swap = list(range(20))
for label in range(2, 7):
    swap[label], swap[label+13] = swap[label+13], swap[label]

def mapped(row):
    return frozenset(swap[x] for x in row)

other = list(rows)
for i, row in enumerate(rows):
    if row <= set(range(2, 7)):
        j = rows.index(mapped(row))
        other[i], other[j] = other[j], other[i]

left, moves = balance_route(rows, params)
right, alternate = balance_route(other, params)
assert moves == alternate
assert [(m['source'], m['destination'], m['label']) for m in moves] == [(0,1,0),(0,2,1),(1,2,0)]
decoded = [tuple(map(mapped, frame)) for frame in right[:moves[-1]['end']+1]]
boundaries = [0] + [m['end'] for m in moves]
mismatches = [sum(a != b for a,b in zip(left[i], decoded[i])) for i in boundaries]
assert mismatches == [25,10,0,0]
g = [set(part) for part in groups]
for m in moves[:2]:
    g[m['source']].remove(m['label'])
    g[m['destination']].add(m['label'])
assert [mapped(part) for part in g] == [g[3],g[1],g[2],g[0]]
assert [(i,j) for i in range(4) for j in range(4) if len(g[i]) >= len(g[j])+2] == [(1,2)]
first, middle, relay = moves
slots = relay['slots']
assert slots == list(range(10)) and len(relay['new_star']) == 6
for path in (left,right):
    for slot in slots:
        value = path[relay['start']][slot]
        assert value == frozenset(first['new_star'][first['slots'].index(slot)])
        assert all(frame[slot] == value for frame in path[first['end']:relay['start']+1])
    assert all(len(path[relay['end']][s]) == 20 for s in slots[6:])

local = {0,1,*range(7,15)}
different = []
for i in range(relay['start'],relay['end']+1):
    assert all(a & local == b & local for a,b in zip(left[i],decoded[i]))
    if left[i] != decoded[i]:
        changed = [j for j,(a,b) in enumerate(zip(left[i],decoded[i])) if a != b]
        assert len(changed) == 1 and changed[0] in slots[6:]
        different.append(i)

# Fixed-presentation control: exchange two original triples within the same donor.
control = list(rows)
control[0],control[1] = control[1],control[0]
control_path,control_moves = balance_route(control,params)
assert control_moves == moves and control_path[0] != left[0]
assert control_path[first['end']:] == left[first['end']:]
print(json.dumps(dict(rows=len(rows), boundary_edits=boundaries, different_rows=mismatches,
    onward_lookup_slots=slots, new_triples=6, full_rows=4, first_different_edit=different[0],
    different_forwarding_frames=len(different), identical_local_projection=True,
    fixed_presentation_identical_suffix=True), indent=2))
