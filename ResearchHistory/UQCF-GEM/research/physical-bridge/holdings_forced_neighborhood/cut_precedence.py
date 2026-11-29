"""Compare frozen and remeasured contracts on the six-site withdrawal."""
import json
from collections import Counter
from itertools import permutations
from terminal_record import PRIOR, SITES, atom, atom_verifier, case, clone_verifier, completions
from terminal_record import preparations, produce, producer, serializations, verifier
from write import tau

PRIOR_SIX = dict(dict(zip(SITES,PRIOR)),R=PRIOR[0]|{4},W=frozenset((0,4)))


def masks(rows, names, palette):
    return [sum(1<<i for i,n in enumerate(names) if x in rows[n]) for x in palette]


def holdings(vertex, names, palette):
    return {n:frozenset(x for x,z in zip(palette,vertex) if z & (1<<i)) for i,n in enumerate(names)}


def normalize(rows, shape, names, palette, target):
    start = masks(rows,names,palette)
    path = producer.normalize(start,shape,len(palette),target)
    end = verifier.model(shape,target,len(palette))[2]
    verifier.path_check(shape,len(palette),target,path,start,end)
    return holdings(path[-1],names,palette),len(path)-1


def try_stale_profile(rows, shape, names, palette, target):
    start = masks(rows,names,palette)
    actual = verifier.profile_check(shape,len(palette),start)
    assert actual == [1,1] and actual != target
    # Even a candidate consisting of the exact start fails the stock exact-start
    # clause. Give the checker this same candidate as its nominated end, so a
    # mismatched endpoint argument cannot explain the rejection.
    try:
        verifier.path_check(shape,len(palette),target,[start],start,start)
    except verifier.InterfaceNotPreserved as exc:
        assert str(exc) == 'exact canonical endpoint'
    else:
        raise AssertionError('stale start passed the stock path checker')
    try:
        path = producer.normalize(start,shape,len(palette),target)
    except producer.ConstructionFailure as exc:
        return 'producer stopped: ' + str(exc.original)
    try:
        verifier.path_check(shape,len(palette),target,path,start,verifier.model(shape,target,len(palette))[2])
    except verifier.InterfaceNotPreserved as exc:
        return 'returned path rejected: ' + str(exc)
    raise AssertionError('stale contract was accepted')


def packet(rows, names, palette, peak):
    index = {x:i for i,x in enumerate(palette)}
    encoded = [sorted(index[x] for x in rows[n]) for n in names]
    request = case('M1','layers',len(palette),[1]*len(rows),1,encoded,{'peak':peak})
    result = produce(request)
    assert result['status']=='PASS' and not clone_verifier.verify_record(request,result)
    return {n:frozenset(palette[i] for i in row) for n,row in zip(names,result['path'][-1])}


def witness_views(rows, names, palette):
    return [[i for i,n in enumerate(names) if x in rows[n]] for x in palette]


def certificate_controls(prior, prepared, tree):
    parents = dict(tree)
    names = list(prior)
    palette = sorted(prior['R'])
    p = [-1]+[names.index(parents[n]) for n in names[1:]]
    start = witness_views(prior,names,palette)
    result = {}
    for site,rows in prepared.items():
        reached = witness_views(rows,names,palette)
        cut = atom.factor(p,start,reached)
        assert atom_verifier.verify_factor(cut)
        receipt, = cut['steps']
        assert receipt['trigger'] and receipt['h_after']==2
        idle = atom.factor(p,reached,reached)
        assert atom_verifier.verify_factor(idle) and idle['steps']==[]
        result[site] = dict(trigger=receipt['trigger'],affected_parent=names[receipt['parent']],
                            source_factor_steps=len(cut['steps']),identity_factor_steps=len(idle['steps']))
    return result


def main():
    tree, = completions(PRIOR_SIX,4)
    prepared = preparations(PRIOR_SIX,tree)
    controls = certificate_controls(PRIOR_SIX,prepared,tree)
    rejection = {s:Counter() for s in prepared}
    fixed_loop_edits = Counter()
    branch_lengths = {s:Counter() for s in prepared}
    runs = joint_rollbacks = 0
    reference = {}
    for shape,names in serializations(tree):
        for palette in permutations(sorted(PRIOR_SIX['R'])):
            # This is the exact [1,1] canonical state on this presented tree.
            one = {n: (PRIOR_SIX['R'] if n=='R' else frozenset((palette[0],))) for n in names}
            assert packet(one,names,palette,1) == one
            returned,edits = normalize(one,shape,names,palette,[1,1])
            assert returned == one and edits>0
            fixed_loop_edits[edits] += 1
            packet_ends = {}
            for site,rows in prepared.items():
                target = verifier.profile_check(shape,len(palette),masks(rows,names,palette))
                assert target == ([1,2] if site=='Y' else [2,1])
                peak = tau(list(rows.values()))
                assert peak == 2
                n,_ = normalize(rows,shape,names,palette,target)
                assert n != rows and tau(list(n.values()))==peak
                assert len(n['X']) == (2 if site=='Y' else 1)
                np = packet(n,names,palette,peak)
                p = packet(rows,names,palette,peak)
                assert p != rows and np != n
                for end in (p,np):
                    assert tau(list(end.values()))==1
                    assert verifier.profile_check(shape,len(palette),masks(end,names,palette)) == [1,1]
                rejection[site][try_stale_profile(p,shape,names,palette,target)] += 1
                # If the caller remeasures ranks instead, both continuations
                # are valid and end in exactly the same complete holdings.
                pn,_ = normalize(p,shape,names,palette,[1,1])
                npn,_ = normalize(np,shape,names,palette,[1,1])
                assert pn == npn == one
                assert p != one
                # Collapse calls that repeat the same endpoint. N is a canonical
                # projection with fixed ranks and P does nothing at cover one.
                branch_lengths[site][(2,2+int(np!=one))] += 1
                packet_ends[site] = p
                if runs == 0:
                    reference[site] = dict(profile=target,post_cut_X=sorted(rows['X']),
                                           normalize_X=sorted(n['X']),normalize_packet_X=sorted(np['X']),
                                           packet_X=sorted(p['X']),joint_fixed_X=sorted(one['X']))
            if packet_ends['Y']==packet_ends['Z']:
                assert packet_ends['Y']==PRIOR_SIX
                joint_rollbacks += 1
            runs += 1
    assert runs==1440 and joint_rollbacks==runs//3
    print(json.dumps(dict(certificate_controls=controls,matched_presentations=runs,
                          frozen_normalize_first_acceptances=2*runs,frozen_packet_first_failures=rejection,
                          remeasured_full_state_joins=2*runs,joint_rollbacks=joint_rollbacks,
                          endpoint_change_counts={site:{str(k):v for k,v in c.items()}
                              for site,c in branch_lengths.items()},
                          internal_edits_at_joint_fixed_endpoint=fixed_loop_edits,
                          reference=reference),sort_keys=True,indent=2))


if __name__ == '__main__':
    main()
