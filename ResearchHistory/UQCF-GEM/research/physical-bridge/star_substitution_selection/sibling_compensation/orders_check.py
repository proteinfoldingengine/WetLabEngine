"""Exhaust every child-list and palette presentation for two named inputs."""
import json
from functools import reduce
from itertools import permutations, product

from anchor import first_read
from common import cases, verifier


def all_presentations(ch, ranks):
    internal = [v for v, children in ch.items() if children]
    for choices in product(*(permutations(ch[v]) for v in internal)):
        order = dict(zip(internal,choices))
        ids, q = [], []
        def build(v):
            ids.append(v)
            if v not in order:
                return ()
            q.append(ranks[v])
            return tuple(build(w) for w in order[v])
        yield build(0), q, ids


def check(case):
    start, spec = case['start'],case['spec']
    tree=verifier.SHAPES[spec['tree']]
    ch, par, internal=verifier.cached_topology(tree)
    ranks=dict(zip(internal,spec['q']))
    groups={}
    earliest=set()
    n=0
    for rep in all_presentations(ch,ranks):
        for palette in permutations(range(len(start))):
            anchor, _, edits=first_read(start,rep,palette)
            events=set(edits)
            if anchor in groups:
                groups[anchor] &= events
            else:
                groups[anchor] = events
            earliest.add(edits[0] if edits else None)
            n+=1
    joint=reduce(set.intersection,groups.values())
    return dict(presentations=n,anchor_choices=len(groups),common_signed_edits=sorted(joint),
                empty_prefix_possible=None in earliest,
                possible_first_edits=sorted(x for x in earliest if x is not None),
                mandatory_per_anchor=[(a,sorted(s)) for a,s in sorted(groups.items())])


if __name__=='__main__':
    items=cases()
    a,b=check(items[121]),check(items[156])
    assert a['common_signed_edits']==[] and a['empty_prefix_possible']
    assert b['common_signed_edits']==b['possible_first_edits']==[(1,9,True)] and not b['empty_prefix_possible']
    assert all(not s for _,s in a['mandatory_per_anchor'])
    assert all(s==[(1,9,True)] for _,s in b['mandatory_per_anchor'])
    print(json.dumps({'121':a,'156':b},indent=2,sort_keys=True))
