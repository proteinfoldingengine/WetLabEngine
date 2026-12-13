"""Test rank opening on the two existing outputs of the normalized loss branch."""
import contextlib
import io
import json
from collections import Counter
import numpy as np

with contextlib.redirect_stdout(io.StringIO()):
    import upstream as prep

counts = Counter()
errors = []
rng = np.random.default_rng(355358)
stock = prep.stock
eye = prep.eye
z, x, u = eye
first_label = stock.pr(z)
target = eye-stock.pr(x)
closure = prep.consumer.full_qutrit_closure_amplitude()
old_reader = {"p0":prep.p0, "closure":closure}


def check(label, actual, expected):
    err = float(np.linalg.norm(actual-expected))
    assert err < 1e-10, (label,err)
    errors.append(err)
    counts[label] += 1


def mass(operator, state):
    return float(np.trace(operator@state@operator.conj().T).real)


def run(name, blocks, prior):
    # The original P0 condition leaves label coordinates x,u.
    encoding = np.kron(prep.p0,eye)@blocks.reshape(9,2)
    state = encoding@prior@encoding.conj().T
    state /= np.trace(state)
    settled = name == "transported"
    raw_pointer = np.einsum("aibi->ab",state.reshape(3,3,3,3))
    check("initial_label",mass(np.kron(first_label,eye),state),0.)
    focus = (x+z)/np.sqrt(2)
    blind = (u+z)/np.sqrt(2)
    rays = [focus,blind,x,u,z,(x+u)/np.sqrt(2)]
    for _ in range(16):
        coeff = rng.normal(size=3)+1j*rng.normal(size=3)
        for vec in (coeff,coeff*(x+u),coeff*(u+z)):
            rays.append(vec/np.linalg.norm(vec))
    result = {}
    for index,q in enumerate(rays):
        k = stock.W.kraus(stock.pr(q),.5)
        local = np.kron(k,eye)
        post = local@state@local.conj().T
        density = np.trace(post).real
        post /= density
        # Independently rebuild the selected joint state using the original
        # minimally dilated writer and its supplied pointer selection, then trace the token.
        selected = 3*np.kron(stock.pr(stock.token(q)),eye)@prep.basis
        lifted = np.kron(selected,eye)@state@np.kron(selected,eye).conj().T
        check("same_selected_pair",np.einsum("aiaj->ij",lifted.reshape(9,9,9,9))/density,post)
        rank = np.linalg.matrix_rank(target@k@prep.logical,tol=1e-10)
        opening = abs(np.vdot(x,q)*np.vdot(z,q)) > 1e-10
        check("stock_rank",rank,1+int(opening))
        label_weight = mass(np.kron(first_label,eye),post)
        values = {}
        for key,reader in old_reader.items():
            comparison = np.kron(first_label,reader)
            joint = mass(comparison,post)
            old_weight = mass(np.kron(eye,reader),post)
            factor = 0. if settled else np.linalg.norm(reader@prep.rays[1])**2
            predicted = .5*abs(np.vdot(x,q)*np.vdot(z,q))**2*raw_pointer[1,1].real*factor/density
            check("joint_"+key,joint,predicted)
            check("reversed_"+key,mass(np.kron(first_label@k,eye)@np.kron(eye,reader),state)/density,joint)
            if not settled:
                check("detects_opening_"+key,int(joint>1e-14),int(opening))
            values[key]=joint
            values[key+"_independent"]=label_weight*old_weight
        if index==0:
            check("focus_p0",values["p0"],0. if settled else 3/55)
            check("focus_closure",values["closure"],0. if settled else 17/1320)
            result["focus"]=values
        if index==1:
            if not settled:
                assert values["p0_independent"]>1e-4 and values["closure_independent"]>1e-4
            result["quiet_independent_control"]=values
    return result


cases={name:run(name,blocks,prior) for name,blocks,prior in (
    ("original_raw",prep.raw_blocks,np.eye(2)/2),
    ("altered_raw",prep.raw_blocks,prep.altered),
    ("transported",prep.settled_blocks,np.eye(2)/2))}
print(json.dumps(dict(cases=cases,counts=dict(counts),max_residual=max(errors)),
                 indent=2,sort_keys=True))
