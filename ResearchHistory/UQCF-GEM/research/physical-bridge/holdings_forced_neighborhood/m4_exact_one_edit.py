"""Counterfactual exhaustive commands and arbitrary one-bit additions."""
from collections import Counter
from functools import lru_cache
from itertools import permutations
import hashlib,json
from pathlib import Path
import m4_unlabeled_topology as m

raw=Path(m.__file__).read_bytes()
assert hashlib.sha1(f"blob {len(raw)}\0".encode()+raw).hexdigest()=="3b918578f091e360012c8a476eab22092dee39be"

@lru_cache(None)
def independent_cover(rows):
    # Solve a minimum hitting set by selecting one element from a shortest
    # remaining row. Remove every row hit by that choice and recurse.
    if not rows:return 0
    a=min(rows,key=len)
    return 1+min(independent_cover(tuple(s for s in rows if x not in s)) for x in a)

def cover(rows):
    return independent_cover(tuple(sorted({tuple(sorted(s)) for s in rows})))

def predicted(h,u,v):
    names=tuple(h)
    slots=[n for n in names if h[n]&{u,v}=={u}]
    demand=set()
    for row in h.values():
        if row&{u,v}=={v}:
            demand.add(tuple(sorted((row-{v})|{u})))
    if len(demand)>len(slots):return None
    ordered=sorted(demand,key=lambda s:(len(s),s))
    k=len(frozenset.union(*h.values()))
    return h|{n:frozenset(ordered[i] if i<len(ordered) else range(k))
              for i,n in enumerate(slots)}

def shapes(post):
    # Scope excludes coincident supports; the tree proof never claimed a
    # reconstruction on such tables.
    if len(set(post.values()))!=len(post):return None,None
    t=m.infer(post,4)
    return len(t),sorted({m.canonical(e,post) for e in t})

def command_scan(h):
    q=cover(h.values());names=list(h);matrix=[sorted(h[n]) for n in names]
    k=len(frozenset.union(*h.values()))
    summary=Counter(); one=[]
    for u,v in permutations(range(k),2):
        req=m.case("M4","clone_sequence",k,[1]*len(matrix),q,matrix,{"operations":[[u,v]]})
        result=m.produce(req)
        summary[result["status"]]+=1
        expected=predicted(h,u,v)
        if expected is None:
            assert result["status"]=="REFUSED"
            continue
        assert result["status"]=="PASS" and not m.verify_record(req,result)
        post={n:frozenset(r) for n,r in zip(names,result["path"][-1])}
        assert post==expected
        hamming=sum(len(h[n]^post[n]) for n in names)
        edits=len(result["path"])-1
        assert edits>=hamming
        # Before clipping, each slot is replaced once, so a one-bit endpoint
        # distance is already one primitive edit.
        if edits==1 or hamming==1:
            assert hamming==edits==1
            n,=(n for n in names if h[n]!=post[n])
            p=cover(post.values())
            assert p==m.tau(result["path"][-1])
            added=sorted(post[n]-h[n]);removed=sorted(h[n]-post[n])
            a,c=shapes(post)
            fact,=result["facts"]["clones"]
            one.append(dict(command=[u,v],site=n,add=added,delete=removed,
                before=q,after=p,safe=fact["safe"],exact=fact["exact"],trees=a,
                codes=c))
    return dict(summary),one

def order_free_candidates(h):
    """Necessary for a 1-bit net change even if all slot pairing is free.
    Cancel identical row values in the current and demanded multisets.
    Under 1-bit change exactly one old and one new row must remain.
    """
    k=len(frozenset.union(*h.values())); all_roles=frozenset(range(k))
    q=cover(h.values()); cand=[]
    for u,v in permutations(range(k),2):
        source=Counter(s for s in h.values() if s&{u,v}=={u})
        demand=Counter({(s-{v})|{u} for s in h.values() if s&{u,v}=={v}})
        if demand.total()>source.total():continue
        demand[all_roles]+=source.total()-demand.total()
        removed=list((source-demand).elements());new=list((demand-source).elements())
        if len(removed)!=1 or len(new)!=1 or len(removed[0]^new[0])!=1:continue
        site,=(n for n in h if h[n]==removed[0])
        post=h|{site:new[0]}
        cand.append(dict(command=[u,v],site=site,add=sorted(new[0]-removed[0]),
                         delete=sorted(removed[0]-new[0]),before=q,after=cover(post.values())))
    return cand

def raw_additions(h):
    q=cover(h.values());k=len(frozenset.union(*h.values()))
    c=Counter();forced=[]
    for n,s in h.items():
        for x in range(k):
            if x in s:continue
            c["examined"]+=1
            post=h|{n:s|{x}}
            if cover(post.values())!=q:continue
            c["cover_preserving"]+=1
            a,codes=shapes(post)
            if a is None:continue
            c["distinct_supports"]+=1
            if not a:continue
            c["compatible"]+=1
            if len(codes)==1:
                c["unique_shape"]+=1
                forced.append([n,x,codes[0],a])
    return dict(c),forced

def run():
    result={}
    for marker in (2,5,None):
        h=m.preparation(marker)
        summ,one=command_scan(h)
        exact=[z for z in one if z["before"]==z["after"]]
        pos=[z for z in exact if z["add"]]
        envelope=order_free_candidates(h)
        assert envelope==[{k:x[k] for k in ('command','site','add','delete','before','after')} for x in one]
        ar,af=raw_additions(h)
        if marker in (2,5):
            assert [z["command"] for z in exact]==[[3,12],[3,13],[8,9]]
            assert [z["command"] for z in pos]==[[8,9]]
            assert len(af)>1 and len({c for _,_,c,_ in af})==2
            assert {c for n,_,c,_ in af if n!='X'}==set(pos[0]['codes'])
            assert len([1 for n,_,_,_ in af if n!='X'])=={2:9,5:5}[marker]
        result[str(marker)]=dict(commands=summ,one_bit=one,order_free_envelope=envelope,
             exact_commands=[z["command"] for z in exact],
             exact_addition_commands=[z["command"] for z in pos],
             arbitrary_additions=ar,arbitrary_unique_shape=af)
    return result

if __name__=="__main__":
    print(json.dumps(run(),sort_keys=True))
