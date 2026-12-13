"""Replay two coupling/receiver rounds with exactly one initial weak occurrence."""
import contextlib
import hashlib
import io
import json
import sys
from collections import Counter
from pathlib import Path

import numpy as np

root = Path(__file__).resolve().parents[1]
module_dir = root / "native_closure_entry"
raw = (module_dir / "calibration.py").read_bytes()
assert hashlib.sha1(f"blob {len(raw)}\0".encode() + raw).hexdigest() == "0ebeedaed2518b6fd6ef9f7f57286eceaa483484"
sys.path.insert(0, str(module_dir))
with contextlib.redirect_stdout(io.StringIO()):
    import calibration as previous

m = previous.model
eye, z, x, u = m.eye, m.z, m.x, m.u
unitary, dark, bright = previous.calibrated, previous.dark, previous.bright
full = np.eye(9)
zero = np.zeros((9,9), dtype=complex)
legs = [np.kron(eye, k) for k in m.legs]
counts = Counter()
errors = []


def check(name,actual,expected):
    residual = float(np.linalg.norm(np.asarray(actual)-np.asarray(expected)))
    assert residual < 1e-10, (name,residual)
    counts[name] += 1
    errors.append(residual)


def channel(operators,state):
    return sum((m.act(k,state) for k in operators),zero.copy())


def click(state):
    return float(np.trace(m.act(legs[2],state)).real)


def posterior(q):
    local = np.kron(m.stock.W.kraus(m.proj(q),.5),eye)
    state = m.act(local,m.raw)
    return state/np.trace(state)


reset = [np.kron(eye,eye-m.proj(x))@unitary,
         np.kron(eye,np.outer(z,x.conj()))@unitary]
check("reset_tp",sum(m.dag(k)@k for k in reset),full)
check("reset_same_effect",sum(m.dag(k)@bright@k for k in reset),previous.must_bright)
check("reset_original",reset[0]@previous.encoded,previous.target)
check("reset_other_kraus",reset[1]@previous.encoded,0)
check("reset_kraus_rank",np.linalg.matrix_rank(np.stack(reset).reshape(2,-1)),2)
identity_row = (3*legs[0]+2*legs[1]+2*legs[3]+4*legs[4])/np.sqrt(33)
check("protected_identity",identity_row@dark,np.sqrt(3/11)*dark)

quiet = [posterior(q) for q in (x,(x+u)/np.sqrt(2),(u+z)/np.sqrt(2))]
avg = sum(quiet)/3
eigen = np.linalg.eigvalsh(avg)
check("rank5",eigen[:4],0)
mu = float(eigen[4])
assert mu > 0
p = previous.model.quiet_proj
other = full-p
check("angles",np.linalg.eigvalsh(other@dark@other),[0,0,0,0,0,0,.5,.5,1])

# All the following channels are silent on the quiet test inputs in round one.
# The 'optimal' route deliberately forgoes the full precursor calibration.
routes = [[unitary],[m.routes["optimal"]],[m.routes["partial"]]]
routes.extend([v] for v in previous.transforms)
routes.append([v/np.sqrt(len(previous.transforms)) for v in previous.transforms])
lower = mu/22
for ops in routes:
    y = channel(ops,p)
    check("unital",channel(ops,full),full)
    check("trace_five",np.trace(y),5)
    check("local_dark_image",dark@y@dark,y)
    effect = sum(m.dag(k)@bright@k for k in ops)
    assert np.trace(effect@y).real > .5-1e-10
    for state in quiet:
        check("first_silent",click(channel(ops,state)),0)
    after_one = channel(legs,channel(ops,avg))
    second_weight = click(channel(ops,after_one))
    assert second_weight >= lower-1e-10
    counts["uniform_second_bound"] += 1


def rounds(state,mode,depth=12):
    # Two classical alternatives store only whether the previous label returned
    # the anchor. For 'repeat' and 'reset' both streams use the same channel.
    ready,skip = state.copy(), zero.copy()
    hits=[]
    for index in range(depth):
        if mode=="repeat":
            contact=m.act(unitary,ready+skip)
        elif mode=="reset":
            contact=channel(reset,ready+skip)
        elif mode=="feedback":
            contact=m.act(unitary,ready)+skip
        else:
            contact=m.act(unitary,ready+skip) if index==0 else ready+skip
        branches=[m.act(k,contact) for k in legs]
        hits.append(float(np.trace(branches[2]).real))
        ready=branches[0]+branches[3]
        skip=branches[1]+branches[4]
        check("all_histories",np.trace(ready+skip)+sum(hits),1)
    return hits


