"""Challenge original case 813 without changing the physical starting table."""
from collections import Counter
import gzip
from itertools import permutations, product
import json
from audit import STOCK, capture, p, test_call, v


def main():
    original = json.loads(gzip.decompress((STOCK/"evidence/science/scientific/CERTIFICATE.json.gz").read_bytes()))["cases"][813]
    spec = original["spec"]
    tree = p.TREES["G"]
    nodes = p.layout(tree)
    tally, by_root, baseline = Counter(), Counter(), None
    for roots, leaves, order in product(permutations((1,5,9)), permutations((6,7,8)), permutations(range(4))):
        names = [0]
        for r in roots:
            names.extend([r, *(leaves if r == 5 else range(r+1,r+4))])
        z, leaf = names.index(5), names.index(7)
        region = sum(1 << i for i in p.vertices(nodes,z))
        q = [2, *({1:1,5:2,9:2}[r] for r in roots)]
        start = [sum(1 << i for i,n in enumerate(names) if mask >> n & 1) for mask in original["start"]]
        path = p.normalize(start,tree,4,q,order)
        peaks = v.path_check(tree,4,q,path,start,p.canonical(tree,4,q,order))
        assert max(peaks)<=1
        fake = dict(spec=dict(spec,q=q),start=start,path=path,failure=None)
        trims,calls = capture(fake,Counter(),(tree,start,order))
        ends = [e for e,l,r in trims if (l,r)==(2,z)]
        tally["runs"] += 1
        tally["trim_at_physical_5"] += bool(ends)
        match=False
        for b,c,x,y in calls:
            if (c,x,y)!=(z,1,2) or not any(e<=b and all(not st[y]&region for st in path[e:b+1]) for e in ends):
                continue
            actual=test_call(path[b],nodes,c,x,y)
            assert actual==path[b:b+len(actual)]
            probe=path[b][:];probe[y]|=1<<z
            assert test_call(probe,nodes,c,x,y) is None
            finish=b+len(actual)-1
            if any(st[y]>>leaf&1 for st in path[:b+1]) or not all(st[y]>>leaf&1 for st in path[finish:]):
                continue
            match=True
            if names==list(range(13)) and order==(0,1,2,3):
                assert original["path"]==path
                outside=next(i for i in range(1,13) if not region>>i&1 and not path[b][y]>>i&1 and
                             any(i in cs and path[b][y]>>u&1 for u,cs in enumerate(nodes)))
                exterior=path[b][:];exterior[y]|=1<<outside
                alternate=test_call(exterior,nodes,c,x,y)
                masked=lambda states:[[a&region for a in st] for st in states]
                assert masked(actual)==masked(alternate)
                writes=[i for i in range(b+1,finish+1) if path[i][y]>>leaf&1 and not path[i-1][y]>>leaf&1]
                baseline=dict(trim=ends,call=b,actual_path=actual,restored_input=probe,
                              refusal="role destination occupied",rejected_edits=0,
                              exterior_site=outside,first_acquisition=writes,finish=finish,outer_end=len(path)-1)
        tally["same_helper_fresh_at_7_and_retained"]+=match
        by_root[str(roots)]+=match
    assert baseline
    return dict(totals=tally,matches_by_root_order=by_root,baseline=baseline)


if __name__=="__main__":
    print(json.dumps(main(),sort_keys=True,indent=2))
