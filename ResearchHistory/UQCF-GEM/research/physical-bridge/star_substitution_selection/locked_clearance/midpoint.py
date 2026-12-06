"""Find every deletion-only first return to the measured entry rank."""
import gzip
import json
import sys
from collections import Counter
from functools import lru_cache
from itertools import permutations
from pathlib import Path

from provenance import certificate, producer, verifier

cases = json.loads(gzip.decompress(certificate.read_bytes()))["cases"]
pairs = json.loads(Path(sys.argv[2]).read_text())["literal_pairs"]


def graph(tree, target, mid):
    """Keep inner ranks exact; allow the outer rank a unit excursion until first return."""
    children, parents, internal = verifier.topology(tree)
    @lru_cache(None)
    def profile(raw):
        rows=[{j for j,z in enumerate(raw) if z>>v&1} for v in children]
        if any(not row for row in rows) or any(not rows[v]<=rows[p] for v,p in parents.items()):
            return None
        return tuple(verifier.hitting([rows[c] for c in children[v]]) for v in internal)

    @lru_cache(None)
    def step(raw):
        possible=[]
        for j,mask in enumerate(raw):
            for v in parents:
                if not (mask>>v&1):
                    continue
                new=list(raw)
                new[j]^=1<<v
                new=tuple(new)
                p=profile(new)
                if p and p[1:]==target[1:] and abs(p[0]-target[0])<=1:
                    possible.append(((j,v),new))
        return possible

    paths=[]
    dead=Counter()
    def first_return(raw,word):
        if profile(raw)==target:
            paths.append(word)
            return
        moves=step(raw)
        if not moves:
            dead[raw]+=1
        for move,new in moves:
            first_return(new,word+(move,))
    first_return(mid,())
    assert paths
    minima=set()
    seen=set()
    def prune_exact(raw):
        if raw in seen:
            return
        seen.add(raw)
        moves=[new for _,new in step(raw) if profile(new)==target]
        if not moves:
            minima.add(raw)
        for new in moves:
            prune_exact(new)
    if profile(mid)==target:
        prune_exact(mid)
    words=set(map(frozenset,paths))
    return dict(paths=len(paths),lengths=sorted(set(map(len,paths))),
                first_cuts=sorted({w[0] for w in paths if w}),
                compulsory_cuts=sorted(frozenset.intersection(*words)),
                distinct_cut_sets=len(words),dead_end_tables_before_return=len(dead),
                exact_pruning_minima=sorted(minima),exact_descent_tables=len(seen))


answers={}
for a,b in pairs:
    for visit,opposite in ((a,b),(b,a)):
        ident,idx,r = visit
        if str(ident) in answers:
            continue
        case=cases[ident]
        spec=case["spec"]
        tree=verifier.SHAPES[spec["tree"]]
        k=spec["k"]
        target=tuple(verifier.profile_check(tree,k,case["start"]))
        assert target==tuple(spec["q"])
        path=producer.normalize(case["start"],tree,k,target)
        assert path==case["path"]
        other,oi,_=opposite
        assert path[idx:idx+9]==cases[other]["path"][oi:oi+9][::-1]
        mid=tuple(path[idx+4])
        res=graph(tree,target,mid)
        res.update(tree=spec["tree"],rank=target[0],receiver=r,midpoint=mid)
        if target[0]==3:
            assert len(res["compulsory_cuts"])==4 and res["paths"]==6
            for j,v in res["compulsory_cuts"]:
                assert (mid[j]>>v)&1 and not (path[idx+8][j]>>v)&1
        answers[str(ident)]=res

presentations={}
for ident in (764,1082):
    case=cases[ident]
    k=case["spec"]["k"]
    tree=verifier.SHAPES[case["spec"]["tree"]]
    mid=case["path"][12]
    target=verifier.profile_check(tree,k,case["start"])
    rows=[]
    for order in permutations(range(k)):
        path=producer.normalize(case["start"],tree,k,target,order)
        end=producer.canonical(tree,k,target,order)
        verifier.path_check(tree,k,target,path,case["start"],end)
        rows.append(dict(order=order,edits=len(path)-1,midpoint=mid in path))
    presentations[str(ident)]=rows

# Keep 0 at R. Remove 2 at R and its tips, then substitute 2 for 0 on the other star.
tree=verifier.SHAPES["G"]
mid=cases[1082]["path"][12]
path=[mid]
moves=[(2,v,False) for v in (12,11,10,9)]
moves.extend((2,v,True) for v in (1,2,3,4))
moves.extend((0,v,False) for v in (4,3,2,1))
for j,v,add in moves:
    new=path[-1][:]
    assert bool(new[j]>>v&1)!=add
    new[j]^=1<<v
    path.append(new)
profiles=[verifier.profile_check(tree,3,raw) for raw in path]
assert all(p==[2,1,1,1] for p in profiles[:-1]) and profiles[-1]==[3,1,1,1]
assert all(raw[0]>>9&1 for raw in path)
out=dict(inverse_pairs=pairs,unique_visits=answers,palette_controls=presentations,
         gain_allowing_alternative=dict(edits=moves,endpoint=path[-1],profiles=profiles))
print(json.dumps(out,indent=2,sort_keys=True))
