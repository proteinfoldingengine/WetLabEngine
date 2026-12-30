"""Fresh diagnostics for rows 3078 and 2797. Use a frozen physical-bridge checkout."""
from hashlib import sha1
from pathlib import Path
from tempfile import TemporaryDirectory
import json, sys
import numpy as np

root=Path(sys.argv[1])
def verify(data, expected):
    actual=sha1(b'blob %d\0'%len(data)+data).hexdigest()
    if actual!=expected: raise ValueError('Source identity mismatch')
    return data

packet=verify((root/'selective_record_consumer/SOURCE_PACKET.json').read_bytes(),
              '26e9fe5dd74b10daadddd5eba8d78e5dc2f6fb1c')
sources={p['git_blob']:p['content'].encode() for p in json.loads(packet)['sources']}
atomic=verify((root/'joint_opening_continuation/atomic_actualization.py').read_bytes(),
              '3861dcad6b21d5f29a2888603fa94bb32e6d3c2c')
files={'vendor/v1513.py':'95d0303d617422d74e61ae017f0354233ec9454b',
       'adaptive.py':'44a87e4cc5bcf531ef7798aadab5d9dbba3482cb'}
with TemporaryDirectory() as tmp:
    local=Path(tmp)
    (local/'vendor').mkdir()
    (local/'vendor/__init__.py').write_text('')
    for name,obj in files.items():
        (local/name).write_bytes(verify(sources[obj],obj))
    (local/'atomic_actualization.py').write_bytes(atomic)
    sys.path.insert(0,tmp)
    import adaptive as a, atomic_actualization as atom
    a.verify_vendor()
    sys.path.pop(0)

res=[]
def check(x,y):
    err=float(np.linalg.norm(np.asarray(x)-np.asarray(y)))
    if not err<1e-12: raise AssertionError((x,y))
    res.append(err)

V=a.base.event_unitary('B2')@a.base.event_unitary('B1')@a.base.event_unitary('A1')
def rho(s):
    state=np.zeros((16,16),complex)
    for h in (0,1):
        v=np.kron(np.eye(8)[4*h],[1,(-1)**(h^s)])/np.sqrt(2)
        state+=np.outer(v,v)/2
    return V.conj().T@state@V

def marginal(state):
    return np.trace(state.reshape(4,4,4,4),axis1=0,axis2=2)
check(marginal(rho(0)),marginal(rho(1)))
law=[]
for s in (0,1):
    r=rho(s)
    initial=a.Snapshot((),r,r,1.,1.)
    p=0
    fixed=0
    for h in (0,1):
        A=a.advance(initial,'A1',h)
        check(A.mass,.5)
        B=a.advance(A,'B1',0)
        check(B.conditional_weight,1)
        C=a.advance(B,'B2',0)
        check(C.conditional_weight,(1-(-1)**s*np.sin(1.2))/2)
        check(C.mass+a.advance(B,'B2',1).mass,.5)
        p+=C.mass
        # Comparison with the same B channel on every branch.
        M=a.base.projector(3,0)@a.instrument('B2',{'A1':0,'B1':0})
        fixed+=float(np.trace(M@B.tau@M.conj().T).real)
    check(fixed,.5)
    law.append(p)
check(law[1]-law[0],np.sin(1.2))
n=len(res)
# Complete orthonormal bases average to I/d, giving a finite exact first moment.
for d in range(2,10):
    c=atom.normalized_corank_one_density(d)
    eye=np.eye(d)
    u=eye[0]
    state=atom.apply_branch(np.sqrt(c)*(eye-atom.projector(u)),eye/d)
    check(np.trace(state),1)
    vals=[]
    for j in range(d):
        v=eye[j]
        val=np.trace(atom.apply_branch(np.sqrt(c)*(eye-atom.projector(v)),state)).real
        check(val,d*(d-2+int(j==0))/(d-1)**2)
        vals.append(val)
    check(np.mean(vals),1)
    check(vals[0]-vals[1],d/(d-1)**2)
print(json.dumps(dict(row3078_checks=n,B2_zero=law,TV=law[1]-law[0],
      fixed_B2_zero=.5,row2797_checks=len(res)-n,dimension_range=[2,9],
      maximum_residual=max(res)),indent=2))
