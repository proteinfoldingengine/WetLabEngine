"""Exhaustive exterior check on the fixed rank-three receiver fixture."""
from itertools import combinations,product
import json, hashlib
from pathlib import Path
from hashlib import sha1
import sys
here=Path(__file__).resolve().parent
root=next(q for q in here.parents if (q/'demos'/'v16.53-four-child-boundary').is_dir())
v53=root/'demos'/'v16.53-four-child-boundary'
for n,h in {"producer.py":"0501a1b32c0a660646ff95ecbb8a37a8f2e04b80","verifier.py":"54e23706c170d0bb82c1b78161290145b6b99af7","coverage.py":"e90576a0285357f62ca2f9d9cac872b2a226e823","cover.py":"7680cbacb22eac984f5377ad0b679e95b4632785","feasibility.py":"9e995e21c9a477034a2fd4be615e28a2551b0bf9"}.items():
    b=(v53/n).read_bytes()
    assert sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()==h
sys.path.insert(0,str(v53))
import producer as p,verifier as v
L=();T=((L,L),L,L,L);profile=[3,2];k=6
base=[7,81,33,11,3,49]
fixed=[m&15 for m in base]
r_support=sum((m>>1&1)<<j for j,m in enumerate(fixed))
label_masks=[tuple(sum(1<<i for i in roles) for roles in combinations(range(k),z)) for z in (2,3)]
pairs,triples=([m for m in rows if m&r_support] for rows in label_masks)
_,_,end=v.model(T,profile,k)
nodes,targets,width=p.data(T,profile);P=list(range(k))
goals=[set(x) for x in p.palettes(P,[width[j] for j in nodes[0]],3)]
mins={x:next(i for i,g in enumerate(goals) if x not in g) for x in P}
assert mins=={0:2,1:1,2:0,3:0,4:0,5:0}
counts={'attempted':0,'admitted':0,'verified':0,'cleared_by_same_write':0}
digest=hashlib.sha256();shortest=1000;longest=0
def edit(a,b):
 j,=tuple(j for j,(x,y) in enumerate(zip(a,b)) if x!=y)
 d=a[j]^b[j];assert d.bit_count()==1
 return d.bit_length()-1,j,bool(b[j]&d)
for A,B,C in product(range(1,64),repeat=3):
 counts['attempted']+=1
 if any((m&A) and (m&B) and (m&C) for m in pairs):continue
 if not any((m&A) and (m&B) and (m&C) for m in triples):continue
 counts['admitted']+=1
 H=[m|((A>>j&1)<<4)|((B>>j&1)<<5)|((C>>j&1)<<6) for j,m in enumerate(fixed)]
 assert v.profile_check(T,k,H)==profile
 trace=[]; F=p.normalize(H,T,k,profile,trace=trace)
 assert v.path_check(T,k,profile,F,H,end)<=1
 counts['verified']+=1
 exact=[t for t in trace if t['kind']=='fixed_root_clearance' and t['child']==1 and t['x']==3]
 assert len(exact)==1 and exact[0]['y']==1
 moves=[edit(a,b) for a,b in zip(F,F[1:])]
 cut=moves.index((1,3,False))
 # In this fixture active role 3 is on leaf 3 alone, so the leaf add/drop
 # pair each has one edit before the root declaration.
 assert moves[cut-2:cut]==[(3,1,True),(3,3,False)]
 counts['cleared_by_same_write']+=1
 shortest=min(shortest,len(moves));longest=max(longest,len(moves))
 digest.update(json.dumps([A,B,C,len(moves),cut,moves[cut-2]],separators=(',',':')).encode()+b'\n')
assert counts==dict(attempted=250047,admitted=4764,verified=4764,cleared_by_same_write=4764)
print(json.dumps(dict(counts=counts,goals=[sorted(x) for x in goals],path_lengths=[shortest,longest],sha256=digest.hexdigest()),sort_keys=True))
