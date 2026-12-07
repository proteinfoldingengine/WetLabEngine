"""Stock M9 negative and exact v16.53 local lift on projected legal paths."""
from collections import Counter
from itertools import permutations
import json
from m9_priority_robust_reception import sample, K, R
from inherited_binding import load_clearance

G=load_clearance()[0].__globals__
LIFT=G['lift_root_path']
TREE=((),((),()),(),())
Q=[2,1]
BLOCK=(4,5,6,7)
NODES,TARGETS,WIDTH=G['data'](TREE,Q)
CHILD=NODES[0][BLOCK.index(R)]

def setup(rec):
    raw=[]
    for frame in rec['path']:
        rows=[frame[j] for j in BLOCK]
        if not raw or raw[-1]!=rows:raw.append(rows)
    init=[1]*K
    for c,row in zip(NODES[0],raw[0]):
        for x in row:init[x]|=1<<c
    rid=rec['nodes'][0][R]
    ((val,),)=[rec['nested_path'][0][l] for l in rec['nodes'][rid]]
    for l in NODES[CHILD]:init[val]|=1<<l
    return init,raw,val

def do(z,order):
    init,root,val=z
    trace=[]
    history=LIFT(init,TREE,Q,root,order,trace)
    assert all(G['coordinate'](state,NODES[CHILD])==1 for state in history)
    tail={x for x in range(K) if history[-1][x]&(1<<NODES[CHILD][0])}
    assert all(tail=={x for x in range(K) if history[-1][x]&(1<<l)} for l in NODES[CHILD])
    word=tuple((d['x'],d['y']) for d in trace if d['child']==CHILD)
    # Independently follow the primitive receiver projection, recording operands.
    observed=[]
    i=BLOCK.index(R)
    for a,b in zip(root,root[1:]):
        if val not in b[i]:
            spare=sorted(set(a[i])-{val},key=order.index)
            assert spare
            y=spare[0]
            observed.append((val,y,tuple(a[i])))
            val=y
    assert tuple((x,y) for x,y,_ in observed)==word
    assert set(tail)=={val}
    return word,observed,sorted(tail)

def widths(record):
    rid=record['nodes'][0][R]; leaf,=record['nodes'][rid]
    raw=[(len(frame[rid]),len(frame[leaf])) for frame in record['nested_path']]
    return tuple(z for i,z in enumerate(raw) if i==0 or z!=raw[i-1])

def run():
    data=[];well=Counter();wA=[];wB=[]
    order_set=list(permutations(range(K)))
    for p in order_set:
        A,*rest=sample(p,True)
        ae=rest[-2]
        B,*rest=sample(p,False)
        be=rest[-2]
        assert ae==be
        wA.append(widths(A));wB.append(widths(B))
        u,v=setup(A),setup(B)
        bits=sum(1<<i for i in [CHILD,*NODES[CHILD]])
        assert [v0&bits for v0 in u[0]]==[v0&bits for v0 in v[0]]
        M,N=[do(x,tuple(range(K))) for x in (u,v)]
        assert M==N
        assert tuple((p[x],p[y]) for x,y in M[0])==ae
        diff=[]
        for o in order_set:
            a,b=do(u,o),do(v,o)
            assert a[-1]==b[-1]
            if a[0]!=b[0]:
                diff.append(o)
        count=8 if p[1]==3 else 0
        assert len(diff)==count
        if p[1]==3:assert diff==[o for o in order_set if max(o.index(0),o.index(3))<o.index(1)]
        well[count]+=1
        if p==(0,3,1,2):
            assert diff==[(0,2,3,1),(0,3,1,2),(0,3,2,1),(2,0,3,1),(2,3,0,1),(3,0,1,2),(3,0,2,1),(3,2,0,1)]
            a,b=[do(x,(0,3,1,2)) for x in (u,v)]
            assert a[0]==((0,3),(3,0),(0,1)) and b[0]==((0,3),(3,1))
            assert a[1][0]==b[1][0]==(0,3,(0,1,2,3))
            assert a[1][1]==(3,0,(0,1,3)) and b[1][1]==(3,1,(1,3))
            witness=dict(outer_semantic=p,inner_encoded=(0,3,1,2),absent=a,present=b)
        data.append(dict(outer=p,inner_distinguishing=diff))
    assert well=={0:18,8:6}
    assert len(set(wA))==len(set(wB))==12 and len(set(wA)&set(wB))==3
    assert sum(w not in wB for w in wA)==sum(w not in wA for w in wB)==18
    def visits3(w):
        s=[a for a,b in w]
        return sum(z==3 and (not i or s[i-1]!=3) for i,z in enumerate(s))
    assert sum(visits3(w)>=5 for w in wA)==12 and all(visits3(w)<5 for w in wB)
    return dict(replays=data,witness=witness,distinct=48,width_only=dict(
                unambiguous_by_arm=[18,18], shared=3, one_sided_five_visits=[12,0]))
if __name__=='__main__':print(json.dumps(run(),sort_keys=True))
