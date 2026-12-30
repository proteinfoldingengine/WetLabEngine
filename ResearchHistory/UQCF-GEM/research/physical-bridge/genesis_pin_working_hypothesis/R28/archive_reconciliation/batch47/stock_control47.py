"""Check the exact formula against the original exchange on arbitrary complex inputs.

Run python -B stock_control47.py /path/to/physical-bridge using the frozen checkout.
"""
import contextlib
import io
import json
from pathlib import Path
import sys
import numpy as np

if not __debug__:
    raise SystemExit('Enable assertions')
root=Path(sys.argv[1]).resolve()
sys.path.insert(0,str(root/'joint_opening_continuation'))
with contextlib.redirect_stdout(io.StringIO()):
    import paired as source

# Use the original basis order. The archived validation loops rebind x,u,z.
z,x,u=np.eye(3)
g=source.exchanged(x,u,z)[2]
t=source.token
nodes,weights=np.polynomial.legendre.leggauss(5)
samples=[]
for s,ws in zip((1+nodes)/2,weights/2):
    for r,wr in zip((1+nodes)/2,weights/2):
        amps=np.sqrt([s,(1-s)*r,(1-s)*(1-r)])
        for i in range(5):
            for j in range(5):
                q=amps*np.exp(2j*np.pi*np.array([0,i,j])/5)
                w=2*(1-s)*ws*wr/25
                contrast=source.pr(t(q))-source.pr(t(q.conj()))
                samples.append((q,w*contrast))
rng=np.random.default_rng(4726)
errors=[]
for eta in [0,.25,.5,.9,1]:
    a=np.sqrt(1-eta)
    b=np.sqrt(1+2*eta)-a
    f=b*(3*a+b)/135
    for _ in range(2):
        v=rng.normal(size=(3,3))+1j*rng.normal(size=(3,3))
        state=v@v.conj().T
        state/=np.trace(state)
        joint=np.zeros((27,27),complex)
        for q,w in samples:
            k=source.W.kraus(source.pr(q),eta)
            joint+=np.kron(w,k@state@k.conj().T)
        actual=source.transfer(joint,g)
        goal=np.zeros((3,3),complex)
        goal[0,1]=f*state[0,1]
        goal[1,2]=f*state[1,2]
        goal[0,2]=2*f*(state[0,2]-state[2,0])
        goal+=goal.conj().T
        error=float(np.linalg.norm(actual-goal))
        assert error<1e-12,error
        errors.append(error)
print(json.dumps(dict(stock_inputs=len(errors),strengths=[0,.25,.5,.9,1],
    rays_per_input=len(samples),maximum_residual=max(errors)),indent=2))
