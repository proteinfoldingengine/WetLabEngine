import sys, json, itertools
import numpy as np
from scipy.optimize import linprog, milp, LinearConstraint, Bounds
sys.path.insert(0,'.')
from mechanisms import group_core, group_parts
C=itertools.combinations
def solve(sizes, guard=True, integer=False):
    gs=group_parts(list(sizes)); k=sum(sizes)
    core={frozenset(t) for t in group_core(gs,3,True)}
    T=[frozenset(t) for t in C(range(k),3)]; n=len(T)
    pairs=list(C(range(k),2))
    Aeq=np.array([[1.0 if set(p)<=t else 0.0 for t in T] for p in pairs])
    beq=np.array([sum(1 for t in core if set(p)<=t) for p in pairs],float)
    c=np.array([-1.0 if t not in core else 0.0 for t in T])   # maximize off-core weight
    if guard:
        Q=list(C(range(k),4))
        Aub=np.array([[1.0 if t<=set(q) else 0.0 for t in T] for q in Q])
    if integer:
        cons=[LinearConstraint(Aeq,beq,beq)]
        if guard: cons.append(LinearConstraint(Aub,1,np.inf))
        r=milp(c,constraints=cons,integrality=np.ones(n),bounds=Bounds(0,1))
    else:
        r=linprog(c,A_ub=-Aub if guard else None,b_ub=-np.ones(len(Aub)) if guard else None,A_eq=Aeq,b_eq=beq,bounds=(0,1),method='highs')
    return dict(status=int(r.status), max_offcore=round(-r.fun,9) if r.status==0 else None)
res={}; ok=[]
unequal=[(4,2,1),(3,3,1),(3,2,2),(3,3,2),(4,3,2),(4,3,3),(5,3,2)]
for s in unequal:
    f=solve(s); res[str(s)+'_frac_guard']=f; ok.append(f['status']==0 and f['max_offcore']<1e-7)
for s in [(3,2,2),(4,3,3),(5,3,2)]:
    p=solve(s,guard=False,integer=True); res[str(s)+'_int_paironly']=p; ok.append(p['status']==0 and p['max_offcore']>0)
for s in [(2,2,2),(3,3,3)]:
    e=solve(s,integer=True); res[str(s)+'_int_guard']=e; ok.append(e['status']==0 and e['max_offcore']>0)
    ef=solve(s); res[str(s)+'_frac_guard']=ef
res['pass']=f"{sum(ok)}/{len(ok)}"; res['ok']=ok
print(json.dumps(res,indent=1))
