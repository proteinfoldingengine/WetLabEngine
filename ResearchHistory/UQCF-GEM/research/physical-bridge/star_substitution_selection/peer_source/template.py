"""Check the fixed-template decoder on mixed binary, ternary and four-child peers."""
from itertools import combinations, permutations, product
import json
from replay import stock, table, verifier

# Each pair is an ordered shape and the list of its internal hitting ranks.
L = ()
B = (L,L)
CASES = [(L,()), (B,(1,)), (B,(2,)), ((L,L,L),(2,)),
         ((L,L,L),(3,)), ((L,L,L,L),(2,)), ((B,L),(2,2))]


def panel():
    trials = 0
    compared = 0
    for peers in product(CASES,repeat=3):
        tree = tuple(s for s,r in peers)
        q = [2] + [v for s,r in peers for v in r]
        nodes,_,width = stock.data(tree,q)
        k = width[0]
        _,_,end = verifier.model(tree,q,k)
        assert end == stock.canonical(tree,k,q)
        rows = table(end,len(nodes))
        children = nodes[0]
        pointers = {}
        for c in children:
            tips = [t for t in stock.vertices(nodes,c) if not nodes[t]]
            assert all(len(rows[t])==1 for t in tips)
            pointers[c] = {rows[t][0]:t for t in tips}
            assert set(pointers[c])==set(rows[c])
        pair = next((a,b) for a,b in combinations(children,2) if set(rows[a]) & set(rows[b]))
        a,b = pair
        common = set(rows[a]) & set(rows[b])
        for enc in permutations(range(k)):
            actual = [[enc[j] for j in row] for row in rows]
            adult_pair = next((u,v) for u,v in combinations(children,2) if set(actual[u]) & set(actual[v]))
            assert adult_pair == pair
            observed = set(actual[a]) & set(actual[b])
            for c in pair:
                decoded = {actual[pointers[c][j]][0] for j in common}
                assert decoded == observed
            compared += 1
        trials += 1
    return dict(ordered_templates=trials,slot_renamings=compared)


if __name__ == '__main__':
    print(json.dumps(panel(),indent=2,sort_keys=True))
