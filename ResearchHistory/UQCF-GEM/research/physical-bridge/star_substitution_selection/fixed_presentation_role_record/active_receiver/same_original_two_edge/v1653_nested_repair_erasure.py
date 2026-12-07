import hashlib,json,sys
from collections import defaultdict
from itertools import permutations
from pathlib import Path
ROOT=next(p for p in Path(__file__).resolve().parents if (p/"demos/v16.53-four-child-boundary").is_dir())
ARCH=ROOT/"demos/v16.53-four-child-boundary"
PINS={"producer.py":"0501a1b32c0a660646ff95ecbb8a37a8f2e04b80","verifier.py":"54e23706c170d0bb82c1b78161290145b6b99af7","cover.py":"7680cbacb22eac984f5377ad0b679e95b4632785","coverage.py":"e90576a0285357f62ca2f9d9cac872b2a226e823","feasibility.py":"9e995e21c9a477034a2fd4be615e28a2551b0bf9"}
for n,h in PINS.items():
    b=(ARCH/n).read_bytes()
    assert hashlib.sha1(f"blob {len(b)}\0".encode()+b).hexdigest()==h,n
sys.path.insert(0,str(ARCH))
import producer as p,verifier as v
def row(h,c):
    return {j for j,z in enumerate(h) if z>>c&1}
def check():
    T=p.TREES['E'];q=[2,3];k=5;N=p.layout(T);Q,L=N[0];f=p.replace_role
    outcomes=defaultdict(set);same_order=defaultdict(set);witness={};n=0
    Oref=(0,1,3,4,2)
    for init in ('identity','reversal','cyclic'):
      for mode in ('compact','inflated'):
        raw=p.initial(T,k,q,init,mode)
        for O in permutations(range(k)):
          E=[]
          def wrapped(cur,nodes,c,x,y,path):
            a=len(path)-1
            ret=f(cur,nodes,c,x,y,path)
            E.append((c,x,y,a,len(path)-1))
            return ret
          plain=p.normalize(raw,T,k,q,order=O)
          p.replace_role=wrapped
          try: got=p.normalize(raw,T,k,q,order=O)
          finally:p.replace_role=f
          assert plain==got
          v.path_check(T,k,q,got,raw,p.canonical(T,k,q,O))
          for i,(c,x,y,a,b) in enumerate(E):
            if c!=L or p.coordinate(got[a],N[0])!=1:continue
            n+=1
            c0,x0,y0,aa,bb=E[i-1]
            assert c0==Q and (x0,y0,bb)==(y,x,a)
            s=tuple(got[a]);out=tuple(got[b])
            assert row(s,L)=={x} and row(out,L)=={y}
            assert row(got[aa],Q)-row(s,Q)=={y}
            outcomes[s].add(y);same_order[O,s].add(y)
            if init=='identity' and O==Oref and mode not in witness:
               witness[mode]=dict(prep=raw,start=got[aa],pause=got[a],next=got[a+1],
                   leaf_completed=got[b],endpoint=got[-1],arguments=[x,y],steps=[aa,a,b])
    assert n==792 and len(outcomes)==150 and sum(len(x)>1 for x in outcomes.values())==150
    assert len(same_order)==428 and sum(len(x)>1 for x in same_order.values())==87
    A=witness['compact'];B=witness['inflated']
    assert A['pause']==B['pause']==[15,19,1,99,1]
    assert A['endpoint']==B['endpoint']==[15,19,1,35,65]
    assert A['arguments']==[3,2] and B['arguments']==[3,4]
    for data in (A,B):
      try:p.normalize(data['pause'],T,k,q,order=Oref)
      except p.ConstructionFailure as exc:assert str(exc.original)=='recursive call requires exact parent'
      else:raise AssertionError('unexpected restart acceptance')
    return dict(crosses=n,raw_keys=len(outcomes),raw_collision_keys=sum(len(x)>1 for x in outcomes.values()),
      same_order_keys=len(same_order),same_order_collision_keys=sum(len(x)>1 for x in same_order.values()),
      common_order=Oref,witness=witness, restart='recursive call requires exact parent')
if __name__=='__main__':
 print(json.dumps(check(),sort_keys=True))
