"""Exact receiver-effect and second-round controls for the archived absorber."""
import contextlib
import io
import json
import numpy as np

with contextlib.redirect_stdout(io.StringIO()):
    import two_rounds as study

m = study.m
consumer = m.source.consumer
errors = []
rng = np.random.default_rng(3651044)
case_count=0


def check(actual,expected):
    err=float(np.linalg.norm(np.asarray(actual)-np.asarray(expected)))
    assert err<1e-10, err
    errors.append(err)


def trial(contraction):
    local = consumer.qutrit_absorbing_channel_kraus(contraction)
    ops = [np.kron(m.eye,k)@study.unitary for k in local]
    check(sum(m.dag(k)@k for k in ops),study.full)
    new_effect=sum(m.dag(k)@study.bright@k for k in ops)
    before=study.channel(ops,study.quiet[1])
    check(study.click(before),0)
    after=study.channel(study.legs,before)
    false=study.click(study.channel(ops,after))
    opening=study.click(study.channel(ops,study.conditions["opening_focus"]))
    return new_effect,false,opening


for magnitude in (0.,.01,.2,.5,.75,1.):
    for _ in range(8):
        alpha=magnitude*np.exp(2j*np.pi*rng.random())
        phase=np.exp(2j*np.pi*rng.random())
        effect,false,opening=trial(np.diag([alpha,phase]))
        check(effect,study.previous.must_bright)
        check(false,abs(alpha)**2*7/1044)
        check(opening,1/110)
        case_count+=1
# The rank-one active projector is recovered from the actual K2 effect.
restricted = m.dag(m.source.logical)@m.dag(m.legs[2])@m.legs[2]@m.source.logical
forced = restricted/np.trace(restricted)
check(forced,np.diag([0,1]))
configured=consumer.qutrit_absorbing_channel_kraus(forced)
check(len(configured),2)
reset_choi=m.stock.A.choi_from_kraus(list(configured))
check(reset_choi,m.stock.A.choi_from_kraus(
    [m.eye-m.proj(m.x),np.outer(m.z,m.x.conj())]))
archive=consumer.closure_contraction()
effect,false,opening=trial(archive)
check(effect,(4/9)*study.previous.must_bright)
check(false,7/9396)
check(opening,4/(9*110))

# Introduce a pure environment only as a diagnostic of recoverability.
e0,e1=np.eye(2)
vac=np.kron(m.eye,e0[:,None])
incoming=np.kron(m.x,e0)
outgoing=np.kron(m.z,e1)
swap=np.eye(6)-m.proj(incoming)-m.proj(outgoing)+np.outer(incoming,outgoing)+np.outer(outgoing,incoming)
check(m.dag(swap)@swap,np.eye(6))
check(swap@vac@ m.z,np.kron(m.z,e0))
check(swap@vac@ m.x,np.kron(m.z,e1))
check(swap@vac@ m.u,np.kron(m.u,e0))
for _ in range(24):
    h=rng.normal(size=(3,3))+1j*rng.normal(size=(3,3))
    rho=h@m.dag(h);rho/=np.trace(rho)
    joint=m.act(swap@vac,rho)
    reduced=np.einsum("aibi->ab",joint.reshape(3,2,3,2))
    check(reduced,consumer.apply_channel(configured,rho))
    check(m.act(m.dag(vac)@m.dag(swap),joint),rho)
print(json.dumps(dict(configurations=case_count,checks=len(errors),max_residual=max(errors),
    archive_focus=float(opening),archive_quiet_second=float(false),
    clean_environment_reversals=24),sort_keys=True,indent=2))
