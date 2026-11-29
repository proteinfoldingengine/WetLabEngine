"""Test terminal X records after atomic withdrawal, with and without an M1 packet."""
import json
from collections import Counter
from itertools import combinations, permutations, product

from cut_boundary import PRIOR, SITES, endpoint
from replay import atom, atom_verifier, block_partitions, parent_assignments, producer, verifier
from write import case, clone_verifier, produce


def completions(rows, cap):
    a = parent_assignments(rows,cap)
    assert a == block_partitions(rows,cap)
    return sorted(a)


def preparations(rows, tree):
    names = list(rows)
    labels = sorted(rows['R'])
    parents = dict(tree)
    parent_indices = [-1] + [names.index(parents[n]) for n in names[1:]]
    assert all(p<i for i,p in enumerate(parent_indices))
    views = [[i for i,row in enumerate(rows.values()) if x in row] for x in labels]
    results = {}
    for site in ('Y','Z'):
        receipt = atom.atomic(parent_indices,views,0,names.index(site))
        assert atom_verifier.verify_atomic(receipt) == (1,True)
        assert (receipt['h_before'], receipt['h_after']) == (1,2)
        after = {site_name:frozenset(x for x,vs in enumerate(receipt['after']) if i in vs)
                 for i,site_name in enumerate(names)}
        assert after[site] == rows[site]-{0}
        assert all(after[n] == rows[n] for n in names if n!=site)
        results[site] = after
    assert sorted(map(len,results['Y'].values())) == sorted(map(len,results['Z'].values()))
    assert all(sum(x in r for r in results['Y'].values()) == sum(x in r for r in results['Z'].values())
               for x in labels)
    return results


def packet_control(prior, prepared, all_row_orders):
    names = tuple(prior)
    orders = list(permutations(names)) if all_row_orders else [names]
    collisions = comparisons = 0
    keep_states = {}
    for priority in permutations(sorted(prior['R'])):
        rank = {x:i for i,x in enumerate(priority)}
        for order in orders:
            both = []
            for site,rows in prepared.items():
                survivor, = rows[site]
                keep, undo = (dict(zip(names,endpoint(tuple(rows.values()),a,s)))
                              for a,s in ((survivor,0),(0,survivor)))
                assert undo == prior
                keep_states[site] = keep
                request = case('M1','layers',len(priority),[1]*len(names),1,
                               [sorted(rank[x] for x in rows[n]) for n in order],{'peak':2})
                r = produce(request)
                assert r['status']=='PASS' and not clone_verifier.verify_record(request,r)
                final = {n:frozenset(priority[i] for i in row) for n,row in zip(order,r['path'][-1])}
                assert final == (undo if rank[0]>rank[survivor] else keep)
                both.append(final)
            comparisons += 1
            match = both[0] == both[1]
            assert match == (rank[0] > max(rank[1],rank[2]))
            if match:
                assert both[0] == prior
                collisions += 1
    assert collisions*3 == comparisons
    return keep_states,dict(matched_presentations=comparisons,identical_complete_states=collisions)


def serializations(edges):
    children = {}
    for child,parent in edges:
        children.setdefault(parent,[]).append(child)
    for orders in product(*(permutations(group) for group in children.values())):
        named_children = dict(zip(children,orders))
        names = []
        def visit(site):
            names.append(site)
            return tuple(visit(child) for child in named_children.get(site,()))
        shape = visit('R')
        yield shape,names


def normalize(rows,shape,names,priority):
    raw = [sum(1<<i for i,name in enumerate(names) if label in rows[name]) for label in priority]
    rank = verifier.profile_check(shape,len(priority),raw)
    path = producer.normalize(raw,shape,len(priority),rank)
    canonical = verifier.model(shape,rank,len(priority))[2]
    verifier.path_check(shape,len(priority),rank,path,raw,canonical)
    final = {name:frozenset(label for label,z in zip(priority,path[-1]) if z&(1<<i))
             for i,name in enumerate(names)}
    return rank, final


