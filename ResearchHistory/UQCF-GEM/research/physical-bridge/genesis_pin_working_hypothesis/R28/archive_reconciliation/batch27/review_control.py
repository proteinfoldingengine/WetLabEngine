"""Independent coordinator audit of reported Batch 27 witness labels; no inherited theorem rerun."""
from itertools import combinations,product
import json
def pairs(R,k):
    return [list(p) for p in combinations(range(1,k+1),2) if all(r&sum(1<<(x-1) for x in p) for r in R)]
def W(R,K):return [i for i,r in enumerate(R) if not r&sum(1<<(x-1) for x in K)]
A=[1,1,2,2,4,4]
assert W(A,[2,3])==[0,1]
A=[4,8,1,1,2,2,1,1];C=[1,1,4,8,2,2,2,2]
assert not pairs(A,4) and not pairs(C,4)
assert W(A[:6],[1,2])==[0,1] and W(A[:6],[2,3])==[1,2,3]
def route(J):
    R=A[:];n=0;first=None
    for i in [6,7]+J+[j for j in range(6) if j not in J]:
        todo=[1<<j for j in range(4) if C[i]&1<<j and not R[i]&1<<j]+[1<<j for j in range(4) if R[i]&1<<j and not C[i]&1<<j]
        for b in todo:
            R[i]^=b;n+=1;assert R[i]
            bad=pairs(R,4)
            if bad and first is None:first={'edit':n,'covers':bad}
    assert R==C and n==12
    return first
bad=route([0,1]);good=route([2,3])
assert bad=={'edit':7,'covers':[[1,2]]} and good is None
cs=[]
for m in (6,8,10,12):
    X=sum(1<<(2*j) for j in range(m));Y=X<<1
    bg=[sum(1<<(2*j+b) for j,b in enumerate(bs)) for bs in product((0,1),repeat=m)];n=len(bg)
    def state(asg):return bg+[side^(1<<(2*j+o)) for j in asg for o,side in enumerate((X,Y))]
    a=state(range(m));c=state([j^1 for j in range(m)])
    full=a[:];full[n:n+2]=c[n:n+2]
    pre=a[:];pre[n]=c[n];pre[n+1]|=c[n+1]
    assert pairs(full,2*m)==pairs(pre,2*m)==[[1,2]]
    cs.append({'m':m,'one_based_pair':[1,2],'zero_based_pair':[0,1]})
print(json.dumps({'X32_frozen_bad_subset':[0,1],'X32_frozen_pair_one_based':[2,3],'extra_bad_route':bad,'extra_good_route':good,'X35_wrong_order':cs},sort_keys=True))
