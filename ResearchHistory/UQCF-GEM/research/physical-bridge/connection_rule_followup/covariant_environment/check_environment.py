"""Retrospective exact audit of an ordinary-pointer covariant return.

The channel is a new mathematical composition of known V and T. Its physical
projector access, new pointer environment, routing, strength and invocation are
not derived. The c=-1/2 Schur endpoint was already known in PR268.
"""
from pathlib import Path
import hashlib
import itertools
import json
import sys
import numpy as np
import sympy as s

HERE=Path(__file__).resolve().parent
SOURCE=HERE/'source'
PINS={'subspace_holonomy.py':'b98ed71c7faa01a501c6de62b269d4b5ff2645c5',
      'primitive_systemhood.py':'3c1fc14d8843cb5c24110291b47203098a880f0d',
      'atomic_actualization.py':'3861dcad6b21d5f29a2888603fa94bb32e6d3c2c',
      'record_dilation.py':'2b722dc944b0c36361265fcdc6e37bc2d841067b'}
for name,expected in PINS.items():
    b=(SOURCE/name).read_bytes()
    actual=hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()
    assert actual==expected,(name,actual)
sys.path.insert(0,str(SOURCE))
import subspace_holonomy as native
import atomic_actualization as atomic
import record_dilation as record

def simp(x): return x.applyfunc(s.simplify)
def same(a,b):
    delta=simp(a-b)
    assert delta==s.zeros(*delta.shape),delta
def tr(x): return s.simplify(s.trace(x))
def ptr_R(z):
    return s.Matrix(3,3,lambda i,j:sum(z[3*r+i,3*r+j] for r in range(3)))
def ptr_env(z):
    return s.Matrix(9,9,lambda i,j:sum(z[3*i+r,3*j+r] for r in range(3)))
def channel(z,ops): return simp(sum((k*z*k.H for k in ops),s.zeros(9)))
I3=s.eye(3); I9=s.eye(9); I27=s.eye(27)
u=s.ones(3,1)/s.sqrt(3)
vs=[]; ws=[]; xs=[]; eta=[]
for j in range(3):
    a=(j+1)%3; b=(j+2)%3
    vs.append((I9[:,3*a+j]+I9[:,3*b+j])/s.sqrt(2))
    ws.append((I9[:,3*a+j]-I9[:,3*b+j])/s.sqrt(2))
    xs.append(I9[:,3*j+j])
    eta.append((I3[:,a]-I3[:,b])/s.sqrt(2))
V=s.Matrix.hstack(*vs); J=s.Matrix.hstack(*ws); X=s.Matrix.hstack(*xs)
S=V*V.H; T=J*J.H; E=X*X.H; Q=S+T
same(S+T+E,I9)
same(V.H*J,s.zeros(3))
eta_matrix=s.Matrix.hstack(*eta)
gram=simp(eta_matrix.H*eta_matrix)
same(gram,s.Matrix([[1,-s.Rational(1,2),-s.Rational(1,2)],[-s.Rational(1,2),1,-s.Rational(1,2)],[-s.Rational(1,2),-s.Rational(1,2),1]]))
same(u.H*eta_matrix,s.zeros(1,3))
assert eta_matrix.rank()==2

# Fixed routing permutes the two input tensor factors. This is supplied.
swap=s.zeros(9)
for r,c in itertools.product(range(3),repeat=2): swap[3*c+r,3*r+c]=1
D=s.kronecker_product(V,I3)*swap*T
D_rays=sum((s.kronecker_product(v,e)*w.H for v,w,e in zip(vs,ws,eta)),s.zeros(27,9))
same(D,D_rays)
same(D.H*D,T)
same(s.kronecker_product(I9,u.H)*D,s.zeros(9))

# This formula uses V,T and coordinate tensor factors, not complementary phases.
C=[V*s.kronecker_product(I3[:,i].T,I3)*T for i in range(3)]
same(sum((c.H*c for c in C),s.zeros(9)),T)
same(sum(C,s.zeros(9)),s.zeros(9))
assert s.Matrix.hstack(*(c.reshape(81,1) for c in C)).rank()==2
for c in C: same(c*c,s.zeros(9))
phases=s.diag(1,-1,s.I)
Jphase=J*phases
same(Jphase*Jphase.H,T)
D_phases=sum((s.kronecker_product(vs[j],eta[j]*phases[j,j])*Jphase[:,j].H for j in range(3)),s.zeros(27,9))
same(D,D_phases)

