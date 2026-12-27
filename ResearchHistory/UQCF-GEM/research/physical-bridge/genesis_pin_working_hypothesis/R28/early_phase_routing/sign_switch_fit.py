"""Nominate a fixed-slice sign-switch witness using bounded deterministic fits."""
import numpy as np
from scipy.optimize import minimize
from bridge_fit import stable,surface

v=3/4
data=stable(v)
calc=lambda x,r=1:surface(3,v,[*x,0],r,data)
for seed in [[-.56,-.74,-.53],[-.03,-.23,0.03]]:
    z=minimize(lambda x:-calc(x)[1]+.002*np.dot(x,x),seed,method="SLSQP",bounds=[(-14,14)]*3,
      constraints=[{"type":"eq","fun":lambda x:calc(x)[0]},
        {"type":"ineq","fun":lambda x:-(calc(x,1.0001)[0]-calc(x,.9999)[0])/.0002-.08}],
      options={"ftol":1e-10,"maxiter":100})
    print([round(float(k)*1e6) for k in z.x],calc(z.x))
