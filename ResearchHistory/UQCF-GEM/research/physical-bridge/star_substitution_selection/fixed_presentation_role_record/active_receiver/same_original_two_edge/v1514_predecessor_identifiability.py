"""Operation identifiability controls for the pinned v15.14 archive."""
from dataclasses import replace
import hashlib
from itertools import product
import json
from pathlib import Path
import sys
import numpy as np

ROOT = next(p for p in Path(__file__).resolve().parents
            if (p/"demos/v15.14-record-dependencies/adaptive.py").is_file())
ARCH = ROOT/"demos/v15.14-record-dependencies"
for file, oid in (("adaptive.py","44a87e4cc5bcf531ef7798aadab5d9dbba3482cb"),
                  ("vendor/v1513.py","95d0303d617422d74e61ae017f0354233ec9454b")):
    raw = (ARCH/file).read_bytes()
    assert hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\0"+raw).hexdigest() == oid
sys.path.insert(0,str(ARCH))
import adaptive as m

I = np.eye(16)
def blocks(r):
    return r.reshape(4,4,4,4).transpose(0,2,1,3).reshape(16,16)

def b_state(r):
    return np.trace(r.reshape(4,4,4,4),axis1=0,axis2=2)

def a_operator(k):
    return np.einsum("ibjb->ij",k.reshape(4,4,4,4))/4

def close(a,b):
    assert np.max(np.abs(a-b)) < 2e-11

def rounded(x):
    return round(float(x),12)

def trace_driver(schedule,bits):
    passed=[]
    returned=[]
    read_bits=[]
    def watch(frame,event,value):
        if frame.f_code is m.advance.__code__:
            if event=="call":
                f=frame.f_locals
                passed.append((f["frame"],f["event"],f["outcome"]))
            elif event=="return":
                returned.append(value)
        elif frame.f_code is m.instrument.__code__ and event=="call":
            f=frame.f_locals
            if f["event"]=="B2":
                read_bits.append(f["realized_reads"]["A1"])
    prev=sys.getprofile()
    sys.setprofile(watch)
    try:
        frames=m.run(schedule,"".join(map(str,bits)))
    finally:
        sys.setprofile(prev)
    assert len(passed)==len(returned)==4 and read_bits==[bits[0]]
    for i,(state,event,bit) in enumerate(passed):
        assert state is frames[i] and returned[i] is frames[i+1]
        assert event==schedule[i] and bit==bits[m.EVENTS.index(event)]
        assert dict(returned[i].records)[event]==bit
    return frames

