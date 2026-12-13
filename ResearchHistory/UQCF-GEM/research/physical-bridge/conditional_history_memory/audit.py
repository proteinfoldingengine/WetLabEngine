"""Exact conditional qutrit history-memory audit; original branch_update cross-check."""
from fractions import Fraction as F
from itertools import product
from pathlib import Path
import hashlib, json, math
import numpy as np
import branch_order as stock
PIN='6f089b7ff2e64a78abed41bf78af42c6307a8f82'
raw=Path(stock.__file__).read_bytes()
assert hashlib.sha1(f'blob {len(raw)}\0'.encode()+raw).hexdigest()==PIN
I=tuple(tuple(F(i==j) for j in range(3)) for i in range(3))
RAYS=((1,0,0),(1,1,0),(1,1,1))
def project(v):
    n=sum(x*x for x in v)
    return tuple(tuple(I[i][j]-F(v[i]*v[j],n) for j in range(3)) for i in range(3))
P=tuple(project(v) for v in RAYS)
PN=tuple(np.eye(3)-stock.projector(np.array(v)) for v in RAYS)
def mul(a,b):return tuple(tuple(sum(x*y for x,y in zip(r,c)) for c in zip(*b)) for r in a)
def trace(a):return sum(a[i][i] for i in range(3))
def scale(a,x):return tuple(tuple(x*y for y in r) for r in a)
def sub(a,b):return tuple(tuple(x-y for x,y in zip(r,s)) for r,s in zip(a,b))
def step(r,p):
    t=mul(mul(p,r),p);w=trace(t);assert w>0
    return w,scale(t,1/w)
def npmat(a):return np.array(a,dtype=float)
def run(word):
    weight=F(1);r=scale(I,F(1,3))
    for j in word:
        w,r=step(r,P[j]);weight*=w
    a,b=stock.branch_update(np.eye(3)/3,[PN[j] for j in word]);assert abs(a-float(weight))<1e-10 and np.max(abs(b-npmat(r)))<1e-10
    return weight,r

def main():
    # Same original first and last event, common branch weight; no consecutive repeated projector.
    words=((0,1,2,1,0),(0,1,0,2,0))
    w,a=run(words[0]);v,b=run(words[1]);assert w==v==F(25,108)
    assert a!=b and mul(P[0],a)==a and mul(P[0],b)==b
    assert trace(mul(a,a))==F(337,625) and trace(mul(b,b))==F(553,625)
    assert all(r[1][1]*r[2][2]>r[1][2]**2 for r in (a,b))
    # Same event multiset additionally: one repeatability occurrence in each arm. Neither repeat changes the conditional state.
    repeated=((0,0,1,2,1,0),(0,1,1,0,2,0))
    assert sorted(repeated[0])==sorted(repeated[1])
    assert run(repeated[0])==(w,a) and run(repeated[1])==(w,b)
    delta=sub(a,b);d2=trace(mul(delta,delta))/2;assert d2==F(101,625)
    # Whole Haar next-event law: for a rank-two balanced difference, TV = sqrt(d2)/(2*(d-1)).
    density=[[F(3,2)*step(r,p)[0] for p in P] for r in (a,b)]
    assert density==[[F(3,2),F(123,100),F(1)],[F(3,2),F(63,50),F(7,5)]]
    # Test all common next words up to depth 7. Only current state and one next ray enter stock branch_update.
    counts={};front=[(a,b)]
    for n in range(1,8):
        nxt=[]
        for r,s in front:
            for p,pn in zip(P,PN):
                wa,ra=step(r,p);wb,rb=step(s,p);assert ra!=rb
                for old,exact,weight in ((r,ra,wa),(s,rb,wb)):
                    prob,out=stock.branch_update(npmat(old),[pn]);assert abs(prob-float(weight))<1e-10 and np.max(abs(out-npmat(exact)))<1e-10
                nxt.append((ra,rb))
        counts[n]=len(nxt);front=nxt
    # A common orthogonal-normal event is allowed by the continuous instrument but collapses both to the same pure ray.
    c=project((0,1,0));wa,ra=step(a,c);wb,rb=step(b,c);assert wa!=wb and ra==rb
    for old,weight in ((a,wa),(b,wb)):
        p,out=stock.branch_update(npmat(old),[npmat(c)]);assert abs(p-float(weight))<1e-10 and np.max(abs(out-npmat(ra)))<1e-10
    # Unobserved continuation averages the distinction, using the inherited qutrit Haar channel formula.
    def avg(r):return tuple(tuple(F(5,8)*r[i][j]+F(1,8)*I[i][j] for j in range(3)) for i in range(3))
    x,y=a,b
    for n in range(1,13):
        x,y=avg(x),avg(y);assert sub(x,y)==scale(delta,F(5,8)**n)
    def strings(r):return [[str(x) for x in row] for row in r]
    return dict(source_blob=PIN,words=words,same_multiset_repeat_controls=repeated,unweighted_joint_branch_weight=str(w),haar_joint_density=str(w*F(3,2)**5),states=[strings(a),strings(b)],purities=[str(trace(mul(r,r))) for r in (a,b)],trace_distance_squared=str(d2),next_Haar_density_at_existing_rays=[[str(z) for z in row] for row in density],whole_next_Haar_TV=math.sqrt(float(d2))/4,common_suffix_counts=counts,total_common_suffixes=sum(counts.values()),stock_common_one_step_calls=2*sum(counts.values()),orthogonal_erasure={'weights':[str(wa),str(wb)],'same_state':strings(ra)},averaged_decay_checks=12,scope='Original branch_update hash-verified and executed, exact rational independent calculation. Historical three projectors and fixed selected outcome words supplied; no recurrence law, no distinct receiver/access or P1 correspondence. Whole-law TV assumes common outcome manifold identification, not a frame-free single-copy readout. No native quiet pass.',native_bridge_status='NOT_DERIVED',gemini_called=False)
if __name__=='__main__':print(json.dumps(main(),indent=2,sort_keys=True))
