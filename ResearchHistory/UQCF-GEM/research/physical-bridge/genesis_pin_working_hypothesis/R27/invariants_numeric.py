"""Replay in token-pointer coordinates. No reduced-frame imports."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'R25'))
from four_arm import make_writer
import numpy as np
V,S,A,B=[np.array(m,dtype=complex) for m in make_writer()]
P=V@V.conj().T
def inputs(sign):
    return [(S+alpha*A+beta*B)@V for alpha,beta in
            [(1,sign*1j),(1,-sign*1j),(sign*1j,sign*1j)]]
def metrics(seq):
    x,y,z=[m@m.conj().T/3 for m in seq]
    return np.array([np.trace(x@y),np.trace(y@z),np.trace(z@x),np.trace(x@y@z)])
seq=inputs(1)
M=metrics(seq)
err=[np.linalg.norm(M.conj()-metrics(inputs(-1))),
     abs(9*M[-1]-2635/3888-155j/31104),
     abs(np.trace(P@A@seq[0]@seq[0].conj().T/3)-(67-5j)/1728)]
rng=np.random.default_rng(27)
W=np.hstack(seq)
for _ in range(256):
    U=np.linalg.qr(rng.normal(size=(27,27))+1j*rng.normal(size=(27,27)))[0]
    out=U@W
    err.extend([np.linalg.norm(out.conj().T@out-W.conj().T@W),
                np.linalg.norm(metrics(np.hsplit(out,3))-M)])
assert max(err)<1e-12
print('PASS: 256 full-space checks, maximum residual',max(err))
