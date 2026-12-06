"""All-presentation native replays and all-length first-loss controls."""
from itertools import combinations
import json

import vacancy_space as space


def bits_of(word):
    return [x for x in space.BITS if word & x]


def edits(path):
    moves = []
    for a,b in zip(path,path[1:]):
        bit, = bits_of(a ^ b)
        row, role = divmod(bit.bit_length()-1, 4)
        moves.append([row, '+' if b & bit else '-', role])
    return moves


def checked_record(rows, target):
    start, end = space.encode(rows), space.encode(target)
    record = space.stock(start, end)
    path = list(map(space.encode,record['path']))
    for perm in space.presentations():
        repeat = space.stock(perm[start],perm[end])
        assert [perm[n] for n in path] == list(map(space.encode,repeat['path']))
    common = start & end
    assert all((n & common) == common for n in path)
    return record, path


def summary(record, path):
    return dict(path=record['path'], moves=edits(path), events=record['events'],
                record_sha256=space.relay.digest(record),
                presentations=len(space.presentations()))


def live_relay():
    early = [[0,3],[1,2],[0,1,2]]
    late = [[0,3],[2,3],[0,1,2]]
    target = [[1,3],[0,2],[0,1,3]]
    observed = []
    for idx, rows in enumerate([early, late]):
        record, path = checked_record(rows, target)
        events = record['events']
        if idx == 0:
            assert [e['kind'] for e in events] == ['direct_vacancy','buffered_cycle']
            assert (events[0]['row'],events[0]['source'],events[0]['target']) == (2,2,3)
            assert events[1]['edges'] == [[0,1,0],[1,0,1]] and events[1]['buffer'] == 2
            assert [sum(2 in r for r in table) for table in record['path'][:3]] == [2,2,1]
            assert edits(path)[:3] == [[2,'+',3],[2,'-',2],[0,'+',2]]
        else:
            assert all(e['kind'] == 'direct_vacancy' for e in events)
            assert all(2 not in table[0] for table in record['path'])
        start,end = path[0],path[-1]
        legal = space.shortest(start,end)
        protected = space.shortest(start,end,start & end)
        assert len(legal) == [4,1][idx] and len(protected) == [2,1][idx]
        assert path in protected
        observed.append(dict(**summary(record,path), shortest_paths=[edits(p) for p in legal],
                             shortest_protected_paths=[edits(p) for p in protected]))
    return observed


def least_protection(start, target):
    common = start & target
    possibilities = []
    expected = space.exits(start,target,0,1,common)['receiver_rows']
    for subset_size in range(common.bit_count()+1):
        for bits in combinations(bits_of(common), subset_size):
            mask = sum(bits)
            if any(mask & other == other for other in possibilities):
                continue
            if space.exits(start,target,0,1,mask)['receiver_rows'] == expected:
                possibilities.append(mask)
    return [space.decode(mask) for mask in possibilities]


def exact_cut():
    target = [[0,2],[1,3],[0,1,2]]
    initial = [[[0,1],[2,3],[0,1,2]], [[0,1],[1,3],[0,2,3]]]
    records = []
    for i,rows in enumerate(initial):
        rec, path = checked_record(rows, target)
        start,end = path[0],path[-1]
        protected = space.exits(start,end,0,1,start & end)
        bare = space.exits(start,end,0,1,0)
        assert protected['receiver_rows'] == [[(0,3)],[(0,2)]][i]
        assert bare['receiver_rows'] == [(0,2),(0,3),(2,3)]
        frame = edits(path).index([0,'-',1])+1
        assert tuple(rec['path'][frame][0]) == protected['receiver_rows'][0]
        records.append(dict(**summary(rec,path), first_loss_frame=frame,
                            all_legal_exit=bare, protected_exit=protected,
                            minimal_protection=least_protection(start,end)))
    # Check all starts with the same target and receiver that require only
    # two exterior incidence changes relative to the first arm.
    x, t = space.encode(initial[0]),space.encode(target)
    tests = []
    for n in range(space.NSTATES):
        if (x ^ n).bit_count()!=2 or (n & 15)!=(x & 15) or space.floors(n)!=space.floors(x):
            continue
        if not space.legal_states(space.floors(x)) & (1 << n):
            continue
        reach = space.exits(n,t,0,1,n & t)
        assert (0,3) in reach['receiver_rows']
        tests.append(dict(initial=space.decode(n), exits=reach['receiver_rows']))
    assert (x ^ space.encode(initial[1])).bit_count()==4
    return dict(arms=records, all_two_edit_exterior_controls=tests)


if __name__ == '__main__':
    print(json.dumps(dict(live_relay=live_relay(), forced_receiver=exact_cut()),
                     sort_keys=True, indent=2))
