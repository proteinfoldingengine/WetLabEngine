"""Replay the direction controls and recover the full-density focus exactly."""
import hashlib
import json
from collections import Counter
from pathlib import Path

import numpy as np
import sympy as sp

PINS = {'atomic_actualization.py': '3861dcad6b21d5f29a2888603fa94bb32e6d3c2c',
        'weak_ray.py': '1fb8d150a2e1373a094346dcceb8886e7b37ae65',
        'record_dilation.py': '2b722dc944b0c36361265fcdc6e37bc2d841067b',
        'closed_process_selection.py': 'f2228278b43e7d174322e82135d899fe49fdd315',
        'process_phase.py': '7d5ec2f3a12d03fe5aeb62230a20fb1a2d6bcdcd',
        'verify_process_phase.py': '2cd230f8cc53fe311475a995d728b54a389c7cfc'}
for filename, expected in PINS.items():
    raw = Path(__file__).with_name(filename).read_bytes()
    assert hashlib.sha1(f'blob {len(raw)}\0'.encode()+raw).hexdigest() == expected
from closed_process_selection import branch_update as sharp_update
from record_dilation import isometry_from_kraus
from weak_ray import branch_update as weak_update, projector
from process_phase import coherent_port

rng = np.random.default_rng(358359)
counts, errors = Counter(), {}
eye = np.eye(3, dtype=complex)
joint_eye = np.eye(27, dtype=complex)
kron = np.kron

def check(name, left, right):
    error = float(np.linalg.norm(np.asarray(left)-np.asarray(right)))
    assert error < 1e-8, (name,error)
    counts[name] += 1
    errors[name] = max(error,errors.get(name,0))

def outer(left,right):
    return np.outer(left,right.conj())

def unit(vector):
    return vector/np.linalg.norm(vector)

def bracket(left,right):
    return left@right-right@left

basis = [eye/np.sqrt(3),np.diag([1,-1,0])/np.sqrt(2),np.diag([1,1,-2])/np.sqrt(6)]
for i,j in [(0,1),(0,2),(1,2)]:
    element = outer(eye[i],eye[j])
    basis.extend([(element+element.T)/np.sqrt(2),1j*(element-element.T)/np.sqrt(2)])
basis = np.array(basis)
scalar = np.eye(9)[0]
scalar_face = kron(projector(scalar),eye)
def op(matrix):
    return np.einsum('aij,ij->a',basis.conj(),matrix)

def writer(strength):
    scale=(np.sqrt(1+2*strength)-np.sqrt(1-strength))**2/12
    ell=np.sqrt(1-3*scale+scale/3)
    operators=[ell*eye,*[np.sqrt(scale)*f for f in basis[1:]]]
    return isometry_from_kraus(operators),ell,np.sqrt(scale)

def reduced(state):
    return np.einsum('aiaj->ij',state.reshape(9,3,9,3))

def pulse(face,angle):
    return np.eye(len(face)) + np.expm1(1j*angle)*face

def compare_directions(frame,strength):
    x,u,v=frame.T
    basis_projectors=[projector(e) for e in (x,u,v)]
    source,ell,scale=writer(strength)
    writer_face=source@source.conj().T
    exchange_a=kron(op(outer(u,x)),v)
    exchange_b=kron(op(outer(v,x)),u)
    g=unit(exchange_a-exchange_b)
    reflection=joint_eye-2*projector(g)
    focus=unit(x+v)
    # Two reducing subspaces cover both placements of an isolated line.
    isolated=projector(exchange_b)  # carrier u is isolated when x,v span the block
    common=kron(projector(op(outer(u,x)))+projector(op(outer(v,x))),eye-projector(x))
    families=[[projector(x),projector(v),projector(focus)],
              [projector(x),projector(u+v),projector(u+1j*v)]]
    for reducing,projections in zip([isolated,common],families):
        for gen in [writer_face,scalar_face,*[kron(np.eye(9),h) for h in projections]]:
            check('reducing',bracket(reducing,gen),0)
    check('isolated_exchange',np.linalg.norm(bracket(isolated,reflection),'fro'),np.sqrt(2))
    for vec in (exchange_a,exchange_b):
        check('dark_sector',writer_face@vec,0)
    check('intact_writer',reflection@source,source)
    # Even a generic new ray with x alone leaves a common orthogonal line.
    q=unit(frame@(rng.uniform(.25,1,3)*np.exp(2j*np.pi*rng.random(3))))
    tang=unit(q-x*np.vdot(x,q))
    _,_,vh=np.linalg.svd(np.stack([x.conj(),tang.conj()]))
    spectator=vh[-1].conj()
    single=projector(kron(op(outer(tang,x)),spectator))
    for h in [writer_face,scalar_face,kron(np.eye(9),projector(q)),kron(np.eye(9),projector(x))]:
        check('two_rays',bracket(single,h),0)
    check('two_ray_obstruction',np.linalg.norm(bracket(single,reflection)),np.sqrt(2))
    # From x and recorded v the last diagonal projector is their complement.
    diagonal=[basis_projectors[0],eye-basis_projectors[0]-basis_projectors[2],basis_projectors[2]]
    def entry(i,j):
        divisor=np.vdot(frame[:,i],q)*np.vdot(q,frame[:,j])
        return diagonal[i]@projector(q)@diagonal[j]/divisor
    for i in range(3):
        for j in range(3):
            check('entries',entry(i,j),outer(frame[:,i],frame[:,j]))
    def carrier(i,j):
        return kron(np.eye(9),entry(i,j))
    left=carrier(2,0)@writer_face@scalar_face@carrier(1,0)
    right=carrier(1,0)@writer_face@scalar_face@carrier(2,0)
    port=coherent_port(left,right,np.pi)
    check('coherent_signed_port',port@port.conj().T/(ell*scale)**2,projector(g))
    # Carrier Lie controls from the three Hermitian faces. Spectrum {0,1,3}.
    H=diagonal[0]+3*diagonal[2]
    levels=[1,0,3]
    gaps={a-b for a in levels for b in levels}
    for i in range(3):
        for j in range(3):
            if i==j:continue
            gap=levels[i]-levels[j]
            component=projector(q)
            for other in sorted(gaps-{gap}):
                component=(bracket(H,component)-other*component)/(gap-other)
            check('carrier_lie_units',component,diagonal[i]@projector(q)@diagonal[j])
    # Compare paths with identical schedules at q and its planar projection.
    for epsilon in [.2,.05,.01,.001]:
        perturbed=np.sqrt(1-epsilon**2)*focus+epsilon*u
        test1,test2=exchange_b.copy(),exchange_b.copy()
        for index in range(5):
            angle=rng.uniform(-np.pi,np.pi)
            test1=pulse(kron(np.eye(9),projector(perturbed)),angle)@test1
            test2=pulse(kron(np.eye(9),projector(focus)),angle)@test2
            for h in [scalar_face,writer_face,kron(np.eye(9),projector(x)),kron(np.eye(9),projector(v))]:
                gate=pulse(h,rng.uniform(-np.pi,np.pi))
                test1=gate@test1
                test2=gate@test2
            check('zero_planar_transfer',np.vdot(exchange_a,test2),0)
            assert np.linalg.norm(test1-test2) <= 2*(index+1)*epsilon+1e-10
            counts['hybrid_bound']+=1

