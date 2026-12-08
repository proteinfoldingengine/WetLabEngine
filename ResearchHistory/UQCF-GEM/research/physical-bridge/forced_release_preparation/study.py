"""Minimize the #246 preparation by deletion and trace legal origins of its paired rows."""
from collections import Counter, deque
from functools import cache
from hashlib import sha256
from itertools import combinations
import json
from pathlib import Path
import sys

prior = Path(sys.argv[1])
assert sha256((prior / "check.py").read_bytes()).hexdigest() == "1f1f1dffe9cca942e258081dc093e0d2fc58525a9df9aa5b27cc11d3d0155ad8"
sys.path.insert(0, str(prior))
from check import bits, guard, menu, update

FULL, X = 31, 2
ORIGINAL = (11, 7, 3, 1, 1, 5, 5, 15, 15, 23, 23, 11)
SOURCE, RECEIVER, PROTECTOR = 0, 1, 2
FORCED = ((PROTECTOR, -X), (RECEIVER, -X))


def independent(rows):
    rooted = rows + (FULL,)
    required = [(i, j) for i, a in enumerate(rooted) for j, b in enumerate(rooted)
                if i != j and a & b == a]
    valid = set()
    for i, row in enumerate(rows):
        for bit in bits(FULL):
            after = list(rooted)
            after[i] ^= bit
            if after[i] and all(after[j] & after[k] == after[j] for j, k in required):
                valid.add((i, -bit if bit & row else bit))
    return valid


def verify_path(start, moves):
    rows = start
    history = []
    for move in moves:
        options = menu(rows, FULL)
        assert independent(rows) == options and move in options
        history.append({"event": move, "menu_size": len(options)})
        rows = update(rows, move)
        assert FULL not in rows or move == moves[-1]
    assert FULL in rows or independent(rows) == menu(rows, FULL)
    return {"start": start, "steps": history, "end": rows}


def quiet_path(start):
    queue = deque([start])
    parent = {start: None}
    while queue:
        rows = queue.popleft()
        options = menu(rows, FULL)
        if not options:
            path = []
            while parent[rows] is not None:
                rows, event = parent[rows]
                path.append(event)
            return tuple(reversed(path))
        for event in sorted(options):
            if event == (RECEIVER, -X):
                continue
            after = update(rows, event)
            if FULL not in after and after not in parent:
                parent[after] = (rows, event)
                queue.append(after)
    return None


def assess(rows):
    other = (rows[0] ^ X, *rows[1:])
    assert guard(rows, RECEIVER) == guard(other, RECEIVER)
    state = rows
    for move in FORCED:
        options = menu(state, FULL)
        assert options == independent(state)
        if options != {move}:
            return None
        state = update(state, move)
    assert menu(state, FULL) == independent(state)
    if menu(state, FULL) or (SOURCE, X) not in menu(other, FULL):
        return None
    assert update(other, (SOURCE, X)) == rows
    return quiet_path(other)


@cache
def origin(target):
    if len(set(target)) == len(target):
        return target, ()
    for i, row in enumerate(target):
        if target.count(row) < 2:
            continue
        for bit in bits(FULL):
            previous_row = row ^ bit
            if previous_row in (0, FULL) or previous_row in target:
                continue
            previous = target[:i] + (previous_row,) + target[i+1:]
            forward = (i, bit if row & bit else -bit)
            if forward in menu(previous, FULL):
                found = origin(previous)
                if found is not None:
                    source, path = found
                    return source, path + (forward,)
    return None


def preparation(target):
    found = origin(target)
    if found is None:
        return None
    start, path = found
    assert len(set(start)) == len(start)
    direct = verify_path(start, path)
    assert direct["end"] == target and len(path) == len(target) - len(set(target))
    site = max(range(len(start)), key=lambda i: start[i].bit_count())
    grow = tuple((site, bit) for bit in bits(FULL ^ start[site]))
    avoiding = verify_path(start, grow)
    assert FULL in avoiding["end"]
    return {"build": direct, "boundary_alternative": avoiding}


by_size = Counter()
passing = []
for count in range(10):
    for extra in combinations(range(3, len(ORIGINAL)), count):
        kept = (0, 1, 2) + extra
        rows = tuple(ORIGINAL[i] for i in kept)
        avoid = assess(rows)
        if avoid is not None:
            by_size[len(rows)] += 1
            passing.append((kept, rows, avoid))

minimum = min(by_size)
winners = [entry for entry in passing if len(entry[0]) == minimum]
kept, rows, avoid = min(winners)
other = (rows[0] ^ X, *rows[1:])
quiet = verify_path(other, avoid)
assert not menu(quiet["end"], FULL) and quiet["end"][RECEIVER] & X
def alternatives(start, target):
    # Seek a two-move cycle and, independently, a quiet outcome. Only witnesses are scored.
    cycle = None
    for event in sorted(menu(start, FULL)):
        nxt = update(start, event)
        undo = (event[0], -event[1])
        if (event != (RECEIVER, -X) and FULL not in nxt and nxt != target
                and undo in menu(nxt, FULL)):
            cycle = verify_path(start, (event, undo))
            break
    from heapq import heappop, heappush
    queue = [(0, 0, start)]
    parent = {start: None}
    quiet = None
    examined = 0
    while queue and examined < 5000:
        _, distance, state = heappop(queue)
        examined += 1
        options = menu(state, FULL)
        if not options:
            trace = []
            while parent[state] is not None:
                state, event = parent[state]
                trace.append(event)
            quiet = verify_path(start, tuple(reversed(trace)))
            break
        for event in sorted(options):
            nxt = update(state, event)
            if event == (RECEIVER, -X) or nxt == target or FULL in nxt or nxt in parent:
                continue
            parent[nxt] = state, event
            heappush(queue, (len(menu(nxt, FULL)), distance + 1, nxt))
    return {"cycle": cycle, "quiet": quiet, "states_popped_for_quiet": examined}


def matched_starts():
    from itertools import permutations
    gains = tuple((i, 1) for i in (8, 6, 4, 0))
    prefix = (7, 3, 1, 4, 5, 14, 15, 22, 23, 11)
    left, right = (10, *prefix), (8, *prefix)
    assert len(set(left)) == len(left) and len(set(right)) == len(right)
    assert guard(left, RECEIVER) == guard(right, RECEIVER)
    sides = []
    orders = []
    for start, target in ((left, rows), (right, other)):
        successes = set()
        for order in permutations(gains):
            state = start
            for move in order:
                options = menu(state, FULL)
                assert independent(state) == options
                if move not in options:
                    break
                state = update(state, move)
            else:
                assert state == target
                successes.add(order)
        orders.append(successes)
        sides.append({"registered_order": verify_path(start, gains) if gains in successes else None,
                      "passing_orders": len(successes), "alternatives": alternatives(start, target)})
    return {"sides": sides, "common_order_count": len(orders[0] & orders[1])}

print(json.dumps({"matched_origins": matched_starts(), "tested": 512, "counts_by_size": by_size, "minimum_nonroot_sites": minimum,
                  "minimum_subsets": [indices for indices, _, _ in winners], "indices": kept,
                  "forced": verify_path(rows, FORCED), "quiet_retention": quiet,
                  "restoration": verify_path(other, ((SOURCE, X),) + FORCED),
                  "forced_preparation": preparation(rows), "control_preparation": preparation(other)},
                 indent=2))
