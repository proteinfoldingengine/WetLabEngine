"""Check all presentations and the endpoint-preserving traversal swap for records 6417/6594."""
from collections import Counter
from itertools import permutations, product
import json

from exact_cover_consumer import PALETTE, presented
from receiver_record_consumption import local, trace


def physical(frame, sites, labels):
    return tuple(sum(1<<labels[x] for x in PALETTE if frame[sites.index(j)] & 1<<x)
                 for j in PALETTE)


def main():
    counts = Counter()
    examples = {}
    for sites,labels in product(permutations(PALETTE),repeat=2):
        arms = []
        for s in (8,10):
            idx,path,stages = trace(presented((s,1,4,6),sites,labels))
            frames = tuple(physical(f,sites,labels) for f in path)
            arms.append((idx,frames,stages[0]))
        (i,a,n),(j,b,m) = arms
        assert a[-1]==b[-1]
        assert a[0][0]^b[0][0]==2 and a[0][1:]==b[0][1:]
        quiet = local(a[:n+1],2)==local(b[:m+1],2)==(4,)
        isolated = (a[n][:3]==b[m][:3] and a[n][3]!=b[m][3] and
                    all(len(local(p[:t+1],3))==2 for _,p,t in arms))
        positive = quiet and isolated and local(a[n:],2)!=local(b[m:],2)
        counts['presentations']+=1
        counts['isolated_at_entry']+=isolated
        counts['full_relay_at_entry']+=positive
        if labels==PALETTE and sites in (PALETTE,(3,1,2,0)):
            assert a[n]==(2,1,4,4) and b[m]==(2,1,4,2) and a[-1]==(1,2,4,1)
            assert local(b,2)==(4,)
            assert local(a,2)==((4,6,2,6,4) if sites==PALETTE else (4,))
            examples[str(sites)] = dict(records=[i,j],boundary_frames=[n,m],
                                        E_histories=[local(a,2),local(b,2)])
    print(json.dumps(dict(counts=counts,examples=examples),indent=2,sort_keys=True))


if __name__=='__main__':
    main()
