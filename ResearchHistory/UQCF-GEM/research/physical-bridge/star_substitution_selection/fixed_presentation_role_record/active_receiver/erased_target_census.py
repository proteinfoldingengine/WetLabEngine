"""Verify target-erased continuations and exterior target facts on the tight M2 domain."""
from collections import Counter, defaultdict
from itertools import combinations
import json

import vacancy_space as space


def tight_records():
    paths = {}
    for case in space.relay.universe.m2(None):
        _, parameters, _, _ = case['identity']
        if parameters['kind'] != 'degree2':
            break
        if sum(parameters['a']) != 7:
            continue
        result = space.relay.mechanisms.produce(case)
        assert result['status'] == 'PASS' and not space.relay.verifier.verify_record(case, result)
        path = tuple(map(space.encode, result['path']))
        paths[path[0],path[-1]] = path
    assert len(paths) == 10128
    return paths


def invariant_inputs(paths):
    seen, equivariant = set(), set()
    for key, path in paths.items():
        if key in seen:
            continue
        orbit = {(g[key[0]],g[key[1]]) for g in space.presentations()}
        seen.update(orbit)
        if all(tuple(g[n] for n in path) == paths[g[key[0]],g[key[1]]] for g in space.presentations()):
            equivariant.update(orbit)
    return equivariant


def continuation(paths):
    equivariant = invariant_inputs(paths)
    counts = defaultdict(Counter)
    receipts = Counter()
    stopping_impossible = 0
    undo_example = receipt_example = None
    source_options = defaultdict(dict)
    for key,path in paths.items():
        start = key[0]
        retired = 0
        for i in range(2,len(path),2):
            lost = path[i-1] ^ path[i]
            row, role = divmod(lost.bit_length()-1,4)
            width = space.floors(start)[row]
            retired |= lost & start
            matches = paths[start,path[i]] == path[:i+1]
            if key in equivariant:
                assert matches and (start,path[i]) in equivariant
            if not matches:
                stopping_impossible += 1
            if i == len(path)-1:
                counts[width]['stop'] += 1
            else:
                added = path[i] ^ path[i+1]
                next_row, next_role = divmod(added.bit_length()-1,4)
                assert next_role == role
                kind = 'undo' if row == next_row else 'remote'
                counts[width][kind] += 1
                if width in (1,3):
                    assert kind == 'remote'
                    if key in equivariant:
                        source_options[path[i],role].setdefault((row,next_row),(key,i))
                if kind == 'undo' and undo_example is None:
                    undo_example = dict(path=list(map(space.decode,path)),loss_frame=i)
            if retired & path[i]:
                assert not matches and i+1<len(path)
                receipts[width] += 1
                if width in (1,3) and receipt_example is None:
                    receipt_example = dict(path=list(map(space.decode,path)),loss_frame=i,
                                           regained=space.decode(retired & path[i]))
    source_witness = None
    for (table, role), options in source_options.items():
        if len(options)<2:
            continue
        witnesses = []
        for (source,receiver),(key,i) in sorted(options.items()):
            witnesses.append(dict(initial=space.decode(key[0]),target=space.decode(key[1]),
                                  loss_frame=i,source=source,receiver=receiver))
        sources = {w['source'] for w in witnesses}
        rows = space.decode(table)
        if (len(sources)==2 and sources=={w['receiver'] for w in witnesses}
                and len({tuple(rows[j]) for j in sources})==1):
            for (key,i) in options.values():
                assert paths[key[0],table] == paths[key][:i+1]
            source_witness = dict(holdings=rows,released_role=role,runs=witnesses,
                                  interchangeable_rows=sorted(sources),
                                  same_prefix_can_stop_for_both=True)
            break
    assert source_witness is not None
    return dict(labeled_calls=len(paths), initial_tables=len({s for s,t in paths}),
                invariant_calls=len(equivariant), source_address_witness=source_witness,
                cuts_by_width=dict(counts), prefixes_incompatible_with_stop=stopping_impossible,
                cuts_with_regained_original_incidence=dict(receipts),
                width_two_undo=undo_example, compulsory_narrow_continuation=receipt_example)


def physical_runs(paths):
    """For each representative start, undo every presentation on every target's full path."""
    groups = defaultdict(list)
    for start, target in paths:
        groups[start].append(target)
    seen = set()
    transforms = []
    for g in space.presentations():
        inverse = [0]*len(g)
        for i,j in enumerate(g):
            inverse[j] = i
        transforms.append((g,inverse))
    for start,targets in groups.items():
        if start in seen:
            continue
        orbit = {g[start] for g,_ in transforms}
        seen.update(orbit)
        outcomes = {}
        for t in targets:
            outcomes[t] = {tuple(inv[n] for n in paths[g[start],g[t]])
                           for g,inv in transforms}
        yield start, outcomes, len(orbit)


def facts(paths):
    metrics = {1: Counter(), 2: Counter()}
    for start, all_runs, weight in physical_runs(paths):
        for size, counts in metrics.items():
            for cells in combinations(range(12), size):
                mask = sum(1 << j for j in cells)
                grouped = defaultdict(list)
                for target in all_runs:
                    grouped[target & mask].append(target)
                for value, targets in grouped.items():
                    if value == start & mask:
                        continue  # This separate population admits the identity.
                    counts['nonempty_changed_facts'] += weight
                    site_rows = {j//4 for j in cells}
                    runs = {path for target in targets for path in all_runs[target]}
                    first = {path[0] ^ path[1] for path in runs}
                    if len(first)==1 and (next(iter(first)).bit_length()-1)//4 not in site_rows:
                        counts['force_first_gain_outside_named_rows'] += weight
                    mandatory = start
                    for target in targets:
                        mandatory &= ~target
                    for loss in space.BITS:
                        if not loss & mandatory:
                            continue
                        next_gains = set()
                        for path in runs:
                            cut = next(i for i in range(2,len(path),2) if path[i-1]^path[i]==loss)
                            next_gains.add(path[cut]^path[cut+1] if cut+1<len(path) else 0)
                        if len(next_gains)!=1 or 0 in next_gains:
                            continue
                        recipient = (next(iter(next_gains)).bit_length()-1)//4
                        if recipient != (loss.bit_length()-1)//4 and recipient not in site_rows:
                            counts['mandate_loss_and_immediate_exterior_gain'] += weight
    return {size: {k: counts[k] for k in ('nonempty_changed_facts',
                                         'force_first_gain_outside_named_rows',
                                         'mandate_loss_and_immediate_exterior_gain')}
            for size, counts in metrics.items()}


if __name__ == '__main__':
    paths = tight_records()
    out = dict(source_loss=continuation(paths), sparse_facts=facts(paths))
    print(json.dumps(out, indent=2, sort_keys=True))
