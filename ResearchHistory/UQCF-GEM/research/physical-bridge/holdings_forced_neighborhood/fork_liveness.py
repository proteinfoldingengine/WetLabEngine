"""Test recurrent histories and stable records at the previously measured P1 fork."""
from functools import lru_cache
from itertools import combinations, permutations
import json

from collective_copy_closure import change
from reconstructed_copy import independent_moves, moves, parent_set, preparation, safe, trees
from replay import atom, atom_verifier, producer, verifier
from two_sided_receiver import columns, holdings
from whole_tree_copy import isomorphism


@lru_cache(None)
def accepted_losses(rows, parent):
    views = columns(rows)
    accepted = {}
    for x, sites in enumerate(views):
        for i in sites:
            try:
                rec = atom.atomic(parent, views, x, i)
            except ValueError:
                continue
            assert atom_verifier.verify_atomic(rec) == (rec['delta_h'], rec['trigger'])
            accepted[i, x] = rec
    expected = {(i, x) for i in range(1, len(rows)) if len(rows[i]) > 1
                for x in rows[i] if not any(parent[j] == i and x in rows[j] for j in range(1, len(rows)))}
    assert expected == accepted.keys()
    return accepted


def holding_graph(rows):
    n = len(rows)
    edges = [([n+x for x in row],) for row in rows]
    edges += [([i for i, row in enumerate(rows) if x in row],) for x in range(len(rows[0]))]
    return edges, [0]*n + [1]*len(rows[0])


def same_orbit(rows, a, b):
    n = len(rows)
    edges, colors = holding_graph(rows)
    left, right = colors.copy(), colors.copy()
    left[a[0]] = right[b[0]] = 2
    left[n+a[1]] = right[n+b[1]] = 3
    return isomorphism(edges, left, right) is not None


def loss_batches(rows, targets):
    families = trees(rows, targets)
    assert set(families) == parent_set(rows, targets)
    raw = set.intersection(*(set(accepted_losses(rows, p)) for p in families))
    # Feasibility of the deletion on all trees by itself is insufficient for symmetry.
    eligible = set(raw)
    present = [(i, x) for i in range(1,len(rows)) for x in rows[i]]
    orbits = []
    while eligible:
        rep = min(eligible)
        orbit = {c for c in present if same_orbit(rows, rep, c)}
        eligible -= orbit
        if orbit <= raw:
            orbits.append(sorted(orbit))
    active = {}
    for k in range(1, len(orbits)+1):
        for sub in combinations(orbits, k):
            batch = tuple(c for group in sub for c in group)
            last = None
            for order in permutations(batch):
                f = rows
                for i,x in order:
                    candidates = trees(f,targets)
                    assert candidates
                    if any((i,x) not in accepted_losses(f,p) for p in candidates):
                        break
                    f = tuple(r-{x} if j==i else r for j,r in enumerate(f))
                    # On accepted paths of this four-state fixture every old tree remains exact.
                    assert set(candidates) <= set(trees(f,targets))
                else:
                    if last is not None:
                        assert last==f
                    last=f
                    continue
                break
            else:
                active[last]=batch
    return raw, active


def canonical_across_fork(rows, parent, permutation):
    children = [[j for j,p in enumerate(parent) if p==i] for i in range(len(rows))]
    order = []
    def visit(i):
        order.append(i)
        return tuple(visit(j) for j in children[i])
    shape = visit(0)
    inputs = [sum(1<<k for k,i in enumerate(order) if x in rows[i]) for x in permutation]
    q = verifier.profile_check(shape,len(inputs),inputs)
    path = producer.normalize(inputs,shape,len(inputs),q)
    goal = verifier.model(shape,q,len(inputs))[2]
    verifier.path_check(shape,len(inputs),q,path,inputs,goal)
    return tuple(q), tuple(goal)


def experiment():
    names,start,q=preparation()
    p1,h,p2,w,t = [names.index(s) for s in ('P1','H','P2','W','T')]
    pending=change(start,[(p1,1)])
    forwarded=change(pending,[(h,1),(p2,1)])
    delivered=change(forwarded,[(w,1),(t,1)])
    states=[start,pending,forwarded,delivered]
    tags=['root','P1','branches','tips']
    result=[]
    for k,rows in enumerate(states):
        copies=moves(rows,q,safe)
        assert set(copies)==independent_moves(rows,q)
        raw,losses=loss_batches(rows,q)
        assert set(copies)==({states[k+1]} if k<3 else set())
        assert set(losses)==({states[k-1]} if k in (1,2) else set())
        result.append(dict(state=tags[k], raw_common_single_losses=sorted((names[i],x) for i,x in raw),
                           invariant_copy_to=[tags[states.index(f)] for f in copies],
                           invariant_loss_to=[tags[states.index(f)] for f in losses],
                           W=sorted(rows[w])))
    # Trigger and normalization diagnostics on each inferred tree; the profile is identical.
    comparisons=0
    for p in trees(pending,q):
        rec=accepted_losses(pending,p)[p1,1]
        assert not rec['trigger'] and rec['tau_before']==rec['tau_after'] and rec['delta_h']==0
        assert holdings(rec['after'],len(names))==start
        for palette in [sorted(start[0]),sorted(start[0],reverse=True)]:
            assert len({canonical_across_fork(s,p,palette) for s in states})==1
            comparisons+=1
    # A raw stock loss can destroy W's named bit as soon as tips hold {0,1}.
    for p in trees(delivered,q):
        rec=accepted_losses(delivered,p)[w,1]
        assert holdings(rec['after'],len(names))[w]=={0}
    return dict(states=result, edges=sum(len(s['invariant_copy_to'])+len(s['invariant_loss_to']) for s in result),
                unique_terminal='tips', nonterminal_cycle=['root','P1','root'],
                common_normal_form_four_state_checks=comparisons,
                P1_erase_trigger=False, raw_W_loss_after_delivery_verified=True)


if __name__=='__main__':
    print(json.dumps(experiment(),indent=2,sort_keys=True))
