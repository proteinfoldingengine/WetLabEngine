"""v16.53: original historical lift, supplied control and stock-plan witness."""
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
import producer as p, verifier as v, copy,json
def moves(F):
    out=[]
    for a,b in zip(F,F[1:]):
        (i,)=tuple(i for i,(u,w) in enumerate(zip(a,b)) if u!=w)
        diff=a[i]^b[i]
        assert diff.bit_count()==1
        j=diff.bit_length()-1
        out.append((j,i,bool(b[i]&(1<<j))))
    return out
L=(); P=list(range(3))
T=((L,L),L,L,L); q=[1,1]; H=[3,15,115]
def supplied(first,second):
    supports=[{0,1,2},{2},{2},{2}]; rootpath=[copy.deepcopy(supports)]
    def change(i,role,plus):
        (supports[i].add if plus else supports[i].remove)(role)
        rootpath.append(copy.deepcopy(supports))
    change(0,first,False);change(0,second,False)
    for i in range(4):change(i,0,True)
    for i in range(4):change(i,2,False)
    trace=[];F=p.lift_root_path(H,T,q,rootpath,P,trace)
    _,_,expected=v.model(T,q,3)
    assert v.path_check(T,3,q,F,H,expected)==0
    end=F.index([1,1,127])
    assert [v.profile_check(T,3,x) for x in F]==[[1,1]]*len(F)
    return dict(prefix=end,end=F[-1],route=trace[0])
sup=[supplied(0,1),supplied(1,0)]
assert [i['prefix'] for i in sup]==[6,10] and [i['route']['y'] for i in sup]==[2,0]
base=p.lift_root_path
T=(L,L,L,(L,L));q=[2,1];H=[15,1,113]
out=[]
for reverse in (False,True):
    root4=3
    def wrapper(state,tree,q,path,order,trace):
        root=next(i for i,(a,b) in enumerate(zip(path,path[1:])) if a[root4]-b[root4]=={0})
        assert path[root+1][root4]-path[root+2][root4]=={2}
        if reverse:
            path=copy.deepcopy(path);path[root+1]=copy.deepcopy(path[root]);path[root+1][root4].remove(2)
        return base(state,tree,q,path,order,trace)
    p.lift_root_path=wrapper
    trace=[]
    try:F=p.normalize(H,T,3,q,trace=trace)
    finally:p.lift_root_path=base
    _,_,expected=v.model(T,q,3)
    peak=v.path_check(T,3,q,F,H,expected)
    idx=moves(F).index((4,0,False))
    c=next(t for t in trace if t['kind']=='fixed_root_clearance' and t['x']==2 and t['child']==4)
    assert not H[0]&((1<<4)|(1<<5)|(1<<6))  # first origin grade at R is zero even after expansion
    out.append(dict(reverse=reverse,steps=len(F)-1,next_after_x=moves(F)[idx+1] if idx+1<len(F)-1 else None,
                    first_z_destination=c['y'],peak=peak,end=F[-1]))
assert [x['first_z_destination'] for x in out]==[1,0]
assert out[0]['end']==out[1]['end']
print(json.dumps(dict(supplied=sup,stock_and_reordered=out),indent=2))
