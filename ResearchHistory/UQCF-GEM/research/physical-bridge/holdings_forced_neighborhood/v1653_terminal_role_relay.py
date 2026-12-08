"""An original paired owner relocation withdraws then restores the sole terminal role."""
from collections import Counter
from itertools import permutations,pairwise
import json
from v1653_anonymous_retained_bit import p,v,s,P,L
import cover
T=((L,L,L),(L,L),(L,L),(L,L))
Q=[3,1,2,2,1]
N,_,W=p.data(T,Q); C=N[0]; END=v.model(T,Q,len(P))[2]
F=[i for i,j in enumerate(N) if not j]
SOURCE,R=C[0],C[2]
SLEAF=N[SOURCE];RLEAF=N[R]
START=[799,33,14337,99,1441]
O0=(1,4,3,0,2)
def roots(a):return [s(a,c) for c in C]
def leaf(a,x):return [j for j in F if a[x]>>j&1]
def full(a,O):
    trace=[]
    states=p.normalize(a,T,len(P),Q,O,trace)
    assert v.path_check(T,len(P),Q,[[z[j] for j in O] for z in states],[a[j] for j in O],END)==1
    assert [e["child"] for e in trace if e["kind"]=="recursive_call" and e["parent_exact"]]==C+C
    at=[(i,roots(z)) for i,z in enumerate(states) if i==0 or roots(states[i-1])!=roots(z)]
    comp=[set(O)-r for r in roots(a)]
    target=[set(O)-set(x) for x in p.palettes(O,[W[c] for c in C],Q[0])]
    ret=cover.reconfigure(comp,target,[len(O)-W[c] for c in C],O)
    assert [b for i,b in at]==[[set(O)-u for u in x] for x in ret]
    edit=[]
    for old,new in pairwise(ret):
        dt=[(r,x,x in n) for r,(b,n) in enumerate(zip(old,new)) for x in b^n]
        assert len(dt)==1
        edit.append(dt[0])
    d=sum(map(len,comp))-len(O)
    assert all(not add for _,_,add in edit[:d])
    k=d
    relays=[]
    while k+1<len(edit) and edit[k][2] and not edit[k+1][2]:
        i,x,_=edit[k]
        j,y,_=edit[k+1]
        assert x==y and i!=j
        assert [r for r,u in enumerate(ret[k]) if x in u]==[j]
        prev,after,gain=[at[u][0] for u in range(k,k+3)]
        relays.append((i,j,x,prev,after,gain))
        k+=2
    assert all(add for _,_,add in edit[k:])
    return states,trace,relays
def run(a,O):
    path,trace,relays=full(a,O)
    options=[]
    for i,j,x,prev,cut,gain in relays:
        if (C[i],C[j])!=(SOURCE,R):continue
        if leaf(path[prev],x)!=SLEAF:continue
        if not all(not leaf(path[g],x) for g in range(cut,gain+1)):continue
        hit=next((g for g in range(gain+1,len(path)) if leaf(path[g],x)),None)
        if hit is None:continue
        if len(leaf(path[hit],x))!=1 or not set(leaf(path[hit],x))<=set(RLEAF):continue
        if any(x not in s(z,R) for z in path[gain:hit+1]):continue
        w=leaf(path[hit],x)[0]
        assert x not in s(path[hit-1],w)
        # Same primitive held-role writer as the documented lift clearance.
        # Confirm the following receiver leaf erase and parent cut on the trace.
        if hit+2>=len(path):continue
        erased=s(path[hit],w)-s(path[hit+1],w)
        dropped=s(path[hit+1],R)-s(path[hit+2],R)
        if len(erased)!=1 or erased!=dropped:continue
        outdated=next(iter(erased))
        if not any((e["kind"],e.get("child"),e.get("x"),e.get("y"))==("fixed_root_clearance",R,outdated,x) for e in trace):continue
        options.append(dict(label=x,root_frames=[prev,cut,gain],first_leaf_write=hit,first_leaf=w,old_label=outdated,
                            retained_in_same_leaf=all(leaf(z,x)==[w] for z in path[hit:]),
                            source_leaf=leaf(path[prev],x)))
    return path,options
def prove():
    assert SOURCE==1 and R==8 and SLEAF==[2,3,4] and RLEAF==[9,10]
    assert F==[2,3,4,6,7,9,10,12,13]
    path,reply=run(START,O0)
    exact=[z for z in reply if z["label"]==3]
    assert len(exact)==1
    q=exact[0]
    assert q["root_frames"]==[21,28,29] and q["first_leaf_write"]==35
    assert q["first_leaf"]==10 and q["old_label"]==0 and q["retained_in_same_leaf"]
    assert [leaf(path[f],3) for f in range(21,36)]==[[2,3,4]]*4+[[2,3],[2]]+[[]]*8+[[10]]
    # Still present at two other child roots: this is a terminal role, not
    # unique whole-network information custody or conservation.
    assert all(all(3 in s(path[i],u) for u in (C[1],C[3])) for i in range(21,32))
    assert all(3 in s(path[i],C[3]) for i in range(21,36))
    assert [s(path[i],R) for i in (21,28,29)]==[{0,2,4},{0,2,4},{0,2,3,4}]
    # Before source withdrawal, receiver is the only child missing 3.
    # Reversing the two root moves would make 3 cover all children
    # by itself, outside the inherited rank-three guard's allowed range.
    assert [c for c in C if 3 not in s(path[21],c)]==[R]
    assert [c for c in C if 3 not in s(path[28],c)]==[SOURCE,R]
    early=path[21].copy();early[3]|=1<<R
    assert p.coordinate(path[21],C)==2 and p.coordinate(early,C)==1
    assert p.coordinate(path[29],C)==2
    try:p.lift_root_path(path[21],T,Q,[roots(path[21]),roots(early)],O0,[])
    except p.ConstructionFailure as e:assert str(e.original)=='unguarded root path'
    else:raise AssertionError('receiver-first acquisition passed the stock guard')
    attempted=path[:22]+[early,path[21]]+path[22:]
    try:v.path_check(T,5,Q,[[a[j] for j in O0] for a in attempted], [START[j] for j in O0],END)
    except v.InterfaceNotPreserved as e:assert str(e)=='total excursion exceeds one',str(e)
    else:raise AssertionError('receiver-first acquisition passed the independent guard')
    for delete in (28,29,35):
        try:v.path_check(T,5,Q,[[a[j] for j in O0] for a in path[:delete]+path[delete+1:]], [START[j] for j in O0],END)
        except v.InterfaceNotPreserved as e:assert str(e)=='nonprimitive move'
        else:raise AssertionError("deleted actual primitive accepted")
    counts=Counter()
    rows=[]
    for O in permutations(P):
        ways=run(START,O)[1]
        counts['orders_with_any_terminal_relay']+=bool(ways)
        counts['orders_with_label3_terminal_relay']+=any(a["label"]==3 for a in ways)
        counts['orders_with_continuous_final_receiver_leaf_after_write']+=any(a["retained_in_same_leaf"] for a in ways)
        if ways:rows.append((O,ways))
    return dict(fixture=START,priority=O0,witness=q,terminal=path[-1],counts=counts,positive_orders=rows)
if __name__=='__main__':print(json.dumps(prove(),sort_keys=True))
