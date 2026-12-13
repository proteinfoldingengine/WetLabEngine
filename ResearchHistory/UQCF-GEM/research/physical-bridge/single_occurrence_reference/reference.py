"""Replay the single-occurrence reference tests with the frozen PR 358 writer."""
import contextlib
import hashlib
import io
import json
import sys
from collections import Counter
from pathlib import Path

import numpy as np

source = Path(__file__).resolve().parents[1] / "joint_opening_continuation"
raw = (source / "paired.py").read_bytes()
blob = hashlib.sha1(f"blob {len(raw)}\0".encode() + raw).hexdigest()
assert blob == "22344bc87078f992bade8ed5ead9e297a0d144b9"
sys.path.insert(0, str(source))
with contextlib.redirect_stdout(io.StringIO()):
    import paired as stock

counts = Counter()
errors = []
rng = np.random.default_rng(358284)


def check(name, actual, expected):
    residual = float(np.linalg.norm(np.asarray(actual) - np.asarray(expected)))
    assert residual < 1e-10, (name, residual)
    errors.append(residual)
    counts[name] += 1


def trace_distance(first, second):
    return float(np.abs(np.linalg.eigvalsh(first-second)).sum()/2)


def projected(matrix, left, right):
    return np.vdot(left, matrix @ right)


def normalized(vector):
    return vector / np.linalg.norm(vector)


identity = np.eye(3, dtype=complex)
z, x, u = identity
plane = identity - stock.pr(z)
chi = np.sqrt([3,2,6])/np.sqrt(11)
rho = plane @ (identity-stock.pr(chi)) @ plane
rho /= np.trace(rho)
writer = stock.writer(.5)
angles = np.arange(32)*2*np.pi/32
scalar = stock.op(identity/np.sqrt(3))
_, _, guard = stock.exchanged(x,u,z)


def harmonics(a, b, fixed):
    first = stock.op(stock.ket(b,a))
    second = stock.op(stock.ket(a,b))
    left, right = np.kron(first,b), np.kron(second,a)
    anchor = np.kron(scalar,fixed)
    original, requested, constant = [], [], []
    for angle in angles:
        ray = (a+np.exp(1j*angle)*b)/np.sqrt(2)
        density, _, pair = stock.pair(rho,ray,.5,writer)
        component = density*projected(pair,left,right)
        original.append(component)
        requested.append(component * projected(stock.pr(ray),b,a))
        constant.append(density*projected(pair,anchor,anchor))
    original, requested = (np.fft.fft(data)/len(data) for data in (original,requested))
    coherence = projected(rho,a,b)
    check("original_fourth",original[4],coherence/24)
    check("second_operand_fifth",requested[5],coherence/48)
    check("original_high_modes",original[5:-4],0)
    check("constant_anchor",constant,np.full(len(angles),projected(rho,fixed,fixed)/18))
    check("constant_reference",.4*original[5],0)
    return float(abs(requested[5]))


a = normalized(x+z)
fixed = normalized(x-z)
fifth = harmonics(a,u,fixed)
for _ in range(8):
    axes = np.linalg.qr(rng.normal(size=(3,3))+1j*rng.normal(size=(3,3)))[0]
    harmonics(*axes.T)

# Check the bandwidth directly on a modified upstream state and decoder.
upstream = normalized(rng.normal(size=54)+1j*rng.normal(size=54)).reshape(9,6)
downstream = normalized(rng.normal(size=54)+1j*rng.normal(size=54)).reshape(9,6)
probs = []
for angle in angles:
    ray = (a+np.exp(1j*angle)*u)/np.sqrt(2)
    amplitude = np.vdot(downstream,3*stock.pr(stock.token(ray))@upstream)
    probs.append(abs(amplitude)**2)
check("one_selected_slot",np.fft.fft(probs)[5:-4]/len(probs),0)

