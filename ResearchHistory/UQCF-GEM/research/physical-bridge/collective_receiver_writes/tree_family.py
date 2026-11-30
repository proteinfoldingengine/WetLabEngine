"""Check the held-out directed tree family and an exact-cover detour."""
from collections import defaultdict
from itertools import permutations
from math import comb
import gzip
import hashlib
import json

from interaction_graph import read_edges
from unique_holder import CERT, STOCK, canonical, path_valid


def plane_trees(preorder):
    # In preorder the next vertex is a child of the previous vertex or of one of its ancestors.
    def grow(n, stack, edges):
        if n == len(preorder):
            yield tuple(sorted(edges))
            return
        child = preorder[n]
        for i,parent in enumerate(stack):
            yield from grow(n+1,stack[:i+1]+(child,),edges+((child,parent),))
    yield from grow(1,(preorder[0],),())


def postorder(root, edges, preorder):
    children = defaultdict(list)
    for child,parent in edges:
        children[parent].append(child)
    def visit(v):
        for child in sorted(children[v],key=preorder.index):
            yield from visit(child)
        yield v
    return tuple(visit(root))


def stock_tree(order):
    q = len(order)
    encoded = tuple(order.index((x+1)%q) for x in order)
    return tuple(sorted((order[a],order[b]) for a,b in read_edges(encoded)))


def held_out(q=7):
    order0 = tuple(range(q))
    realized = {stock_tree(order) for order in permutations(order0)}
    candidates = set()
    roots = defaultdict(set)
    for r in order0:
        pre = order0[r:] + order0[:r]
        for edges in plane_trees(pre):
            assert stock_tree(postorder(r,edges,pre)) == edges
            candidates.add(edges)
            undirected = tuple(sorted(tuple(sorted(e)) for e in edges))
            roots[undirected].add(r)
    assert realized == candidates
    for edges in candidates:
        r, = set(order0)-{x for x,y in edges}
        pre = order0[r:]+order0[:r]
        last_child = max((x for x,y in edges if y == r),key=pre.index)
        undirected = tuple(sorted(tuple(sorted(e)) for e in edges))
        assert roots[undirected] == {r,last_child}
    num = comb(2*q-2,q-1)
    assert len(candidates) == num and 2*len(roots) == num
    return {"sites":q,"visit_orders":5040,"directed":len(candidates),"undirected":len(roots),
            "per_root":len(candidates)//q,"exact_candidate_set_match":True,
            "postorder_orders_verified":len(candidates)}


def detour():
    data = (STOCK/"evidence/science/scientific/CERTIFICATE.json.gz").read_bytes()
    assert hashlib.sha256(data).hexdigest() == CERT
    graph, = [e["graph"] for e in json.loads(gzip.decompress(data))["entries"] if (e["m"],e["k"])==(3,4)]
    indices = {tuple(s):i for i,s in enumerate(graph["states"])}
    rows = [2,1,4]
    def index():
        return indices[tuple(1+sum(1 << (v+1) for v,r in enumerate(rows) if r & (1<<c)) for c in range(4))]
    path = [index()]
    def replace(site, new):
        rows[site] |= new
        path.append(index())
        rows[site] = new
        path.append(index())
    for actor,receiver in ((0,2),(1,2),(0,2)):
        a,b = rows[actor],rows[receiver]
        replace(actor,8)
        replace(receiver,a)
        replace(actor,b)
    assert rows == [1,2,4]
    assert path_valid(path,787,indices[canonical(3,4,3)],graph,3,0)
    return {"start_record":787,"stock_swap_edges":["XY"],"detour_swap_edges":["XZ","YZ","XZ"],
            "primitive_edits":len(path)-1,"exact_cover":3}


if __name__=="__main__":
    print(json.dumps({"held_out":held_out(),"detour":detour()},indent=2,sort_keys=True))
