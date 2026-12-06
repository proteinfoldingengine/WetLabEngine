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

def screen(V,nodes,targets,width):
    k=len(V[0]); q=targets['0']
    P=tuple(frozenset(V[i]) for i in nodes[0])
    p=dict(a=[width]*len(P),k=k)
    out=[]
    for i,S in enumerate(P):
      for x in sorted(S):
        Q=tuple(A-{x} if j==i else A for j,A in enumerate(P))
        err,covers=_primitive([P,Q],p,q-1,q)
        if err:
            out.append(dict(i=i,x=x,width=len(Q[i]),error=err,tau=tau(Q)))
            continue
        trace=lifts(V,nodes,targets,i,x)
        assert not (errors:=verify_nested(trace,nodes,targets,k)),errors
        out.append(dict(i=i,x=x,width=len(Q[i]),tau=tau(Q),rewrite=len(trace)==4,trace=trace))
    return out

with patch('subprocess.check_output',side_effect=source_bytes):
  c=independent_guards(2,3,6,1,1,'M9')
  r=native(c)
  assert not (errors:=verify_record(c,r)),errors
  b=r['facts']['parent_boundaries']; ts=r['targets']; ns=r['nodes']; at=33
  V=r['nested_path'][b[at]]
  assert V[13]==list(range(5)) and V[14:16]==[[2],[4]]
  stock=screen(V,ns,ts,2)
  assert {e['x']:e['rewrite'] for e in stock if e['i']==4 and 'trace' in e}=={0:False,1:False,2:True,3:False,4:True}
  assert next(e['trace'] for e in stock if e['i']==4 and e['x']==2)==r['nested_path'][b[at]:b[at+1]+1]
  analytic=[]
  for h,q in product((2,3,4),(2,3,4)):
    k=h*(q+1)
    # h active labels 0..h-1; y=h belongs to first tight row.
    R=[[*range(h+1)]]+[list(range(h*j,h*(j+1))) for j in range(1,q+1)]
    V=[list(range(k))]; ns=[[]];ts={'0':q}
    for row in R:
        i=len(ns);ns[0].append(i);ns.append([]);ts[str(i)]=h;V.append(row)
        for x in row[:h]:
            ns[i].append(len(ns));ns.append([]);V.append([x])
    assert tau(tuple(map(frozenset,R)))==q
    assert not verify_nested([V],ns,ts,k)
    choices=screen(V,ns,ts,h)
    chosen=[x for x in choices if 'trace' in x]
    assert [(x['i'],x['x'],x['rewrite']) for x in chosen]==[(0,x,True) for x in range(h)]
    y=[x for x in choices if x['i']==0 and x['x']==h][0]
    assert y['tau']==q+1 and y['error']==['upper hitting guard']
    # Adjacent transpositions of active labels AND their leaves preserve V.
    for a in range(h-1):
        v,w=ns[1][a:a+2]
        assert all(sorted(a+1 if x==a else a if x==a+1 else x for x in row)==V[w if j==v else v if j==w else j]
                   for j,row in enumerate(V))
    analytic.append(dict(h=h,q=q,legal=[v['x'] for v in chosen],spare_tau=y['tau']))
print(json.dumps(dict(stock_same_checkpoint=[{k:v for k,v in e.items() if k!='trace'} for e in stock],
                      symmetric_family=analytic),sort_keys=True))
