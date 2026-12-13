import hashlib, json
from pathlib import Path
import numpy as np
pins={'record_dilation.py':'2b722dc944b0c36361265fcdc6e37bc2d841067b','atomic_actualization.py':'3861dcad6b21d5f29a2888603fa94bb32e6d3c2c'}
for name,sha in pins.items():
    raw=Path(__file__).with_name(name).read_bytes()
    assert hashlib.sha1(f'blob {len(raw)}\0'.encode()+raw).hexdigest()==sha
import record_dilation as rec
import atomic_actualization as atom
rng=np.random.default_rng(344346)
checks=0; residual=0.; pairs=0; calls=0

def adj(x):return x.conj().T

def check(x,y):
    global checks,residual
    err=float(np.linalg.norm(x-y)); residual=max(residual,err); checks+=1
    assert err<1e-10

def unitary():return np.linalg.qr(rng.normal(size=(3,3))+1j*rng.normal(size=(3,3)))[0]

def apply(k,x):
    global calls
    calls+=1
    return atom.apply_branch(k,x)

V0=rec.isometry_from_kraus(rec.coordinate_plane_instrument())
ps=rec.record_projectors(3)
for k in range(3):
    i,j=[l for l in range(3) if l!=k]
    for _ in range(12):
        ue,uc=unitary(),unitary();V=np.kron(ue,uc)@V0@adj(uc)
        S=V@adj(V);sf=atom.minimal_face_path(S,1)
        cf=atom.minimal_face_path(np.kron(ue@ps[k]@adj(ue),np.eye(3)),1)
        U=uc[:,[i,j]]; W=np.column_stack([np.kron(ue[:,j],uc[:,i]),np.kron(ue[:,i],uc[:,j])])
        K=np.kron(ue[:,k:k+1],U);reflect=2*S-np.eye(9)
        check(reflect@W,K);check(reflect@K,W)
        for r in [.25,.5,.75]:
            h=np.sqrt(r*(1-r))
            for z in [0,.4*h,h,-h,1j*h,-1j*h,h*np.exp(.37j)]:
                pairs+=1
                rho=np.array([[r,z],[np.conj(z),1-r]])
                X=V@U@rho@adj(U)@adj(V)
                a=apply(cf[1],X);b=apply(cf[0],X)
                check(a,W@rho@adj(W)/2);check(b,K@rho@adj(K)/2)
                pin_a=apply(sf[0],a)+apply(sf[1],a)
                pin_b=apply(sf[0],b)+apply(sf[1],b)
                pin_all=apply(sf[0],a+b)+apply(sf[1],a+b)
                check(pin_a,(a+b)/2);check(pin_b,(a+b)/2);check(pin_all,a+b)
print(json.dumps({'pairs':pairs,'checks':checks,'stock_apply_calls':calls,'max_residual':residual,'seed':344346},sort_keys=True))
