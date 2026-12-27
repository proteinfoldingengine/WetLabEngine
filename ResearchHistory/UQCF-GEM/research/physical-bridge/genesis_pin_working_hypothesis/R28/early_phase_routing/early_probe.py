"""Bounded deterministic geometry scout, not proof. Fixed seeds and cap."""
import json
import numpy as np
from scipy.optimize import minimize
from bridge_fit import stable, surface
from trial_dual import trial

def continuation():
    last=np.array([-.1747,-.0576,3.3657,.125])
    guide=np.array(json.load(open("coeff.txt"))[4])/1e6
    rows=[]
    for i in range(129):
        v=i/512
        data=stable(v)
        fn=lambda s,r=1:surface(3,v,s,r,data)
        def merit(x):
            return -fn(x)[1]+.11*np.dot(x-last,x-last)+.0005*np.dot(x,x)
        result=minimize(merit,last,method="SLSQP",bounds=[(-14,14)]*3+[(0,14)],
                        constraints=[{"type":"eq","fun":lambda x:fn(x)[0]},
                            {"type":"ineq","fun":lambda x:-(fn(x,1.0001)[0]-fn(x,.9999)[0])/.0002-.08}],
                        options={"ftol":1e-10,"maxiter":100})
        if abs(fn(result.x)[0])>1e-7:
            print("no root fit",i,flush=True)
            break
        last=result.x
        if i%8==0 or (fn(last)[1]<0 and (not rows or rows[-1][-1]>=0)):
            print("forward",i,round(fn(last)[1],7),[round(float(x),6) for x in last],flush=True)
        rows.append([i,[round(float(x)*1e6) for x in last],float(fn(last)[1])])
    with open("forward.json","w") as f: json.dump(rows,f)
    print("inherit knot L2 separation",np.linalg.norm(last-guide),flush=True)

if __name__=="__main__":
    continuation()
    for v in [1/16,1/8,3/16,1/4,5/16,3/8,1/2,5/8,3/4,7/8]:
        probes=[]
        for H in [0,1/8,1/4,1/2,1,2]:
            q=v*(1-v)*H
            opt=trial(v,q)
            probes.append((H,round(opt[2],6),np.round(opt[0],3).tolist()))
        print("dual",v,probes,flush=True)
