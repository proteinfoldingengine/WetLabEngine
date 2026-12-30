"""Bounded coordinator diagnostics, not the inherited upper conversion or full native campaign."""
from itertools import combinations
from math import ceil
from collections import Counter
import json

def tau(A,k,limit=4):
    # Exact when the returned value is <= limit; otherwise only >limit.
    masks=[sum(1<<x for x in row) for row in A]
    for t in range(limit+1):
        for hit in combinations(range(k),t):
            m=sum(1<<x for x in hit)
            if all(m&r for r in masks):return t
    return limit+1
def degree(A,k):return [sum(x in r for r in A) for x in range(k)]
def L(v,b,t):
    if not 0<=t<=b<=v:raise ValueError("invalid cover domain")
    return 1 if t==0 else (v*L(v-1,b-1,t-1)+b-1)//b
def check(A,k,want):
    assert tau(A,k)==want,(A,k,want)
def core(U): return [set(U)-{x} for x in sorted(U)]
def pad(A,k):return [set(a) for a in A]
def exact_cover_min(v,b,t):
    blocks=list(combinations(range(v),b)); targets=list(combinations(range(v),t))
    masks=[sum(1<<i for i,T in enumerate(targets) if set(T)<=set(B)) for B in blocks]
    goal=(1<<len(targets))-1
    for n in range(1,len(blocks)+1):
        for choice in combinations(masks,n):
            cover=0
            for a in choice:cover|=a
            if cover==goal:return n
    raise AssertionError
def cover_checks():
    results=[]
    for v in range(1,6):
        for b in range(1,v+1):
            for t in range(1,b+1):
                optimum=exact_cover_min(v,b,t); lower=L(v,b,t)
                assert optimum>=lower
                results.append([v,b,t,lower,optimum])
    assert L(8,4,2)==6 and L(9,5,3)==11 and L(9,5,2)==4
    # X16's explicit mixed witness and ten-label complete cores.
    mixed=[{int(x)-1 for x in r} for r in ("2349","134","124","123","678","578","568","567")]
    check(mixed,9,4);check(core(range(5))+core(range(5,10)),10,4)
    return {"small_cover_minima":results,"nine_label_g":L(8,4,2),"nine_label_r":L(9,5,3),"ten_label_cover_g":L(9,5,2),"ten_label_structural_g":5,"mixed_floor_sum":sum(map(len,mixed)),"mixed_degree":max(degree(mixed,9))}
def toggle(A,i,x,add,floors,k,lo=3,hi=4):
    assert (x not in A[i])==add
    if add:A[i].add(x)
    else:A[i].remove(x)
    assert len(A[i])>=floors[i]
    v=tau(A,k,hi)
    assert lo<=v<=hi, (i,x,add,v)
    return v
def automatic_checks():
    # Explicit failure of converse projection, every primitive.
    A=[{0},{1},{2},{3},{2,3,4,5}]; floors=[1]*4+[4]
    full=[tau(A,6)]; retained=[tau(A[:4],6)]
    for i,x,add in [(2,0,True),(2,2,False),(3,1,True),(3,3,False)]:
        full.append(toggle(A,i,x,add,floors,6));retained.append(tau(A[:4],6))
    assert full[-1]==3 and retained[-1]==2
    # Forward lifting of the retained band path, with large-root union restoration.
    A=[{0},{1},{2},{3},{0,1,4,5}];dest=[{0},{1},{2},{4},{1,2,3,5}]
    forward=[]
    for i,x,add in [(3,2,True),(3,3,False),(3,4,True),(3,2,False),(4,2,True),(4,3,True),(4,0,False),(4,4,False)]:
        v=toggle(A,i,x,add,floors,6); assert v==tau(A[:4],6);forward.append(v)
    assert A==dest and 3 in forward
    budget=[]
    for m in range(2,9):
        B=core(range(4))+core(range(4,8))+[{0,1,2,3,4,5,8} for _ in range(m)]
        check(B,9,4);S=sum(map(len,B));M=max(degree(B,9));Dmax=len(B)-M-1
        assert Dmax==4 and S>9*Dmax
        budget.append([m,S,M,Dmax])
    return {"converse_full":full,"converse_projection":retained,"forward_tau":forward,"mixed_budget_exclusion":budget}