for frame in [eye,*[np.linalg.qr(rng.normal(size=(3,3))+1j*rng.normal(size=(3,3)))[0] for _ in range(7)]]:
    for strength in [.25,.5,.75]:
        compare_directions(frame,strength)

# Compute the actual cyclic module generated by adjoint action on the
# writer's off-diagonal block. Independent of its nonzero scalar amplitude.
def adjoint_dimension():
    generators=[]
    for h in basis[1:]:
        generators.append(np.array([[np.vdot(fi,bracket(h,fj)) for fj in basis[1:]] for fi in basis[1:]]))
    queue=[np.eye(8).reshape(64)/np.sqrt(8)]
    pos=0
    while pos<len(queue):
        v=queue[pos].reshape(8,8)
        pos+=1
        for op_ad in generators:
            w=(op_ad@v).reshape(64)
            for _ in range(2):
                arr=np.stack(queue)
                w-=arr.T@(arr.conj()@w)
            if np.linalg.norm(w)>1e-9:
                queue.append(unit(w))
            if len(queue)==64:return len(queue)
    return len(queue)
check('adjoint_module',adjoint_dimension(),64)

def exact_focus():
    v,x,u=sp.eye(3).columnspace()
    q=(x+v)/sp.sqrt(2)
    chi=sp.Matrix([sp.sqrt(3),sp.sqrt(2),sp.sqrt(6)])/sp.sqrt(11)
    h=sp.eye(3)-v*v.T
    rho=h*(sp.eye(3)-chi*chi.T)*h
    rho/=sp.trace(rho)
    k=(sp.eye(3)+q*q.T)/sp.sqrt(2)
    sigma=k*rho*k
    den=sp.trace(sigma)
    sigma/=den
    phi=(6*q*q.T-sp.eye(3)).reshape(9,1)/(3*sp.sqrt(3))
    a=sp.kronecker_product((u*x.T).reshape(9,1),v)
    b=sp.kronecker_product((v*x.T).reshape(9,1),u)
    R=sp.eye(27)-(a-b)*(a-b).T
    def act(state):
        t=R*sp.kronecker_product(phi*phi.T,state)*R.T
        return sum([t[3*j:3*j+3,3*j:3*j+3] for j in range(9)],sp.zeros(3))
    corr=act(sigma).applyfunc(sp.simplify)
    olddiag=sp.diag(*rho.diagonal())
    dephased=act(k*olddiag*k/den)
    # Rebuild from the complete archived selected state with stock calls.
    old=np.array((sp.eye(3)-chi*chi.T)/2,dtype=complex)
    _,selected=sharp_update(old,0)
    weak_density,current=weak_update(selected,projector(unit(eye[0]+eye[1])),.5)
    token=op((6*projector(unit(eye[0]+eye[1]))-eye)/(3*np.sqrt(3)))
    g=unit(kron(op(outer(eye[2],eye[1])),eye[0])-kron(op(outer(eye[0],eye[1])),eye[2]))
    reflection=joint_eye-2*projector(g)
    live=kron(projector(token),current)
    actual=reduced(reflection@live@reflection)
    check('focus_matrix',actual,np.array(corr,dtype=complex))
    check('focus_density',weak_density,float(den))
    blank=op((6*projector(eye[1])-eye)/(3*np.sqrt(3)))
    blind=kron(projector(blank),current)
    check('blind_delivery',reduced(reflection@blind@reflection),current)
    check('idle_delivery',reduced(live),current)
    assert corr.det()>0 and sigma.det()==0 and sp.simplify(dephased.det())==sp.Rational(36,6655)
    return {'prior_offdiag':str(rho[1,2]),'live_reflection_matrix':str(corr),
            'live_three_copy_weight':str(sp.factor(corr.det())),
            'dephased_three_copy_weight':str(sp.factor(dephased.det()))}
focus=exact_focus()
print(json.dumps({'counts':dict(counts),'max_residual':max(errors.values()),'focus':focus,'pins':PINS},
                 sort_keys=True,indent=2))
