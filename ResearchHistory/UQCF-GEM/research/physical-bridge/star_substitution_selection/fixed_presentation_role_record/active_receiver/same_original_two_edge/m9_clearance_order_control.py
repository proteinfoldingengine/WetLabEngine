"""M9 receiver memory through parent support return; byte-pinned stock replay."""
import hashlib,json,subprocess,sys
from pathlib import Path
from unittest.mock import patch
d=Path(sys.argv[1]).resolve()
v=d.parent/'v16.53-four-child-boundary'
expected={d/'model.py':'a4a6407990c36084ab3b6e8e7da9022a4f9d63a8',
 d/'mechanisms.py':'ab3541cba29d5e1ebd4fe6c56128daf020c1a81f',
 d/'verifier.py':'e19999dfd46cd134d8191a59da7b8bf2cdb74b43',
 d/'inherited_binding.py':'528d40b034d670b1ace3c4d75d84d62df3cef923',
 v/'producer.py':'0501a1b32c0a660646ff95ecbb8a37a8f2e04b80',
 v/'feasibility.py':'9e995e21c9a477034a2fd4be615e28a2551b0bf9'}
for path,oid in expected.items():
    assert subprocess.check_output(['git','hash-object',str(path)],text=True).strip()==oid
sys.path.insert(0,str(d))
from mechanisms import native
from verifier import independent_guards,verify_record
from inherited_binding import PARENT,BASE
stock=subprocess.check_output
git_bytes={('git','show',PARENT+':'+BASE+name):(v/name).read_bytes()
           for name in ('producer.py','feasibility.py')}
def source_bytes(argv,*a,**kw):
    if tuple(argv) in git_bytes:
        assert not a and not kw
        return git_bytes[tuple(argv)]
    return stock(argv,*a,**kw)

from model import tau
from verifier import _primitive, verify_nested
from itertools import product
from inherited_binding import load_clearance

def lifts(V,nodes,targets,i,x):
    ch=nodes[0][i]
    S=set(V[ch])
    U={z for j in nodes[ch] for z in V[j]}
    k=len(V[0])
    source=[sum(1<<j for j,row in enumerate(V) if z in row) for z in range(k)]
    records=[source[:]]
    used=x in U
    if used:
        clear,_=load_clearance()
        clear(source,nodes,ch,x,min(S-U),records)
    source[x]&=~(1<<ch)
    records.append(source[:])
    trace=[[[z for z in range(k) if w[z]&(1<<j)] for j in range(len(V))] for w in records]
    assert len(trace)==(4 if used else 2)
    return trace

from math import comb
from collections import Counter

def edit(a,b):
    i,x,z=next((i,x,x in v) for i,(u,v) in enumerate(zip(a,b))
                 for x in sorted(set(u)^set(v)))
    return i,x,z

def probe(c,r):
    errors=verify_record(c,r)
    assert not errors,errors
    _,params,rows,_=c['identity']
    h,q,k=params['h'],params['q'],params['k']
    ns,ts,P,N=r['nodes'],r['targets'],r['path'],r['nested_path']
    B=r['facts']['parent_boundaries']
    out=[]
    for t in range(len(P)-2):
        i,x,a=edit(P[t],P[t+1]);j,y,b=edit(P[t+1],P[t+2])
        if a or b or i!=j:continue
        ch=ns[0][i];start=N[B[t]]
        S=set(P[t][i]);U=set().union(*(start[l] for l in ns[ch]));unused=S-U
        if len(S)-h<2 or len(unused)<2:continue
        if not ((x in U and y==min(unused)) or (y in U and x==min(unused))):continue
        # Independently rebuild the stock local trace; use original primitive clear routine.
        exact0=lifts(start,ns,ts,i,x)
        exact1=lifts(exact0[-1],ns,ts,i,y)
        assert exact0+exact1[1:]==N[B[t]:B[t+2]+1]
        rev0=lifts(start,ns,ts,i,y);rev1=lifts(rev0[-1],ns,ts,i,x)
        rev=rev0+rev1[1:]
        assert rev[-1]==N[B[t+2]]
        assert sorted([len(exact0)+len(exact1)-2,len(rev)-1])==[4,6]
        long=(exact0,exact1) if x in U else (rev0,rev1)
        short=(rev0,rev1) if x in U else (exact0,exact1)
        assert [len(z)-1 for z in long]==[3,3] and [len(z)-1 for z in short]==[1,3]
        assert long[1][0]==long[0][-1]
        second_role=y if x in U else x
        assert second_role not in U
        assert any(second_role in long[1][0][v] for v in ns[ch])
        assert all(second_role not in long[1][-1][v] for v in ns[ch])
        # Replace only the parent intermediate, and splice the whole nested path.
        altP=P[:t+1]+[[rev0[-1][v] for v in ns[0]]]+P[t+2:]
        altN=N[:B[t]]+rev+N[B[t+2]+1:]
        assert len(altP)==len(P) and abs(len(altN)-len(N))==2
        assert altP[0]==P[0] and altP[-1]==P[-1]
        assert altN[0]==N[0] and altN[-1]==N[-1]
        assert altN[B[t]+len(rev)-1:]==N[B[t+2]:]
        primitive,covers=_primitive([tuple(map(frozenset,v)) for v in altP],
                                      dict(a=[h]*len(rows),k=k),q-1,q)
        if primitive:
            out.append(dict(parent=t,row=i,stock_order=[x,y],alternate_refused=primitive))
            continue
        assert not (errors:=verify_nested(altN,ns,ts,k)),errors
        out.append(dict(parent=t,row=i,stock_order=[x,y],alt_order=[y,x],
          initial=start,common_join=rev[-1],original_nested_frames=[B[t],B[t+2]],
          alternate_nested_end=B[t]+len(rev)-1,stock_local_steps=len(exact0)+len(exact1)-2,
          alt_local_steps=len(rev)-1,alt_parent_cover_at_intermediate=covers[t+1]))
    return out

summary=[]
with patch('subprocess.check_output',side_effect=source_bytes):
  for h,q in product((2,3),(3,4)):
    n=comb(h+q-2,h)
    c=independent_guards(h,q,2*n,1,1,'M9')
    R=native(c)
    events=probe(c,R)
    expected={(2,3):3,(2,4):13,(3,3):4,(3,4):19}
    assert len(events)==expected[h,q] and all('alternate_refused' not in e for e in events)
    counts=Counter(e['stock_local_steps'] for e in events)
    summary.append(dict(h=h,q=q,full_original_verifier=True,stock_short=counts[4],
                        stock_long=counts[6],events=events))
assert sum(len(x['events']) for x in summary)==39
print(json.dumps(summary,sort_keys=True))