H=s.Matrix([[79,0,0],[0,13,-8],[0,-8,16]])/108
z=V*H*V.H
R=[s.kronecker_product(I3[:,i]*I3[:,i].T,I3) for i in range(3)]
tau=sum((p*z*p for p in R),s.zeros(9))
disturbed=(z+tau)/2
closure=s.Matrix([[0,0,0],[0,s.Rational(1,4),-s.Rational(1,6)],[0,-s.Rational(1,6),s.Rational(5,9)]])

def parity(perm):
    return (-1)**sum(perm[i]>perm[j] for i in range(3) for j in range(i+1,3))
permutations=[]
for perm in itertools.permutations(range(3)):
    P=s.zeros(3)
    for old,new in enumerate(perm): P[new,old]=1
    U=s.kronecker_product(P,P)
    same(P*u,u)
    same(U*V,V*P)
    same(U*J,parity(perm)*J*P)
    same(P*eta_matrix,parity(perm)*eta_matrix*P)
    same(s.kronecker_product(U,P)*D,D*U)
    for i in range(3): same(U*C[i]*U.H,C[perm[i]])
    permutations.append((perm,P,U))

result=[]
for g in [s.Rational(0),s.Rational(1,4),s.Rational(3,4),s.Rational(1)]:
    a=s.sqrt(1-g)
    A=S+a*T+E
    ops=[A,*[s.sqrt(g)*c for c in C]]
    W=s.kronecker_product(A,u)+s.sqrt(g)*D
    same(W.H*W,I9)
    same(sum((k.H*k for k in ops),s.zeros(9)),I9)
    for perm,P,U in permutations: same(s.kronecker_product(U,P)*W,W*U)
    for j in range(3):
        Cj=s.kronecker_product(I3,I3[:,j]*I3[:,j].T)
        same(sum((k.H*Cj*k for k in ops),s.zeros(9)),Cj)
    for j,k in itertools.product(range(3),repeat=2):
        quiet=vs[j]*vs[k].H
        same(channel(quiet,ops),quiet)
    out=channel(disturbed,ops)
    same(out,A*disturbed*A.H+g*V*ptr_R(T*disturbed*T)*V.H)
    same(out,ptr_env(W*disturbed*W.H))
    expected_coefficient=(6-g/s.Integer(2)+2*s.sqrt(1-g))/16
    assert ptr_R(out)[1,2]==s.simplify(expected_coefficient*H[1,2])
    assert tr(T*out)==(1-g)/4
    assert tr(g*T*z)==0 and tr(g*T*disturbed)==g/4
    Kenv=[s.kronecker_product(I9,I3[:,i].T)*W for i in range(3)]
    same(channel(disturbed,Kenv),out)
    kr=s.Matrix.hstack(*(k.reshape(81,1) for k in Kenv)).rank()
    assert kr==(1 if g==0 else 3)
    result.append({'g':str(g),'full_CPTP':True,'full_covariance_permutations':6,
                   'quiet_matrix_units':9,'carrier_populations_preserved':True,
                   'jump_probability':str(g/4),'output_deficit':str(tr(T*out)),
                   'carrier_offdiagonal':str(ptr_R(out)[1,2]),
                   'closure_probability':str(tr(closure*ptr_R(out))),
                   'minimal_Kraus_rank':kr})

# The native constructor can realize a supplied graph subspace, but it receives
# the already chosen target W_g W_g^dagger. It does not produce that target.
W0=s.kronecker_product(I9,u)
P0=W0*W0.H
g=s.Rational(3,4)
Wg=s.kronecker_product(S+T/2+E,u)+s.sqrt(g)*D
Pg=Wg*Wg.H
asnp=lambda a:np.array(a.evalf(),dtype=complex)
rotation=native.direct_rotation(asnp(P0),asnp(Pg))
rotation_error=float(np.max(np.abs(rotation@asnp(W0)-asnp(Wg))))
assert rotation_error<2e-13,rotation_error
try:
    native.direct_rotation(asnp(S),asnp(T))
