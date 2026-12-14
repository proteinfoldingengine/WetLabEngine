"""All-outcome delivery of the weak record to the archived exchange."""
import contextlib
import io
import json
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"weak_event_phase_transfer"))
with contextlib.redirect_stdout(io.StringIO()):
    import check as prior
m,run,U=prior.m,prior.run,prior.U
S=prior.state
mass=np.trace(S).real
stock=m.stock
g=stock.exchanged(m.x,m.u,m.z)[2]
exchange=np.kron(np.eye(27)-2*m.proj(g),m.eye)
def trace_record(joint):
    return np.einsum('aiaj->ij',joint.reshape(9,9,9,9))
def record(joint):
    return np.einsum('aibi->ab',joint.reshape(9,9,9,9))
def quadrature(n):
    nodes,weights=np.polynomial.legendre.leggauss(5)
    joint=np.zeros((81,81),complex)
    for s,ws in zip((1+nodes)/2,weights/2):
        for t,wt in zip((1+nodes)/2,weights/2):
            amps=np.sqrt([s,(1-s)*t,(1-s)*(1-t)])
            for i in range(n):
                for j in range(n):
                    q=amps*np.exp(2j*np.pi*np.array([0,i,j])/n)
                    post=prior.select(S,q,.5)
                    joint+=2*(1-s)*ws*wt/n**2*np.kron(m.proj(stock.token(q)),post)
    return joint
joint=quadrature(5)
# In the original Hermitian operator basis, complex conjugation of q flips
# the three imaginary-generator coordinates of its real-valued token.
flip=np.diag([1,1,1,1,-1,1,-1,1,-1])
reverse=m.act(np.kron(flip,np.eye(9)),joint)
unread=trace_record(joint)
independent=np.kron(record(joint),unread)/mass
def stats(j):
    pair=trace_record(m.act(exchange,j))
    stock_hits=mass*np.array(run.rounds(pair/mass,"repeat",4))
    return dict(stock_hits=stock_hits.tolist(),pass_gate=np.trace(np.kron(m.eye,m.p0)@m.act(U,pair)).real,
        signed_difference=(prior.read(pair,np.pi/2)-prior.read(pair,-np.pi/2)).tolist())
result={k:stats(v) for k,v in [('paired',joint),('reversed',reverse),('independent',independent)]}
errors=[]
def check(a,b):
    err=float(np.linalg.norm(np.asarray(a)-b))
    assert err<1e-10,err
    errors.append(err)
check(quadrature(7),joint)
check(np.trace(joint),mass)
check(record(joint),record(reverse))
check(trace_record(reverse),unread)
check(record(independent),record(joint))
check(trace_record(independent),unread)
V=np.kron(stock.writer(.5),m.eye)
check(trace_record(m.act(V,S)),unread)
check(exchange@V,V)
delta=trace_record(m.act(exchange,joint-reverse))
dp=np.einsum('aibi->ab',delta.reshape(3,3,3,3))
h=float(dp[1,2].real)
check(dp,h*(np.outer(m.x,m.u)+np.outer(m.u,m.x)))
for i in range(3):
    check(delta[3*i:3*i+3,3*i:3*i+3],np.zeros((3,3)))
for candidate in (joint,reverse,independent):
    marginal=np.einsum('api bqi->apbq',candidate.reshape(9,3,3,9,3,3)).reshape(27,27)
    verified=stock.transfer(marginal,g)
    after=trace_record(m.act(exchange,candidate))
    check(verified,np.einsum('aibi->ab',after.reshape(3,3,3,3)))
rng=np.random.default_rng(1921)
for _ in range(64):
    q=rng.normal(size=3)+1j*rng.normal(size=3)
    q/=np.linalg.norm(q)
    check(flip@stock.token(q),stock.token(q.conj()))
    check(np.trace(prior.select(delta,q,.5)),3*h*(q[1].conj()*q[2]).real)
# The unconditioned isotropic second occurrence has two equipartitioned Haar
# bins. Integrating |Re(q1* q2)| gives 1/6, so TV is |h|/4 at eta=1/2.
tv=abs(h)/4
def orient_prob(j):
    pair=trace_record(m.act(exchange,j))
    ptr=np.einsum('aibi->ab',pair.reshape(3,3,3,3))
    return .5+ptr[1,2].real/(4*mass)
check(abs(orient_prob(joint)-orient_prob(reverse)),tv/mass)
# Direct comparison with the formal full-ray orientation bit benchmark.
E=sum(s*(run.legs[3]@prior.law(s*np.pi/2)).conj().T@(run.legs[3]@prior.law(s*np.pi/2)) for s in (1,-1))
W=np.einsum('ji,aibj->ab',E,joint.reshape(9,9,9,9))
check(W,W.conj().T)
record_tv=float(np.abs(np.linalg.eigvalsh(W)).sum())
assert 0<record_tv<prior.tv
print(json.dumps(dict(arms=result,checks=len(errors),max_residual=max(errors),
    holder_mass=mass,pointer_xu_difference=h,bin_probability_given_survival=[orient_prob(joint),orient_prob(reverse)],
    next_weak_tv_given_survival=tv/mass,token_read_tv_per_input=record_tv,
    full_ray_tv_per_input=prior.tv),indent=2))
