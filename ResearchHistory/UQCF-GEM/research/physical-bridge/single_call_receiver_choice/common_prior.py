"""Read paired and common-prior paths in every presentation of the five-leaf witness."""
from collections import Counter, defaultdict
from itertools import permutations, product
import gzip
import hashlib
import json
from replay import ARCHIVE, cover, edit, label_map, producer, show


def test():
    payload=(ARCHIVE/"evidence/science/scientific/CERTIFICATE.json.gz").read_bytes()
    assert hashlib.sha256(payload).hexdigest()=="f2de35e7f7fea13621c332cae71dbdc69da63cf8dd806827601fa90b07145a25"
    [e]=[e for e in json.loads(gzip.decompress(payload))["entries"] if (e["m"],e["k"])==(5,3)]
    states=e["graph"]["states"]
    rows=[tuple(sum(1<<j for j,z in enumerate(raw) if z & (1<<(v+1))) for v in range(5)) for raw in states]
    index={v:i for i,v in enumerate(rows)}
    arms=[(4,1,6,2,2),(4,1,6,1,2)]
    common=(4,1,6,3,2)
    goal=(1,2,4,1,1)
    assert cover(common)==3 and all(cover(a)==3 for a in arms)
    assert [edit(common,a) for a in arms]==[(3,0,-1),(3,1,-1)]
    release=(2,2,-1)
    replies=[(2,2,1),(1,2,1)]
    expected=[((3,0,-1),release,replies[0]),((3,1,-1),release,replies[1])]
    counts=Counter()
    by_goal=[defaultdict(list),defaultdict(list)]
    for sites,palette in product(permutations(range(5)),permutations(range(3))):
        lookup=label_map(palette)
        def path_for(start):
            raw=tuple(lookup.index(start[i]) for i in sites)
            state_id=index[raw]
            rec=e["normalizations"][state_id]
            assert rec["q"]==3
            path=[]
            for t in rec["path"]:
                tmp=[None]*5
                for v,site in enumerate(sites):
                    tmp[site]=lookup[rows[t][v]]
                path.append(tuple(tmp))
            edits=tuple(edit(a,b) for a,b in zip(path,path[1:]))
            return edits,path[-1],rec
        pair=[path_for(arm) for arm in arms]
        assert pair[0][1]==pair[1][1]
        both_first=all(es[0]==release for es,_,_ in pair)
        contrast=all(es[:2]==(release,r) for (es,_,_),r in zip(pair,replies))
        counts["paired_presentations"]+=1
        counts["both_first_named_loss"]+=int(both_first)
        counts["specified_contrast"]+=int(contrast)
        counts["focal_endpoint_presentations"]+=int(pair[0][1]==goal)
        counts["specified_contrast_at_focal_endpoint"]+=int(contrast and pair[0][1]==goal)
        es,end,rec=path_for(common)
        for i,prefix in enumerate(expected):
            if es[:3]==prefix:
                ids=rec["path"]
                assert producer.normalize(states[rec["state"]],5,3,3)==[states[j] for j in ids]
                by_goal[i][end].append({"leaf_order":sites,"palette_order":palette,
                                       "archive_id":rec["state"],"archive_path":ids,
                                       "first_three":es[:3]})
    overlap=sorted(set(by_goal[0]) & set(by_goal[1]))
    example=None
    if overlap:
        dest=overlap[0]
        example={"endpoint":show(dest),"rollback":by_goal[0][dest][0],"propagation":by_goal[1][dest][0]}
    return {"paired":dict(counts),"common_prior":{"tested":720,
             "rollback_prefix":sum(map(len,by_goal[0].values())),
             "propagation_prefix":sum(map(len,by_goal[1].values())),
             "shared_endpoints":len(overlap),"shared_endpoint_example":example}}


if __name__=="__main__":
    print(json.dumps(test(),sort_keys=True,indent=2))