except ValueError as e:
    direct_ST_rejected=str(e)
else:
    raise AssertionError('Direct rotation between orthogonal S,T should reject')
W1=s.kronecker_product(S+E,u)+D
try:
    native.direct_rotation(asnp(P0),asnp(W1*W1.H))
except ValueError as e:
    endpoint_rejected=str(e)
else:
    raise AssertionError('Native direct-rotation endpoint should reject')

# A one-pointer unitary cannot convert all stock symmetric rays to eta rays.
stock=s.Matrix.hstack(*[(I3[:,(j+1)%3]+I3[:,(j+2)%3])/s.sqrt(2) for j in range(3)])
stock_gram=stock.H*stock
assert stock_gram!=gram
cc=s.symbols('c',real=True)
gram_family=(1-cc)*I3+cc*s.ones(3)
assert s.factor(gram_family.det())==(cc-1)**2*(2*cc+1)
rank_cases={str(c):gram_family.subs(cc,c).rank() for c in [s.Rational(-1,2),s.Rational(0),s.Rational(1)]}
assert rank_cases=={'-1/2':2,'0':3,'1':1}

# Execute both unchanged constructors in a NEW supplied composition.
# minimal_face_path(S+E,1/2) supplies A_(3/4) and sqrt(3)/2*T.
# Only the latter branch is routed through discard-record then stock V.
# These constructors accept supplied matrices; no existing caller makes this link.
native_V=record.isometry_from_kraus(record.coordinate_plane_instrument())
native_A,native_Tbranch=atomic.minimal_face_path(asnp(S+E),0.5)
native_ops=[native_A]
for i in range(3):
    trace_row=asnp(s.kronecker_product(I3[:,i].T,I3))
    native_ops.append(native_V@trace_row@native_Tbranch)
exact_ops=[S+T/2+E,*[s.sqrt(3)*c/2 for c in C]]
source_composition_errors=[]
for i,j in itertools.product(range(9),repeat=2):
    unit=s.zeros(9); unit[i,j]=1
    calculated=record.instrument_channel(tuple(native_ops),asnp(unit))
    expected=asnp(channel(unit,exact_ops))
    source_composition_errors.append(float(np.max(np.abs(calculated-expected))))
source_composition_error=max(source_composition_errors)
assert source_composition_error<2e-14,source_composition_error

# Equal pairwise transition probabilities do not make the two pointer-ray
# families deterministically interconvertible. Their required environment
# Gram matrix has diagonal1/off-diagonal-1 and is not positive.
required_environment_gram=2*I3-s.ones(3)
assert sorted(required_environment_gram.eigenvals())==[-1,2]

packet={'source_blobs':PINS,'eta_gram':str(gram),'eta_rank':2,
        'known_return_parameter':'c=-1/2','phase_free_formula_verified':True,
        'isometry_and_channel_tests':result,
        'new_composition_native_caller_found':False,
        'environment_dimension_beyond_9D_pair':3,
        'quiet_environment':'supplied pure invariant u',
        'native_direct_rotation_supplied_target_error':rotation_error,
        'native_direct_S_to_T_rejection':direct_ST_rejected,
        'native_full_restoration_endpoint_rejection':endpoint_rejected,
        'new_native_constructor_composition_matrix_units':81,
        'new_native_constructor_composition_max_error':source_composition_error,
        'stock_writer_pointer_gram':str(stock_gram),
        'stock_rays_to_eta_rays_unitary_possible':False,
        'stock_rays_to_eta_rays_deterministic_pointer_only_channel_possible':False,
        'required_pure_transform_environment_gram':str(required_environment_gram),
        'return_Gram_ranks':rank_cases,
        'all_assertions_passed':True}
(HERE/'results.json').write_text(json.dumps(packet,indent=2)+'\n')
print(json.dumps(packet,indent=2))
