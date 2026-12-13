"""Test the receiver effect forced by the quiet examples and full loss precursor."""
import contextlib
import io
import json
import numpy as np

with contextlib.redirect_stdout(io.StringIO()):
    import receiver as model

eye = model.eye
z,x,u = eye
dag,proj,act = model.dag,model.proj,model.act
kron = np.kron
source = model.source
errors = []
checks = 0
rng = np.random.default_rng(366365)


def check(actual,expected):
    global checks
    err=float(np.linalg.norm(np.asarray(actual)-np.asarray(expected)))
    assert err<1e-10,err
    errors.append(err)
    checks+=1


def basis_of(projector):
    values,vectors=np.linalg.eigh(projector)
    return vectors[:,values>.5]


def random_rotation(n):
    return np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))[0]


bright=kron(eye,proj(u))
dark=np.eye(9)-bright
change=model.controlled([eye,model.move(model.d,x),model.move(model.d,x)])
calibrated=change@model.routes["archived"]
encoded=source.raw_blocks.reshape(9,2)
target=source.settled_blocks.reshape(9,2)
check(calibrated@encoded,target)
for label,n in zip(eye,source.rays):
    check(calibrated@kron(label,n),kron(label,z))
quiet6=model.quiet_proj+proj(kron(z,x))
must_bright=np.eye(9)-quiet6
check(dag(calibrated)@bright@calibrated,must_bright)
check(must_bright@encoded,0)
check(np.linalg.matrix_rank(np.column_stack((basis_of(model.quiet_proj),encoded)),tol=1e-10),6)

# A finite experimental set suffices to span all six quiet directions.
precursor=encoded@dag(encoded)/2
raw=model.raw
certificates=[precursor]
for ray in (x,(x+u)/np.sqrt(2),(u+z)/np.sqrt(2)):
    local=kron(model.stock.W.kraus(proj(ray),.5),eye)
    sample=act(local,raw)
    certificates.append(sample/np.trace(sample))
gram=sum(certificates)
eigen=np.linalg.eigvalsh(gram)
check(eigen[:3],0)
assert eigen[3]>.001
check(basis_of(quiet6)@dag(basis_of(quiet6)),np.eye(9)-must_bright)
dark_frame,bright_frame=basis_of(dark),basis_of(bright)
transforms=[]
for _ in range(10):
    # Arbitrary rotations within the old-output dark/bright sectors mix labels.
    arbitrary=dark_frame@random_rotation(6)@dag(dark_frame)+bright_frame@random_rotation(3)@dag(bright_frame)
    transforms.append(arbitrary@calibrated)
effects=[dag(unitary)@bright@unitary for unitary in transforms]
for effect in effects:
    check(effect,must_bright)
    check(np.trace(effect@gram),0)
    check(np.trace(effect),3)
check(sum(effects)/len(effects),must_bright)
assert np.linalg.norm(transforms[0]@kron(proj(z),eye)-kron(proj(z),eye)@transforms[0])>.1

# Trace-preserving loss of just one bright input to a bath. It fixes every
# originally calibrated encoded state and saturates the trace-deficit bound.
erased=kron(z,u)
reset=kron(z,z)
project=proj(erased)
table={}
for fraction in (0.,.1,.5,1.):
    l0=(np.eye(9)-(1-np.sqrt(1-fraction))*project)@calibrated
    l1=np.sqrt(fraction)*np.outer(reset,erased.conj())@calibrated
    check(dag(l0)@l0+dag(l1)@l1,np.eye(9))
    check(l0@encoded,target)
    check(l1@encoded,0)
    effect=dag(l0)@bright@l0+dag(l1)@bright@l1
    check(np.trace(effect),3-fraction)
    check(effect,must_bright-fraction*project)
    np.testing.assert_array_less(-1e-10,np.linalg.eigvalsh(effect-(1-fraction)*must_bright)+1e-15)
    for label,q in model.rays:
        local=kron(model.stock.W.kraus(proj(q),.5),eye)
        after=act(local,raw)
        after/=np.trace(after)
        p= np.trace(effect@after).real/3
        check(p,(1-fraction)*np.trace(must_bright@after).real/3)
        if label=="focus":
            check(p,(1-fraction)/110)
            table[str(fraction)]=float(p)
        rev=act(local,act(l0,raw)+act(l1,raw))
        check(np.trace(bright@rev),0)

writer=kron(model.stock.writer(.5),eye)
unread=np.einsum("aiaj->ij",act(writer,raw).reshape(9,9,9,9))
local_state=model.old(act(calibrated,unread))
check(model.weights(local_state)[2],1/336)
model.first_hit_history(local_state)
for q in (x,(x+z)/np.sqrt(2),(x+u)/np.sqrt(2)):
    local=kron(model.stock.W.kraus(proj(q),.5),eye)
    after=act(local,raw)
    output=model.old(act(calibrated,after))/np.trace(after)
    if abs(q[0])>.1:
        check(model.weights(output)[2],1/110)
        check(output[2,2]*3/5,9/550)
        check(model.weights(act(model.legs[2],output))/model.weights(output)[2],
              np.array([36,18,12,25,17])/108)
    else:
        check(model.weights(output)[2],0)
print(json.dumps(dict(checks=checks,max_residual=max(errors),
                      certificate_positive_eigenvalues=eigen[3:].tolist(),
                      erasure_focus_first_hit=table,
                      label_mixing_unitaries=len(transforms),
                      unread_first_hit=model.weights(local_state)[2],
                      inherited_transfer_residual=float(np.linalg.norm(calibrated@encoded-target))),
                 indent=2,sort_keys=True))
