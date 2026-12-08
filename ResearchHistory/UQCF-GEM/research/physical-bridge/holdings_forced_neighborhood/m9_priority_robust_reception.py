"""An unavoidable receiver-parent clip effect, but an exact leaf-read null."""
from itertools import combinations,permutations
from collections import Counter
from pathlib import Path
import json,sys
root=next(x for x in Path(__file__).resolve().parents if (x/"demos").is_dir())
sys.path.insert(0,str(root/"demos"/"v16.54-parent-support-connectivity"))
from mechanisms import produce
from model import state,shadow,tau
from universe import case
from verifier import verify_record
K=4;R=5;S=7
START=(6,5,5,15,7,7,15,3)
END=(12,9,10,8,15,8,14,15)

def brute_cover(rows):
    for n in range(1,K+1):
        for C in combinations(range(K),n):
            if all(set(C)&row for row in rows):return C

def lift_snapshots(raw,layer):
    # Standalone reconstruction of exact one-layer union joins. Track real boundaries.
    seq=[raw[0]]; at=[0]; packets={}
    for i,f in enumerate(raw[1:],1):
        C=brute_cover(f); h=list(f)
        if layer and len(C)==3:
            x,y=C[:2]
            for j,row in enumerate(f):
                if y in row:h[j]=row|{x}
            if h[R]!=f[R]:packets[i]=(x,y)
            assert tuple(h)==shadow(f)
        b=list(seq[-1])
        for j,t in enumerate(h):
            for x in sorted(t-b[j]):
                b[j]=b[j]|{x};seq.append(tuple(b))
        for j,t in enumerate(h):
            for x in sorted(b[j]-t):
                b[j]=b[j]-{x};seq.append(tuple(b))
        at.append(len(seq)-1)
    return seq,at,packets

def sample(order,armed):
    enc={x:i for i,x in enumerate(order)}
    z=list(START)
    if not armed:z[S]|=8
    rows=lambda m:[sorted(enc[x] for x in range(K) if w>>x&1) for w in m]
    c=case('M9','native',K,[1]*8,2,rows(z),dict(target=rows(END),shift=0,reverse=False),N=4,h=1)
    record=produce(c)
    assert not verify_record(c,record)
    f=record['facts'];p=f['parent_record']['facts']
    raw=[state(v) for v in p['preliminary_path']]; actual=[state(v) for v in record['path']]
    peaks=max(len(brute_cover(v)) for v in raw)
    assert peaks==(3 if armed else 2)
    layers=p['layers']
    assert len(layers)==armed and (not armed or layers[0]['peak']==3)
    path,marks,packets=lift_snapshots(raw,armed)
    assert path==actual
    assert bool(packets)==armed
    ids=record['nodes'][0]
    assert record['nested_path'][0][ids[R]]==rows(START)[R]
    leaf,=record['nodes'][ids[R]]
    initial=record['nested_path'][0][leaf]
    events=tuple((order[d['x']],order[d['y']]) for d in f['clearance'] if d['child']==ids[R])
    leaf_changes=[v[leaf] for i,v in enumerate(record['nested_path']) if not i or v[leaf]!=record['nested_path'][i-1][leaf]]
    return record,raw,marks,packets,initial,events,leaf_changes

def run():
    out=[];stats=Counter()
    for order in permutations(range(K)):
        A,ar,am,ap,ai,ae,al=sample(order,True)
        B,br,bm,bp,bi,be,bl=sample(order,False)
        assert ai==bi and ae==be and al==bl
        assert A['nodes']==B['nodes']
        assert A['nested_path'][-1]==B['nested_path'][-1]
        extra=[]
        for i,(x,y) in ap.items():
            assert all(ar[i][j]==br[i][j] for j in range(8) if j!=S)
            assert {order[t] for t in ar[i][S]}=={0,1}
            assert {order[t] for t in br[i][S]}=={0,1,3}
            assert order[x]==order[0]
            rvA=A['path'][am[i]][R];rvB=B['path'][bm[i]][R]
            assert set(rvA)==set(rvB)|{x} and x not in rvB
            assert A['nested_path'][A['facts']['parent_boundaries'][am[i]]][A['nodes'][0][R]]==rvA
            extra.append((i,am[i],bm[i],order[x],order[y]))
        stats[order[0]]+=1
        out.append(dict(order=order,extra=extra,receiver_clearance=ae))
    assert stats=={i:6 for i in range(K)}
    return dict(orders=out,top_label_census=stats)

if __name__=='__main__':print(json.dumps(run(),sort_keys=True))
