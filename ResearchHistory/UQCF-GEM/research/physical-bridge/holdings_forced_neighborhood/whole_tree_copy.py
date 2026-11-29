"""Find renaming-invariant same-label writes in the full prepared tree."""
from collections import Counter
from functools import lru_cache
from itertools import combinations, permutations
import json

from anchored_withdrawal import all_completions
from exchange_boundary import native_errors, nodes_of, profile
from two_sided_receiver import layout, replay


def refine(edges, left, right):
    """Shared color refinement for two copies, with already paired vertices individualized."""
    while True:
        def keys(colors):
            return [(colors[i], tuple(tuple(sorted(colors[j] for j in nbrs)) for nbrs in edge))
                    for i, edge in enumerate(edges)]
        a, b = keys(left), keys(right)
        palette = {s: j for j,s in enumerate(sorted(set(a+b)))}
        na, nb = [palette[s] for s in a], [palette[s] for s in b]
        if Counter(na) != Counter(nb):
            return None
        if len(set(na)) == len(set(left)):
            return na,nb
        left,right = na,nb


def isomorphism(edges, left, right):
    pair = refine(edges,left,right)
    if pair is None:
        return None
    a,b = pair
    sizes = Counter(a)
    options = [(n,c) for c,n in sizes.items() if n>1]
    if not options:
        mapping = [b.index(c) for c in a]
        valid = all({mapping[j] for j in group} == set(target)
                   for i,row in enumerate(edges)
                   for group,target in zip(row,edges[mapping[i]]))
        return mapping if valid else None
    _, c = min(options)
    i = a.index(c)
    fresh = max(a)+1
    a[i] = fresh
    for j in range(len(b)):
        if b[j] == c:
            trial = list(b)
            trial[j] = fresh
            witness = isomorphism(edges,a,trial)
            if witness is not None:
                return witness
    return None


def colored_tree(rows, parents):
    n = len(rows)
    k = len(rows[0])
    nodes = nodes_of(parents)
    edges = [(kids, [parents[i]] if i else [], [n+x for x in rows[i]])
             for i,kids in enumerate(nodes)]
    edges += [([], [], [i for i,r in enumerate(rows) if x in r]) for x in range(k)]
    base = [0]*n + [1]*k
    return edges,base


def automorphism_orbits(rows, parents):
    n = len(rows)
    edges,base = colored_tree(rows,parents)
    colors,_ = refine(edges,base,base)
    orbits = []
    for c in sorted(set(colors)):
        candidates = [i for i,v in enumerate(colors) if v==c]
        while candidates:
            i = candidates[0]
            orbit = [i]
            for j in candidates[1:]:
                a,b = list(colors),list(colors)
                a[i] = b[j] = max(colors)+1
                if isomorphism(edges,a,b) is not None:
                    orbit.append(j)
            orbits.append(orbit)
            candidates = [v for v in candidates if v not in orbit]
    return ([o for o in orbits if o[0]<n],
            [[v-n for v in o] for o in orbits if o[0]>=n])


def signed_primitives(rows, nodes, targets, site_orbits, label_orbits):
    accepted = []
    for s in site_orbits:
        if len(s)!=1 or s==[0]:
            continue
        for lab in label_orbits:
            if len(lab)!=1:
                continue
            i,x = s[0],lab[0]
            end = list(rows)
            end[i] = end[i] ^ {x}
            if not native_errors([rows,tuple(end)],nodes,targets):
                accepted.append((i,x,x in end[i]))
    return sorted(accepted)


def selections(items):
    for k in range(1,len(items)+1):
        yield from combinations(items,k)


def add(rows, sites, x):
    changed = list(rows)
    for i in sites:
        changed[i] = rows[i] | {x}
    return tuple(changed)


def copy_choices(rows, parents, nodes, targets, site_orbits, label_orbits):
    """All invariant sets adding one label; every ordering must be legal from this exact start."""
    assert profile(rows,nodes)==targets
    all_moves = {}
    for lab in label_orbits:
        if len(lab)!=1:
            continue
        x, = lab
        eligible = [s for s in site_orbits if all(i and x not in rows[i] and x in rows[parents[i]]
                                                 for i in s)]
        for subset in selections(eligible):
            sites = tuple(sorted(i for orbit in subset for i in orbit))
            end = add(rows,sites,x)
            # Nesting holds in every ordering since each parent held x in the start.
            # With additions only, every local cover rank is nonincreasing.
            loss = sum(targets[i]-v for i,v in profile(end,nodes).items())
            if loss <= 1:
                all_moves[(x,sites)] = loss
    return all_moves


def decode(rows, parents, nodes, targets):
    so,lo = automorphism_orbits(rows,parents)
    primitives = signed_primitives(rows,nodes,targets,so,lo)
    return so,lo,primitives,copy_choices(rows,parents,nodes,targets,so,lo)


def check_orders(rows, sites, x, nodes, targets, loss):
    for order in permutations(sites):
        trace = [rows]
        for i in order:
            trace.append(add(trace[-1],[i],x))
        assert not native_errors(trace,nodes,targets)
        assert sum(abs(v-targets[i]) for i,v in profile(trace[-1],nodes).items())==loss


