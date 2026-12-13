"""Receiver-local closure outcomes after the raw loss pair, with both read orders."""
import contextlib
import hashlib
import io
import json
import sys
from collections import Counter
from pathlib import Path

import numpy as np

root = Path(__file__).resolve().parents[1]
geometry_path = root/"successor_coordinate_consumption"/"event_geometry.py"
raw = geometry_path.read_bytes()
assert hashlib.sha1(f"blob {len(raw)}\0".encode()+raw).hexdigest() == "c1dd465dcf8e7cb9f4dacc4c3e7a798ae870185f"
sys.path.insert(0,str(geometry_path.parent))
sys.path.insert(0,str(root/"single_occurrence_reference"))
import event_geometry as geometry
with contextlib.redirect_stdout(io.StringIO()):
    import upstream as source

counts = Counter()
errors = []
rng = np.random.default_rng(365366)
stock = source.stock
dag = source.adjoint
proj = stock.pr
eye = source.eye
z,x,u = eye
p0,p1,p2 = source.p0,source.p1,source.p2
d = (x+u)/np.sqrt(2)
n1,n2,n0 = source.rays
legs = (eye-p0,(eye-p1)@p0,(eye-p2)@p1@p0,(eye-p0)@p2@p1@p0,
        source.consumer.full_qutrit_closure_amplitude())


def check(label, actual, expected):
    error = float(np.linalg.norm(np.asarray(actual)-np.asarray(expected)))
    assert error<1e-10, (label,error)
    counts[label]+=1
    errors.append(error)


def move(a,b):
    return geometry.canonical_transport(proj(a),proj(b))


def controlled(blocks):
    unitary = sum(np.kron(proj(label),block) for label,block in zip(eye,blocks))
    check("unitary",dag(unitary)@unitary,np.eye(9))
    return unitary


def act(operator,state):
    return operator@state@dag(operator)


def old(state):
    return np.einsum("aiaj->ij",state.reshape(3,3,3,3))


def pointer(state):
    return np.einsum("aibi->ab",state.reshape(3,3,3,3))


def weights(state):
    return np.array([np.trace(act(l,state)).real for l in legs])


def prepare(blocks,prior):
    encoding = np.kron(p0,eye)@blocks.reshape(9,2)
    state=act(encoding,prior)
    return state/np.trace(state)


check("complete_instrument",sum(dag(k)@k for k in legs),eye)
check("native_receiver_effect",dag(legs[2])@legs[2],proj(u)/3)
check("second_outcomes",weights(proj(n2)),np.array([36,18,12,25,17])/108)
routes = dict(archived=controlled([move(n1,n0),move(n2,n0),eye]),
              partial=controlled([eye,move(d,x),move(d,x)]),
              optimal=controlled([move(d,u),move(d,x),move(d,x)]),
              idle=controlled([move(d,x)]*3))

rays=[("focus",(x+z)/np.sqrt(2)),("quiet_inside",(x+u)/np.sqrt(2)),
      ("quiet_perp",(z+u)/np.sqrt(2))]
for axis in eye:
    rays.append(("coordinate",axis))
for _ in range(32):
    ray=rng.normal(size=3)+1j*rng.normal(size=3)
    for label,mask in (("generic",z+x+u),("inside",x+u),("perp",z+u)):
        rays.append((label,stock.unit(ray*mask)))

# Build the entire quiet span independently on the two-dimensional input support.
quiet_columns=[]
active_columns=[]
for _,q in rays:
    k=stock.W.kraus(proj(q),.5)
    words=[np.kron(k@x,n2),np.kron(k@u,n0)]
    active_columns.extend(words)
    if abs(q[0]*q[1])<1e-12:
        quiet_columns.extend(words)
quiet=np.stack(quiet_columns,axis=1)
check("quiet_rank",np.linalg.matrix_rank(quiet,tol=1e-10),5)
check("active_rank",np.linalg.matrix_rank(np.stack(active_columns,axis=1),tol=1e-10),6)
check("witness_orthogonal",np.kron(z,d).conj()@quiet,0)
q_basis=np.linalg.svd(quiet,full_matrices=False)[0][:,:5]
quiet_proj=q_basis@dag(q_basis)
check("occupied_span",quiet_proj+proj(np.kron(z,d)),np.kron(eye,proj(n0)+proj(d)))


