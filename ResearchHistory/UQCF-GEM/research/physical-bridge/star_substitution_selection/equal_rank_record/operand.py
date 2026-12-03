"""Reconstruct each live replacement's saved support and remaining edits on the original paths."""
import json
import sys
from collections import Counter
from census import certified,producer,verifier

def traversal(children,root):
    return [root]+[v for child in children[root] for v in traversal(children,child)]

def run():
    counts=Counter()
    active={}
    def observe(frame,event,arg):
        if frame.f_code is not producer.replace_role.__code__:
            return
        loc=frame.f_locals
        if event=="call":
            active[frame]=(tuple(loc["current"]),len(loc["path"]))
        elif event=="return":
            before,index=active.pop(frame)
            x,y=loc["x"],loc["y"]
            assert x!=y
            sites=traversal(loc["nodes"],loc["child"])
            states=[before,*loc["path"][index:]]
            start={v for v in sites if before[x]>>v&1}
            assert not any(before[y]>>v&1 for v in sites)
            assert [v for v in sites if v in start]==loc["used"]
            counts["replacement_calls"]+=1
            counts["empty_calls"]+=not start
            counts["primitive_edits"]+=len(states)-1
            actual=[]
            for t,state in enumerate(states):
                X={v for v in sites if state[x]>>v&1}
                Y={v for v in sites if state[y]>>v&1}
                U=X|Y
                assert U==start
                counts["local_frames"]+=1
                if t:
                    prev=states[t-1]
                    changes=[j for j,(a,b) in enumerate(zip(prev,state)) if a!=b]
                    assert len(changes)==1
                    last=changes[0]
                    assert last in {x,y} and (prev[last]^state[last]).bit_count()==1
                    other,= {x,y}-{last}
                    inferred_x,inferred_y=(other,last) if state[last]>prev[last] else (last,other)
                    assert (inferred_x,inferred_y)==(x,y)
                    counts["directions_from_physical_edit"]+=1
                    if X==Y==U and U:
                        assert state[last]>prev[last] and last==inferred_y
                        counts["full_overlap_directions_from_last_gain"]+=1
                missing=U-Y
                counts["frames_with_both_full"]+=bool(U and X==Y==U)
                if missing:
                    assert X==U
                    v=next(v for v in sites if v in missing)
                    j,add=y,True
                elif X:
                    v=next(v for v in reversed(sites) if v in X)
                    j,add=x,False
                else:
                    assert t==len(states)-1
                    continue
                result=list(state)
                result[j]^=1<<v
                assert result==list(states[t+1])
                actual.append((j,v,add))
            for t,state in enumerate(states):
                X={v for v in sites if state[x]>>v&1}
                Y={v for v in sites if state[y]>>v&1}
                predicted={(y,v,True) for v in (X|Y)-Y}|{(x,v,False) for v in X}
                assert len(predicted)==len(actual[t:]) and predicted==set(actual[t:])

    previous=sys.getprofile()
    try:
        for _,shape,q,path,_ in certified():
            sys.setprofile(observe)
            try:
                new=producer.normalize(path[0],verifier.SHAPES[shape],len(path[0]),q)
            finally:
                sys.setprofile(previous)
            assert new==path and not active
            counts["exact_campaign_replays"]+=1
    finally:
        sys.setprofile(previous)
    assert counts["local_frames"]==counts["primitive_edits"]+counts["replacement_calls"]
    return counts

if __name__=="__main__":
    print(json.dumps(run(),indent=2,sort_keys=True))
