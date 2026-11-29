"""Copy closure when every write must be valid on every newly reconstructed tree."""
from collections import Counter, defaultdict
from functools import lru_cache
from itertools import combinations, permutations, product
import json

from anchored_withdrawal import child_block_trees, stock_options
from collective_copy_closure import change
from exchange_boundary import native_errors, nodes_of, profile
from two_sided_receiver import columns, holdings, layout, replay
from whole_tree_copy import refine, isomorphism
from write import clone_verifier


@lru_cache(maxsize=20000)
def cover(block):
    return clone_verifier.covering_number(block)


def ranks(rows, parents):
    return tuple(cover(tuple(sorted((rows[i] for i in kids), key=sorted))) if kids else 0
                 for kids in nodes_of(parents))


def connected(parents):
    for i in range(1,len(parents)):
        at = i
        for _ in parents:
            at = parents[at]
            if at == 0:
                break
        else:
            return False
    return True


@lru_cache(maxsize=5000)
def trees(rows, targets):
    """Enumerate child blocks by exact cover, allowing equal holdings when acyclic."""
    n = len(rows)
    hubs = [i for i,q in enumerate(targets) if q]
    min_arity = max(2, n-1-4*(len(hubs)-1))
    options = {}
    for site in hubs:
        possible = [i for i in range(1,n) if i != site and rows[i] <= rows[site]]
        options[site] = []
        for k in range(max(targets[site],min_arity),5):
            for block in combinations(possible,k):
                if cover(tuple(sorted((rows[i] for i in block),key=sorted))) == targets[site]:
                    mask = sum(1<<i for i in block)
                    options[site].append((mask,block))
    order = sorted(hubs,key=lambda i:len(options[i]))
    parents = [-1]*n
    found = []
    def assign(pos,free):
        if pos==len(order):
            if not free and connected(parents):
                found.append(tuple(parents))
            return
        site = order[pos]
        for mask,block in options[site]:
            if mask & free == mask:
                for child in block:
                    parents[child] = site
                assign(pos+1,free ^ mask)
    assign(0,(1<<n)-2)
    return tuple(sorted(found))


def parent_search(rows,targets=None):
    """Independent child-to-parent assignments with capacity and cycle checks."""
    n = len(rows)
    hubs = [i for i,r in enumerate(rows) if sum(j!=i and s<=r for j,s in enumerate(rows))>=2]
    if targets is not None:
        hubs = [i for i in hubs if targets[i]]
    candidates = {i:[j for j in hubs if i!=j and rows[i]<=rows[j]] for i in range(1,n)}
    order = sorted(candidates,key=lambda i:(len(candidates[i]),-len(rows[i]),i))
    degree = [0]*n
    parent = [-1]*n
    result = []
    def assign(pos):
        if pos==len(order):
            if 1 in degree or not connected(parent):
                return
            if targets is None or ranks(rows,parent)==targets:
                result.append(tuple(parent))
            return
        i = order[pos]
        for p in candidates[i]:
            if degree[p]<4:
                degree[p]+=1
                parent[i]=p
                assign(pos+1)
                degree[p]-=1
    assign(0)
    return tuple(sorted(result))


@lru_cache(maxsize=2000)
def incidence_orbits(rows):
    """All symmetries of the holding table, without edges, names or an ordered palette."""
    n = len(rows)
    edges = [([n+x for x in row],) for row in rows]
    edges += [([i for i,row in enumerate(rows) if x in row],) for x in range(len(rows[0]))]
    base = [0]*n+[1]*len(rows[0])
    gens = []
    while True:
        cols,_ = refine(edges,base,base)
        groups = [(k,c) for c,k in Counter(cols).items() if k>1]
        if not groups:
            break
        _,c = min(groups)
        i = cols.index(c)
        fresh = max(cols)+1
        base = cols.copy()
        base[i] = fresh
        for j in range(i+1,len(cols)):
            if cols[j]==c:
                trial=cols.copy()
                trial[j]=fresh
                mapping = isomorphism(edges,base,trial)
                if mapping is not None:
                    gens.append(mapping)
    unseen = {(i,x) for i in range(1,n) for x in rows[0]-rows[i]}
    result = []
    while unseen:
        rep = min(unseen)
        orbit = {rep}
        queue = [rep]
        for i,x in queue:
            for g in gens:
                cell = (g[i],g[n+x]-n)
                if cell not in orbit:
                    queue.append(cell)
                    orbit.add(cell)
        assert orbit<=unseen
        unseen-=orbit
        result.append(tuple(sorted(orbit)))
    return result