# Reference R is initially I/3. Factor order for the swap is A,B,R.
# Stock.op writes operator vectors in a Hermitian basis in the archived writer.
conversion = stock.F.reshape(9,9).T
check("basis_isometry",conversion.conj().T@conversion,np.eye(9))
swap = np.eye(9).reshape(3,3,3,3).transpose(1,0,2,3).reshape(9,9)
rotation = np.kron(conversion,np.eye(3))
original_guard = stock.pr(guard)
composed_guard = rotation@original_guard@rotation.conj().T
disturbance = (55+15*np.sqrt(17))/162
swap_examples = {}
for strength in (0.,.1,.5,1.):
    unitary = np.kron(identity,np.sqrt(1-strength)*np.eye(9)+1j*np.sqrt(strength)*swap)
    refs = []
    for label,ray in (("quiet_z",z),("quiet_x",x),("opening",normalized(x+z)),
                      ("complex",normalized(x+u+1j*z))):
        _, carrier, pair = stock.pair(rho,ray,.5,writer)
        token = stock.pr(conversion@stock.token(ray))
        check("intact_pair",rotation@pair@rotation.conj().T,np.kron(token,carrier))
        out = unitary@np.kron(token,identity/3)@unitary.conj().T
        out = out.reshape(9,3,9,3)
        retained = np.einsum("ikjk->ij",out)
        ref = np.einsum("ikil->kl",out)
        marg_a = np.einsum("ikjk->ij",token.reshape(3,3,3,3))
        check("retained_channel",retained,(1-strength)*token+strength*np.kron(marg_a,identity/3))
        check("reference_channel",ref,(1-8*strength/9)*identity/3+8*strength*stock.pr(ray.conj())/9)
        check("disturbance",trace_distance(token,retained),strength*disturbance)
        click = np.trace(composed_guard@np.kron(retained,carrier)).real
        if label == "quiet_z":
            check("quiet_false_positive",click,strength*125/2268)
            swap_examples[str(strength)] = float(click)
        if label in ("quiet_z","quiet_x"):
            refs.append(ref)
    check("reference_distance",trace_distance(*refs),8*strength/9)

# Retain a purification of the original mixed state, with an explicit prior tag.
# Columns of preparation are carrier vectors for the two tag values.
values, vectors = np.linalg.eigh(rho)
preparation = vectors[:,1:]*np.sqrt(values[1:])
check("prior_marginal",preparation@preparation.conj().T,rho)


def tag_state(ray):
    k = stock.W.kraus(stock.pr(ray),.5)
    conditional = k@preparation
    density = np.linalg.norm(conditional)**2
    reference = conditional.T@conditional.conj()/density
    weight, _, pair = stock.pair(rho,ray,.5,writer)
    selector = 3*np.kron(stock.pr(stock.token(ray)),identity)@writer
    actual = selector@preparation
    check("conditional_tag",actual.T@actual.conj()/weight,reference)
    check("pair_with_prior_tag",actual@actual.conj().T/weight,pair)
    return density,reference


d_z,tag_z = tag_state(z)
d_x,tag_x = tag_state(x)
d_f,tag_f = tag_state(normalized(x+z))
check("focus_mixture",tag_f,(41*tag_x+14*tag_z)/55)
for _ in range(64):
    ray = normalized(rng.normal(size=3)+1j*rng.normal(size=3))
    projected_ray = plane@ray
    t = np.linalg.norm(projected_ray)**2
    d_q,tag_q = tag_state(ray)
    d_v,tag_v = tag_state(normalized(projected_ray))
    check("convex_posterior",d_q*tag_q,t*d_v*tag_v+(1-t)*d_z*tag_z)
    check("convex_weights",d_q,t*d_v+(1-t)*d_z)
print(json.dumps(dict(source_blob=blob,counts=dict(counts),max_residual=max(errors),
                      fifth_harmonic=fifth,quiet_guard_probability=swap_examples,
                      full_swap_pair_distance=disturbance,
                      focus_tag_shift=trace_distance(tag_f,tag_z),
                      inherited_replay_max_residual=max(stock.residual.values())),
                 sort_keys=True,indent=2))
