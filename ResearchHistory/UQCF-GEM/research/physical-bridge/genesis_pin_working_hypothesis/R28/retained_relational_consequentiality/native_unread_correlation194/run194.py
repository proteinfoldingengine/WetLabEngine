"""§194: replay original complete receiver, exact rational Choi PPT threshold."""
import ast, hashlib, pathlib, types, itertools, json
import numpy as np
import sympy as S
import predictive_consumer as pc
PINS={'predictive_consumer.py':'9ecbd92ccde7c8e60b245d5939551ed02e384ae0','receiver.py':'288277a5e2e6e2054342d177aa748f68d029cc7d'}
for name,pin in PINS.items():
 raw=pathlib.Path(name).read_bytes()
 assert hashlib.sha1(f'blob {len(raw)}\0'.encode()+raw).hexdigest()==pin
# Original full source legs literally extracted from PR365 rather than replacing losses with sink.
tree=ast.parse(pathlib.Path('receiver.py').read_text())
node=next(n for n in tree.body if isinstance(n,ast.Assign) and any(isinstance(t,ast.Name) and t.id=='legs' for t in n.targets))
eye=np.eye(3,dtype=complex);p0,p1,p2=pc.active_event_projectors()
ns=dict(eye=eye,p0=p0,p1=p1,p2=p2,source=types.SimpleNamespace(consumer=pc))
exec(compile(ast.Module(body=[node],type_ignores=[]),'receiver_legs','exec'),ns)
K=ns['legs'];M=pc.closure_contraction()
assert np.linalg.norm(sum(k.conj().T@k for k in K)-eye)<1e-12
assert np.linalg.norm(K[-1][1:,1:]-M)<1e-12
def act(Ks,r):return sum(k@r@k.conj().T for k in Ks)
def rational(k):
 r=S.Matrix([[S.Rational(float(x.real)).limit_denominator(72) for x in row] for row in k])
 assert np.max(abs(np.array(r,dtype=float)-k))<1e-14
 return r
