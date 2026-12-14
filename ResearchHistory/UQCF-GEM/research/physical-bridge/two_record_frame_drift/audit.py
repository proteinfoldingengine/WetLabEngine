"""Two-record drift controls on the occupied stopped-writer column."""
import json
import numpy as np
rng=np.random.default_rng(204)
A=np.array([1,-1,0])/np.sqrt(2)
B=np.array([1,0,1])/np.sqrt(2)
alpha=np.arccos(B@A)
E=(A-np.cos(alpha)*B)/np.sin(alpha)
swap=np.eye(9).reshape(3,3,9).swapaxes(0,1).reshape(9,9)
anti=(np.eye(9)-swap)/2
def ray(t):
    return np.cos(t)*B+np.sin(t)*E
errors=[]
def check(a,b):
    err=float(np.max(np.abs(np.asarray(a)-b)))
    assert err<1e-10,err
    errors.append(err)
def read(a,b):
    v=np.kron(a,b)
    return np.vdot(v,anti@v).real
rows=[]
for deg in [0,1,5,15,30,40]:
    eps=np.radians(deg)
    delta=min(eps,alpha/2)
    f=read(B,ray(delta))
    t=read(B,ray(alpha-delta))
    rows.append([deg,f,t,(1+t-f)/2])
    for _ in range(12):
        G=np.linalg.qr(rng.normal(size=(3,3))+1j*rng.normal(size=(3,3)))[0]
        check(read(G@B,G@ray(delta)),np.sin(delta)**2/2)
        check(read(G@B,G@ray(alpha-delta)),np.sin(alpha-delta)**2/2)
check(ray(alpha),A)
print(json.dumps(dict(checks=len(errors),maximum_residual=max(errors),rows=rows),indent=2))
