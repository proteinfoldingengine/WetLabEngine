"""Replay the same five transfers and inspect B's next stock action."""
from hashlib import sha1
from pathlib import Path
import json
import sys

root = next(p for p in (Path.cwd(), *Path(__file__).resolve().parents)
            if (p / "ResearchHistory/UQCF-GEM/demos").is_dir())
archive = root / "ResearchHistory/UQCF-GEM/demos/v16.54-parent-support-connectivity"
for name, digest in [("mechanisms.py", "ab3541cba29d5e1ebd4fe6c56128daf020c1a81f"),
                     ("model.py", "a4a6407990c36084ab3b6e8e7da9022a4f9d63a8")]:
    data = (archive / name).read_bytes()
    assert sha1(b"blob " + str(len(data)).encode() + b"\0" + data).hexdigest() == digest
sys.path.insert(0, str(archive))
from mechanisms import balance_route, group_parts, group_core

def replay(widths):
    groups = group_parts(widths)
    receiver = frozenset(groups[1])
    rows = group_core(groups, 3, False)
    rows += [frozenset(range(25))] * (88 - len(rows))
    path, moves = balance_route(rows, dict(form="module", sizes=widths, h=3, k=25))
    actions = [(m['source'], m['destination'], m['label']) for m in moves]
    assert actions[:5] == [(0,1,0),(0,2,1),(0,3,2),(0,4,3),(1,0,0)]
    sizes_at_return = []
    for index, (m, (source, dest, label)) in enumerate(zip(moves, actions)):
        assert label == min(groups[source])
        groups[source].remove(label)
        groups[dest].add(label)
        frame = path[m['end']]
        assert set(group_core(groups,3,False)) == {row for row in frame if len(row)==3}
        assert m['before'][0] > m['after'][0]
        if index == 4:
            assert groups[1] == receiver
            sizes_at_return = list(map(len,groups))
    boundary = moves[4]['end']
    assert moves[5]['start'] == boundary
    def owned(frame):
        return {i: row for i,row in enumerate(frame) if row <= receiver}
    assert len(owned(rows)) == 20 and owned(rows) == owned(path[boundary])
    slots = moves[5]['slots']
    assert all(8 in path[boundary][i] and path[boundary][i] <= receiver for i in slots)
    eligible = [(i,j) for i,a in enumerate(sizes_at_return)
                for j,b in enumerate(sizes_at_return) if a >= b+2]
    assert actions[5][:2] == min(eligible)
    return dict(widths=widths,return_edit=boundary,widths_at_return=sizes_at_return,
                eligible=eligible,next_action=actions[5],slots=slots),owned(rows)

a, own_a = replay([8,6,4,4,3])
b, own_b = replay([8,6,5,3,3])
assert own_a == own_b and a['slots'] == b['slots']
assert a['next_action'] == (1,4,8) and b['next_action'] == (1,3,8)
print(json.dumps([a,b],indent=2))
