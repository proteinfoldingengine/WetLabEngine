"""Recover the graph made by stock cross-site writes at a fixed physical target."""
from functools import lru_cache
from itertools import permutations
import json

from replay import hitting_rank
from unique_holder import archive
from producer import normalize


def cycles(assignment):
    remaining = set(range(len(assignment)))
    result = []
    while remaining:
        first = min(remaining)
        cycle = [first]
        site = assignment[first]
        while site != first:
            cycle.append(site)
            site = assignment[site]
        remaining.difference_update(cycle)
        result.append(tuple(cycle))
    return result


@lru_cache(None)
def read_edges(assignment):
    q = len(assignment)
    k = q + 1
    cols = [1 + sum(1 << (i+1) for i,a in enumerate(assignment) if a == j) for j in range(k)]
    path = normalize(cols,q,k,q)
    frames = [tuple(sum(1 << j for j,c in enumerate(state) if c & (1 << (i+1)))
                    for i in range(q)) for state in path]
    assert all(hitting_rank(tuple(sorted(state)),k) == q for state in frames)
    assert frames[-1] == tuple(1<<i for i in range(q))
    assert all(sum((x^y).bit_count() for x,y in zip(a,b)) == 1 for a,b in zip(frames,frames[1:]))
    assert (len(frames)-1)%6 == 0
    edges = []
    for i in range(0,len(frames)-1,6):
        before,buffered,write,end = (frames[i+j] for j in (0,2,4,6))
        actor, = (v for v in range(q) if before[v] != buffered[v])
        receiver, = (v for v in range(q) if buffered[v] != write[v])
        assert actor != receiver and buffered[actor] == 1 << q
        assert before[receiver] == 1 << actor and write[receiver] == before[actor]
        assert end[actor] == before[receiver]
        edges.append((actor,receiver))
    return tuple(edges)


def certificate_pairs():
    check = archive()
    answer = {}
    for permutation, expected in [((1,0,2),(0,1)),((2,1,0),(0,2))]:
        directions = set()
        records = set()
        for order in permutations(range(3)):
            rows = tuple(1 << order.index(permutation[i]) for i in order)
            idx,mark,assignment,events,end = check(rows)
            records.add(idx)
            assert mark == 0 and len(events) == 1
            source,receiver,_,_ = events[0]
            arc = (order[source],order[receiver])
            assert tuple(sorted(arc)) == expected
            directions.add(arc)
        assert len(directions) == 2
        answer[str(permutation)] = {"presentations":6, "physical_arcs":sorted(directions),
                                    "certificate_indices":sorted(records),
                                    "identity_order_index":check(tuple(1<<p for p in permutation))[0]}
    return answer


def census():
    result = {}
    for q in range(2,7):
        perms = list(permutations(range(q)))
        long_cycle = tuple((v+1)%q for v in range(q))
        trees, orientations = set(), set()
        count = 0
        for p in perms:
            initial_cycles = cycles(p)
            for order in perms:
                rank = {site:i for i,site in enumerate(order)}
                encoded = tuple(rank[p[site]] for site in order)
                edges = tuple((order[a],order[b]) for a,b in read_edges(encoded))
                parent = dict(edges)
                assert len(edges) == len(parent) == q - len(initial_cycles)
                for cycle in initial_cycles:
                    root = max(cycle,key=rank.__getitem__)
                    for v in cycle:
                        if v == root:
                            assert v not in parent
                        else:
                            assert parent[v] in cycle and rank[parent[v]] > rank[v]
                            # Nearest surviving predecessor in the original cyclic order.
                            pos = cycle.index(v)
                            predecessor = next(cycle[(pos-j)%len(cycle)] for j in range(1,len(cycle))
                                               if rank[cycle[(pos-j)%len(cycle)]] > rank[v])
                            assert parent[v] == predecessor
                if p == long_cycle:
                    trees.add(tuple(sorted(tuple(sorted(edge)) for edge in edges)))
                    orientations.add(tuple(sorted(edges)))
                count += 1
        result[q] = {"presentations":count,"distinct_encoded_stock_inputs":len(perms),
                     "undirected_trees_for_one_full_cycle":len(trees),
                     "directed_trees_for_one_full_cycle":len(orientations)}
    return result


if __name__=="__main__":
    print(json.dumps({"certificate_pairs":certificate_pairs(),"fixed_target_census":census()},
                     sort_keys=True,indent=2))