def first_hit_history(state):
    w=state[2,2].real
    still=state.copy()
    total=0.
    for j in range(16):
        born=weights(still)
        check("first_hit_depth",born[2],w/3*(4/9)**j)
        total+=born[2]
        still=sum(act(k,still) for i,k in enumerate(legs) if i!=2)
    check("trace_balance",total+np.trace(still),1)
    check("first_hit_total",total,w*3/5*(1-(4/9)**16))


def compare(name,state):
    w=pointer(state)[1,1].real
    answer={}
    for label,q in rays:
        local=np.kron(stock.W.kraus(proj(q),.5),eye)
        post=act(local,state)
        density=np.trace(post).real
        post/=density
        z_amp,x_amp,u_amp=abs(q)**2
        isolated=w*x_amp*z_amp/(3*density)
        for route,mixer in routes.items():
            output=old(act(mixer,post))
            hits=weights(output)
            check("all_outcomes",sum(hits),1.)
            check("local_effect",hits[2],output[2,2].real/3)
            # Reverse the same calls and keep the same primary selected outcome.
            rev=old(act(local,act(mixer,state)))
            if name!="settled" or route!="archived":
                check("reverse_local_dark",weights(rev)[2],0)
            if name!="settled":
                target=dict(optimal=isolated,partial=isolated/2,idle=0.,
                            archived=(w*x_amp*z_amp+x_amp*u_amp)/(6*density))[route]
                check("conditional_formula",output[2,2],target)
                check("quiet_bound",np.trace(post@(np.eye(9)-quiet_proj)),isolated)
            if label in ("focus","quiet_inside","quiet_perp"):
                first_hit_history(output)
                answer.setdefault(label,{})[route]=float(hits[2])
    # No resolved ray anywhere in this calculation: apply the original stacked
    # isometry on the loss pointer and trace only its new nine-dimensional record.
    writer=np.kron(stock.writer(.5),eye)
    joint=act(writer,state).reshape(9,9,9,9)
    unread=np.einsum("aiaj->ij",joint)
    check("unread_map",unread,7*state/8+np.kron(eye/3,old(state))/8)
    answer["unread"]={}
    for route,mixer in routes.items():
        output=old(act(mixer,unread))
        hit=weights(output)[2]
        if name!="settled":
            expected=dict(optimal=w/108,partial=w/216,idle=0.,archived=(w+1)/216)[route]
            check("unread_formula",hit,expected)
        baseline=weights(old(act(mixer,state)))[2]
        if name=="settled" and route=="archived":
            check("transport_twice_baseline",baseline,w/9)
        else:
            check("no_weak_call",baseline,0)
        first_hit_history(output)
        answer["unread"][route]=float(hit)
    return answer


raw=prepare(source.raw_blocks,np.eye(2)/2)
result={name:compare(name,state) for name,state in (
    ("original",raw),("adjusted",prepare(source.raw_blocks,source.altered)),
    ("settled",prepare(source.settled_blocks,np.eye(2)/2)))}
check("focus_sharp",result["original"]["focus"]["optimal"],1/55)
check("focus_archived",result["original"]["focus"]["archived"],1/110)
check("archived_false_click",result["original"]["quiet_inside"]["archived"],7/522)
check("unread_sharp",result["original"]["unread"]["optimal"],1/168)

# Breaking the two-system association before the coupling leaves the marginal
# readings intact and causes false activity on a quiet ray.
q=(u+z)/np.sqrt(2)
local=np.kron(stock.W.kraus(proj(q),.5),eye)
selected=act(local,raw)
selected/=np.trace(selected)
independent=np.kron(pointer(selected),old(selected))
false_hit=weights(old(act(routes["optimal"],independent)))[2]
assert false_hit>0
print(json.dumps(dict(results=result,mispaired_quiet=float(false_hit),counts=dict(counts),
                      max_residual=max(errors),source_replay_residual=max(source.errors)),
                 indent=2,sort_keys=True))