@lru_cache(maxsize=20000)
def eligible(rows,targets,cell):
    new = change(rows,[cell])
    i,x = cell
    candidates = trees(rows,targets)
    assert candidates
    for p in candidates:
        if x not in rows[p[i]]:
            return False
        siblings = [j for j in range(1,len(rows)) if p[j]==p[i]]
        if cover(tuple(sorted((new[j] for j in siblings),key=sorted))) != targets[p[i]]:
            return False
    return True


@lru_cache(maxsize=30000)
def safe(rows,targets,batch):
    if not batch:
        return True
    if not all(eligible(rows,targets,cell) for cell in batch):
        return False
    return all(safe(change(rows,[cell]),targets,batch[:k]+batch[k+1:])
               for k,cell in enumerate(batch))


def static(rows,targets,batch):
    end = change(rows,batch)
    return all(all(x in rows[p[i]] for i,x in batch) and ranks(end,p)==targets
               for p in trees(rows,targets))


def moves(rows,targets,check):
    singles = [o for o in incidence_orbits(rows) if static(rows,targets,o) and check(rows,targets,o)]
    batches = [()]
    for o in singles:
        new = []
        for b in batches:
            union = tuple(sorted(b+o))
            if static(rows,targets,union) and (not b or check(rows,targets,union)):
                new.append(union)
        batches.extend(new)
    return [change(rows,b) for b in batches if b]


def closure(start,targets,check):
    queue = [start]
    seen = {start}
    graph = {}
    for rows in queue:
        graph[rows] = moves(rows,targets,check)
        for end in graph[rows]:
            if end not in seen:
                seen.add(end)
                queue.append(end)
    return graph


def summary(graph,start,names,targets):
    @lru_cache(None)
    def ways(rows):
        return sum(ways(s) for s in graph[rows]) if graph[rows] else 1
    out = [dict(receiver_rows={n:sorted(r[names.index(n)]) for n in ('T','W')},
                trees=len(trees(r,targets))) for r,ends in graph.items() if not ends]
    return dict(states=len(graph),edges=sum(map(len,graph.values())),histories=ways(start),ends=out,
                tree_counts=sorted(set(len(trees(r,targets)) for r in graph)))


def preparation():
    names,stages,_ = replay(2)
    start = stages[-1]
    initial_trees = parent_search(start)
    qs = {ranks(start,p) for p in initial_trees}
    q, = qs
    assert set(initial_trees)=={layout(names,t) for t in child_block_trees(dict(zip(names,start)))}
    assert initial_trees==trees(start,q)
    return names,start,q


def independent_orbits(rows):
    """Try label-class permutations and compare whole row multisets; include twin swaps."""
    n = len(rows)
    labels = list(range(len(rows[0])))
    groups = defaultdict(list)
    for x in labels:
        groups[tuple(i for i,row in enumerate(rows) if x in row)].append(x)
    classes = defaultdict(list)
    for support,block in groups.items():
        signature = (len(block),tuple(sorted(len(rows[i]) for i in support)))
        classes[signature].append(block)
    row_groups = defaultdict(list)
    for i,row in enumerate(rows):
        row_groups[row].append(i)
    rep = {(i,x):(i,x) for i in range(1,n) for x in rows[0]-rows[i]}
    def root(c):
        while rep[c]!=c:
            rep[c]=rep[rep[c]]
            c=rep[c]
        return c
    def join(c,d):
        rep[root(c)]=root(d)
    for i,x in rep:
        for j in row_groups[rows[i]]:
            join((i,x),(j,x))
        for y in groups[tuple(j for j,r in enumerate(rows) if x in r)]:
            join((i,x),(i,y))
    block_classes=list(classes.values())
    for targets in product(*(permutations(blocks) for blocks in block_classes)):
        images = {x:y for blocks,new_blocks in zip(block_classes,targets)
                  for a,b in zip(blocks,new_blocks) for x,y in zip(a,b)}
        translated = [frozenset(images[x] for x in row) for row in rows]
        if Counter(translated)!=Counter(rows):
            continue
        # Any choice among sites with equal translated holdings gives the same orbits.
        for i,x in rep:
            join((i,x),(row_groups[translated[i]][0],images[x]))
    result=defaultdict(list)
    for c in sorted(rep):
        result[root(c)].append(c)
    return sorted(tuple(xs) for xs in result.values())


@lru_cache(maxsize=15000)
def parent_set(rows,targets):
    return frozenset(parent_search(rows,targets))


