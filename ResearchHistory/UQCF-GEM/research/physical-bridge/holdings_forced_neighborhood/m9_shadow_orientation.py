"""Cut-orientation counterfactual; direct calls to the archival producer and verifier."""
from itertools import combinations, permutations
import json
from m9_matched_cut_local_gate import P,K,make,run as matched
from mechanisms import produce
from model import cover,shadow,state,tau
from verifier import verify_record

def full(z,order):
    encode={x:i for i,x in enumerate(order)}
    def decode(s):return [sorted(order[x] for x in row) for row in s]
    c=make(z)
    for rows in (c['identity'][2],c['identity'][3]['target']):
        rows[:]=[sorted(encode[x] for x in row) for row in rows]
    r=produce(c)
    assert not verify_record(c,r)
    f=r['facts']; m=f['parent_record']['facts']
    raw=[decode(s) for s in m['preliminary_path']]
    parents=[decode(s) for s in r['path']]
    initial,terminal=[decode(r['nested_path'][i]) for i in (0,-1)]
    peaks=[i for i,s in enumerate(raw) if tau(state(s))==4]
    selected=[tuple(order[x] for x in cover(state(m['preliminary_path'][i]))) for i in peaks]
    receiver=[row[P] for i,row in enumerate(parents) if i==0 or row[P]!=parents[i-1][P]]
    edits=[(order[e['x']],order[e['y']]) for e in f['clearance'] if e['child']==13]
    return dict(raw=raw,initial=initial,receiver=receiver,edits=edits,terminal=terminal,
                peaks=peaks,selected=selected,target_order=m['target_order'],layers=m['layers'])

def exact_support(s):
    """Independent cover enumeration. Check all realizable packet orientations, not orders."""
    for k in range(1,K+1):
        hits=[set(c) for c in combinations(range(K),k) if all(set(c)&set(row) for row in s)]
        if hits:break
    assert k==4
    pair_set={pair for c in hits for pair in permutations(sorted(c),2)}
    receivers=set()
    for x,y in pair_set:
        witness=next(c for c in hits if {x,y}<=c)
        order=[x,y]+sorted(witness-{x,y})+sorted(set(range(K))-witness)
        idx={x:i for i,x in enumerate(order)}
        transformed=state([[idx[x] for x in row] for row in s])
        assert cover(transformed)==tuple(range(k))
        post=shadow(transformed)
        assert tau(post)==k-1
        actual={i for i,(a,b) in enumerate(zip(transformed,post)) if a!=b}
        expected={i for i,row in enumerate(s) if y in row and x not in row}
        assert actual==expected and actual
        if P in actual:receivers.add(x)
    possible=set().union(*hits)-set(s[P])
    assert possible==receivers
    assert any(y not in s[P] or x in s[P] for x,y in pair_set)
    return dict(covers=len(hits),pairs=len(pair_set),possible=sorted(possible))

def run():
    matched()
    orders=[tuple(range(K)),(1,0,*range(2,K)),(*range(6),7,6,8)]
    records={}
    for z in (21,5):
        results=[full(z,O) for O in orders]
        base,reverse,irrelevant=results
        assert all(row['target_order']==list(range(8)) and len(row['layers'])==1 for row in results)
        assert base['raw']==reverse['raw']==irrelevant['raw']
        assert all(row['initial'][13:16]==[[3,5],[3],[5]] for row in results)
        assert set(tuple(c[:2]) for c in base['selected'])=={(0,1)}
        assert set(tuple(c[:2]) for c in irrelevant['selected'])=={(0,1)}
        assert set(tuple(c[:2]) for c in reverse['selected'])=={(1,0)}
        assert all(1 in base['raw'][i][P] and 0 not in base['raw'][i][P] for i in base['peaks'])
        summaries=[exact_support(base['raw'][i]) for i in base['peaks']]
        assert base['edits']==irrelevant['edits']==([(3,1),(5,8)] if z==21 else [(3,0),(5,1),(0,8)])
        assert reverse['edits']==[(3,1),(5,8)] and all(0 not in row for row in reverse['receiver'])
        assert base['receiver']==irrelevant['receiver']
        assert base['initial'][13:16]==reverse['initial'][13:16]
        records[z]=dict(orders=[{k:v for k,v in row.items() if k not in ('raw','initial')} for row in results],
                        exact= summaries)
    assert records[21]['orders'][1]['receiver']==records[5]['orders'][1]['receiver']
    assert records[21]['orders'][1]['terminal'][13:16]==records[5]['orders'][1]['terminal'][13:16]==[[1,8],[1],[8]]
    return records

if __name__=='__main__':print(json.dumps(run(),sort_keys=True))
