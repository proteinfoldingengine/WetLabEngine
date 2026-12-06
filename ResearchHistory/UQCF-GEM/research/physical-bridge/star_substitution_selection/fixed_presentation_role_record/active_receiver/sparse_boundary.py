"""Stock replays, endpoint erasure and graph controls for the sparse exterior relay."""
from collections import deque
from itertools import permutations, product
import json

import relay
import vacancy_space as space


def cell_action(left, right):
    row, role = divmod((left ^ right).bit_length()-1, 4)
    return [row, '+' if right > left else '-', role]


def possible_targets(start):
    widths = space.floors(start)
    return [n for n in space.states_in(space.legal_states(widths)) if space.floors(n)==widths]


def inverse_tables():
    for g in space.presentations():
        undo = [0]*len(g)
        for n, mapped in enumerate(g):
            undo[mapped] = n
        yield g,undo


def all_views(start, targets):
    paths = {t:set() for t in targets}
    for g,undo in inverse_tables():
        for target in targets:
            rec = space.stock(g[start],g[target])
            paths[target].add(tuple(undo[space.encode(v)] for v in rec['path']))
    return paths


def path_to(graph, start, end):
    parents = {start: None}
    todo = deque([start])
    while todo:
        n = todo.popleft()
        if n == end:
            break
        for m in graph[n]:
            if m not in parents:
                parents[m] = n
                todo.append(m)
    out = [end]
    while out[-1] != start:
        out.append(parents[out[-1]])
    return out[::-1]


def graph_checks(start, target, moving, lost, prefix):
    protected = start & target
    bit = 1 << (4*moving + lost)
    comp = list(space.states_in(space.reachable(space.floors(start),start,protected)))
    graph = {n:[m for m in comp if (m^n).bit_count()==1] for n in comp}
    edges = sum(map(len,graph.values()))//2
    assert edges == len(comp)-1
    stock_path = list(map(space.encode, space.stock(start,target)['path']))
    assert path_to(graph,start,target)==stock_path
    assert [cell_action(x,y) for x,y in zip(stock_path,stock_path[1:])][:4] == prefix
    before = set(space.states_in(space.reachable(space.floors(start),start,protected|bit)))
    triples = set()
    for u in before:
        for v in graph[u]:
            if u^v != bit:
                continue
            for w in graph[u]:
                if w not in before:
                    continue
                for z in graph[w]:
                    if z in before:
                        triples.add(tuple(tuple(cell_action(a,b)) for a,b in ((z,w),(w,u),(u,v))))
    expected = {((r,'-',0),(moving,'+',0),(moving,'-',lost)) for r in (0,moving)}
    assert triples == expected
    # Test the first receipt independently of the later exterior loss.
    received = 1 << (4*moving)
    pre_gain = set(space.states_in(space.reachable(space.floors(start),start,protected,received)))
    predecessors = {tuple(cell_action(w,n))
                    for n in pre_gain if n^received in graph[n]
                    for w in graph[n] if w in pre_gain}
    assert predecessors == {(0,'-',0)}
    bare = space.exits(start,target,0,0,0)
    secured = space.exits(start,target,0,0,protected)
    return dict(protected_vertices=len(comp),protected_edges=edges,
                protected_source_exit=secured,bare_source_exit=bare,
                two_edits_before_first_forbidden_loss=sorted(triples),
                edit_before_first_exterior_receipt=sorted(predecessors))


def cases():
    data = []
    for rows, moving, spare, lost in [([[0],[1,2,3],[0,2,3]],1,1,3),
                                     ([[0],[0,1,2],[1,2,3]],2,3,1)]:
        start = space.encode(rows)
        targets = possible_targets(start)
        runs = all_views(start,targets)
        masks = {'both':(1<<7)|(1<<9), 'only_B':1<<7, 'only_C':1<<9, 'neither':0}
        controls = {}
        for name,mask in masks.items():
            allowed = [t for t in targets if not t&mask]
            first = {tuple(cell_action(p[0],p[1])) if len(p)>1 else ('stop',)
                     for t in allowed for p in runs[t]}
            controls[name] = dict(targets=len(allowed), first_actions=sorted(first,key=str))
        exterior_controls = {}
        for name in ('both_hold_old_role', 'one_exterior_change'):
            allowed = []
            for t in targets:
                ext = space.decode(t)[1:]
                rule = (all(0 in r for r in ext) if name == 'both_hold_old_role'
                        else sum(r != s for r, s in zip(ext, rows[1:])) <= 1)
                if rule:
                    allowed.append(t)
            acts = {tuple(cell_action(p[0],p[1])) if len(p)>1 else ('stop',)
                    for t in allowed for p in runs[t]}
            exterior_controls[name] = dict(targets=len(allowed),first_actions=sorted(acts,key=str))
            assert len(acts) > 1
        compatible = [t for t in targets if not t & masks['both']]
        assert {tuple(space.decode(t)[0]) for t in compatible} == {(1,),(3,)} and len(compatible)==2
        prefix = [[0,'+',spare],[0,'-',0],[moving,'+',0],[moving,'-',lost]]
        evidence = []
        for t in compatible:
            p, = runs[t]
            assert [cell_action(a,b) for a,b in zip(p,p[1:])][:4] == prefix
            rec = space.stock(start,t)
            def peers(table):
                return [j for j in (1,2) if set(table[0]).intersection(table[j])]
            assert peers(rec['path'][0]) == [3-moving]
            assert peers(rec['path'][2]) == [moving]
            assert cell_action(p[2],p[3]) == [moving,'+',0]
            evidence.append(dict(target=space.decode(t),path=rec['path'],events=rec['events'],
                                 graph=graph_checks(start,t,moving,lost,prefix),
                                 sha256=relay.digest(rec)))
        data.append(dict(initial=rows,controls=controls,anonymous_rule_ablations=exterior_controls,
                         compatible=evidence))
    return data


