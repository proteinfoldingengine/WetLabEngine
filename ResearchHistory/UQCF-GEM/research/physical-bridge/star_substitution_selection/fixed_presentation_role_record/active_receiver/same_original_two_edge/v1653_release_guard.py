"""Exploratory four-child extension of the reviewed relay, not a numbered campaign.
The only fixture extension is D={0}; historical producer/verifier are unchanged.
A targeted tracer fault is used only in the omission intervention.
"""
from hashlib import sha1
from pathlib import Path
import sys
here=Path(__file__).resolve().parent
root=next(q for q in here.parents if (q/'demos'/'v16.53-four-child-boundary').is_dir())
v53=root/'demos'/'v16.53-four-child-boundary'
for n,digest in {"producer.py":"0501a1b32c0a660646ff95ecbb8a37a8f2e04b80","verifier.py":"54e23706c170d0bb82c1b78161290145b6b99af7","cover.py":"7680cbacb22eac984f5377ad0b679e95b4632785","coverage.py":"e90576a0285357f62ca2f9d9cac872b2a226e823","feasibility.py":"9e995e21c9a477034a2fd4be615e28a2551b0bf9"}.items():
    b=(v53/n).read_bytes()
    assert sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()==digest
sys.path.insert(0,str(v53))
import producer as p,verifier as v,json
orig=json.loads('[[[3631,5633,25089,327783,111,183,259,500225],[2,2,2,2,2,2,2,1]],[[3631,5633,25089,458791,111,183,259,500225],[2,2,2,2,2,2,2,1]]]')
tree=((((),()),((),()),()),(((),()),((),())),((),()),())
assert orig==[[r['frames'][0],r['ranks']] for r in json.loads((here/'result.json').read_bytes())]
P=(0,5,6,1,2,3,4,7)
names="Q R A AX AY B BX BY C T U UX UY V VX VY S SX SY D".split()
children,parents,_=v.topology(tree)
def run(pre,role):
 raw=[m|((1<<19) if r==role else 0) for r,m in zip(P,pre[0])]
 q=v.profile_check(tree,8,raw)
 tr=[]
 F=p.normalize(raw,tree,8,q,trace=tr)
 _,_,expected=v.model(tree,q,8)
 verdict=v.path_check(tree,8,q,F,raw,expected)
 ats=[]
 g=[[[n] if (row>>i)&1 else [] for i,n in enumerate(names)] for row in raw]
 for index,(a,b) in enumerate(zip(F,F[1:]),1):
  (z,)=tuple(i for i,(x,y) in enumerate(zip(a,b)) if x!=y)
  one=a[z]^b[z]
  assert one.bit_count()==1
  idx=one.bit_length()-1
  if not (b[z]&one):
   pp=parents[idx]
   if P[z]==1 and names[idx] in ('B','R'):
    ats.append((index,names[idx],g[z][idx][:],{P[k]:g[k][pp][:] for k in range(8)}))
   g[z][pp]+=g[z][idx];g[z][idx]=[]
 return dict(q=q,verdict=verdict,ats=ats,steps=len(F)-1,trace=tr)

import inspect,sys
source,offset=inspect.getsourcelines(p.lift_root_path)
line=offset+next(i for i,l in enumerate(source) if l.strip()=='path.append(current[:])')
fail_line=offset+next(i for i,l in enumerate(source) if "raise ValueError('root step not primitive')" in l)
def emit(pre):
 raw=pre[0][:]
 raw[0]|=1<<19
 q=v.profile_check(tree,8,raw)
 baseline=p.normalize(raw,tree,8,q)
 blame=[]
 mismatches=[]
 def hook(f,e,arg):
  if f.f_code is p.lift_root_path.__code__ and e=='line' and f.f_lineno==line:
   z=f.f_locals
   if z['child']==1 and P[z['x']]==1 and not z['add']:
    assert not blame
    assert not (z['current'][z['x']]&2)
    z['current'][z['x']]|=2
    blame.append(z['path'][-1][:])
  if f.f_code is p.lift_root_path.__code__ and e=='exception' and f.f_lineno==fail_line and str(arg[1])=='root step not primitive':
   mismatches.extend((names[children[0][i]], P[j], add) for i,j,add in f.f_locals['edits'])
  return hook
 sys.settrace(hook)
 try:
  try:p.normalize(raw,tree,8,q)
  except p.ConstructionFailure as e:
   fault=e.path
   err=str(e.original)
  else:raise AssertionError('must reject')
 finally:sys.settrace(None)
 assert len(blame)==1
 idx=next(i for i in range(1,len(baseline)) if baseline[i-1][3]&2 and not baseline[i][3]&2)
 assert baseline[idx-1]==blame[0]
 assert fault[:-1]==baseline[:idx] and fault[-1]==fault[-2] and len(fault)==idx+1
 assert err=='root step not primitive',err
 assert mismatches==[('R',1,False),('R',2,False)],mismatches
 a,b=baseline[idx:idx+2]
 (j,)=tuple(k for k,(u,v) in enumerate(zip(a,b)) if u!=v)
 changed=(a[j]^b[j]).bit_length()-1
 addition=bool(b[j]&(1<<changed))
 # independently pull receiver's pre-release role-1 origins backwards from R.
 demand=2
 for a,b in reversed(list(zip(baseline[:idx-1],baseline[1:idx]))):
  loss,gain=a[3]&~b[3],b[3]&~a[3]
  demand&=~gain
  for u,par in parents.items():
   if loss>>u&1 and demand>>par&1:demand|=1<<u
 packet=[n for i,n in enumerate(names) if (raw[3]&demand)>>i&1]
 return dict(steps=len(baseline)-1,cut=idx,next=[names[changed],P[j],addition],failed=err,mismatches=mismatches,packet=packet)
if __name__=='__main__':
 forward=[run(x,0) for x in orig]
 outcomes=[emit(x) for x in orig]
 for stock,outcome in zip(forward,outcomes):
  assert stock['verdict']==1 and stock['q']==[2,2,2,2,2,2,2,1]
  assert len(stock['ats'])==2 and set(stock['ats'][-1][2])==set(outcome['packet'])
 assert forward[0]['ats'][0][-1]==forward[1]['ats'][0][-1]
 assert forward[0]['ats'][1][-1]==forward[1]['ats'][1][-1]
 assert [len(s['ats'][0][2]) for s in forward]==[2,1]
 assert [len(x['packet']) for x in outcomes]==[4,3]
 assert [(o['steps'],o['cut'],o['next']) for o in outcomes]==[(82,48,['B',6,True]),(80,46,['B',6,True])]
 assert [[b for _,_,b,_ in s['ats']] for s in forward]==[
  [['B','BX'],['R','B','BX','A']], [['B'],['R','B','A']]]
 print(json.dumps(outcomes,indent=2))

