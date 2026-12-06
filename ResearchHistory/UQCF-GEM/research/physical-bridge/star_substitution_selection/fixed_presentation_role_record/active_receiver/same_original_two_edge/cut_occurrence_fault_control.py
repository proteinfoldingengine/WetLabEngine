"""Exploratory fault control for exact reviewed replay; not an admissible path.
Run: python3 -B cut_occurrence_fault_control.py
Original replay pins all historical sources. See PR #228 comment 7438397548.
"""
import sys, json
import replay as p
stock=p.producer.replace_role
names=p.names
targets_seen=[]
drop_holder=[]

def drop_one_R_release(cur,nodes,child,x,y,path):
    n=len(path)
    before=cur[x]
    stock(cur,nodes,child,x,y,path)
    if len(nodes)==len(names) and child==1 and x==p.P.index(1) and before&(1<<child) and not cur[x]&(1<<child):
        assert not drop_holder, 'two losses'
        assert path[-1][x] ^ path[-2][x] == 1<<child
        drop_holder.append((n,len(path)-1,p.P[y]))
        path.pop()
        cur[x]|=1<<child
        assert path[-1]==cur

def edits(paths):
    out=[]
    for a,b in zip(paths,paths[1:]):
        (z,)=tuple(i for i,(x,y) in enumerate(zip(a,b)) if x!=y)
        one=a[z]^b[z]
        assert one.bit_count()==1
        idx=one.bit_length()-1
        out.append((p.names[idx],p.P[z],bool(b[z]&one)))
    return out

def run(high):
    r=p.arm(high)
    H=r['frames'][0]
    q=r['ranks']
    p.producer.replace_role=drop_one_R_release
    drop_holder.clear()
    trace=[]
    try:m=p.producer.normalize(H,p.tree,8,q,trace=trace)
    finally:p.producer.replace_role=stock
    assert len(drop_holder)==1
    J=r['cuts']['R']['step']
    e0=edits(r['frames'])
    e1=edits(m)
    assert e0[J-1]==('R',1,False)
    assert e0[:J-1]+e0[J:]==e1
    assert len(m)==len(r['frames'])-1
    assert m[-1][3]^r['terminal'][3]==2
    assert all(x==y for k,(x,y) in enumerate(zip(m[-1],r['terminal'])) if k!=3)
    _,_,expected=p.verifier.model(p.tree,q,8)
    try:p.verifier.path_check(p.tree,8,q,m,H,expected)
    except Exception as e: reject=(type(e).__name__,str(e))
    else:raise AssertionError('expected rejection')
    assert reject[1]=='exact canonical endpoint',reject
    return dict(arm='high' if high else 'low',cut=J,flip=drop_holder[0],next=e0[J],same_remaining_actions=len(e0)-J,mutant_rejected=reject,
                changed_final_frame=[p.P[3],p.names[1]],phases_identical=[s['kind'] for s in trace]==[s['kind'] for s in r['trace']])
print(json.dumps([run(True),run(False)],indent=2))