out={}
conditions=dict(zip(("quiet_x","quiet_in_plane","quiet_perp"),quiet))
conditions["opening_focus"]=posterior((x+z)/np.sqrt(2))
paths={}
for name,state in conditions.items():
    hits={mode:rounds(state,mode) for mode in ("repeat","reset","feedback","once")}
    if name.startswith("quiet"):
        for mode in ("reset","feedback","once"):
            check("indefinite_control_prefix",hits[mode],0)
    initial = m.act(unitary,state)
    branches=[m.act(k,initial) for k in legs]
    next_weights=[click(m.act(unitary,branch)) for branch in branches]
    check("safe_anchor_paths",[next_weights[0],next_weights[3]],[0,0])
    check("second_first_hit",hits["repeat"][1],sum(next_weights[i] for i in (0,1,3,4)))
    check("feedback_first_hit_law",hits["feedback"],hits["once"])
    paths[name]=next_weights
    out[name]={mode:values[:3] for mode,values in hits.items()}

# A false second hit and a genuine first hit both leave the same local state.
first = m.act(legs[2],m.act(unitary,conditions["opening_focus"]))
quiet_index = int(np.argmax([out[name]["repeat"][1] for name in list(conditions)[:3]]))
selected = quiet[quiet_index]
second = m.act(legs[2],m.act(unitary,channel(legs,m.act(unitary,selected))))
for trial in (first,second):
    check("local_state_after_hit",m.old(trial)/np.trace(trial),m.proj(m.n2))
assert max(paths[q][1] for q in list(conditions)[:3])>1e-5
assert max(paths[q][4] for q in list(conditions)[:3])>1e-5
# Can the surviving pair itself recover the anchor-return bit on the quiet
# ensemble? Keep the actual outcome priors, including the three-source mixture.
first_mixture=m.act(unitary,avg)
by_label=[m.act(k,first_mixture) for k in legs]
returned=by_label[0]+by_label[3]
unsafe=by_label[1]+by_label[4]
check("anchor_record_quiet",np.trace(returned+unsafe),1)
check("return_support_rank",np.linalg.matrix_rank(returned,tol=1e-10),3)
check("unsafe_support_rank",np.linalg.matrix_rank(unsafe,tol=1e-10),6)
check("unsafe_dark_range",dark@unsafe@dark,unsafe)
check("return_in_unsafe_range",dark@returned@dark,returned)
helstrom_error=(1-np.sum(np.abs(np.linalg.eigvalsh(returned-unsafe))))/2
assert helstrom_error>0
# With orthogonal archived outcome labels, a fixed projector on labels 0,3
# implements this exact bit without preparing any new event-dependent state.
record=np.zeros((5,5),complex)
record[0,0]=record[3,3]=1
stack=np.vstack(legs)
selected_record=np.kron(record,full)@stack
after_selection=m.act(selected_record,first_mixture).reshape(5,9,5,9)
check("coarse_native_record",np.einsum("aiaj->ij",after_selection),returned)
check("quiet_in_plane_exact",out["quiet_in_plane"]["repeat"][1],7/1044)
check("quiet_average_exact",sum(out[n]["repeat"][1] for n in list(conditions)[:3])/3,7/3132)
# Include arbitrary complex quiet preparations for the feedback induction.
rng=np.random.default_rng(365284)
for _ in range(16):
    a=rng.normal(size=3)+1j*rng.normal(size=3)
    for mask in (x+u,u+z):
        state=posterior(m.stock.unit(a*mask))
        check("complex_quiet_feedback",rounds(state,"feedback",6),0)
        check("complex_quiet_reset",rounds(state,"reset",6),0)
print(json.dumps(dict(minimum_pair_error_for_anchor_record=float(helstrom_error),
    anchor_record_probability=float(np.trace(returned).real),checks=dict(counts),raw_quiet_mixture_minimum=mu,
    uniform_second_probability_lower_bound=lower,
    calibrated_average_second_probability=sum(out[n]["repeat"][1] for n in list(conditions)[:3])/3,
    first_hit_probabilities=out,second_hit_by_previous_outcome=paths,
    maximum_residual=max(errors)),indent=2,sort_keys=True))