def independent_moves(rows,targets):
    """Check set inclusion on every edge of each proposed batch's subset lattice."""
    def accepted(cells):
        source=parent_set(rows,targets)
        # If any source tree fails at the end or after one cell, reject before subset expansion.
        end=change(rows,cells)
        if not source<=parent_set(end,targets):
            return False
        if any(not source<=parent_set(change(rows,[c]),targets) for c in cells):
            return False
        states={frozenset():source}
        for k in range(1,len(cells)+1):
            for chosen in combinations(cells,k):
                mask=frozenset(chosen)
                ts=parent_set(change(rows,chosen),targets)
                if any(not states[mask-{cell}]<=ts for cell in chosen):
                    return False
                states[mask]=ts
        return True
    # Reject impossible cells individually first to bound enumeration of large orbits.
    source=parent_set(rows,targets)
    orbits=independent_orbits(rows)
    assert set(orbits)==set(incidence_orbits(rows))
    safe_orbits=[]
    for o in orbits:
        # A fixed parent must already hold the label if its child is the first edit.
        if all(all(x in rows[p[i]] for i,x in o) for p in source) and accepted(o):
            safe_orbits.append(o)
    result=set()
    for k in range(1,len(safe_orbits)+1):
        for chosen in combinations(safe_orbits,k):
            cells=tuple(c for orbit in chosen for c in orbit)
            if k==1 or accepted(cells):
                result.add(change(rows,cells))
    return result


def pretty_graph(graph,start,names,targets):
    arrivals=Counter({start:1})
    for r in sorted(graph,key=lambda f:sum(map(len,f))):
        for end in graph[r]:
            arrivals[end]+=arrivals[r]
    terminals=Counter()
    histories=Counter()
    for rows,ends in graph.items():
        if not ends:
            value=str(int(1 in rows[names.index('W')]))
            terminals[value]+=1
            histories[value]+=arrivals[rows]
    return dict(states=len(graph),edges=sum(map(len,graph.values())),terminal_tables=sum(terminals.values()),
                terminal_tables_by_W_bit=dict(sorted(terminals.items())),
                maximal_histories_by_W_bit=dict(sorted(histories.items())),
                final_W_rows=sorted({tuple(sorted(r[names.index("W")])) for r in graph if not graph[r]}),
                possible_trees_at_start=len(trees(start,targets)),
                target_profile={names[i]:q for i,q in enumerate(targets) if q})


def veto(names,rows,q):
    h,p=map(names.index,('H','P2'))
    batch=tuple(sorted([(h,x) for x in rows[p]-rows[h]]+[(p,x) for x in rows[h]-rows[p]]))
    assert static(rows,q,batch) and not safe(rows,q,batch)
    bad={}
    for k in range(len(batch)+1):
        for subset in combinations(batch,k):
            f=change(rows,subset)
            ts=trees(f,q)
            assert frozenset(ts)==parent_set(f,q)
            for c in set(batch)-set(subset):
                future=parent_set(change(f,[c]),q)
                if not set(ts)<=future:
                    bad[frozenset(subset),c]=min(set(ts)-future)
    assert {len(prefix) for prefix,c in bad}=={3}
    rejected=sum(any((frozenset(order[:k]),cell) in bad for k,cell in enumerate(order))
                 for order in permutations(batch))
    assert rejected==72
    prefix=frozenset((h,x) for x in (8,9,10))
    cell=(p,5)
    witness=bad[prefix,cell]
    before=change(rows,prefix)
    after=change(before,[cell])
    assert witness[p]==h and ranks(after,witness)[h]==3 and ranks(before,witness)[h]==4
    return dict(stock_start_tree_orders=720,orders_passing_all_new_trees=720-rejected,
                orders_rejected=rejected,first_failure_after_writes=3,
                witness=dict(prior_additions=[['H',8],['H',9],['H',10]],refused=['P2',5],
                             alternate_parent_of_P2=names[witness[p]],cover_at_H=[4,3]))


def source_examples(names,cut_zero,cut_one,targets):
    h,t,w = (names.index(n) for n in ('H','T','W'))
    add_h = (h,1)
    copies = []
    for start in (cut_zero,cut_one):
        after = change(start,[add_h])
        orbit, = [b for b in incidence_orbits(start) if add_h in b]
        assert eligible(start,targets,add_h)
        assert eligible(after,targets,(w,1))
        for previous,cell in [(start,add_h),(after,(w,1))]:
            end = change(previous,[cell])
            for parent in trees(previous,targets):
                native_targets = {i:q for i,q in enumerate(targets) if q}
                assert not native_errors([previous,end],nodes_of(parent),native_targets)
                assert ranks(end,parent)==targets
        copies.append(dict(first_write_orbit=sorted((names[i],x) for i,x in orbit),
                           two_individual_writes=[['H',1],['W',1]],
                           both_writes_legal_across_all_trees=True))
    assert len(copies[0]['first_write_orbit'])==4 and len(copies[1]['first_write_orbit'])==1
    middle=change(cut_one,[add_h])
    end=change(middle,[(w,1),(t,1)])
    assert middle in moves(cut_one,targets,safe) and end in moves(middle,targets,safe)
    return dict(after_loss_0=copies[0],after_loss_1=copies[1],
                invariant_two_batch_witness_after_loss_1=[[['H',1]],[['T',1],['W',1]]])


