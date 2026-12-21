"""Selected new coordinator diagnostics, not original historical campaign or proof of universal band conversion."""
from itertools import combinations, combinations_with_replacement, product
from collections import Counter
from fractions import Fraction
from math import comb
import json, random

def masks(k,n): return [sum(1<<v for v in t) for t in combinations(range(k),n)]
def covers(rows,k,n): return [x for x in masks(k,n) if all(x&r for r in rows)]
def tau(rows,k):
    return next(n for n in range(k+1) if covers(rows,k,n))
def triple(s): return sum(1<<(int(x)-1) for x in s)
def cm(s): return [triple(t) for t in s.split()]
def degree(rows,k): return [sum(bool(r&(1<<v)) for r in rows) for v in range(k)]
def setrows(rows,k): return [set(v for v in range(k) if r&(1<<v)) for r in rows]
def maskrows(rows): return [sum(1<<v for v in r) for r in rows]

# Actual original X10/X11/X12 hubs, all smaller covers checked.
core5=masks(5,3)
x10=core5+[(1<<i)|(1<<5)|(1<<6) for i in range(5)]+[core5[0]]
assert tau(x10,7)==4
x10guards=[g for g in combinations(x10,8) if not covers(g,7,2)]
assert x10guards
g=cm("145 167 246 257 347 356"); reserve=cm("456 236 234 135 134 126 127")
expected=cm("123 145 167 246 257 347 356 456 457 467 567")
assert tau(g,7)==3 and set(covers(g,7,3))==set(expected)
assert tau(g+reserve,7)==4 and all(triple("1234")&r for r in g+reserve)
line=expected[:7]
assert all(sum(not bool(r&c) for c in line)<=1 for r in masks(7,3))
wide=masks(4,3)+[triple("567"),(1<<7)|(1<<8)|(1<<9)]
two=masks(4,3)+[m<<4 for m in masks(4,3)]
assert tau(wide,10)==4 and tau([wide[0],*wide[-2:]],10)==3
assert tau(two,8)==4 and tau(two[:5],8)==3

# X13: actual exhausted-palette missed-colour counts; all labelled loopless cubic
# multigraphs on six vertices via multiplicities, tested for perfect matching.
colour=[(1<<a)|(1<<b)|(1<<c) for a,b,c in product(range(3),range(3,6),range(6,9))]
miss=[sum(not bool(a&b) for b in colour) for a in masks(9,3)]
assert max(miss)==8
pairs=list(combinations(range(6),2))
def cubic(i,rem,edges):
    if i==len(pairs):
        if not any(rem): yield tuple(edges)
        return
    u,v=pairs[i]
    for n in range(min(rem[u],rem[v])+1):
        rr=list(rem);rr[u]-=n;rr[v]-=n
        if any(rr[j]>0 and not any(j in e for e in pairs[i+1:]) for j in range(6)):continue
        yield from cubic(i+1,rr,edges+[n])
def matching(edges,vs):
    if not vs:return True
    u=min(vs)
    return any(tuple(sorted((u,v))) in edges and matching(edges,vs-{u,v}) for v in vs-{u})
ng=0
for mult in cubic(0,[3]*6,[]):
    es={e for e,n in zip(pairs,mult) if n};assert matching(es,set(range(6)));ng+=1
# X14: all four compact roots on seven labels, including repeated supports.
n4=0
for rows in combinations_with_replacement(masks(7,3),4):
    assert covers(rows,7,2);n4+=1
assert tau(cm("123 145 245 678"),8)==3

# Elementary coordinator implementation of X14C/X15S/X15L LOWER schedules only.
# Does not implement inherited maximum-layer A, full permutation M or palette-room AE.
def cycle(edges):
    adj={}
    for e in edges:adj.setdefault(e[0],[]).append(e)
    v=edges[0][0]; seen={};path=[]
    while v not in seen:
        seen[v]=len(path);e=adj[v][0];path.append(e);v=e[1]
    return path[seen[v]:]
