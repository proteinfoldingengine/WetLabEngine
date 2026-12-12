"""Independent reconstruction of first-pass endpoint and lift in reviewed v16.53 fixture.
Stock cover.py is unchanged. Other formulas reconstructed; not full normalizer replay.
"""
import json, hashlib
from pathlib import Path
from itertools import permutations,combinations
from collections import Counter
import cover, feasibility
from stock_clearance import clear_role
P=tuple(range(5)); R,U,V=8,9,10
N=[[1,5,8,11],[2,3,4],[],[],[],[6,7],[],[],[9,10],[],[],[]]
ROOT=N[0]; W=[1,2,2,1]; START=([799,97,161,2051,1281],[799,99,161,2051,1281])
raw=Path(__file__).with_name('cover.py').read_bytes()
assert hashlib.sha1(f'blob {len(raw)}\0'.encode()+raw).hexdigest()=='7680cbacb22eac984f5377ad0b679e95b4632785'
raw=Path(__file__).with_name('feasibility.py').read_bytes()
assert hashlib.sha1(f'blob {len(raw)}\0'.encode()+raw).hexdigest()=='9e995e21c9a477034a2fd4be615e28a2551b0bf9'
def s(f,c):return {j for j,m in enumerate(f) if m>>c&1}
def vertices(i):return [i]+[v for c in N[i] for v in vertices(c)]
def q(f,children):return next(k for k in range(1,6) if any(all(any(f[j]>>c&1 for j in C) for c in children) for C in combinations(P,k)))
def valid(f):
 assert all(f[j]&1 for j in P)
 assert all(s(f,c) and s(f,c)<=s(f,i) for i,cs in enumerate(N) for c in cs)
 assert [q(f,N[i]) for i in (1,5,8)]==[1,2,2] and abs(q(f,ROOT)-3)<=1
# First child calls end at the stock canonical local state for these leaf-only subtrees.
def replay(z,O):
 f=list(z)
 for i,w in zip(ROOT,W):
  labels=[j for j in O if j in s(f,i)]
  for c in N[i]:
   j=labels[0] if w==1 else labels[N[i].index(c)]
   for l in P:f[l]=(f[l]|1<<c) if l==j else f[l]&~(1<<c)
 valid(f)
 start=[s(f,i) for i in ROOT]
 _,roots=feasibility.minimum(tuple(W),3)
 target=[{O[j] for j in A} for A in roots]
 path=cover.reconfigure([set(P)-A for A in start],[set(P)-A for A in target],[5-w for w in W],O)
 log=[];cuts=[];clear=[];seq=[f[:]]
 for before,after in zip(path,path[1:]):
  dif=[(i,j,j not in after[i]) for i in range(4) for j in O if (j in before[i])!=(j in after[i])]
  assert len(dif)==1
  i,x,add=dif[0];c=ROOT[i];assert s(f,c)==set(P)-before[i]
  if not add:
   used=set().union(*(s(f,v) for v in vertices(c)[1:]))
   if x in used:
    y=next(j for j in O if j in s(f,c) and j not in used)
    before_state=f[:];clear.append((c,x,y,before_state))
    vs=[v for v in vertices(c)[1:] if x in s(f,v)]
    offset=len(seq)
    clear_role(f,N,c,x,y,seq)
    for step in seq[offset:]:valid(step)
   f[x]&=~(1<<c);cuts.append((c,x))
  else:f[x]|=1<<c
  seq.append(f[:]);valid(f)
 assert [s(f,i) for i in ROOT]==target
 return cuts,clear,f
# Fixed-node label-invariant observation: multiset of column patterns, with cut role marked.
def signature(f,ns,x):return sorted((int(j==x),tuple(int(f[j]>>v&1) for v in ns)) for j in P)
C=Counter();matches=[]
for O in permutations(P):
 a,b=[replay(z,O) for z in START];ac,bc=[[x for c,x in v[0] if c==R] for v in (a,b)]
 ca,cb=[[e for e in v[1] if e[0]==R] for v in (a,b)]
 C['presentations']+=1
 C['different_clearance_trace']+=int([(x,y) for c,x,y,f in ca]!=[(x,y) for c,x,y,f in cb])
 if ac!=bc or not ca or not cb:continue
 _,x,y,F=ca[-1];_,z,w,G=cb[-1]
 if not(x==z==ac[-1] and y!=w):continue
 if any((f^g)&~((1<<U)|(1<<V)) for f,g in zip(F,G)):continue
 if s(F,R)-(s(F,U)|s(F,V))!={y} or s(G,R)-(s(G,U)|s(G,V))!={w}:continue
 if s(F,V)!=s(G,V) or s(F,V)!={x}:continue
 assert sorted(f.bit_count() for f in F)!=sorted(g.bit_count() for g in G)
 C['strong_matches']+=1
 local=[R,U,V]; outside=[v for v in range(12) if v not in local]
 assert signature(F,local,x)==signature(G,local,x)
 separating=[v for v in outside if signature(F,local+[v],x)!=signature(G,local+[v],x)]
 # Exact criterion for every exterior subset: roles y,w are the exchanged leaf labels.
 assert s(F,U)=={w} and s(G,U)=={y}
 assert separating==[v for v in outside if bool(F[y]>>v&1)!=bool(F[w]>>v&1)]
 n=0
 for k in range(len(outside)+1):
  for sub in combinations(outside,k):
   assert (signature(F,local+list(sub),x)!=signature(G,local+list(sub),x))==bool(set(sub)&set(separating));n+=1
 C['anchor_subset_checks']+=n
 # Invariant observation without naming an exterior site: count of overlaps of U's role with outside sites.
 ef=sum(F[j].bit_count() for j in s(F,U))-2
 eg=sum(G[j].bit_count() for j in s(G,U))-2
 # The other binary child is uniquely identified by the rooted shape and receiver.
 anchor,=[i for i in ROOT if i!=R and len(N[i])==2]
 assert anchor==5 and anchor in separating
 # A label-invariant relation, not a decoder used by the actual stock code.
 bit_in=[];bit_out=[];bit_before_v=[]
 for f,spare in [(F,y),(G,w)]:
  g=f[:];steps=[];clear_role(g,N,R,x,spare,steps)
  assert len(steps)==2
  bit_in.append(int(bool(s(f,U)&s(f,anchor))))
  bit_before_v.append(int(bool(s(f,V)&s(f,anchor))))
  g[x]&=~(1<<R);valid(g)
  bit_out.append(int(bool(s(g,V)&s(g,anchor))))
  assert s(g,U)==s(f,U) and s(g,anchor)==s(f,anchor)
 assert bit_in==[1,0] and bit_before_v==[0,0] and bit_out==[0,1]
 C['stock_clearance_relation_checks']+=2
 matches.append(dict(anchor_node=anchor,bit_in=bit_in,bit_before_v=bit_before_v,bit_out=bit_out,order=O,cut=x,adds=[y,w],pre_cut=[F,G],anchors=separating,local_signature=signature(F,local,x),external_role_counts=[ef,eg],column_counts=[sorted(f.bit_count() for f in F),sorted(g.bit_count() for g in G)]))
assert C['different_clearance_trace']==16 and C['strong_matches']==4
print(json.dumps(dict(counts=dict(C),matches=matches,scope='Stock cover.reconfigure and feasibility modules hash-verified and executed; exact clear_role excerpt executed; first child-pass endpoint and lift wrapper independently reconstructed. Matched historical counts; no full original normalize replay. Fixed named receiver nodes and pending cut role; exterior reads diagnostic, not derived.'),indent=2))
