"""Exact unlabeled incidence checks. Run in a sibling folder to kl_leaf_access/."""
from envdata import atlas,o,Counter,product
cols,T,add,canon,edits=(o[k] for k in ('cols','classes','add','canon','edits'))
V=range(121); full=set(cols)
D=list(product((False,True),(-1,1),(-1,1)))
I=(False,1,1)
def pt(i,R,s=0): return add(atlas['transform'](i,*R,0,0),s)
def act(c,R,s=0): return sum(1<<pt(i,R,s) for i in V if c>>i&1)
def det(R): return (-1 if R[0] else 1)*R[1]*R[2]
def bits(v): return {i for i in V if v>>i&1}
H=sum(1<<i for i in (0,99,111,120))
tile={s:act(H,I,s) for s in V}
assert len(set(tile.values()))==121
assert all({act(c,R) for c in full}==full for R in D)
assert all({act(c,I,s) for c in full}==full for s in (1,11))
assert all(atlas['near'][i]=={add(i,j) for j in (12,21,111,120)} for i in V)
single=Counter(sum(act(c,R)==c for R in D) for c in cols if c&1)
assert single=={1:176,2:24}
print('Single withdrawals at one source, chart symmetry order:',sorted(single.items()))
# Stabilizers of one source patch before and after completing the four-cell loss.
for a in (0,1):
 group=edits(0,a)
 assert [R for R in D if {act(c,R) for c in group}==group]==[I]
 assert all(sum(act(c,R)==c for R in D)==1 for c in group)
 for R in D:
  g,=[s for s in bits(H) if act(H,R,s)==H]
  assert {act(c,R,g) for c in group}==edits(0,a^(det(R)<0))
 # Every 21-set has two supersets in the entire parent.
 short={c^tile[s] for s in V for c in edits(s,a)}
 assert len(short)==484 and all(x.bit_count()==21 for x in short)
 matches={x:{c for c in full if x&~c==0} for x in short}
 assert all(len(m)==2 for m in matches.values())
 double=Counter();sym=Counter()
 for t in T:
  # Ground truth generates the example. Inference below uses only the multiset.
  obs=Counter(cols)
  for s in t:
   for c in edits(s,a):
    obs[c]-=1
    obs[c^tile[s]]+=1
  assert {c for c in obs if c.bit_count()==25}==full
  assert Counter(obs.values())=={2:472,1:24}
  deficits={c for c in full if obs[c]==1}
  choices={x:matches[x]&deficits for x in obs if x.bit_count()==21}
  assert len(deficits)==len(choices)==12
  double[sum(len(d)==2 for d in choices.values())]+=1
  inferred={}
  while choices:
   x=next(x for x,d in choices.items() if len(d)==1)
   c,=choices.pop(x)
   inferred[x]=c
   for d in choices.values(): d.discard(c)
  assert Counter(x^c for x,c in inferred.items())==Counter({tile[s]:4 for s in t})
  # Each permitted linear part sends the marked tile at s to the tile at
  # R*s plus a common translation. A three-set has no nonzero translation.
  ds=[det(R) for R in D if canon([pt(i,R) for i in t])==t]
  sym[ds.count(1),ds.count(-1)]+=1
  if t==(0,1,66):
   assert ds.count(1)==1
   print('Rigid completed example',t,'arm',a)
 assert double=={0:2148,2:226,4:6}
 assert sym=={(1,0):2080,(1,1):240,(2,0):40,(2,2):20}
 print('Arm',a,'unique complete matchings',len(T),'initial double candidates',sorted(double.items()))
 print('Arm',a,'(same-arm automorphisms, opposite-arm isomorphisms)',sorted(sym.items()))
assert (0,1,66) in T
# Exact four-source boundary for containment alone.
for a,t in enumerate([(0,6,61,55),(0,66,71,5)]):
 deficits={c for s in t for c in edits(s,a)}
 short={c^tile[s] for s in t for c in edits(s,a)}
 assert len(short)==len(deficits)==16
 def solutions(pending,remaining):
  if not pending:return 1
  x=min(pending,key=lambda v:sum(v&~c==0 for c in remaining))
  return sum(solutions(pending-{x},remaining-{c}) for c in remaining if x&~c==0)
 assert solutions(short,deficits)==2
 print('Two containment matchings at four sources',t,'arm',a)
print('PASS')
