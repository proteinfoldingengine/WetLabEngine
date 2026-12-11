"""Readback-pinned original helpers, supplied continuation; NumPy replay."""
import hashlib,json
from pathlib import Path
from itertools import product
import numpy as np
root=Path(__file__).resolve().parent
for name,expected in [('record_dilation.py','2b722dc944b0c36361265fcdc6e37bc2d841067b'),('atomic_actualization.py','3861dcad6b21d5f29a2888603fa94bb32e6d3c2c')]:
    data=(root/name).read_bytes();assert hashlib.sha1(b'blob '+str(len(data)).encode()+b'\0'+data).hexdigest()==expected
from record_dilation import coordinate_plane_instrument,isometry_from_kraus,record_projectors,fourier_matrix,instrument_channel
from atomic_actualization import apply_branch,minimal_face_path
I=np.eye(3,dtype=complex);Q=np.diag([int(i!=j) for i,j in product(range(3),repeat=2)])
V=isometry_from_kraus(coordinate_plane_instrument());P=record_projectors(3);U=fourier_matrix(3)
F=[2*np.kron(k,k)@Q for k in coordinate_plane_instrument()];R=[np.kron(p,I)@Q for p in P]
W=sum(np.kron(f,I[:,k:k+1]) for k,f in enumerate(F));K=tuple(f/np.sqrt(2) for f in F+R)
N=0;error=0.
def check(a,b):
    global N,error
    delta=float(np.max(np.abs(a-b)));error=max(error,delta);assert delta<1e-12;N+=1
check(W.conj().T@W,Q)
for z0,z1 in product([1,-1,1j,-1j],repeat=2):
    D=np.diag([z0,z1,1]);v=np.kron(D,I)@V;S=v@v.conj().T;guard=minimal_face_path(S,1.)
    for a,b in product(range(3),repeat=2):
        H=np.outer(I[:,a],I[:,b]);Y=apply_branch(v,H);X=instrument_channel(tuple(F),Y)
        target=instrument_channel(guard,X);L=apply_branch(W,Y)
        direct=instrument_channel(K,apply_branch(W.conj().T,L));check(direct,target)
        # Every original Fourier outcome, measured after any diagonal offset.
        recovered=np.zeros_like(Y)
        for t in range(3):
            B=np.kron(np.eye(9),U[:,t:t+1].conj().T)
            branch=apply_branch(B,L);Z=np.diag(np.conj(U[:,t])*np.sqrt(3))
            local=np.kron(I,Z)
            recovered+=apply_branch(local,instrument_channel(tuple(R),branch))
        check((X+recovered)/2,target)
result={'status':'PASS','source_hashes':2,'matrix_comparisons':N,'max_abs_error':error,'native_binding':'NOT_DERIVED','scope':'Unchanged original helpers in supplied harness, no native caller.'}
print(json.dumps(result,indent=2,sort_keys=True));(root/'ORIGINAL_REPLAY.json').write_text(json.dumps(result,indent=2,sort_keys=True)+'\n')