def competing_events(names, start, targets):
    """Replay the original loss worker at the two ends of a legal loop."""
    p1,h,p2,w,t=(names.index(n) for n in ('P1','H','P2','W','T'))
    pending=change(start,[(p1,1)])
    forwarded=change(pending,[(h,1),(p2,1)])
    assert moves(start,targets,safe)==[pending] and moves(pending,targets,safe)==[forwarded]
    for rows,keys in [(start,set()),(pending,{('P1',1)})]:
        for parent in trees(rows,targets):
            tree=[(names[i],names[parent[i]]) for i in range(1,len(names))]
            actions=stock_options(names,columns(rows),tree)
            assert set(actions)==keys
            if actions:
                after,_=actions['P1',1]
                assert holdings(after,len(rows))==start
    # A joint state would have a child holding 1 beneath a parent that lacks it.
    both=list(forwarded)
    both[p1]=both[p1]-{1}
    for parent in trees(pending,targets):
        assert any(not both[i]<=both[parent[i]] for i in (h,p2))
    for parent in trees(forwarded,targets):
        tree=[(names[i],names[parent[i]]) for i in range(1,len(names))]
        assert ('P1',1) not in stock_options(names,columns(forwarded),tree)
    assert all(1 not in r[w] and 1 not in r[t] for r in (start,pending))
    return dict(loop=[[['P1',1,'add']],[['P1',1,'withdraw']]],
                competing_copy=[['H',1],['P2',1]],both_actions_have_legal_joint_order=False,
                W_has_1_anywhere_in_loop=False,
                stock_losses_when_P1_lacks_1=0,stock_losses_when_P1_alone_below_root_has_1=1)


def experiment():
    names,stages,cuts=replay(2)
    names_check,start,q=preparation()
    assert start==stages[-1] and names_check==names
    controls=[(n,change(start,[(names.index(n),1)])) for n in names if n.startswith("L0_")]
    assert len(controls)==3
    policies={}
    for label,s in [('original',start),*controls]:
        policies[label]={}
        for name,check in [('reconstruct_between_batches',static),('reconstruct_between_primitives',safe)]:
            graph=closure(s,q,check)
            policies[label][name]=summary(graph,s,names,q)
            for r,ends in graph.items():
                assert frozenset(trees(r,q))==parent_set(r,q)
                if check is safe:
                    assert set(ends)==independent_moves(r,q)
    # The source replays are separate alternatives branching directly from the same stage zero.
    cut1_index=1+len(cuts['cut_zero'])
    first0, first1 = stages[1],stages[cut1_index]
    assert all(first0[i]==first1[i]==stages[0][i] for i in range(len(names)) if names[i]!='T')
    assert [s[names.index('T')] for s in (stages[0],first0,first1)]==[{0,1},{1},{0}]
    variants=[('no_cut',stages[0]),('first_loss_0',first0),('first_loss_1',first1),
              ('exhaust_loss_0',stages[cut1_index-1]),('exhaust_loss_1',start)]
    results={}
    for label,s in variants:
        initial=parent_search(s)
        targets,={ranks(s,p) for p in initial}
        assert initial==trees(s,targets)
        graph=closure(s,targets,safe)
        if label.startswith('first_loss'):
            assert targets==q
            for r,ends in graph.items():
                assert parent_set(r,targets)==frozenset(trees(r,targets))
                assert set(ends)==independent_moves(r,targets)
        results[label]=pretty_graph(graph,s,names,targets)
    assert results['first_loss_0']['maximal_histories_by_W_bit']=={'0':4}
    assert results['first_loss_1']['maximal_histories_by_W_bit']=={'1':42}
    assert len({json.dumps(policies[n],sort_keys=True) for n,s in controls})==1
    positive = policies['original']['reconstruct_between_primitives']
    assert (positive['states'],positive['edges'],positive['tree_counts'])==(4,3,[2])
    return dict(source_cut_experiment=results,tree_refresh=policies,
                source_examples=source_examples(names,first0,first1,q),
                reversible_alternative=competing_events(names,start,q),
                private_label_counterexample=veto(names,start,q))


if __name__=='__main__':
    print(json.dumps(experiment(),indent=2,sort_keys=True))