def hybrid_path(B,Z,k,edges=None):
    A=pad(B,k);F=[a&z for a,z in zip(B,Z)];U=[a|z for a,z in zip(B,Z)]
    floors=list(map(len,B));assert floors==list(map(len,Z));check(B,k,4);check(Z,k,4)
    D=list(map(max,zip(degree(B,k),degree(Z,k))))
    pairs=list(combinations(range(k),2)); cap=[]; union=[]
    for x,y in pairs:
        b=sum({x,y}<=f for f in F)
        ok=D[x]+D[y]-b<=len(A)-2
        un=any(not({x,y}&u) for u in U)
        assert ok or un
        cap.append(ok);union.append(un)
    if edges is None:edges=[(x,y,i) for i,(a,z) in enumerate(zip(A,Z)) for x,y in zip(sorted(a-z),sorted(z-a))]
    pending=list(edges);moves=0;cycles=[];greedy=0;max_excess=0
    def primitive(i,x,add):
        nonlocal moves,max_excess
        before=sum(len(a^z) for a,z in zip(A,Z))
        assert (x not in A[i])==add
        if add:A[i].add(x)
        else:A[i].remove(x)
        d=degree(A,k);excess=sum(max(0,a-b) for a,b in zip(d,D));max_excess=max(max_excess,excess)
        assert excess<=1 and all(F[j]<=a<=U[j] and len(a)>=floors[j] for j,a in enumerate(A))
        assert tau(A,k)>=3
        assert sum(len(a^z) for a,z in zip(A,Z))==before-1
        moves+=1
    def transfer(e):
        x,y,i=e;primitive(i,y,True);primitive(i,x,False);pending.remove(e)
    while pending:
        d=degree(A,k)
        assert all(a<=b for a,b in zip(d,D))
        e=next((e for e in pending if d[e[1]]<D[e[1]]),None)
        if e is not None:transfer(e);greedy+=1;continue
        # Follow an actual outgoing edge until a label repeats.
        e=pending[0]; trail=[];seen={};v=e[0]
        while v not in seen:
            seen[v]=len(trail)
            step=next(e for e in pending if e[0]==v);trail.append(step);v=step[1]
        cycle=trail[seen[v]:];assert len(cycle)>=2
        start=degree(A,k)
        for step in [cycle[0]]+cycle[1:][::-1]:transfer(step)
        assert degree(A,k)==start
        cycles.append([len(cycle),len({e[2] for e in cycle})])
    assert A==Z
    return {"pairs":len(pairs),"capacity_pass":sum(cap),"union_pass":sum(union),"union_only":sum(not b and u for b,u in zip(cap,union)),"moves":moves,"greedy":greedy,"cycles":cycles,"max_excess":max_excess,"zero_capacity":D.count(0)}
def renewal():
    out=[]
    for m in [22,23,26]:
        Q=set(range(m));a,b,c,d,e,f=range(m,m+6);U=set(range(m,m+6))
        V0,V1,W0,W1=[set(range(m+6+4*j,m+10+4*j)) for j in range(4)]
        B=[Q|{a,b,c},Q|{d,e,f},Q|{a,d,e},U,V0,W0]
        Z=[Q|{b,c,f},Q|{a,d,e},Q|{a,d,e},U,V1,W1]
        D=list(map(max,zip(degree(B,m+22),degree(Z,m+22))))
        assert D[a]==3 and D[f]==2 and D[0]==3
        assert D[0]+D[a]-sum({0,a}<=x&y for x,y in zip(B,Z))==5
        assert all(not({0,a}&(B[4]|Z[4])) for _ in [0])
        result=hybrid_path(B,Z,m+22);result["m"]=m;out.append(result)
    # Repeated nonadjacent row colors in a saturated length-four cycle, with unused label.
    B=[{0,2},{1,3},{4,5},{6,7}];Z=[{1,3},{0,2},{4,5},{6,7}]
    repeat=hybrid_path(B,Z,9,[(0,1,0),(1,2,1),(2,3,0),(3,0,1)])
    assert repeat["cycles"]==[[4,2]] and repeat["max_excess"]==1
    # Original rejected exact-endpoint control (Q represented by one label).
    Q={0};x,y,u1,u2,u3,u4,u5,v1,v2,v3,v4,w1,w2,w3,w4,p=range(1,17)
    bad=[Q|{x,v3,u2},Q|{y,u1,p},Q|{x,w3,u3},{x,u1,u2,u3,u4,u5},{v1,v2,v3,v4},{w1,w2,w3,w4}]
    assert all({u1,v3,w3}&a for a in bad) and tau(bad,17)<=3
    return {"historical_controls":out,"repeated_color_cycle":repeat,"rejected_endpoint_tau":tau(bad,17)}
