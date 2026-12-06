"""Integer pair-only witnesses (HiGHS MILP proposes; exactly re-checked with Fraction/int arithmetic in witness_verify.py)."""
import json, itertools
import numpy as np
from scipy.optimize import milp, LinearConstraint, Bounds
import cert_verify as V
C=itertools.combinations
out={}
for s in [(3,2,2),(4,3,3),(5,3,2)]:
    k,core,T,P,Q,w=V.setup(s)
    A=np.array([[1.0 if p<=t else 0.0 for t in T] for p in P]); b=np.array([w[p] for p in P],float)
    c=np.array([-1.0 if t not in core else 0.0 for t in T])
    r=milp(c,constraints=[LinearConstraint(A,b,b)],integrality=np.ones(len(T)),bounds=Bounds(0,1))
    x=[int(round(v)) for v in r.x]
    out[str(s)]=dict(sizes=list(s),triples=[",".join(map(str,sorted(t))) for t,v in zip(T,x) if v==1],milp_obj=-r.fun)
json.dump(out,open('pair_only_witnesses.json','w'),indent=1,sort_keys=True)
