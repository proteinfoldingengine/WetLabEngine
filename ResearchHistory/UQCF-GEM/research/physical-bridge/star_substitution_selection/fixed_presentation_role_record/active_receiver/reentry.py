"""Exhaust the tight M2 inputs and test predictions made from a row's local history."""
from collections import Counter, defaultdict
import json

import vacancy_space as space


def masks(table):
    return tuple((table >> (4*r)) & 15 for r in range(3))


def action(before, after):
    bit = before ^ after
    assert bit.bit_count() == 1
    row, role = divmod(bit.bit_length()-1, 4)
    return row, '+' if after & bit else '-', role


def run_cases(*, tight=True):
    for case in space.relay.universe.m2(None):
        params = case['identity'][1]
        if params['kind'] != 'degree2':
            break
        if tight and sum(params['a']) != 7:
            continue
        rec = space.relay.mechanisms.produce(case)
        assert rec['status'] == 'PASS'
        assert not space.relay.verifier.verify_record(case, rec)
        yield tuple(map(space.encode,rec['path'])), rec['events']


def local_forecast(initial, current, returned):
    """Only the initial and current row and the locally witnessed reentry are inputs."""
    assert initial.bit_count() == current.bit_count() == 2
    assert initial & current == 1 << returned
    outside = 15 ^ (initial | current)
    assert outside.bit_count() == 1
    return outside.bit_length()-1


def next_local_replacement(history):
    """Read just the last two complete replacements at one row."""
    if len(history)<2:
        return None
    (v,z),(returned,x) = history[-2:]
    if returned!=z or len({v,z,x})!=3:
        return None
    y, = set(range(4))-{v,z,x}
    return y,z


def vacancy(rows):
    spare, = [z for z in range(4) if sum(bool(row & 1 << z) for row in rows) == 1]
    return spare


def witness(record, frame):
    path, events = record
    return dict(initial=space.decode(path[0]),target=space.decode(path[-1]),frame=frame,
                path=[space.decode(t) for t in path],events=events)


def orbit_counts(positive, records):
    """Count distinct archived inputs and physical presentations, including stabilizers."""
    seen, histogram = set(), Counter()
    for s,t in records:
        if (s,t) in seen:
            continue
        views = [(g[s],g[t]) for g in space.presentations()]
        orbit = set(views)
        seen.update(orbit)
        histogram[sum(key in positive for key in views)] += len(orbit)
    assert seen == records.keys()
    return dict(sorted(histogram.items()))


