"""Independent direct enumeration; rows are physical sets of label names."""
from collections import Counter
from itertools import permutations
import json
from replay import LEAF, producer, verifier

def test(source):
    rows = [set(source), set('b'), set('ac'), set('abc')]
    result = Counter()
    ends = Counter()
    tree = (LEAF,) * 3
    for children in permutations(range(3)):
        sites = (3,) + children
        for palette in permutations('abc'):
            columns = [sum(1 << pos for pos, site in enumerate(sites) if j in rows[site])
                       for j in palette]
            target = verifier.profile_check(tree, 3, columns)
            path = producer.normalize(columns, tree, 3, target)
            verifier.path_check(tree, 3, target, path, columns, verifier.model(tree,target,3)[2])
            def unpack(state):
                return [{j for j, mask in zip(palette,state) if mask & (1<<sites.index(i))}
                        for i in range(4)]
            first = unpack(path[1])
            assert all(first[i] == rows[i] for i in (0,1,3))
            assert first[2] == set(source)
            result[''.join(sorted(rows[2] - first[2]))] += 1
            ends[''.join(sorted(unpack(path[-1])[2]))] += 1
    return {'lost':dict(result),'terminal_receiver':dict(ends)}

if __name__ == '__main__':
    orbit = {tuple(ordered) for a,b,c in permutations((1,2,4))
             for ordered in permutations((a,b,a|c,7))}
    assert len(orbit) == 144
    print(json.dumps({s:test(s) for s in 'ac'},indent=2,sort_keys=True))