ks=[rational(k) for k in K];eyeS=S.eye(3)
assert sum((k.T*k for k in ks),S.zeros(3))==eyeS
assert [k.rank() for k in ks]==[1,1,1,1,2]
# Invariant subspace A=span(z,x): all legs send it into itself;
# only K4 can carry an A-to-u cross component and K4 x=x/2, K4 z=0, K4 u·u=2/3.
assert all(k[2,0]==k[2,1]==0 for k in ks)
assert all(k[2,2]==0 or k[:,0:2]==S.zeros(3,2) for k in ks[:-1])
assert ks[-1][:,0]==S.zeros(3,1) and ks[-1][:,1]==S.Matrix([0,S.Rational(1,2),0]) and ks[-1][2,2]==S.Rational(2,3)
# Independent exact ray projectors with original normals.
ps=[]
for ray in [S.Matrix([1,0,0]),S.Matrix([1,1,0]),S.Matrix([1,1,1])]:ps.append(eyeS-ray*ray.T/(ray.dot(ray)))
a,b,c=ps
assert ks==[eyeS-a,(eyeS-b)*a,(eyeS-c)*b*a,(eyeS-a)*c*b*a,a*c*b*a]
def ptranspose(r):
 return S.Matrix(6,6,lambda i,j:r[(i//2)*2+j%2,(j//2)*2+i%2])
def pt(r):
 return r.reshape(3,2,3,2).transpose(0,3,2,1).reshape(6,6)
def neg(r):
 return float(-np.linalg.eigvalsh(pt(r)).clip(max=0).sum())
def nspec(r):return np.linalg.eigvalsh(pt(r)).tolist()
phi=S.Matrix([0,0,1,0,0,1]);initial=phi*phi.T/2
r=initial
J=[S.kronecker_product(k,S.eye(2)) for k in ks]
Jnp=[np.kron(k,np.eye(2)) for k in K]
rho=np.array(initial,dtype=complex)
absorb=[np.kron(k,np.eye(2)) for k in pc.qutrit_absorbing_channel_kraus(M)]
sink=rho.copy()
sel=rho.copy()
pplus=np.array([0,1,1j])/np.sqrt(2);pminus=pplus.conj()
sp=np.outer(pplus,pplus.conj());sm=np.outer(pminus,pminus.conj())
rows=[];threshold=None
diag_exact={}
for n in range(31):
 rt=ptranspose(r)
 rr=np.array(r,dtype=complex)
 assert np.linalg.norm(rr-rho)<1e-12
 assert S.trace(r)==1 and r.is_symmetric()
 assert all(S.simplify(x)==0 for x in (S.Matrix(2,2,lambda i,j:sum(r[2*a+i,2*a+j] for a in range(3)))-S.eye(2)/2))
 # Exact all principal minors until the first PSD depth; then local CP preserves PPT.
 witness=None;minors=None
 assert r[4,4]==0 and r[2,5]==S.Rational(1,2*3**n)
 assert rt.extract([3,4],[3,4]).det()==-S.Rational(1,4*9**n)
 if threshold is None:
  minors=[]
  for size in range(1,7):
   for indices in itertools.combinations(range(6),size):
    val=rt.extract(indices,indices).det()
    minors.append((indices,val))
  negs=[(ind,v) for ind,v in minors if v<0]
  if negs:
   ind,val=min(negs,key=lambda t:t[1]);witness=dict(indices=list(ind),det=str(val))
  else:
   threshold=n;diag_exact=dict(depth=n,partial_transpose=[[str(v) for v in rt.row(i)] for i in range(6)],all_minors=[dict(indices=list(ind),det=str(v)) for ind,v in minors])
 # Original selected closure diagnostic and separate older absorbing completion comparison.
 weight=float(np.trace(sel).real)
 rn=(3/4)**n
 expected=rn/(5*rn*rn-8*rn+5)
 assert abs(neg(sel/weight)-expected)<1e-12
 nr=neg(rho)
 upper=0.5*(1/3)**n
 assert nr<=upper+1e-12
 state_d=float(np.abs(np.linalg.eigvalsh(sp-sm)).sum()/2)
 readerr=max(abs(pc.event_readings(sp)-pc.event_readings(sm)))
 flagerr=max(abs(np.array([np.trace(k@sp@k.conj().T).real for k in K])-np.array([np.trace(k@sm@k.conj().T).real for k in K])))
 assert abs(state_d-(1/3)**n)<1e-12 and readerr<1e-12 and flagerr<1e-12
 rows.append(dict(n=n,complete_negativity=nr,negativity_upper=upper,analytic_minor=str(-S.Rational(1,4*9**n)),complete_pt_eigenvalues=nspec(rho),exact_npt_witness=witness,selected_weight=weight,selected_negativity=neg(sel/weight),selected_closed_formula=expected,absorbing_negativity=neg(sink),phase_trace_distance=state_d,phase_expected=(1/3)**n,event_read_gap=float(readerr),flag_read_gap=float(flagerr),reference_marginal_error=float(np.linalg.norm(np.einsum('aiaj->ij',rho.reshape(3,2,3,2))-np.eye(2)/2))))
 r=sum((k*r*k.T for k in J),S.zeros(6))
 rho=act(Jnp,rho);sink=act(absorb,sink);sel=Jnp[-1]@sel@Jnp[-1].conj().T
 sp=act(K,sp);sm=act(K,sm)
# Coherent full stop-stack exists algebraically; no added invocation or physical read.
V=np.vstack(K)
assert np.linalg.norm(V.conj().T@V-eye)<1e-12
# Coherent joint reference remains pure and maximally mixed, so entanglement negativity exactly 1/2.
vr=np.kron(V,np.eye(2))@np.array(initial,dtype=complex)@np.kron(V,np.eye(2)).conj().T
ref=np.einsum('aiaj->ij',vr.reshape(15,2,15,2))
unread=sum(vr[6*j:6*j+6,6*j:6*j+6] for j in range(5))
assert np.linalg.norm(ref-np.eye(2)/2)<1e-12 and np.linalg.norm(unread-act(Jnp,np.array(initial,dtype=complex)))<1e-12 
# Exact imaginary source law K0..K3 kill antisymmetric active operator, K4 scales it.
Y=S.Matrix([[0,0,0],[0,0,-1],[0,1,0]])
assert all(k*Y*k.T==S.zeros(3) for k in ks[:-1])
assert ks[-1]*Y*ks[-1].T==Y/3
output=dict(pins=PINS,kraus=[[[str(v) for v in k.row(i)] for i in range(3)] for k in ks],
threshold=threshold,exact_psd_certificate=diag_exact,rows=rows,complete_coherent_reference_error=float(np.linalg.norm(ref-np.eye(2)/2)),complete_coherent_old_negativity=.5,coherent_trace=float(np.trace(vr).real),coherent_readout_removal_error=float(np.linalg.norm(unread-act(Jnp,np.array(initial,dtype=complex)))),imaginary_factor='1/3')
print(json.dumps(output,sort_keys=True))
