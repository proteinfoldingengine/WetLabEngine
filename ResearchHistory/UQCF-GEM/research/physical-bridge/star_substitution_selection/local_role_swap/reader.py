"""Trace the original 3297 reads after a first loss and at the identical terminal table."""
import json
import sys
from pathlib import Path
from archive_test import cases, chain, meet, owners, physical, producer, verifier
from peer import intervene
from local_swap import transpose

def token_replay(path,parents):
    origins=[(j,v) for j,mask in enumerate(path[0]) for v in range(mask.bit_length()) if mask>>v&1]
    live=[v for j,v in origins]
    history=[tuple(live)]
    for old,new in zip(path,path[1:]):
        change=[j for j,(a,b) in enumerate(zip(old,new)) if a!=b]
        j,=change
        delta=old[j]^new[j]
        assert delta.bit_count()==1
        v=delta.bit_length()-1
        if old[j]>new[j]:
            for k,(label,origin) in enumerate(origins):
                if label==j and live[k]==v:
                    live[k]=parents[v]
        assert all(new[j]>>u&1 for (j,_),u in zip(origins,live))
        history.append(tuple(live))
    assert dict(zip(origins,live))==owners(path[0],meet(path),parents)
    return origins,history

def traced(case,stale,number_edits):
    pos=0
    reads=[]
    tail=[]
    def trace(frame,event,arg):
        nonlocal pos
        co=frame.f_code
        if co.co_filename!=producer.__file__:
            return None
        if pos==number_edits and event in ('line','return','call'):
            tail.append((co.co_name,frame.f_lineno,event))
        if co is producer.replace_role.__code__:
            loc=frame.f_locals
            if event=='call':
                frames=chain(frame)
                x,root=physical(frames,loc['x'],loc['child'])
                y,_=physical(frames,loc['y'],loc['child'])
                local_sites=producer.vertices(loc['nodes'],loc['child'])
                mapped=[physical(frames,0,v)[1] for v in local_sites]
                if pos>=79 and set(mapped)&{0,1,2,3}:
                    reads.append(dict(index=pos,root=root,source=x,destination=y,scope=mapped,
                        vacancy_passes=all(not loc['current'][loc['y']]>>v&1 for v in local_sites),
                        source_support=[m for m,v in zip(mapped,local_sites) if loc['current'][loc['x']]>>v&1]))
            if event=='return':
                pos+=2*len(loc['used'])
        elif event=='return' and co.co_name=='change':
            pos+=1
        return trace
    prev=sys.gettrace()
    try:
        sys.settrace(trace)
        if stale:
            path,err=intervene(case,9,0,3)
            assert err is None
        else:
            s=case['spec']
            path=producer.normalize(case['start'],verifier.SHAPES[s['tree']],s['k'],s['q'])
    finally:
        sys.settrace(prev)
    assert pos==number_edits
    return path,dict(affected_scope_reads_from_79=reads,producer_events_after_final_helper=tail)

def main():
    c=cases()[3297]
    base=c['path']
    stale,error=intervene(c,9,0,3)
    assert error is None
    a,ta=traced(c,False,len(base)-1)
    b,tb=traced(c,True,len(stale)-1)
    assert a==base and b==stale
    spec=c['spec']
    tree=verifier.SHAPES[spec['tree']]
    ch,parents,_=verifier.topology(tree)
    verifier.path_check(tree,9,spec['q'],b,c['start'],a[-1])
    local=a[:79]+transpose(a[79],ch,12,7,6)
    verifier.path_check(tree,9,spec['q'],local,c['start'],a[-1])
    token,H=token_replay(a,parents)
    token2,J=token_replay(b,parents)
    _,K=token_replay(local,parents)
    assert token==token2 and a[-1]==b[-1] and J[-1]==K[-1]
    matches=[(i,j) for i,s in enumerate(a) for j,t in enumerate(b) if s==t and H[i]!=J[j]]
    differing=[(j,v,u,w) for (j,v),u,w in zip(token,H[-1],J[-1]) if u!=w]
    return dict(case=3297,full_matches_with_unequal_owners=matches,lengths_in_edits=[len(a)-1,len(b)-1],
                factual=ta,stale=tb,different_terminal_owners=differing,local_and_stale_all_terminal_owners_equal=True,
                total_tokens=len(token))

if __name__=='__main__':
    print(json.dumps(main(),indent=2,sort_keys=True))
