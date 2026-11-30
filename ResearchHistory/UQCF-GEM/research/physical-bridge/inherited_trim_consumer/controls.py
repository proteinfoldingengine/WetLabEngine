"""Separate whole-run acquisition from restoration and challenge the physical ordering."""
from collections import Counter
import gzip
from itertools import permutations
import json
from audit import STOCK, capture, p, v


def new_records(cases):
    counts, first = Counter(), None
    for idx, case in enumerate(cases):
        trims, calls = capture(case, Counter())
        if case["failure"]:
            continue
        path = case["path"]
        spec = case["spec"]
        tree = p.TREES[spec["tree"]]
        nodes = p.layout(tree)
        for begin, child, x, y in calls:
            sites = p.vertices(nodes, child)
            region = sum(1 << s for s in sites)
            for end, label, root in trims:
                if (root,label) != (child,y) or end > begin:
                    continue
                if any(st[y] & region for st in path[end:begin+1]):
                    continue
                used = [s for s in sites if path[begin][x] >> s & 1]
                if len(used) < 2:
                    continue
                finish = begin + 2*len(used)
                retained = [s for s in used if s != child and
                            all(st[y] >> s & 1 for st in path[finish:])]
                fresh = [s for s in retained if not path[0][y] >> s & 1]
                never = [s for s in fresh if not any(st[y] >> s & 1 for st in path[:begin+1])]
                counts["qualifying_calls"] += 1
                counts["continuously_retained"] += bool(retained)
                counts["entry_absent_continuously_retained"] += bool(fresh)
                counts["first_ever_continuously_retained"] += bool(never)
                if never and first is None:
                    first = dict(index=idx,spec=spec,trim=end,call=begin,child=child,x=x,y=y,
                                 first_sites=never,input=path[0],trim_before=path[end-1],trim_after=path[end],
                                 at_call=path[begin],after_call=path[finish],outer_return=path[-1],
                                 verifier_peaks=v.path_check(tree,spec["k"],spec["q"],path,path[0],
                                                            v.model(tree,spec["q"],spec["k"])[2]))
    return dict(counts=counts,first=first)


def presentations(case):
    totals, by_order = Counter(), Counter()
    start = case["start"]
    for roots in permutations((1,5,6)):
        for leaves in permutations((2,3,4)):
            names = [0]
            tree = []
            for r in roots:
                names.append(r)
                tree.append(p.T if r==1 else p.L)
                if r == 1:
                    names.extend(leaves)
            tree = tuple(tree)
            state = [sum(1 << i for i,z in enumerate(names) if mask >> z & 1) for mask in start]
            child = names.index(1)
            for order in permutations(range(2)):
                q = [2,1]
                trace = []
                path = p.normalize(state,tree,2,q,order,trace)
                spec = case["spec"]
                assert v.path_check(tree,2,q,path,state,p.canonical(tree,2,q,order)) == [0,0,0]
                trims,calls = capture(dict(spec=spec,path=path,start=state,failure=None),Counter(),(tree,state,order))
                for y in range(2):
                    hits=[(e,b) for e,l,r in trims for b,c,x,d in calls
                          if (r,l)==(child,y) and (c,d)==(child,y) and e<=b and
                          all(not st[y] & sum(1<<i for i in p.vertices(p.layout(tree),child)) for st in path[e:b+1])]
                    if hits:
                        totals["trim_and_return_"+str(y)]+=1
                        by_order[str((roots,order,y))]+=1
                totals["presentations"]+=1
                totals["three_leaves_hold_0_at_return"]+=all(path[-1][0]>>names.index(s)&1 for s in leaves)
    return dict(totals=totals,matched_by_root_order_palette_and_label=by_order)


if __name__ == "__main__":
    cases=json.loads(gzip.decompress((STOCK/"evidence/science/scientific/CERTIFICATE.json.gz").read_bytes()))["cases"]
    print(json.dumps(dict(acquisition=new_records(cases),case37=presentations(cases[37])),indent=2,sort_keys=True))
