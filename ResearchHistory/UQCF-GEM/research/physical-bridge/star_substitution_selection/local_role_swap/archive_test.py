"""Replay same-owner swaps, splice a local route, and compare the complete suffix and custody."""
import json
import sys
from collections import Counter
from functools import lru_cache
from pathlib import Path
from local_swap import transpose

prior = Path(sys.argv[2]) if len(sys.argv)>2 else Path(__file__).resolve().parent.parent/'completed_role_read'
sys.path.insert(0,str(prior))
from slot import cases, chain, physical, producer, verifier

def meet(path):
    E=path[0][:]
    for state in path[1:]:
        E=[a&b for a,b in zip(E,state)]
    return E

def swap_intervals(case):
    moves=0
    pending={}
    records=[]
    def observe(frame,event,arg):
        nonlocal moves
        code=frame.f_code
        if event not in ('call','return') or code.co_filename!=producer.__file__:
            return
        if event=='return' and code.co_name=='change':
            moves+=1
        elif event=='return' and code is producer.replace_role.__code__:
            moves+=2*len(frame.f_locals['used'])
        elif code.co_name=='swap':
            loc=frame.f_locals
            i,j=loc['i'],loc['j']
            if loc['owner'][i]!=loc['owner'][j]:
                return
            clocks=chain(frame)
            flat=clocks[0].f_locals['flat']
            if event=='call':
                x,root=physical(clocks,flat[i],loc['owner'][i])
                y,parent=physical(clocks,flat[j],0)
                pending[frame]=dict(lo=moves,x=x,y=y,root=root,parent=parent)
            else:
                rec=pending.pop(frame)
                assert physical(clocks,flat[i],0)[0]==rec['y'] and physical(clocks,flat[j],0)[0]==rec['x']
                records.append(dict(rec,hi=moves))
    s=case['spec']
    previous=sys.getprofile()
    try:
        sys.setprofile(observe)
        path=producer.normalize(case['start'],verifier.SHAPES[s['tree']],s['k'],s['q'])
    finally:
        sys.setprofile(previous)
    assert not pending and path==case['path'] and moves==len(path)-1
    return records

@lru_cache(maxsize=150000)
def profile(tree,state):
    return tuple(verifier.profile_check(tree,len(state),list(state)))

def validate(path,tree,ranks):
    peak=0
    for i,state in enumerate(path):
        p=profile(tree,tuple(state))
        cost=sum(abs(a-b) for a,b in zip(p,ranks))
        peak=max(peak,cost)
        assert cost<=1
        if i:
            assert sum((a^b).bit_count() for a,b in zip(state,path[i-1]))==1
    return peak

@lru_cache(None)
def canonical(spec_tree,q,k):
    return verifier.model(verifier.SHAPES[spec_tree],q,k)[2]

def owners(initial,E,parents):
    result={}
    for j,mask in enumerate(initial):
        for v in range(mask.bit_length()):
            if not mask>>v&1:
                continue
            w=v
            while not E[j]>>w&1:
                w=parents[w]
            result[j,v]=w
    return result

def main():
    counts=Counter()
    per_shape=Counter()
    peaks=Counter()
    focal={}
    corpus=cases()
    for n,c in enumerate(corpus):
        tree=verifier.SHAPES[c['spec']['tree']]
        children,parents,_=verifier.cached_topology(tree)
        q=tuple(c['spec']['q'])
        path=c['path']
        assert path[-1]==canonical(c['spec']['tree'],q,len(path[0]))
        assert profile(tree,tuple(path[-1]))==profile(tree,tuple(path[0]))==q
        validate(path,tree,q)
        swaps=swap_intervals(c)
        counts['exact_stock_replays']+=1
        counts['cases_with_swap']+=bool(swaps)
        for sw in swaps:
            l,h=sw['lo'],sw['hi']
            start,end=path[l],path[h]
            assert profile(tree,tuple(start))==profile(tree,tuple(end))==q
            alt=transpose(start,children,sw['root'],sw['x'],sw['y'])
            assert alt[-1]==end
            distance=sum((a^b).bit_count() for a,b in zip(start,end))
            assert len(alt)==distance+1
            stage_peak=validate(alt,tree,q)
            entire=path[:l]+alt+path[h+1:]
            validate(entire,tree,q)
            assert entire[-1]==path[-1]
            e_before=meet(path[:l+1])
            e_after=meet(path[:l]+alt)
            assert e_after==[a&b for a,b in zip(e_before,end)]
            e_stock=meet(path[:h+1])
            e_return=meet(entire)
            e_default=meet(path)
            assert all(a&b==a for a,b in zip(e_stock,e_after))
            assert all(a&b==a for a,b in zip(e_default,e_return))
            counts['swaps']+=1
            counts['stock_interval_edits']+=h-l
            counts['local_interval_edits']+=distance
            counts['strictly_shorter']+=distance<h-l
            counts['strictly_more_original_support_at_swap_return']+=e_after!=e_stock
            counts['strictly_more_original_support_at_outer_return']+=e_return!=e_default
            per_shape[c['spec']['tree']]+=1
            peaks[stage_peak]+=1
            if n==3297 and l==79:
                E=[e_stock,e_after,e_default,e_return]
                focal=dict(swap=sw,local=alt,stock_length=h-l,peak=stage_peak,
                           total_edits=len(entire)-1,surviving_masks=E)
                default=owners(c['start'],e_default,parents)
                new=owners(c['start'],e_return,parents)
                focal['different_terminal_owners']=[[j,v,default[j,v],new[j,v]]
                                                   for j,v in default if default[j,v]!=new[j,v]]
    assert focal
    return dict(counts=counts,per_shape=per_shape,local_interval_peaks=peaks,focal=focal)

if __name__=='__main__':
    print(json.dumps(main(),indent=2,sort_keys=True))