def read_final_rows(rows, names, priority):
    # This caller supplies neither a recipient nor the pair for the packet.
    covers = [p for p in combinations(priority,2) if all(r.intersection(p) for r in rows.values())]
    assert not set.intersection(*(set(r) for r in rows.values()))
    assert covers == [tuple(priority[:2])]
    rank = {x:i for i,x in enumerate(priority)}
    request = case('M1','layers',len(priority),[1]*len(rows),1,
                   [sorted(rank[x] for x in rows[n]) for n in names],{'peak':2})
    result = produce(request)
    assert result['status']=='PASS' and not clone_verifier.verify_record(request,result)
    slot = names.index('X')
    return sorted(len(frame[slot]) for frame in (result['path'][0], result['path'][-1]))


def tree_trial(prior, tree, prepared, keep_states):
    n = len(prior)
    labels = sorted(prior['R'])
    internal_x = any(parent=='X' for _,parent in tree)
    pairs = Counter()
    count = 0
    reference = None
    for shape,names in serializations(tree):
        for priority in permutations(labels):
            ranks, finals = {}, {}
            for site,rows in prepared.items():
                ranks[site],finals[site] = normalize(rows,shape,names,priority)
            pair = tuple(len(finals[site]['X']) for site in ('Y','Z'))
            pairs[pair] += 1
            if internal_x:
                assert ranks == {'Y':[1,2],'Z':[2,1]} and pair == (2,1)
            else:
                assert ranks == {'Y':[2],'Z':[2]} and finals['Y'] == finals['Z'] and pair == (1,1)
            if n == 6:
                assert read_final_rows(finals['Y'],names,priority) == [2,2]
                assert read_final_rows(finals['Z'],names,priority) == [1,2]
                # Isolate the receiving row. Enlarge X on the Z endpoint; keep
                # both of its descendants and all other sites exactly as reached.
                expanded = dict(finals['Z'], X=finals['Y']['X'])
                assert finals['Z']['X'] < expanded['X']
                assert all(expanded[child] <= expanded[parent] for child,parent in tree)
                assert read_final_rows(expanded,names,priority) == [2,2]
            # Test every possible M1 terminal state, independently of which
            # row or priority order produced it in the preceding operation.
            common = None
            for rows in (prior,keep_states['Y'],keep_states['Z']):
                assert set.intersection(*(set(r) for r in rows.values()))
                rank,final = normalize(rows,shape,names,priority)
                assert rank == [1]*len(rank)
                if common is None:
                    common = final
                assert final == common and len(final['X']) == 1
            if reference is None:
                reference = dict(named_traversal=names,priority=priority,profiles=ranks,
                                 terminal={site:{s:sorted(r) for s,r in f.items()}
                                           for site,f in finals.items()},
                                 packet_first_terminal={s:sorted(r) for s,r in common.items()})
                # A second invocation on the admitted direct endpoint returns to it.
                for site in prepared:
                    _,again = normalize(finals[site],shape,names,priority)
                    assert again == finals[site]
            count += 1
    expected = (12*120 if n==6 else (4 if internal_x else 24)*24)
    assert count == expected
    return dict(tree=tree,presentations=count,X_terminal_sizes_Y_then_Z={str(k):v for k,v in pairs.items()},
                reference=reference, later_reader_checks=(3*count if n==6 else 0))


def main():
    five = dict(zip(SITES,PRIOR))
    six = dict(five,R=five['R']|{4},W=frozenset((0,4)))
    report = {}
    for name,prior in [('five',five),('six',six)]:
        primary = completions(prior,4)
        assert len(primary) == (2 if name=='five' else 1)
        prepared = preparations(prior,primary[0])
        for tree in primary:
            assert preparations(prior,tree) == prepared
        relaxed = completions(prior,5)
        assert len(relaxed) == 2
        for rows in prepared.values():
            assert completions(rows,4) == primary and completions(rows,5) == relaxed
        keep_states,collision = packet_control(prior,prepared,all_row_orders=(name=='five'))
        report[name] = dict(prior={s:sorted(r) for s,r in prior.items()},trees_cap_five=relaxed,
                            packet_control=collision,
                            direct_and_packet_first=[tree_trial(prior,t,prepared,keep_states) for t in primary])
    print(json.dumps(report,sort_keys=True,indent=2))


if __name__ == '__main__':
    main()