def reverse_names_check(rows,parents,targets,primitives,choices):
    # Root remains in slot zero, as required by the stock verifier.
    n,k = len(rows),len(rows[0])
    site = [0]+list(range(n-1,0,-1))
    label = list(reversed(range(k)))
    moved = [None]*n
    tree = [-1]*n
    for i,p in enumerate(parents):
        moved[site[i]] = frozenset(label[x] for x in rows[i])
        if i:
            tree[site[i]] = site[p]
    _,_,test_primitives,test_choices = decode(tuple(moved),tree,nodes_of(tree),
                                               {site[i]:q for i,q in targets.items()})
    assert set(test_primitives)=={(site[i],label[x],a) for i,x,a in primitives}
    assert test_choices=={(label[x],tuple(sorted(site[i] for i in sites))):loss
                          for (x,sites),loss in choices.items()}


def peripheral_controls(initial,names,parents,nodes,targets):
    result = []
    for leaf in nodes[0]:
        if nodes[leaf]:
            continue
        other = add(initial,[leaf],1)
        assert not native_errors([initial,other],nodes,targets) and profile(other,nodes)==targets
        _,_,primitive,choices = decode(other,parents,nodes,targets)
        reverse_names_check(other,parents,targets,primitive,choices)
        surviving = [key for key,d in choices.items() if d==0]
        assert not surviving
        attempted = add(other,[names.index('P1')],1)
        assert not native_errors([other,attempted],nodes,targets)
        assert profile(attempted,nodes)[0]==targets[0]-1
        assert all(initial[names.index(s)]==other[names.index(s)] for s in ('P1','H','T','W'))
        result.append(dict(only_extra_membership=names[leaf],exact_equivariant_copy_sets=len(surviving),
                           root_rank_after_tried_P1_copy=targets[0]-1))
    assert len(result)==3
    return result


def full_run(depth):
    names, stages, _ = replay(depth)
    initial = stages[-1]
    tree, = all_completions(dict(zip(names,stages[0])))
    parents = layout(names,tree)
    nodes = nodes_of(parents)
    targets = profile(initial,nodes)
    queue = [initial]
    edges = {}
    states = []
    for rows in queue:
        so,lo,primitives,choices = decode(rows,parents,nodes,targets)
        reverse_names_check(rows,parents,targets,primitives,choices)
        accepted = []
        for (x,sites),loss in sorted(choices.items()):
            check_orders(rows,sites,x,nodes,targets,loss)
            if loss==0:
                end = add(rows,sites,x)
                accepted.append(end)
                if end not in queue:
                    queue.append(end)
        edges[rows] = accepted
        states.append(dict(holders_of_1=sorted(names[i] for i,r in enumerate(rows) if 1 in r),
                           fixed_sites=sorted(names[o[0]] for o in so if len(o)==1),
                           fixed_labels=sorted(o[0] for o in lo if len(o)==1),
                           invariant_signed_primitives=sorted((names[i],x,'+' if a else '-')
                                                             for i,x,a in primitives),
                           invariant_one_label_additions=sorted((x,sorted(names[i] for i in sites),loss)
                                                              for (x,sites),loss in choices.items())))
    @lru_cache(None)
    def ways(rows):
        return sum(ways(f) for f in edges[rows]) if edges[rows] else 1

    terminal, = [rows for rows,ends in edges.items() if not ends]
    assert states[0]['invariant_signed_primitives']==[('P1',1,'+')]
    assert all((0 in r)==(1 in r) for r in terminal)
    assert all(r-{1}==s-{1} for r,s in zip(terminal,initial))
    assert all(row <= end for rows in queue for row,end in zip(rows,terminal))
    # Independently build the candidate state AND edge sets from the two arms of the tree.
    arm_a = ['H','W']
    arm_b = ['P'+str(i) for i in range(2,depth+1)]+['T']
    def prefix(u,v):
        names_held = set(['P1']+arm_a[:u]+arm_b[:v])
        return add(initial,[i for i,s in enumerate(names) if s in names_held],1)
    reference = {initial:{prefix(0,0)}}
    for u in range(len(arm_a)+1):
        for v in range(len(arm_b)+1):
            if depth==2 and u!=v:
                continue
            reference[prefix(u,v)] = {prefix(u+a,v+b) for a,b in ((0,1),(1,0),(1,1))
                                       if u+a<=len(arm_a) and v+b<=len(arm_b)
                                       and (depth!=2 or a==b)}
    assert reference == {s:set(ends) for s,ends in edges.items()}
    assert ways(initial)=={2:1,3:25,4:41}[depth]
    answer = dict(sites=len(names),exact_states=len(edges),exact_transitions=sum(map(len,edges.values())),
                  maximal_batch_histories=ways(initial),terminal_states=1,
                  final_footprint=sorted(names[i] for i,s in enumerate(terminal) if 1 in s),
                  states=states)
    answer['one_bit_peripheral_controls'] = peripheral_controls(initial,names,parents,nodes,targets)
    if depth==2:
        assert states[1]['invariant_signed_primitives']==[('P1',1,'-')]
        # A different invariant rank-exact opening copies several different labels.
        h,p = names.index('H'),names.index('P2')
        cells = [(h,x) for x in sorted(initial[p]-initial[h])]+[(p,x) for x in sorted(initial[h]-initial[p])]
        assert len(cells)==6
        count = 0
        for order in permutations(cells):
            frames = [initial]
            for i,x in order:
                frames.append(add(frames[-1],[i],x))
            assert not native_errors(frames,nodes,targets)
            assert all(profile(f,nodes)==targets for f in frames)
            count += 1
        answer['multi_label_counterexample']=dict(additions=6,orders_stock_verified=count,
                                                   recipients=['H','P2'])
    return answer


if __name__ == '__main__':
    print(json.dumps([full_run(d) for d in (2,3,4)],indent=2,sort_keys=True))
