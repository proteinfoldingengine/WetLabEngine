"""Predict the next peer using only a physical root loss and current child supports."""
import json
from collections import Counter,defaultdict
from functools import lru_cache
from itertools import combinations
from slot import cases,custody,run,verifier

def edit(x,y):
    hits=[(j,(a^b).bit_length()-1,b>a) for j,(a,b) in enumerate(zip(x,y)) if a!=b]
    assert len(hits)==1
    return hits[0]

def holdings(raw,site):
    return frozenset(j for j,z in enumerate(raw) if z>>site&1)

@lru_cache(None)
def topology(shape,q,k):
    tree=verifier.SHAPES[shape]
    ch,parent,inside=verifier.topology(tree)
    _,_,canonical=verifier.model(tree,q,k)
    widths={v:len(holdings(canonical,v)) for v in parent}
    return ch,parent,dict(zip(inside,q)),widths

def detect(raw,last,structure):
    role,source,added=last
    if added:
        return None
    children,parent,rank,width=structure
    p=parent[source]
    cs=children[p]
    if rank[p]!=len(cs):
        return None
    supports={v:holdings(raw,v) for v in cs}
    if any(role in row or len(row)!=width[v] for v,row in supports.items()):
        return None
    overlaps=[(i,j,supports[i]&supports[j]) for i,j in combinations(cs,2) if supports[i]&supports[j]]
    if len(overlaps)!=1:
        return None
    i,j,shared=overlaps[0]
    if source not in (i,j) or len(shared)!=1:
        return None
    peer=j if i==source else i
    donor,=shared
    return p,peer,donor

def sites(children,root):
    yield root
    for v in children[root]:
        yield from sites(children,v)

def main():
    counts=Counter()
    examples={}
    by_shape=Counter()
    report={}
    for ident,case in enumerate(cases()):
        spec=case["spec"]
        tree=verifier.SHAPES[spec["tree"]]
        path=case["path"]
        q=tuple(verifier.profile_check(tree,len(path[0]),path[0]))
        assert q==tuple(spec["q"])
        structure=topology(spec["tree"],q,spec["k"])
        transitions=[edit(x,y) for x,y in zip(path,path[1:])]
        counts["physical_edits"]+=len(transitions)
        counts["cases"]+=1
        predicted=set()
        cache=defaultdict(list)
        for index,last in enumerate(transitions,1):
            counts["physical_losses"]+=not last[2]
            candidate=detect(path[index],last,structure)
            if candidate is None:
                continue
            predicted.add(index)
            p,peer,donor=candidate
            a,s,_=last
            used=[v for v in sites(structure[0],peer) if path[index][donor]>>v&1]
            assert used and used[0]==peer
            gain=(a,peer,True)
            counts["candidates"]+=1
            by_shape[spec["tree"]]+=1
            actual=transitions[index:index+2*len(used)]
            exact=[(a,v,True) for v in used]+[(donor,v,False) for v in reversed(used)]
            correct=bool(actual and actual[0]==gain)
            counts["exact_next_gain"]+=correct
            counts["terminal_candidates"]+=not actual
            counts["complete_peer_edit_set"]+=sorted(actual)==sorted(exact)
            counts["exact_ordered_word"]+=actual==exact
            counts["multi_site_peer"]+=len(used)>1
            key=(tuple(path[index]),p,tuple(sorted((s,peer))),a,donor)
            for before,old_peer in cache[key]:
                if old_peer!=peer:
                    counts["same_invocation_table_opposite_routes"]+=1
                    examples.setdefault("opposite_routes",dict(case=ident,indices=[before,index],peers=[old_peer,peer],
                                                               previous_losses=[transitions[before-1],last],state=path[index]))
            cache[key].append((index,peer))
            if not correct or actual!=exact:
                examples.setdefault("prediction_failure",dict(case=ident,index=index,prediction=exact,actual=actual))
        crosses=[]
        run(case,crosses)
        observed={c["calls"][0]["end"] for c in crosses}
        assert len(observed)==len(crosses)
        counts["native_crosses"]+=len(observed)
        counts["unmatched_predicates"]+=len(predicted-observed)
        counts["missed_crosses"]+=len(observed-predicted)
        if observed!=predicted:
            examples.setdefault("boundary_mismatch",dict(case=ident,extra=sorted(predicted-observed),missed=sorted(observed-predicted)))
        if ident==86:
            idx=22
            raw=path[idx]
            E=custody(path)[idx]
            r={}
            for target in (5,6):
                a=raw[:]
                a[3]|=1<<target
                b=a[:]
                b[2]&=~(1<<target)
                # Check the full inherited path and profiles, changing only the final two edits.
                alternative=path[:idx+1]+[a,b]
                assert b!=raw
                before=verifier.profile_check(tree,4,raw)
                after=verifier.profile_check(tree,4,b)
                peaks=verifier.path_check(tree,4,list(q),alternative,case["start"],b)
                r[target]=dict(final=b,outer_target_restored=after==list(q),peaks=peaks,
                               canonical=b==path[-1],rank_at_shared=before)
            report=dict(state=raw,ever_surviving=list(E),holdings=[[j for j,z in enumerate(raw) if z>>v&1] for v in (1,5,6)],
                        original_support_at_leaves=[sorted(holdings(E,v)) for v in (5,6)],choices=r)
    return dict(counts=counts,by_shape=by_shape,examples=examples,case86=report)

if __name__=="__main__":
    print(json.dumps(main(),indent=2,sort_keys=True))
