import hashlib,json,itertools,collections
from model import state,cover,tau,shadow,Path
# Original model is unchanged; the transpose and matching are diagnostic adapters.
raw=__import__('pathlib').Path(__file__).with_name('model.py').read_bytes()
assert hashlib.sha1(f'blob {len(raw)}\0'.encode()+raw).hexdigest()=='a4a6407990c36084ab3b6e8e7da9022a4f9d63a8'
FIX=[('fixed',(-1,0,0,0,1,1),(1,23,47),(5,23,43),2,0,2,1),('same_source',(-1,0,0,0,1,1),(1,23,47),(15,23,47),2,2,2,1),('masked',(-1,0,0,0,0,0,2,5,5,5),(187,309,613,41),(187,301,613,49),0,0,3,2)]
def root_rows(p,z,perm):
 return state([{i for i,j in enumerate(perm) if z[j]>>c&1} for c in range(1,len(p)) if p[c]==0])
def restore(rows,order,p,z):
 out=list(z)
 for c,row in zip([i for i in range(1,len(p)) if p[i]==0],rows):
  for k,j in enumerate(order):
   if k in row:out[j]|=1<<c
   else:out[j]&=~(1<<c)
 return tuple(out)
def run(p,z,order):
 rows=root_rows(p,z,order);w=cover(rows)
 if len(w)<2:
  try:shadow(rows)
  except ValueError:return None,w
  raise AssertionError('cover1 unexpectedly admitted')
 new=shadow(rows);v=restore(new,order,p,z)
 assert all(a&b==a for a,b in zip(z,v))
 assert tau(new)==len(w)-1
 return v,tuple(order[k] for k in w)
def fullcover(p,z):
 k=sum(1<<i for i in range(1,len(p)) if p[i]==0)
 return min(n for n in range(1,len(z)+1) if any(__import__('functools').reduce(int.__or__,S,0)&k==k for S in itertools.combinations(z,n)))
def pair_outputs(p,z):
 order=tuple(range(len(z)));rows=root_rows(p,z,order);t=tau(rows);result=set();K=set(range(len(rows)))
 for S in itertools.combinations(order,t):
  if not all(set(S)&row for row in rows):continue
  for x,y in itertools.permutations(S,2):
   path=Path(rows);path.packet(x,y);out=restore(path.last,order,p,z)
   assert tau(path.last)==t-1
   result.add((x,y,out))
 return sorted(result)
def main():
 results=[]
 for name,p,a,q,sa,sq,c,r in FIX:
  A=list(a);A[sa]&=~(1<<c);A=tuple(A);Q=list(q);Q[sq]&=~(1<<c);Q=tuple(Q)
  assert fullcover(p,A)>fullcover(p,a) and fullcover(p,Q)==fullcover(p,q)
  C=collections.Counter();examples={};alloutputs={}
  for order in itertools.permutations(range(len(a))):
   preA,wa=run(p,a,order);preQ,wq=run(p,q,order);postA,pa=run(p,A,order);postQ,pq=run(p,Q,order)
   C['presentations']+=1
   for key,z,out in [('preA',a,preA),('preQ',q,preQ),('postA',A,postA),('postQ',Q,postQ)]:
    C[key+'_rejected' if out is None else key+'_writes']+=1
    if out is not None:
     C[key+'_receiver_gain']+=out[r]!=z[r]
     C[key+'_new_c_access']+=not bool(z[r]&(1<<c)) and bool(out[r]&(1<<c))
     alloutputs.setdefault(key,set()).add(out)
   C['both_post_write']+=postA is not None and postQ is not None
   C['same_post_receiver']+= (None if postA is None else postA[r])==(None if postQ is None else postQ[r])
   if postA is not None and (postA[r]!=A[r]):examples.setdefault('active_receiver_write',dict(order=order,output=postA,cover=pa,quiet=postQ))
   if postA is not None and not A[r]&(1<<c) and postA[r]&(1<<c):examples.setdefault('active_new_c_access',dict(order=order,output=postA,cover=pa,quiet=postQ))
   if postQ is not None and not Q[r]&(1<<c) and postQ[r]&(1<<c):examples.setdefault('quiet_new_c_access',dict(order=order,output=postQ,cover=pq,active=postA))
  variants={}
  for key,z in [('preA',a),('preQ',q),('postA',A),('postQ',Q)]:
   candidates=pair_outputs(p,z)
   variants[key]={'ordered_pairs':len(candidates),'receiver_gain':sum(o[r]!=z[r] for x,y,o in candidates),'new_c_access':sum(not bool(z[r]&(1<<c)) and bool(o[r]&(1<<c)) for x,y,o in candidates),'pair_outcomes':[{'x':x,'y':y,'row':o[r],'out':o} for x,y,o in candidates]}
  results.append(dict(name=name,preA=a,preQ=q,postA=A,postQ=Q,receiver=r,lost=c,counts=dict(C),distinct_outputs={k:len(v) for k,v in alloutputs.items()},examples=examples,minimum_cover_packet_variants=variants))
 return dict(source_blob='a4a6407990c36084ab3b6e8e7da9022a4f9d63a8',results=results,native_bridge_status='NOT_DERIVED')
if __name__=='__main__': print(json.dumps(main(),indent=2,sort_keys=True))
