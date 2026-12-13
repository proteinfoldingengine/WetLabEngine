"""First and last record theorem. Execute as a separate replay."""
import hashlib
import itertools
import json
from collections import Counter
from pathlib import Path

import numpy as np

for filename, expected in [('weak_ray.py','1fb8d150a2e1373a094346dcceb8886e7b37ae65'),
                           ('atomic_actualization.py','3861dcad6b21d5f29a2888603fa94bb32e6d3c2c')]:
    data=Path(__file__).with_name(filename).read_bytes()
    assert hashlib.sha1(f'blob {len(data)}\0'.encode()+data).hexdigest()==expected
from weak_ray import kraus, projector
from atomic_actualization import minimal_face_path

rng = np.random.default_rng(362363)
counts = Counter()
errors = {}


def check(key, actual, expected):
    residual = float(np.linalg.norm(np.asarray(actual)-np.asarray(expected)))
    assert residual < 1e-9, (key,residual)
    errors[key] = max(errors.get(key,0),residual)
    counts[key] += 1


def adjoint(a):
    return a.conj().T


def hermitian(d):
    basis = [np.eye(d)/np.sqrt(d)]
    for j in range(1,d):
        diag = np.zeros(d)
        diag[:j],diag[j] = 1,-j
        basis.append(np.diag(diag)/np.sqrt(j*(j+1)))
    for i,j in itertools.combinations(range(d),2):
        mat = np.outer(np.eye(d)[i], np.eye(d)[j])
        basis.extend([(mat+mat.T)/np.sqrt(2),1j*(mat-mat.T)/np.sqrt(2)])
    return np.array(basis)


def scales(d, lam):
    weights = np.full(d*d,(1-lam)/d)
    weights[0] += d*lam
    return weights


def raw_design():
    omega = np.exp(2j*np.pi/3)
    rays = list(np.eye(3))
    for a,b in itertools.product(range(3), repeat=2):
        rays.append(np.array([omega**(a*j*j+b*j) for j in range(3)])/np.sqrt(3))
    return np.array([kraus(projector(ray),.5)/np.sqrt(12) for ray in rays])


def frame(d,lam):
    basis = hermitian(d)
    weights = scales(d,lam)
    ops = np.sqrt(weights)[:,None,None]*basis
    kappa, c0 = weights[1],weights[0]
    norms = np.full(d*d, (d-2/d)/kappa**2+2/(d*c0*kappa))
    norms[0] = (1/c0**2+(d*d-1)/kappa**2)/d
    rows = np.einsum('jab,ibc,hca->hji',basis,basis,basis,optimize=True)
    rows /= np.sqrt(np.outer(weights,weights))[None,:,:]
    rows = rows.reshape(d*d,-1)/np.sqrt(norms[:,None])
    check('orthonormal_success_rows',rows@adjoint(rows),np.eye(d*d))
    return ops,rows,norms


def choi(ops,d):
    rows=ops.reshape(-1,d*d)
    return rows.T@rows.conj()


def replay(d,eta,m,use_raw=False):
    lam = 1-(np.sqrt(1+(d-1)*eta)-np.sqrt(1-eta))**2/(d+1)
    ops,rows,norms=frame(d,lam)
    a=lam**(m-2)
    probability=float(np.sum(scales(d,a)/norms))
    identity=np.eye(d).ravel()
    ideal=np.outer(identity,identity)
    unconditioned=lam**m*ideal+(1-lam**m)*np.eye(d*d)/d
    if use_raw:
        endpoint=raw_design()
        middle=endpoint
        if m==4:
            middle=np.einsum('aij,bjk->abik',endpoint,endpoint).reshape(144,d,d)
        transform=endpoint.reshape(len(endpoint),-1)@np.linalg.pinv(ops.reshape(len(ops),-1))
        check('dilation_isometry',adjoint(transform)@transform,np.eye(d*d))
        rows=rows@adjoint(np.kron(transform,transform))
        first=last=endpoint
    else:
        middle=np.sqrt(scales(d,a))[:,None,None]*hermitian(d)
        transformations=[]
        for _ in range(2):
            noise=rng.normal(size=(d*d,d*d))+1j*rng.normal(size=(d*d,d*d))
            transformations.append(np.linalg.qr(noise)[0])
        last,first=[np.einsum('ij,jab->iab',t,ops) for t in transformations]
        rows=rows@adjoint(np.kron(*transformations))
    # Column indices below retain the actual intervening records.
    history=np.einsum('jab,kbc,icl->jikal',last,middle,first,optimize=True)
    history=history.reshape(len(last)*len(first),-1)
    success=rows@history
    check('complete_channel',choi(history,d),unconditioned)
    check('selected_channel',choi(success,d),probability*ideal)
    check('row_gram',rows@adjoint(rows),np.eye(d*d))
    if use_raw or (d<=3 and m in (3,11)):
        yes,no=minimal_face_path(adjoint(rows)@rows,1.)
        check('selected_projector',choi(yes@history,d),probability*ideal)
        check('rejected_projector',choi(no@history,d),unconditioned-probability*ideal)
    assert np.linalg.matrix_rank(probability*unconditioned,tol=1e-10)==d*d
    counts['blind_full_rank']+=1
    if use_raw:
        counts['word_histories']+=len(first)*len(last)*len(middle)
    # Independent linear-system dimension using actual expanded paths.
    if (use_raw and m==3) or (d<=3 and m==3):
        projected=history.reshape(len(first)*len(last),-1,d*d)@(np.eye(d*d)-ideal/d)
        flat=projected.reshape(len(history),-1)
        nullity=len(history)-np.linalg.matrix_rank(flat,tol=1e-10)
        check('direct_identity_space',nullity,d*d+len(history)-d**4)
        check('solution_residual',rows@flat,0)
    return probability


out={}
for d,eta,m in itertools.product(range(2,6),(.25,.5,.75),(3,4,11,20,100)):
    p=replay(d,eta,m)
    counts['minimal_pairs']+=1
    if (d,eta)==(3,.5):
        out[m]=p
for m in (3,4):
    check('uncompressed_endpoints',replay(3,.5,m,True),out[m])

# Flag replacement on one scalar-sector test at depth eleven.
lam=7/8
threshold=(.25-lam**11)/(lam**10-lam**11)
for t in (0.,threshold/2,threshold,(1+threshold)/2,1.):
    val=(1-t)*lam**11+t*lam**10
    bell=np.eye(3)[:,:2].T.reshape(-1)/np.sqrt(2)
    state=val*np.outer(bell,bell)+(1-val)*np.eye(6)/6
    pt=state.reshape(2,3,2,3).transpose(2,1,0,3).reshape(6,6)
    check('association_crossing',np.linalg.eigvalsh(pt)[0],(1-4*val)/6)
print(json.dumps(dict(counts=dict(counts),max_error=max(errors.values()),
                      endpoint_full_probabilities=out,association_threshold=threshold),
                 indent=2,sort_keys=True))
