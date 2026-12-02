"""Test whether an archived start and return carrier encode the live original grade."""
from collections import Counter
import json
from check import frozen_response
from model import certificate, direct_grade, initial_owners, move, producer, rank, transfer, verifier


def cohort():
    data = certificate()
    counts = Counter()
    shortest = {}
    conflicts = {}
    for index, case in enumerate(data['cases']):
        if case['failure'] is not None:
            counts['failed_calls_skipped'] += 1
            continue
        counts['successful_calls'] += 1
        path = case['path']
        start = tuple(path[0])
        assert list(start) == case['start']
        spec = case['spec']
        tree = verifier.SHAPES[spec['tree']]
        ch, par, _ = verifier.cached_topology(tree)
        owners = initial_owners(start)
        core = list(start)
        seen = {}
        outgoing = {}
        case_flags = set()
        for frame, raw in enumerate(path):
            if frame:
                transfer(owners, *move(path[frame-1],raw), par)
            table = tuple(raw)
            core = [a & b for a,b in zip(core, table)]
            if frame+1 < len(path):
                action = move(raw, path[frame+1])
                state = table, tuple(core)
                seen_actions = outgoing.setdefault(state, {})
                for alternative, prior in seen_actions.items():
                    if alternative == action:
                        continue
                    kinds = ['different_edits']
                    if not action[2] and not alternative[2]:
                        kinds.append('two_different_losses')
                    for kind in kinds:
                        case_flags.add(kind)
                        key = (frame-prior, index, prior)
                        if kind not in conflicts or key < conflicts[kind][0]:
                            conflicts[kind] = key, (index,prior,frame,tuple(core))
                seen_actions[action] = frame
            old = seen.get(table)
            if old:
                previous, saved = old
                for j,(a,b) in enumerate(zip(saved,core)):
                    if a == b or table[j] & ~start[j]:
                        continue
                    family = 'repeated_whole_table'
                    key = (frame-previous, index, previous, j)
                    if family not in shortest or key < shortest[family][0]:
                        shortest[family] = (key, (index,j,previous,frame))
            seen[table] = (frame, tuple(core))
        for flag in case_flags:
            counts['calls_with_'+flag+'_at_same_provenance_state'] += 1
        tracked = Counter((j,site) for (j,_),site in owners.items())
        for (j, origin), actual_owner in owners.items():
            survivor = origin
            while not core[j] >> survivor & 1:
                survivor = par[survivor]
            assert survivor == actual_owner
        for j, (first, last, kept) in enumerate(zip(start,path[-1],core)):
            if last & ~first:
                counts['end_carrier_outside_input'] += 1
                continue
            counts['end_carrier_within_input'] += 1
            prediction = direct_grade(tree, first, last, {v:1 for v in ch if first >> v & 1})
            exact = all(value == tracked[j,v] for v,value in prediction.items())
            assert exact == (last == kept)
            if last == kept:
                counts['endpoint_map_exact'] += 1
                continue
            counts['endpoint_map_wrong'] += 1
            for family in ['strict_or_identity'] + (['identical_label_carrier'] if first == last else []):
                key = (len(path),index,j)
                if family not in shortest or key < shortest[family][0]:
                    shortest[family] = key,(index,j,0,len(path)-1)
    counts.setdefault('calls_with_two_different_losses_at_same_provenance_state', 0)
    return data, counts, shortest, conflicts


