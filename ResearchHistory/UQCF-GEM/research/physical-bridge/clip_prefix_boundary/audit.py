"""Original v16.54 clip: terminal-prefix and retrospective route audit."""
import hashlib, itertools, json
from collections import Counter
from pathlib import Path as FilePath
from model import state, tau, clip

PIN='a4a6407990c36084ab3b6e8e7da9022a4f9d63a8'
raw=FilePath(__file__).with_name('model.py').read_bytes()
assert hashlib.sha1(f'blob {len(raw)}\0'.encode()+raw).hexdigest()==PIN
P=(-1,0,0,0,1,1)
FULL=63
L=[m for m in range(1,64,2) if all(i==0 or not(m>>i&1) or m>>p&1 for i,p in enumerate(P))]

def union(rows):
    r=0
    for m in rows:r|=m
    return r

def roots(z,order):
    return state([{i for i,j in enumerate(order) if z[j]>>v&1} for v in (1,2,3)])

def restore(v,z,order):
    out=[m&~14 for m in z]
    for c,row in zip((1,2,3),v):
        for i in row:out[order[i]]|=1<<c
    return tuple(out)

def check(z,s,c,order):
    w=list(z);w[s]&=~(1<<c);w=tuple(w)
    a,b=roots(z,order),roots(w,order)
    q,t=tau(a),tau(b)
    assert t in (q,q+1)
    prefix=[a,b]
    # No additional source action is introduced in this call.
    try:
        out,layers=clip(prefix,q)
    except AssertionError:
        assert t==q+1
        outcome='terminal_rise_rejected'
    else:
        assert t==q and out==prefix and layers==[]
        outcome='terminal_quiet_unchanged'
    # Separately supplied return edge, not a native consequence or occurrence.
    closed=[a,b,a]
    out,layers=clip(closed,q)
    assert out[0]==out[-1]==a and max(map(tau,out))<=q
    mapped=[restore(v,z,order) for v in out]
    assert all(union(v)==FULL for v in mapped)
    assert all(all(i==0 or not(m>>i&1) or m>>p&1 for i,p in enumerate(P)) for v in mapped for m in v)
    assert all(sum((x^y).bit_count() for x,y in zip(v,u))==1 for v,u in zip(mapped,mapped[1:]))
    if t==q:
        assert out==closed and layers==[]
    else:
        assert layers and b not in out
    source_loss_edges=[]
    for x,y in zip(mapped,mapped[1:]):
        if x[s]&(1<<c) and not y[s]&(1<<c):
            source_loss_edges.append((x,y))
    exact_raw=any(x==z and y==w for x,y in source_loss_edges)
    if t>q:assert not exact_raw
    else:assert exact_raw
    return dict(outcome=outcome,q=q,t=t,original=z,raw_after=w,source=s,child=c,order=order,rewritten=mapped,layers=layers,source_loss_edges=source_loss_edges,exact_raw_edge=exact_raw)

def main():
    C=Counter(); fixed=[]; witness={}; hist=Counter()
    for z in itertools.product(L,repeat=3):
        if union(z)!=FULL:continue
        for s,m in enumerate(z):
            for c in (1,2,3):
                if not m>>c&1 or any(p==c and m>>i&1 for i,p in enumerate(P)):continue
                w=list(z);w[s]&=~(1<<c)
                if union(w)!=FULL:continue
                C['events']+=1
                for order in itertools.permutations(range(3)):
                    d=check(z,s,c,order)
                    C['presentations']+=1; C[d['outcome']]+=1
                    k=f"{d['q']}->{d['t']}";hist[k]+=1
                    if d['t']>d['q']:
                        C['supplied_return_clipped']+=1
                        C['raw_rising_state_removed']+=1
                        key='rise_deletion_removed' if not d['source_loss_edges'] else 'rise_deletion_rewritten'
                        C[key]+=1;witness.setdefault(key,d)
                        if d['source_loss_edges']:
                            assert not d['exact_raw_edge']
                    else:C['quiet_closed_route_unchanged']+=1
    for name,z,s in [('active',(1,23,47),2),('quiet',(5,23,43),0)]:
        for order in itertools.permutations(range(3)):
            fixed.append(dict(name=name,**check(z,s,2,order)))
    assert C['events']==11571 and C['presentations']==69426
    return dict(source_blob=PIN,counts=dict(C),transition_presentations=dict(hist),witnesses=witness,fixed_controls=fixed,scope='Original clip executed on transposed root rows; source-loss admission independently reconstructed; supplied return edges are counterfactual diagnostic continuations, not actual native events; q is initial root cover, not full profile.',native_bridge_status='NOT_DERIVED',gemini_called=False)
if __name__=='__main__':print(json.dumps(main(),indent=2,sort_keys=True))