def run():
    start = m.start()
    before = [start]+[m.advance(start,"B1",bit) for bit in (0,1)]
    rows = []
    for old in before:
        branches=[m.advance(old,"A1",bit) for bit in (0,1)]
        weights=[f.conditional_weight for f in branches]
        assert min(weights)>0 and abs(sum(weights)-1)<1e-12
        sigma=[b_state(f.rho)*w for f,w in zip(branches,weights)]
        close(sigma[0]+sigma[1],b_state(old.rho))
        error=(1-np.abs(np.linalg.eigvalsh(sigma[0]-sigma[1])).sum())/2
        assert 0 < error < .5
        rows.append(dict(prior=old.records,weights=list(map(rounded,weights)),
                         receiver_min_single_copy_error=rounded(error)))
    receiver_bounds=[]
    for b1 in (0,1):
        inputs=[]
        outputs=[]
        for a1 in (0,1):
            early=m.advance(m.advance(start,"A1",a1),"B1",b1)
            late=m.advance(m.advance(start,"B1",b1),"A1",a1)
            close(early.rho,late.rho);close(early.tau,late.tau)
            inputs.append(b_state(late.rho))
            zero=m.advance(late,"B2",0)
            close(zero.conditional_weight,m.advance(early,"B2",0).conditional_weight)
            close(zero.conditional_weight+m.advance(late,"B2",1).conditional_weight,1)
            outputs.append(zero.conditional_weight)
        # A common effect attaining the input probability-gap upper bound.
        vals,vectors=np.linalg.eigh(inputs[1]-inputs[0])
        positive=vectors[:,vals>1e-12]
        effect=positive@positive.conj().T
        limit=m.base.distance(*inputs)
        close(np.trace(effect@(inputs[1]-inputs[0])).real,limit)
        gap=abs(outputs[1]-outputs[0])
        assert gap>limit+0.4
        receiver_bounds.append(dict(B1=b1,stock_B2_zero=list(map(rounded,outputs)),
            receiver_only_max_gap=rounded(limit),stock_gap=rounded(gap),
            worst_arm_absolute_error_lower_bound=rounded((gap-limit)/2)))
    R=blocks(start.rho)
    singular=np.linalg.svd(R,compute_uv=False)
    assert singular[-1]>.01
    original=[]
    local_control=[]
    for bit in (0,1):
        k=m.base.projector(0,bit)@m.instrument("A1",{})
        ka=a_operator(k)
        close(np.kron(ka,np.eye(4)),k)
        f=m.advance(start,"A1",bit)
        # Joint labelled subnormalized output reconstructs all matrix-unit images.
        S=np.linalg.solve(R.T,blocks(f.tau).T).T
        close(S,np.kron(ka,ka.conj()))
        # B-only labelled output reconstructs the effect, not the update on A.
        effect=np.linalg.solve(R.T,b_state(f.tau).reshape(-1)).reshape(4,4).T
        close(effect,ka.conj().T@ka)
        alternative=m.base.tensor_word("IXII")@k
        out=alternative@start.rho@alternative.conj().T
        close(b_state(out),b_state(f.tau))
        distance=m.base.distance(out/f.mass,f.rho)
        assert distance>.05
        local_control.append(rounded(distance))
        original.append(k)

    # Reflect in a direction orthogonal to the exceptional pure component of
    # each prior. Inside B1=0 the two B1-sector projectors are scalar.
    psi=np.linalg.eigh(start.rho)[1][:,-1]
    qb=m.base.projector(2,0)
    xi=qb@m.base.event_unitary("B1")@psi
    cols=np.column_stack((qb@psi,xi))
    span=np.linalg.pinv(cols)
    complement=qb-cols@span
    eta=complement[:,np.argmax(np.linalg.norm(complement,axis=0))]
    eta=eta/np.linalg.norm(eta)
    W=I-2*np.outer(eta,eta.conj())
    close(W@W,I)
    for frame in before:
        close(W@frame.rho@W.conj().T,frame.rho)
        close(W@frame.tau@W.conj().T,frame.tau)
    E=original[0].conj().T@original[0]
    difference=W.conj().T@E@W-E
    vals,vecs=np.linalg.eigh(difference)
    witness=vecs[:,np.argmax(abs(vals))]
    probe_gap=abs(np.linalg.norm(original[0]@W@witness)**2-np.linalg.norm(original[0]@witness)**2)
    assert probe_gap>.05
    runs=0
    for schedule in m.schedules():
        for bits in product((0,1),repeat=4):
            reference=trace_driver(schedule,bits)
            f=start
            for e,honest in zip(schedule,reference[1:]):
                if e=="A1":
                    f=replace(f,rho=m._frozen(W@f.rho@W.conj().T),
                              tau=m._frozen(W@f.tau@W.conj().T))
                f=m.advance(f,e,bits[m.EVENTS.index(e)])
                assert (f.records,f.event,f.control_bit)==(honest.records,honest.event,honest.control_bit)
                close(f.rho,honest.rho);close(f.tau,honest.tau)
                close(f.mass,honest.mass);close(f.conditional_weight,honest.conditional_weight)
            runs+=1
    assert runs==80
    return dict(predecessors=rows,receiver_only_test=receiver_bounds,
                input_coefficient_rank=int(np.linalg.matrix_rank(R)),
                smallest_singular_value=rounded(singular[-1]),
                labeled_B_only_local_alternative_joint_distances=local_control,
                indistinguishable_complete_runs=runs,matched_successor_snapshots=runs*4,
                joint_alternative_probe_probability_gap=rounded(probe_gap))

if __name__=="__main__":
    print(json.dumps(run(),indent=2))