def witness(case,index,j,a,b,pc):
    spec=case['spec']; path=case['path']
    tree=verifier.SHAPES[spec['tree']]
    ch,par,_=verifier.cached_topology(tree)
    addr={0:()}
    for p in ch:
        for k,c in enumerate(ch[p]):
            addr[c]=addr[p]+(k,)
    owners=initial_owners(path[0])
    actual={}
    for n, row in enumerate(path[:b+1]):
        if n:
            transfer(owners,*move(path[n-1],row),par)
        if n==a or n==b:
            actual[n]={v:sum(label==j and held==v for (label,_),held in owners.items())
                       for v in ch if row[j]>>v&1}
    src=[v for v in ch if path[0][j]>>v&1]
    kept=list(actual[b])
    predicted=direct_grade(tree,path[0][j],path[b][j],{v:1 for v in src})
    raw=pc.analyze([addr[v] for v in src],[addr[v] for v in kept])
    assert [predicted[v] for v in kept]==raw['fiber_sizes']
    assert predicted!=actual[b]
    discrepancy = {v:actual[b][v]-predicted[v] for v in kept if predicted[v]!=actual[b][v]}
    assert sum(discrepancy.values())==0
    return {'case':index,'label':j,'frame_pair':[a,b],'case_edits':len(path)-1,
            'table_at_first':path[a],'table_at_second':path[b],'same_complete_holdings':path[a]==path[b],
            'initial_table':path[0],'initial_label_mask':path[0][j], 'terminal_label_mask':path[b][j],
            'retained_sites':kept,'archived_fiber_sizes_from_original_start':raw['fiber_sizes'],
            'tracked_grade_at_first':actual[a],'tracked_grade_at_second':actual[b],
            'tracked_minus_inferred_at_second':discrepancy,'edits_between': [move(path[n-1],path[n]) for n in range(a+1,b+1)]}


def palette_challenge(case):
    spec, start = case['spec'], case['start']
    tree = verifier.SHAPES[spec['tree']]
    ch, par, _ = verifier.cached_topology(tree)
    answers = []
    for order in ((0,1,2,3),(0,1,3,2)):
        trace = []
        path = producer.normalize(start,tree,spec['k'],spec['q'],order=order,trace=trace)
        peaks = verifier.path_check(tree,spec['k'],spec['q'],path,start,path[-1])
        assert trace[0] == {'kind':'anchor','pair':[0,1],'label':1,'end':0}
        owners = initial_owners(start)
        for n in range(1,len(path)):
            label,site,is_gain = move(path[n-1],path[n])
            amount = sum(j==label and dest==site for (j,_),dest in owners.items())
            if not is_gain and amount:
                parent = par[site]
                signature = sorted(mask.bit_count() for mask in start if mask >> parent & 1)
                answers.append({'palette':order,'first_anchor':trace[0],
                    'first_positive_loss':[label,site,parent,amount],
                    'prior_primitive_edits':n-1,'rank_at_cut':rank(tree,tuple(path[n])),
                    'parent_initial_label_support_sizes':signature,'verifier_excursions':peaks})
                break
            transfer(owners,label,site,is_gain,par)
    assert [a['first_positive_loss'] for a in answers] == [[2,7,5,1],[2,3,1,1]]
    assert answers[0]['parent_initial_label_support_sizes'] != answers[1]['parent_initial_label_support_sizes']
    return answers


if __name__=='__main__':
    data, counts, shortest, conflicts = cohort()
    pc = frozen_response()
    examples = {k:witness(data['cases'][n],n,j,a,b,pc) for k,(_, (n,j,a,b)) in shortest.items()}
    conflicting_calls = {}
    for kind, (_, (i,a,b,core)) in conflicts.items():
        case = data['cases'][i]
        path = case['path']
        tree = verifier.SHAPES[case['spec']['tree']]
        ch, par, _ = verifier.cached_topology(tree)
        owners = initial_owners(path[0])
        saved = {}
        for t in range(b+1):
            if t:
                transfer(owners,*move(path[t-1],path[t]),par)
            if t in (a,b):
                saved[t] = dict(owners)
        assert saved[a] == saved[b] and path[a] == path[b]
        conflicting_calls[kind] = {'case':i,'frames':[a,b], 'initial_table':path[0],
            'holdings':path[a], 'persistent_masks':core, 'all_original_owners_identical':True,
            'next_edits':[move(path[a],path[a+1]),move(path[b],path[b+1])],
            'edits_between':[move(path[t],path[t+1]) for t in range(a,b)]}
    challenge = palette_challenge(data['cases'][316])
    print(json.dumps({'counts':counts,'examples':examples,'conflicting_calls':conflicting_calls,
                      'case_316_same_anchor_positive_loss':challenge},
                     sort_keys=True,indent=2))