def other_registered_controls():
    start = space.encode([[0,1],[2,3],[0,1,2]])
    runs = all_views(start,possible_targets(start))
    out = {}
    for name,mask in [('fixed_wide_only',1<<11), ('loss_and_fixed_wide',(1<<6)|(1<<11)),
                      ('two_exterior_losses',(1<<6)|(1<<10))]:
        accepted = {t:v for t,v in runs.items() if not t & mask}
        first, next_gain = set(),set()
        for paths in accepted.values():
            for p in paths:
                if len(p)==1:
                    first.add(('stop',))
                    continue
                first.add(tuple(cell_action(p[0],p[1])))
                if name == 'two_exterior_losses':
                    i = next(i for i in range(2,len(p),2) if p[i-1]^p[i]==1<<10)
                    next_gain.add(tuple(cell_action(p[i],p[i+1])))
        counts = dict(targets=len(accepted),first_actions=sorted(first,key=str),
                      targets_omitting_A3=sum(not t&(1<<3) for t in accepted))
        if name == 'two_exterior_losses':
            assert next_gain == {(0,'+',2)}
            counts['next_after_C_loses_2'] = sorted(next_gain)
        else:
            assert first - {('stop',)} == {(0,'+',3)}
        out[name] = counts
    wide_tests = []
    for missing in (2,3):
        rows = [[0,1],[2,3],sorted(set(range(4))-{missing})]
        start = space.encode(rows)
        paths = all_views(start,possible_targets(start))
        accepted = [t for t in paths if not t & (1 << (8+missing))]
        first = {tuple(cell_action(p[0],p[1])) for t in accepted if t!=start for p in paths[t]}
        unconstrained = {tuple(cell_action(p[0],p[1])) for t in paths if t!=start for p in paths[t]}
        assert start in accepted and len(accepted)==12 and first=={(0,'+',missing)}
        assert len(unconstrained)>1
        # Any legal first gain is reversible, so it can precede a protected
        # target-reaching walk by immediately undoing it.
        near = [start^bit for bit in space.BITS if start^bit>start
                and space.legal_states(space.floors(start)) & (1 << (start^bit))]
        with_detours = [cell_action(start,n) for n in near]
        assert len(with_detours)==2
        wide_tests.append(dict(initial=rows,nonidentity_targets=11,idle_targets=1,
                               stock_first_gain=sorted(first),
                               first_gains_without_retention=sorted(unconstrained),
                               legal_first_gains_with_detours=with_detours))
    out['widest_row'] = wide_tests
    return out


def generic(k):
    roles = set(range(k))
    rows = [[0], sorted(roles-{0}), sorted(roles-{1})]
    endpoints = []
    # Generate from the anonymous exterior predicate with no receiver target.
    for holes in product(range(k),repeat=2):
        ext = [sorted(roles-{hole}) for hole in holes]
        if not all(0 in row for row in ext) or sum(a!=b for a,b in zip(rows[1:],ext))>1:
            continue
        for role in set(holes):
            endpoints.append([[role],*ext])
    assert len(endpoints)==2*k-3
    if k <= 5:
        label_orders = list(permutations(range(k)))
    else:
        label_orders = sorted({tuple((offset+sign*x)%k for x in range(k))
                               for offset in range(k) for sign in (-1,1)})
    checked = 0
    for target in endpoints:
        hole, = roles-set(target[1])
        expected = [[0,'+',1],[0,'-',0],[1,'+',0],[1,'-',hole]]
        if target[0] != [1]:
            expected += [[0,'+',hole],[0,'-',1]]
        for labels in label_orders:
            for order in permutations(range(3)):
                def mapping(table):
                    return [sorted(labels[x] for x in table[i]) for i in order]
                initial, end = mapping(rows), mapping(target)
                case = relay.universe.case('M2','degree2',k,list(map(len,initial)),None,initial,
                                           {'target':end})
                rec = relay.mechanisms.produce(case)
                assert rec['status']=='PASS' and not relay.verifier.verify_record(case,rec)
                moves = []
                for a,b in zip(rec['path'],rec['path'][1:]):
                    j, = [j for j in range(3) if a[j]!=b[j]]
                    x, = set(a[j])^set(b[j])
                    moves.append([order[j], '+' if x in b[j] else '-', labels.index(x)])
                assert moves==expected
                checked+=1
    return dict(k=k,endpoints=len(endpoints),presentations_per_endpoint=len(label_orders)*6,
                stock_records=checked)


if __name__ == '__main__':
    print(json.dumps(dict(shared_mandate=cases(),additional_controls=other_registered_controls(),
                          family=[generic(k) for k in range(3,9)]),sort_keys=True,indent=2))
