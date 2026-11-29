"""Full invariant, rank-exact, additive closure, allowing arbitrary mixtures of labels."""
from collections import Counter, deque
from functools import lru_cache
from itertools import combinations
import json

from anchored_withdrawal import all_completions
from exchange_boundary import native_errors, nodes_of, profile
from two_sided_receiver import layout, replay
from whole_tree_copy import colored_tree, isomorphism, refine


def generators(rows, parents):
    # Orbit transversals and pointwise stabilizers generate the full group.
    edges, base = colored_tree(rows,parents)
    result = []
    while True:
        colors,_ = refine(edges,base,base)
        choices = [(size,c) for c,size in Counter(colors).items() if size>1]
        if not choices:
            return result
        _,c = min(choices)
        i = colors.index(c)
        fresh = max(colors)+1
        base = list(colors)
        base[i] = fresh
        for j,color in enumerate(colors):
            if j==i or color!=c:
                continue
            trial = list(colors)
            trial[j] = fresh
            g = isomorphism(edges,base,trial)
            if g is not None:
                result.append(g)


def change(rows, cells):
    out = list(rows)
    for i,x in cells:
        out[i] = out[i] | {x}
    return tuple(out)


def safe_orbits(rows, parents, nodes, targets):
    n = len(rows)
    gens = generators(rows,parents)
    unseen = {(i,x) for i in range(1,n) for x in rows[parents[i]]-rows[i]}
    orbits = []
    while unseen:
        rep = min(unseen)
        orbit = {rep}
        todo = [rep]
        for i,x in todo:
            for g in gens:
                cell = (g[i],g[n+x]-n)
                if cell not in orbit:
                    orbit.add(cell)
                    todo.append(cell)
        assert orbit <= unseen
        unseen -= orbit
        if profile(change(rows,orbit),nodes)==targets:
            orbits.append(orbit)
    return orbits


def moves(rows, parents, nodes, targets):
    orbits = safe_orbits(rows,parents,nodes,targets)
    partial = [rows]
    for orbit in orbits:
        additions = []
        for state in partial:
            end = change(state,orbit)
            if profile(end,nodes)==targets:
                additions.append(end)
        partial.extend(additions)
    return partial[1:]


def closure(initial,parents,nodes,targets):
    queue = deque([initial])
    seen = {initial}
    edges = {}
    while queue:
        rows = queue.popleft()
        ends = moves(rows,parents,nodes,targets)
        edges[rows] = ends
        for end in ends:
            if end not in seen:
                queue.append(end)
                seen.add(end)
    @lru_cache(None)
    def paths(rows):
        return sum(paths(e) for e in edges[rows]) if edges[rows] else 1
    return edges,paths(initial)


def exact_reference(rows, names, marked):
    # This independent graph uses the two predicted sequences, without a symmetry solver.
    index = {n:i for i,n in enumerate(names)}
    def cells(sites,labels):
        return {(index[s],x) for s in sites for x in labels}
    a = [] if marked else [cells(['P1'],[1]),cells(['H','P2'],[1]),cells(['T','W'],[1])]
    h,p = (rows[index[n]] for n in ('H','P2'))
    b = [cells(['H'],p-h)|cells(['P2'],h-p), cells(['W'],p-h)|cells(['T'],h-p)]
    def frame(i,j):
        return change(rows, set().union(*a[:i],*b[:j]))
    return {frame(i,j):{frame(i+u,j+v) for u,v in ((1,0),(0,1),(1,1))
                         if i+u<=len(a) and j+v<=len(b)}
            for i in range(len(a)+1) for j in range(len(b)+1)}


def verify_prefixes(graph,nodes,targets):
    # Every ordering is a path in the subset lattice. Check each distinct primitive edge.
    tested = set()
    for rows,ends in graph.items():
        for end in ends:
            cells = [(i,x) for i,(old,new) in enumerate(zip(rows,end)) for x in sorted(new-old)]
            for k in range(len(cells)):
                for prefix in combinations(cells,k):
                    before = change(rows,prefix)
                    for cell in set(cells)-set(prefix):
                        after = change(before,[cell])
                        edge = (before,after)
                        if edge not in tested:
                            assert not native_errors(edge,nodes,targets)
                            assert profile(before,nodes)==targets and profile(after,nodes)==targets
                            tested.add(edge)
    return len(tested)


def experiment():
    names,stages,_ = replay(2)
    base = stages[-1]
    tree, = all_completions(dict(zip(names,stages[0])))
    parents = layout(names,tree)
    nodes = nodes_of(parents)
    targets = profile(base,nodes)
    result = []
    for marker in [None]+[i for i in nodes[0] if not nodes[i]]:
        initial = change(base,[(marker,1)]) if marker is not None else base
        if marker is not None:
            assert not native_errors([base,initial],nodes,targets) and profile(initial,nodes)==targets
        graph,histories = closure(initial,parents,nodes,targets)
        reference = exact_reference(initial,names,marker is not None)
        assert {s:set(ends) for s,ends in graph.items()} == reference
        terminal, = [s for s,ends in graph.items() if not ends]
        assert all((1 in terminal[names.index(n)])==(marker is None) for n in ('T','W'))
        addresses = sorted(names[i] for i,s in enumerate(terminal) if 1 in s)
        result.append(dict(one_extra_membership=None if marker is None else [names[marker],1],
                           exact_states=len(graph),exact_transitions=sum(map(len,graph.values())),
                           maximal_batch_histories=histories,unique_terminal=True,
                           initial_nonempty_choices=len(graph[initial]),final_label_1_sites=addresses,
                           receiver_endpoints={n:sorted(terminal[names.index(n)]) for n in ('T','W')},
                           native_primitive_edges_checked=verify_prefixes(graph,nodes,targets)))
    return result


if __name__ == '__main__':
    print(json.dumps(experiment(),indent=2,sort_keys=True))
