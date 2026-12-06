"""Construct comparison paths using only one initially slack role as a temporary buffer.

The proof allows any finite number of rows and roles at column capacity two.
The census exercises the historical three-row/four-role domain.
"""
from collections import Counter
import json

import relay


def find_cycle(edges):
    """Return a directed simple cycle, retaining the physical row on each edge."""
    outgoing = {}
    for edge in edges:
        outgoing.setdefault(edge[0], []).append(edge)
    done = set()
    for start in outgoing:
        if start in done:
            continue
        stack = [(start, iter(outgoing[start]))]
        active = {start: 0}
        tree_edges = []
        while stack:
            vertex, choices = stack[-1]
            edge = next(choices, None)
            if edge is None:
                stack.pop()
                del active[vertex]
                done.add(vertex)
                if tree_edges:
                    tree_edges.pop()
                continue
            dest = edge[1]
            if dest in active:
                return tree_edges[active[dest]:] + [edge]
            if dest in done or dest not in outgoing:
                continue
            tree_edges.append(edge)
            active[dest] = len(stack)
            stack.append((dest, iter(outgoing[dest])))
    return []


def comparison(start, target, w):
    initial = tuple(map(frozenset, start))
    target = tuple(map(frozenset, target))
    current = list(initial)
    assert all(len(a) == len(b) for a,b in zip(initial,target))
    edges = [(x, y, i) for i,(a,b) in enumerate(zip(initial,target))
             for x,y in zip(sorted(a-b), sorted(b-a))]
    initial_counts = Counter(x for row in initial for x in row)
    assert initial_counts[w] < 2
    path = [tuple(current)]

    def transfer(x, y, i):
        assert x in current[i] and y not in current[i]
        current[i] = current[i] | {y}
        path.append(tuple(current))
        current[i] = current[i] - {x}
        path.append(tuple(current))

    while (cycle := find_cycle(edges)):
        if any(y == w for _,y,_ in cycle):
            first = next(j for j,edge in enumerate(cycle) if edge[1] == w)
            for j in range(len(cycle)):
                transfer(*cycle[(first-j) % len(cycle)])
        else:
            first = next(j for j,(_,_,i) in enumerate(cycle) if w not in current[i])
            ordered = cycle[first:] + cycle[:first]
            x, y, i = ordered[0]
            transfer(x, w, i)
            for other in reversed(ordered[1:]):
                transfer(*other)
            transfer(w, y, i)
        assert Counter(x for row in current for x in row) == initial_counts
        for e in cycle:
            edges.remove(e)
    while edges:
        edge = next(e for e in edges if sum(e[1] in row for row in current) < 2)
        transfer(*edge)
        edges.remove(edge)
    return path


def check(path, initial, target, w):
    initial, target = tuple(map(frozenset,initial)), tuple(map(frozenset,target))
    assert path[0] == initial and path[-1] == target
    for before, after in zip(path, path[1:]):
        assert sum(len(a ^ b) for a,b in zip(before,after)) == 1
        assert all(len(row) >= len(start) and start & end <= row <= start | end | {w}
                   for start,end,row in zip(initial,target,after))
        counts = Counter(x for row in after for x in row)
        assert max(counts.values(), default=0) <= 2


def main():
    pairs = runs = steps = 0
    for case in relay.universe.m2(None):
        _, params, initial, choice = case['identity']
        if params['kind'] != 'degree2':
            break
        pairs += 1
        for w in range(params['k']):
            if sum(w in row for row in initial) >= 2:
                continue
            path = comparison(initial, choice['target'], w)
            check(path, initial, choice['target'], w)
            runs += 1
            steps += len(path)-1
    return dict(endpoint_pairs=pairs, initially_slack_role_trials=runs, verified_primitive_edits=steps)


if __name__ == '__main__':
    print(json.dumps(main(), sort_keys=True, indent=2))
