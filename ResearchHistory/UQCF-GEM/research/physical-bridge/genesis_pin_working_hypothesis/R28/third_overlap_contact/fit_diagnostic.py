import numpy as np
from scipy.optimize import minimize
from mpmath import mp
from verify import terms,target_value
mp.dps=42
B0,g0,_,_=terms(mp); B=np.array(B0.tolist(),complex); C=np.linalg.inv(B)
g=np.array(list(g0),complex); target=float(target_value(mp,B0,g0))
for anchor in [2,3]:
    ix=[j for j in range(4) if j!=anchor]
    z0=g[ix]; norm=np.vdot(z0,z0).real
    o=np.r_[z0.real,z0.imag]
    def z(x):
        g1=g.copy();g1[ix]=x[:3]+1j*x[3:];return g1
    def v(x,M): return np.vdot(z(x),M@z(x)).real
    for preserve in [False,True]:
        constraints=[{"type":"ineq","fun":lambda x:.98-v(x,C)},{"type":"eq","fun":lambda x:np.dot(x,x)-norm},{"type":"eq","fun":lambda x:v(x,B)-target}]
        if preserve:
            constraints += [{"type":"eq","fun":lambda x: x[2]**2+x[5]**2-abs(z0[2])**2}]
        r=minimize(lambda x:np.dot(x-o,x-o),o,method='SLSQP',constraints=constraints,options={'maxiter':120,'ftol':1e-11})
        print(anchor,preserve,r.success,list(map(float,r.x)),v(r.x,B)-target,1-v(r.x,C))
        direction=np.zeros(6)
        # Look for a simple coordinate displacement with opposite strict signs.
        for i in range(6):
            d=np.zeros(6);d[i]=.001
            def rec(s):
                x=np.round(r.x,5)+s*d
                if preserve:
                    x[[2,5]] *= abs(z0[2])/np.linalg.norm(x[[2,5]])
                    u=[0,1,3,4]; x[u] *= np.linalg.norm(o[u])/np.linalg.norm(x[u])
                else: x *= np.sqrt(norm)/np.linalg.norm(x)
                return v(x,B)-target,1-v(x,C)
            a,b=rec(-1),rec(1)
            if a[0]*b[0]<0 and min(a[1],b[1])>0:
                print('BRACKET',i,a,b)
