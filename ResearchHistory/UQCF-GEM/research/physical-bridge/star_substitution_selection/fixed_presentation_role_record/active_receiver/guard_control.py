"""Adversarial finite check for the exact registered 20-row target.

Every permitted 0-mark overlay is considered, including arbitrary other-row
edits with a constant local raw row. A closure is a set of (row, leaves, read
word) states, never a limit on the number of inserted idle moves.
"""
from collections import deque
from itertools import combinations
import json


def advance(state, target):
    old, leaves, reads = state
    old = set(old)
    leaves = list(leaves)
    old.update(target - old)
    for x in sorted(old - target):
        if x in leaves:
            y = min(old - set(leaves))
            leaves[leaves.index(x)] = y
            reads += ((x,y),)
        old.remove(x)
    return frozenset(old), tuple(leaves), reads


def allow(raw):
    if 1 in raw and 0 not in raw:
        return (raw, raw | {0})
    return (raw,)


def closure(states, raw, expected):
    states = set(states)
    queue = deque(states)
    while queue:
        current = queue.popleft()
        for allowed in allow(raw):
            nxt = advance(current, allowed)
            assert nxt[2] == expected[:len(nxt[2])]
            if nxt not in states:
                states.add(nxt)
                queue.append(nxt)
    return states


def check(start, target):
    raw = start
    frames = [raw]
    for x in sorted(target-start):
        raw = raw | {x}
        frames.append(raw)
    for x in sorted(start-target):
        raw = raw - {x}
        frames.append(raw)
    initial = (start,tuple(sorted(start)[:3]),())
    expected = initial
    for raw in frames[1:]:
        expected = advance(expected, raw)
    possible = closure([initial], start, expected[2])
    for raw in frames[1:]:
        new = {advance(state, after) for state in possible for after in allow(raw)}
        possible = closure(new, raw, expected[2])
    assert {advance(state, target) for state in possible} == {expected}


def run():
    roles = frozenset(range(8))
    starts = [frozenset(c) for n in range(3,9) for c in combinations(range(8),n)]
    targets = [frozenset(c) for c in combinations(range(3,8),3)] + [frozenset(range(3)), roles]
    for start in starts:
        for target in targets:
            check(start, target)
    return dict(starts=len(starts), local_targets=len(targets),
                start_target_pairs=len(starts)*len(targets), competing_clearance_words=0)


if __name__ == "__main__":
    print(json.dumps(run(), sort_keys=True, indent=2))
