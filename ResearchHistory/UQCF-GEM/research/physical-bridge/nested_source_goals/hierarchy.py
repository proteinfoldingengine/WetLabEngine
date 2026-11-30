"""Independently reconstruct admissible trees and replay the tagged source witness."""
from collections import Counter, defaultdict
from itertools import permutations, product
import json
from replay import decode, first_and_tail, preparation, run, verifier

BOTTOM = (2,0,1)
ID = (0,1,2)
IDENTITY = (ID,)*3


def fixture(src, orders, palette, tagged):
    sources = (tuple(src), (0,))
    tree,cols,sites = preparation(BOTTOM,sources,orders,palette)
    if tagged:
        for name,tag in [(("source",0),5),(("source",1),6)]:
            for parent in range(name[1]+1):
                cols[palette.index(tag)] |= 1 << sites["parent",parent]
            cols[palette.index(tag)] |= 1 << sites[name]
    return tree,cols,sites


def census(rows, named_ranks):
    """Enumerate parents from row containment. No tree or vertex order enters the search."""
    n = len(rows)
    full = frozenset.union(*rows)
    candidates = [i for i,r in enumerate(rows) if sum(s<=r for s in rows)-1 >= 2]
    counts = Counter()
    witnesses = {}
    for root in (i for i,x in enumerate(rows) if x==full):
        others = [i for i in range(n) if i!=root]
        choices = [[j for j in candidates if i!=j and rows[i]<=rows[j]] for i in others]
        for assignment in product(*choices):
            parents = dict(zip(others,assignment))
            children = defaultdict(list)
            for i,p in parents.items():
                children[p].append(i)
            if any(len(ch) not in (2,3,4) for ch in children.values()):
                continue
            reached = {root}
            todo = [root]
            while todo:
                new = set(children.get(todo.pop(),[]))-reached
                reached.update(new)
                todo.extend(new)
            if len(reached)!=n:
                continue
            ternary = all(len(ch)==3 for ch in children.values())
            union = all(rows[v] == frozenset.union(*(rows[i] for i in ch)) for v,ch in children.items())
            ranks = {v:verifier.hitting([rows[i] for i in ch]) for v,ch in children.items()}
            for name,ok in (("inherited_arities",True),("native_52",all(len(ch)<=3 for ch in children.values())),
                            ("ternary",ternary),("union",union),
                            ("supplied_ranks",ranks==named_ranks),("ternary_and_ranks",ternary and ranks==named_ranks),
                            ("union_and_ranks",union and ranks==named_ranks)):
                if ok:
                    counts[name] += 1
                    witnesses[name] = (root,parents)
    return counts,witnesses


def recovery():
    result = {}
    for tagged in (False,True):
        palette = tuple(range(7 if tagged else 5))
        for src in (1,2):
            t,cols,sites = fixture([src],IDENTITY,palette,tagged)
            rows = [frozenset(v) for v in decode(cols,palette,range(len(sites)))]
            ranks = {sites["parent",0]:2,sites["parent",1]:2,sites["receiver"]:3}
            counts,w = census(rows,ranks)
            _,original,_ = verifier.topology(t)
            if tagged:
                assert counts["ternary"] == counts["union"] == 1
                assert w["ternary"] == w["union"] == (0,original)
            else:
                assert counts["ternary"] > 1
            result[("tagged" if tagged else "untagged")+str(src)] = counts
    return result


def tagged_runs():
    palette = tuple(range(7))
    variants = {(o,m,t,palette) for o,m,t in product(permutations(ID),repeat=3)}
    # All relative orders of the three active labels, private markers before or after them.
    for tips,active in product(permutations(ID),repeat=2):
        for p in ((*active,3,4,5,6),(6,5,4,3,*active)):
            variants.add((ID,ID,tips,p))
    both = 0
    for o,m,l,p in sorted(variants):
        orders = (o,m,l)
        pair = [run(BOTTOM,((s,),(0,)),orders,p,prepared=fixture([s],orders,p,True)) for s in (1,2)]
        a,b = pair
        assert (a[0],b[0]) == ((0,1,2),(0,2,1)) and a[2]==b[2]
        h,t1 = first_and_tail(a[1],BOTTOM,l,0)
        h2,t2 = first_and_tail(b[1],BOTTOM,l,0)
        assert h==h2 and sorted([len(t1),len(t2)])==[1,5]
        both += 1
    t,cols,_ = fixture([1,2],IDENTITY,palette,True)
    initial = verifier.profile_check(t,7,cols)
    for s in (1,2):
        _,end,_ = fixture([s],IDENTITY,palette,True)
        assert sum((x^y).bit_count() for x,y in zip(cols,end)) == 1
        assert initial == verifier.profile_check(t,7,end)
    return both


def visited_controls():
    # Observe the exact global prefix after mapping both traversals to physical site names.
    from replay import producer
    p = tuple(range(7))
    out = []
    for l in ((0,1,2),(0,2,1)):
        orders = (ID,ID,l)
        fixed = fixture([1],orders,p,True)
        tree,start,sites = fixed
        prof = verifier.profile_check(tree,7,start)
        path = producer.normalize(start,tree,7,prof)
        labels = sorted(sites,key=str)
        word = tuple(decode(z,p,[sites[v] for v in labels]) for z in path[:5])
        g,loc,_,_ = run(BOTTOM,((1,),(0,)),orders,p,prepared=fixed)
        prefix,tail = first_and_tail(loc,BOTTOM,l,0)
        out.append((word,g,prefix,len(tail)-1))
    assert out[0][:3]==out[1][:3] and [r[3] for r in out]==[4,0]
    # Source visited first: the stock parent itself removes the private marker from that leaf.
    orders = ((1,0,2),ID,ID)
    tree,start,sites = fixture([1],orders,p,True)
    path = producer.normalize(start,tree,7,verifier.profile_check(tree,7,start))
    assert decode(path[0],p,[sites["source",0]])==((1,5),)
    assert decode(path[1],p,[sites["source",0]])==((1,),)
    return {"same_global_prefix_states":5,"same_computed_word":out[0][1],
            "remaining_local_edits":[out[0][3],out[1][3]],"outer_source_trim_when_visited_first":"bf to b"}


if __name__=="__main__":
    print(json.dumps({"hierarchies":recovery(),"tagged_matched_presentations":tagged_runs(),
                      "visit_order_control":visited_controls()},sort_keys=True,indent=2))