def examine():
    records = {}
    counts, waits, sources, examples = Counter(), Counter(), Counter(), {}
    positive, immediate, original_test = set(), set(), set()
    post_transfer = defaultdict(list)
    marked_frames = []
    for path, events in run_cases():
        key = path[0],path[-1]
        assert key not in records
        records[key] = path,events
        original = masks(path[0])
        retired = 0
        latest_gain = [None]*3
        local_history = [[] for _ in range(3)]
        for i in range(2,len(path),2):
            table = path[i]
            rows = masks(table)
            row, sign, lost = action(path[i-1],table)
            owner, plus, gained = action(path[i-2],path[i-1])
            assert (owner,plus,sign) == (row,'+','-')
            latest_gain[row] = gained
            local_history[row].append((gained,lost))
            retired |= path[i-1] ^ table
            post_transfer[path[0],path[i-2],path[i-1],table].append((key,i))
            counts['completed_losses'] += 1
            if retired & table & ~path[0]:
                counts['cuts_with_regained_noninitial'] += 1
                if i == len(path)-1:
                    counts['terminal_with_regained_noninitial'] += 1
                    examples.setdefault('regained_noninitial_can_stop',(key,i))

            live = retired & table & path[0]
            predictions = {j:forecast for j,history in enumerate(local_history)
                           if (forecast:=next_local_replacement(history)) is not None}
            detectable = sum(1 << (4*j+z) for j,z in enumerate(latest_gain)
                             if z is not None and original[j] & (1<<z))
            assert detectable == live
            if not live:
                assert not predictions
                continue
            assert live.bit_count() == 1 and i < len(path)-1
            pivot,z = divmod(live.bit_length()-1,4)
            y = local_forecast(original[pivot],rows[pivot],z)
            assert predictions == {pivot:(y,z)}
            counts['regained_floor_cuts'] += 1
            positive.add(key)
            marked_frames.append((key,i,pivot,z,y,row))
            active, = [e for e in events if e['start'] < i < e['end']]
            assert active['kind'] == 'buffered_cycle' and active['buffer'] == z
            assert active['edges'][0][1:] == [y,pivot]
            assert masks(path[-1])[pivot] == 15 ^ original[pivot]
            j = next(j for j in range(i,len(path)-1) if action(path[j],path[j+1])[0]==pivot)
            assert action(path[j],path[j+1]) == (pivot,'+',y)
            assert action(path[j+1],path[j+2]) == (pivot,'-',z)
            assert active['end'] == j+2
            spare = vacancy(rows)
            assert (j==i) == (spare==y)
            waits[j-i] += 1
            sources[(original[row].bit_count(),row==pivot,j==i)] += 1
            if j==i:
                immediate.add(key)
            if original[row].bit_count() in (1,3) and row!=pivot and not rows[pivot] & (1<<lost):
                assert spare == lost == y and j==i
                counts['registered_remote_cuts'] += 1
                original_test.add(key)
                examples.setdefault('remote_source',(key,i))

    assert len(records)==10128 and len(marked_frames)==1332
    # Hold fixed the whole initial table and the complete most recent transfer,
    # including the two physical snapshots immediately before the common cut.
    matched = Counter()
    for key,i,pivot,z,y,row in marked_frames:
        path = records[key][0]
        choices = post_transfer[path[0],path[i-2],path[i-1],path[i]]
        stops = [(k,n) for k,n in choices if n == len(records[k][0])-1]
        if stops:
            matched['all_marked_with_matching_stop'] += 1
            if any(n==i for k,n in stops):
                matched['also_same_edit_count'] += 1
            if row != pivot and vacancy(masks(path[i])) == y:
                matched['immediate_remote_with_matching_stop'] += 1
                if 'matched_stop' not in examples:
                    examples['matched_positive'] = key,i
                    examples['matched_stop'] = stops[0]
    selected = {label:witness(records[key],frame) for label,(key,frame) in examples.items()}
    return dict(calls=len(records),counts={k:counts[k] for k in (
                    'completed_losses','regained_floor_cuts','registered_remote_cuts',
                    'cuts_with_regained_noninitial','terminal_with_regained_noninitial')},
                calls_with_reentry=len(positive),calls_with_immediate_cleanup=len(immediate),
                calls_with_registered_remote_test=len(original_test),
                intervening_edits=dict(sorted(waits.items())),
                sources=[dict(width=w,at_pivot=p,immediate=q,cuts=n)
                         for (w,p,q),n in sorted(sources.items())],
                matching_stop_controls=dict(matched),
                presentation_histogram_for_any_reentry=orbit_counts(positive,records),
                presentation_histogram_for_registered_remote_test=orbit_counts(original_test,records),
                examples=selected)


def equal_table_audit():
    first = [[0],[0,1,2],[1,2,3]]
    second = [[0],[1,2,3],[0,1,2]]
    center = [[0],[1,2,3],[1,2,3]]
    results = []
    for start,goal in ((first,second),(second,first)):
        for target in (goal,center):
            s,t = space.encode(start),space.encode(target)
            rec = space.stock(s,t)
            assert rec['path'][2] == center
            pending = []
            for j, (left,right) in enumerate(zip(start,target)):
                pending.extend((x,y,j) for x,y in zip(sorted(set(left)-set(right)),
                                                      sorted(set(right)-set(left))))
            e = rec['events'][0]
            assert e['kind']=='direct_vacancy' and e['end']==2
            pending.remove((e['source'],e['target'],e['row']))
            if pending:
                edge, = pending
                next_event = rec['events'][1]
                assert edge == (next_event['source'],0,next_event['row'])
            else:
                assert len(rec['path'])==3
            results.append(dict(initial=start,target=target,cut=center,previous_source=e['row'],
                                remaining_edges=pending,events=rec['events']))
    return results


def exclusion_census():
    counts = Counter()
    for path,events in run_cases(tight=False):
        target = path[-1]
        counts['calls'] += 1
        for left,right in zip(path,path[1:]):
            lost = left & ~right
            if lost:
                assert not lost & target
                counts['primitive_losses'] += 1
                if not lost & path[0]:
                    counts['losses_of_noninitial_cells'] += 1
    assert counts['calls']==113028
    return dict(counts)


if __name__=='__main__':
    print(json.dumps(dict(census=examine(),equal_table=equal_table_audit(),
                          terminal_exclusion=exclusion_census()),sort_keys=True,indent=2))
