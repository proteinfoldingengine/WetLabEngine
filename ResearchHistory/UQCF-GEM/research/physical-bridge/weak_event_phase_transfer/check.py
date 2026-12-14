"""Trace coherence through a weak occurrence on the surviving loss pointer."""
import contextlib
import io
import json
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"repeated_quiet_receiver"))
with contextlib.redirect_stdout(io.StringIO()):
    import two_rounds as run

m,U=run.m,run.unitary
D=np.kron(m.p0,m.proj((m.x-m.u)/np.sqrt(2)))
C=np.eye(9)-D
def law(beta):
    return U@(C+np.exp(1j*beta)*D)
def misses(state,op):
    return sum(m.act(k@op,state) for i,k in enumerate(run.legs) if i!=2)
def read(state,beta):
    op=law(beta)
    return np.r_[[np.trace(m.act(k@op,state)).real for k in run.legs],
                 run.click(m.act(U,misses(state,op)))]
def select(state,q,eta):
    k=m.stock.W.kraus(m.proj(q),eta)
    return m.act(np.kron(k,m.eye),state)
rho=run.conditions["quiet_in_plane"]
live=misses(rho,U)
state=misses(live,U)
mass=float(np.trace(state).real)
omega=float((state[4,8]-state[5,7]).real)
g1,g2=np.sqrt(3)/18,1/6
errors=[]
def check(a,b):
    err=float(np.linalg.norm(np.asarray(a)-b))
    assert err<1e-10,err
    errors.append(err)
def rates(q,eta,beta):
    post=select(state,q,eta)
    return read(post,beta)-read(post,-beta)
rng=np.random.default_rng(1912)
# Verify the block support, real antisymmetric component and sector effect coefficients.
check(state.imag,0)
check(state[:3,:],0)
skew=np.zeros((3,3))
skew[1,2]=omega
skew[2,1]=-omega
block=state[3:6,6:9]
check(block-block.T,skew)
for i,g in [(1,g1),(2,g2)]:
    k=run.legs[3]@law(np.pi/2)
    check((k.conj().T@k)[3*i+1,3*i+2].imag,g)
basis=(m.x+1j*m.u)/np.sqrt(2)
for _ in range(64):
    q=rng.normal(size=3)+1j*rng.normal(size=3)
    q/=np.linalg.norm(q)
    beta=rng.uniform(-np.pi,np.pi)
    eta=rng.random()
    a=np.sqrt(1-eta)
    b=np.sqrt(1+2*eta)-a
    answer=4*np.sin(beta)*omega*b*(q[1].conj()*q[2]).imag*(
        g1*(a+b*abs(q[1])**2)+g2*(a+b*abs(q[2])**2))
    actual=rates(q,eta,beta)
    check(actual[:5],[0,0,0,answer,-answer])
    check(actual,-rates(q.conj(),eta,beta))
for stage in (live,misses(misses(m.raw,U),U)):
    check(read(select(stage,basis,.5),np.pi/2),read(select(stage,basis,.5),-np.pi/2))
pinched=sum(m.act(np.kron(m.proj(e),m.eye),state) for e in m.eye)
check(read(select(pinched,basis,.5),np.pi/2),read(select(pinched,basis,.5),-np.pi/2))
post=select(state,basis,.5)
dens=float(np.trace(post).real)
sample=[read(post,beta)/dens for beta in (np.pi/2,-np.pi/2)]
# Integrating the original isotropic instrument without resolving its ray.
writer=np.kron(m.stock.writer(.5),m.eye)
unread=np.einsum("aiaj->ij",m.act(writer,state).reshape(9,9,9,9))
check(np.trace(unread),mass)
check(read(unread,np.pi/2),read(unread,-np.pi/2))
a=b=1/np.sqrt(2)
tv=4*abs(omega)*b*(g1+g2)*(a/6+b/16)
# Independent one-dimensional moment checks after the Dirichlet change of variables.
x,weight=np.polynomial.legendre.leggauss(20)
angle=(x+1)*np.pi/4
weight=weight*np.pi/4
s=np.sin(angle)**2
ds=np.sin(2*angle)*weight
for power,expected in [(0,1/6),(1,1/16)]:
    moment=(2/np.pi)*np.sum(2*s**(2+power)*ds)*np.sum(np.sqrt(s*(1-s))*s**power*ds)
    check(moment,expected)
print(json.dumps(dict(checks=len(errors),maximum_residual=max(errors),joint_skew=omega,
    survival_mass=mass,example_density_per_initial_input=dens,
    conditional_readouts=[v.tolist() for v in sample],
    joint_tv_per_initial_input=tv,joint_tv_given_survival=tv/mass),indent=2))
