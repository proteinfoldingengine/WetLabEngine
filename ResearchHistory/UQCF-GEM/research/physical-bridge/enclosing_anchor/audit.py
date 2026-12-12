"""Original enclosing v16.53 caller, with read-only call/return trace."""
import hashlib,sys,json,itertools,collections
from pathlib import Path
import producer as p
PINS={'producer.py':'0501a1b32c0a660646ff95ecbb8a37a8f2e04b80','cover.py':'7680cbacb22eac984f5377ad0b679e95b4632785','feasibility.py':'9e995e21c9a477034a2fd4be615e28a2551b0bf9'}
for n,h in PINS.items():
 raw=Path(__file__).with_name(n).read_bytes();assert hashlib.sha1(f'blob {len(raw)}\0'.encode()+raw).hexdigest()==h
L=();T=(L,(L,(L,L)),L);OUT=(T,L,L,L)
N=p.layout(OUT);R=N[0][0];D=p.vertices(N,R)[1:];MASK=sum(1<<v for v in D);C=N[R];ROOTMASK=sum(1<<x for x in N[0])
def sig(z):return tuple(sorted(m&MASK for m in z if m&MASK))
def ov(z,cs):return tuple(sum(all(m>>c&1 for c in pair) for m in z) for pair in itertools.combinations(cs,2))
def loc(z):return ov(z,p.layout(T)[0])
def validity(path,q):
 for a in path:
  assert all(m&1 for m in a)
  assert all(any(m>>v&1 for m in a) for v in range(len(N)))
  assert all(not(m>>j&1) or m>>i&1 for m in a for i,cs in enumerate(N) for j in cs)
  assert sum(abs(p.coordinate(a,c)-v) for c,v in zip((c for c in N if c),q))<=1
 assert all(sum((a^b).bit_count() for a,b in zip(z,w))==1 for z,w in zip(path,path[1:]))
 assert [p.coordinate(path[-1],c) for c in N if c]==q

def trace_run(z,q,order):
 observed={'lift':[],'reentry':[]};active={}
 def watch(frame,event,arg):
  if frame.f_globals is not p.__dict__:return
  n=frame.f_code.co_name;d=frame.f_locals
  if event=='call':
   if n=='lift_root_path' and d['tree']==OUT:
    rec={'before':list(d['state']),'root_path':[[sorted(s) for s in v] for v in d['root_path']]};observed['lift'].append(rec);active[id(frame)]=rec
   elif n=='_normalize' and d['t']==T:
    rec={'input':list(d['state'])};observed['reentry'].append(rec);active[id(frame)]=rec
  elif event=='return' and id(frame) in active:
   rec=active.pop(id(frame));rec['path']=[list(s) for s in arg] if arg else None
   if n=='_normalize':rec['anchor']=d.get('anchor');rec['chosen']=d.get('chosen')
 tr=[];sys.setprofile(watch)
 try:path=p.normalize(z,OUT,len(z),q,order,tr)
 finally:sys.setprofile(None)
 plain=p.normalize(z,OUT,len(z),q,order,[]);assert path==plain
 validity(path,q)
 assert len(observed['lift'])==1 and len(observed['reentry'])==2
 l=observed['lift'][0];v=l['path'];assert v[0]==l['before']
 assert sig(v[0])==sig(v[-1]) and ov(v[0],C)==ov(v[-1],C)
 first,second=observed['reentry'];assert ov(v[0],C)==loc(first['path'][-1]);assert ov(v[-1],C)==loc(second['input'])
 boundaries=[0]+[i for i in range(1,len(v)) if any((a^b)&ROOTMASK for a,b in zip(v[i-1],v[i]))]
 assert len(boundaries)==len(l['root_path']) and boundaries[-1]==len(v)-1
 assert all(sig(v[i])==sig(v[0]) and ov(v[i],C)==ov(v[0],C) for i in boundaries)
 assert len([e for e in tr if e['kind']=='recursive_call' and e['child']==R])==2
 return dict(order=order,start=z,first_input=first['input'],first_output=first['path'][-1],second_input=second['input'],before=v[0],after=v[-1],overlaps=ov(v[0],C),root_boundaries=len(boundaries),lift_frames=len(v),changed_roles=any((a^b)&MASK for a,b in zip(v[0],v[-1])),receiver_clearances=sum(e['kind']=='fixed_root_clearance' and e['child']==R for e in tr),transient_changed_frames=sum(sig(w)!=sig(v[0]) for w in v),first_anchor_overlap=loc(first['input']),second_anchor_overlap=loc(second['input']),first_anchor=first['anchor'],second_anchor=second['anchor'],first_path=first['path'])
def main():
 cnt=collections.Counter();witness={};fail=collections.Counter()
 for r in (1,2,3):
  q=[r,2,1,2];m=p.data(OUT,q)[2][0]
  for k in (m,m+1):
   for perm,mode in itertools.product(('identity','reversal','cyclic'),('compact','inflated')):
    z=p.initial(OUT,k,q,perm,mode)
    for O in itertools.permutations(range(k)):
     cnt['attempts']+=1
     try:d=trace_run(z,q,O)
     except p.ConstructionFailure as exc:
      cnt['stock_refusals']+=1;fail[str(exc.original)]+=1;continue
     cnt['completed']+=1
     for key in ['root_boundaries','lift_frames','changed_roles','receiver_clearances','transient_changed_frames']:cnt[key]+=d[key]
     cnt['first_to_second_overlap_changed']+=d['first_anchor_overlap']!=d['second_anchor_overlap'];cnt['after_first_to_second_overlap_changed']+=loc(d['first_output'])!=d['second_anchor_overlap']
     if d['changed_roles']:witness.setdefault('role_change',d)
     if d['first_anchor_overlap']!=d['second_anchor_overlap']:witness.setdefault('first_pass_changed_overlap',d)
 embedded=[]
 for ext in (({0},{0},{0}),({0},{1},{1}),({0},{1},{2})):
  z=[1|(m<<1) for m in (63,87,129)]
  for c,S in zip(N[0][1:],ext):
   for j in S:z[j]|=1<<c
  q=[p.coordinate(z,c) for c in N if c]
  for O in itertools.permutations(range(3)):
   d=trace_run(z,q,O);a=d['first_anchor'];assert O[a]==next(j for j in O if j in (0,1))
   f,g=d['first_path'][:2];assert f==d['first_input'] and sum((m^n).bit_count() for m,n in zip(f,g))==1
   lost,=[j for j,(m,n) in enumerate(zip(f,g)) if m&2 and not n&2]
   assert O[lost]==1-O[a] and loc(f)==(2,0,0) and loc(g)==(1,0,0)
   assert loc(d['first_output'])==d['second_anchor_overlap']==(1,0,1)
   embedded.append(dict(q=q,order=O,first_anchor=O[a],first_source_loss=O[lost],first_local_before=f,first_local_after=g,second_overlap=d['second_anchor_overlap']))
 return dict(pins=PINS,tree=OUT,counts=dict(cnt),embedded_PR317=embedded,refusals=dict(fail),witnesses=witness,scope='Original whole producer, read-only call trace and traced/untraced equality; supplied tree/profile/stock initial modes/palette order; independent path checks, not original verifier. No receipt binding.',native_bridge_status='NOT_DERIVED')
if __name__=='__main__':print(json.dumps(main(),indent=2,sort_keys=True))