def shared_hubs():
    out=[]
    for h in range(2,9):
        x=0;U=set(range(1,h+1));V=set(range(h+1,2*h+1));us=sorted(U);vs=sorted(V);t=h//2
        UG=[set(us[:t]),set(us[t:])]
        VG=[set(vs[:t]),set(vs[t:])] if h%2==0 else [set(vs[:t]),set(vs[t:2*t]),set(vs[2*t:])]
        H={min(UG[0]),min(UG[1]),min(VG[0]),min(VG[1])}
        blocks=[]
        for a in UG:
            for b in VG:
                L=(U-a)|(V-b);assert len(L)>=h
                first=min(L&H);blocks.append({first}|set(sorted(L-{first})[:h-1]))
        A=core(U|{x})+core(V|{x})+blocks
        check(A,2*h+1,4);assert all(H&r for r in A)
        check(A[:h+1]+[V],2*h+1,3)
        core_triples=[{x,u,v} for u in U for v in V]
        assert all(any(not K&B for B in blocks) for K in core_triples)
        assert len(A)==2*h+(6 if h%2==0 else 8)
        # Exhaust all floor-h possible blockers on this small constructor, count maximum core triples missed.
        maximum=max(sum(not set(b)&K for K in core_triples) for b in combinations(range(2*h+1),h))
        assert maximum==h*h//4
        out.append([h,len(A),len(blocks),len(core_triples),maximum,ceil(h*h/maximum)])
    return out
def module_checks():
    lines=[{int(x)-1 for x in s} for s in ("123","145","167","246","257","347","356")]
    R=[set(range(7))-s for s in lines]
    assert all(sum(set(K)<=L for L in lines)==1 for K in combinations(range(7),2))
    check(R,7,3);check(R[:3],7,2)
    out=[];six=[]
    for h in range(2,10):
        t=ceil(h/4);k=7*t+h
        blocks=[set(range(i*t,(i+1)*t)) for i in range(7)]
        A=[set.union(*(blocks[i] for i in sorted(r))) for r in R]+[set(range(7*t,k))]
        check(A,k,4);check(A[:3]+A[7:],k,3)
        H={0,t,3*t,7*t};assert all(H&a for a in A)
        C=[]
        for a in A:
            b=min(H&a);C.append({b}|set(sorted(a-{b})[:h-1]))
        check(C,k,4);check(C[:3]+C[7:],k,3)
        out.append([h,k,4*t,len(H),ceil(8*h/k),len(C)])
        if h%2==0:
            # Two disjoint triples-of-blocks, each root union of two h/2 blocks.
            t2=h//2;B=[set(range(i*t2,(i+1)*t2)) for i in range(6)]
            A2=[B[i]|B[j] for group in ((0,1,2),(3,4,5)) for i,j in combinations(group,2)]
            check(A2,3*h,4);assert max(degree(A2,3*h))==2
            six.append([h,3*h,2])
    return {"expanded_modules":out,"six_root_saturated_feasible_controls":six,"module_pairs":21,"seven_root_floor4_strict_slack":[[k,28,3*k] for k in (11,12)]}
if __name__=="__main__":
    result={"X16":cover_checks(),"X17":automatic_checks(),"X18":renewal(),"X19":shared_hubs(),"X20":module_checks(),"scope":"Bounded explicit controls; no inherited M/O1/A/F/J/AE implementation or original full campaign rerun; no unbounded theorem proved by enumeration."}
    print(json.dumps(result,sort_keys=True,indent=2))
