import numpy as np
from bridge_fit import stable

def support(B,g,v,shift,k,m,upper=False):
    sg=-1 if upper else 1
    tau=np.vdot(g,B@g).real-v*(1-v)*shift; norm=np.vdot(g[:2],g[:2]).real
    J=sg*B+m*np.linalg.inv(B)
    H=J[:2,:2]+k*np.eye(2)
    if np.linalg.eigvalsh(H)[0]<1e-8:return None
    K=J[2:,2:]-J[2:,:2]@np.linalg.solve(H,J[:2,2:])
    c=(abs(g[2])**2*K[0,0]+abs(g[3])**2*K[1,1]).real-k*norm-m-sg*tau
    z=2*g[2].conjugate()*K[0,1]*g[3]
    return c,z

def sample(v):
    B,g,_,_,sh,_=stable(v)
    u=B[2,3]; anc=1-abs(u)**2-abs(g[2])**2-abs(g[3])**2
    cd=2*u*g[3]*g[2].conjugate()
    pool=[(-3.25,2),(-3.42,2.17),(-4.24,3.03),(-12,12),(-12,11.3),(-11,11),(-2.9,1.62),(2,0),(2,1),(2.5,0)]
    models=[]
    for upper in (False,True):
        for k,m in pool:
            z=support(B,g,v,sh,k,m,upper)
            if z is not None: models.append((k,m,upper,*z))
    out=[]
    for t in np.linspace(0,1,257):
        z=((1-t)+1j*t)/((1-t)-1j*t)
        best=max([(-(anc+(cd*z.conjugate()).real),"PSD")]+[(c+(d*z.conjugate()).real,(k,m,s)) for k,m,s,c,d in models])
        out.append((best[0],float(t),best[1]))
    print(v, min(out),len([x for x in out if x[0]<0]),[(round(t,3),round(x,5),v) for x,t,v in out if x<.004][:35])
for v in [1/32,1/16,1/8,3/16,1/4]:
    sample(v)