def repair(A,C,k,D,saturated=False,q=None):
    A=[set(r) for r in A];C=[set(r) for r in C];floor=list(map(len,A));assert floor==list(map(len,C))
    stats=Counter(); steps=0
    def deg():return [sum(v in r for r in A) for v in range(k)]
    def check():
        d=deg();assert all(len(r)>=h for r,h in zip(A,floor))
        assert max(d)<=D+int(saturated) and sum(v>D for v in d)<=int(saturated)
        if q: assert not covers(maskrows(A),k,q-2)
    def transfer(x,y,i):
        nonlocal steps
        assert x in A[i] and y not in A[i]
        A[i].add(y);steps+=1;check()
        A[i].remove(x);steps+=1;check()
    check()
    while A!=C:
        es=[(x,y,i) for i,(a,b) in enumerate(zip(A,C)) for x,y in zip(sorted(a-b),sorted(b-a))]
        old=len(es);d=deg();assert all(v<=D for v in d)
        greedy=next((e for e in es if d[e[1]]<D),None)
        if greedy:transfer(*greedy);stats["greedy"]+=1
        else:
            cyc=cycle(es);x,y,i=cyc[0]
            if saturated:
                transfer(x,y,i)
                for e in reversed(cyc[1:]):transfer(*e)
                stats["saturated_cycle"]+=1
            else:
                z=next(v for v in range(k) if d[v]<D)
                j=next((j for j,e in enumerate(cyc) if z not in A[e[2]]),None)
                if j is not None:
                    cyc=cyc[j:]+cyc[:j];x,y,i=cyc[0]
                    transfer(x,z,i)
                    for e in reversed(cyc[1:]):transfer(*e)
                    transfer(z,y,i);stats["inside_buffer"]+=1
                else:
                    outside=next(j for j,row in enumerate(A) if x in row and z not in row)
                    assert outside not in {e[2] for e in cyc}
                    saved=set(A[outside])
                    transfer(x,z,outside)
                    for e in reversed(cyc):transfer(*e)
                    transfer(z,x,outside);assert A[outside]==saved
                    stats["outside_buffer"]+=1
        assert sum(len(a-b) for a,b in zip(A,C))<old
    assert A==C
    return dict(stats),steps
def level(A,k,D,M,q):
    A=[set(r) for r in A];floor=list(map(len,A));steps=0
    def deg():return [sum(v in r for r in A) for v in range(k)]
    def check():
        assert max(deg())<=M and all(len(r)>=h for r,h in zip(A,floor))
        assert not covers(maskrows(A),k,q-2)
    check()
    while max(deg())>D:
        d=deg();x=next(i for i,t in enumerate(d) if t>D);y=next(i for i,t in enumerate(d) if t<D)
        i=next(i for i,r in enumerate(A) if x in r and y not in r)
        A[i].add(y);check();A[i].remove(x);check();steps+=2
        assert sum(max(t-D,0) for t in deg())==sum(max(t-D,0) for t in d)-1
    return A,steps

# Exact forced outside-row buffer: full labels 0 and 1 each in 3 rows, spare 2
# in BOTH cycle rows; outside row borrow is unavoidable for first cycle.
a=[{0,2},{1,2},{0,3},{0,4},{1,3},{1,4}]
c=[{1,2},{0,2},*a[2:]]
outside=repair(a,c,5,3);assert outside[0].get("outside_buffer")==1
inside=repair([{0},{1}],[{1},{0}],3,1);assert inside[0].get("inside_buffer")==1
sat=repair([{0},{1}],[{1},{0}],2,1,True);assert sat[0].get("saturated_cycle")==1
# X14 saturated exact-four eight-label two-core permutation.
rr=random.Random(20261221)
cases=[]
for _ in range(20):
    dest=two.copy();rr.shuffle(dest)
    cases.append(repair(setrows(two,8),setrows(dest,8),8,3,True,4))
# X15 nine-label endpoint samplings (attempt count fixed; no feasibility assertion
# where examples not found). Exact four verified before protected leveling.
rng=random.Random(20261222); nine=[]
for r in [7,8,9]:
    found=[]; ts=masks(9,3);pairm=masks(9,2);threem=masks(9,3)
    for _ in range(30000):
        t=rng.sample(ts,r)
        if max(degree(t,9))>r-4:continue
        if any(all(x&u for u in t) for x in threem):continue
        if not covers(t,9,4):continue
        found.append(t)
        if len(found)==8:break
    paths=[]
    for t in found:
        dest=t.copy();rng.shuffle(dest)
        # Random relabelling of same exact incidence pattern makes different endpoints.
        lab=list(range(9));rng.shuffle(lab)
        dest=[sum(1<<lab[v] for v in range(9) if u&(1<<v)) for u in dest]
        L,n=level(setrows(t,9),9,3,r-4,4);R,m=level(setrows(dest,9),9,3,r-4,4)
        z=repair(L,R,9,3,3*r==27,4);paths.append({"level_source":n,"level_destination":m,"middle":z})
    nine.append({"r":r,"exact_samples":len(found),"paths":paths})
print(json.dumps({"x10":{"tau":4,"eight_guard_selections":len(x10guards)},"x11":{"minimum_covers":len(expected),"reserves":len(reserve),"tau":4},"x12":{"wide_tau":4,"wide_guard_tau":3,"two_core_tau":4,"two_core_guard_tau":3},"x13":{"total_colours":len(colour),"all_floor_triples":len(miss),"max_missed":max(miss),"labelled_cubic_multigraphs":ng},"x14":{"seven_label_4root_multisets":n4,"eight_label_sharp_guard_tau":3,"saturated_paths":cases},"x15":{"outside":outside,"inside":inside,"saturated":sat,"nine_label_controls":nine}},sort_keys=True,indent=2))
