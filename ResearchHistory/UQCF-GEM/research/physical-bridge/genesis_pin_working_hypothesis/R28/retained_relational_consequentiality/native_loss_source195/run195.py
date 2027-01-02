"""§195 original raw loss source and original complete stopped receiver."""
import numpy as np, sympy as S, ast, hashlib, pathlib, types, json
import predictive_consumer as pc, event_geometry as geometry, record_dilation as D
from collections import Counter
PINS={'predictive_consumer.py':'9ecbd92ccde7c8e60b245d5939551ed02e384ae0','receiver.py':'288277a5e2e6e2054342d177aa748f68d029cc7d','upstream.py':'7da11ba2da05457de952c20020078f08fe9dc20e','event_geometry.py':'c1dd465dcf8e7cb9f4dacc4c3e7a798ae870185f','paired.py':'22344bc87078f992bade8ed5ead9e297a0d144b9','record_dilation.py':'2b722dc944b0c36361265fcdc6e37bc2d841067b'}
for n,h in PINS.items():
 raw=pathlib.Path(n).read_bytes()
 assert hashlib.sha1(f'blob {len(raw)}\0'.encode()+raw).hexdigest()==h
def nodes(n):return ast.parse(pathlib.Path(n).read_text()).body
def execute(L,ns):exec(compile(ast.Module(body=L,type_ignores=[]),'archived_source_slice','exec'),ns)
def funcs(L,names):return [n for n in L if isinstance(n,ast.FunctionDef) and n.name in names]
def has_assign(n,name):
 return isinstance(n,ast.Assign) and any(isinstance(t,ast.Name) and t.id==name for t in n.targets)
def slice_between(L,a,b):
 i=next(i for i,n in enumerate(L) if has_assign(n,a));j=next(i for i,n in enumerate(L) if has_assign(n,b));return L[i:j]
pair=nodes('paired.py')
pn=dict(np=np,D=D)
execute(funcs(pair,{'dag','ket','pr','writer'}),pn)
# Original F declaration and its loop; op is the next unrelated function.
i=next(i for i,n in enumerate(pair) if has_assign(n,'I'));j=next(i for i,n in enumerate(pair) if isinstance(n,ast.FunctionDef) and n.name=='op')
execute(pair[i:j],pn)
stock=types.SimpleNamespace(**pn)
up=nodes('upstream.py'); ns=dict(np=np,consumer=pc,stock=stock,errors=[])
execute(funcs(up,{'check','adjoint'}),ns);execute(slice_between(up,'eye','basis'),ns)
source=types.SimpleNamespace(**ns)
rec=nodes('receiver.py'); rn=dict(np=np,source=source,geometry=geometry,counts=Counter(),errors=[])
# Original aliases and functions, no original sweep or unrelated import.
start=next(i for i,n in enumerate(rec) if has_assign(n,'stock'));stop=next(i for i,n in enumerate(rec) if has_assign(n,'routes'))
execute(rec[start:stop+1],rn)
K=rn['legs'];routes=rn['routes'];prepare=rn['prepare'];old=rn['old'];pointer=rn['pointer'];weights=rn['weights']
assert [np.linalg.matrix_rank(k,tol=1e-10) for k in K]==[1,1,1,1,2]
assert np.linalg.norm(sum(k.conj().T@k for k in K)-np.eye(3))<1e-12
printout={}
def act(k,r):return k@r@k.conj().T
J=[np.kron(np.eye(3),k) for k in K]
def step(r):return sum(act(k,r) for k in J)
def pt(r):return r.reshape(3,3,3,3).transpose(2,1,0,3).reshape(9,9)
def negativity(r):return float(-np.linalg.eigvalsh(pt(r)).clip(max=0).sum())
def tdist(a,b):return float(np.abs(np.linalg.eigvalsh(a-b)).sum()/2)
V=stock.writer(.5); assert np.linalg.norm(V.conj().T@V-np.eye(3))<1e-12
W=V.reshape(9,3,3)
def unread(r):
 result=sum(act(np.kron(k,np.eye(3)),r) for k in W)
 assert np.linalg.norm(result-(7*r/8+np.kron(np.eye(3)/3,old(r))/8))<1e-12
 return result
# Actual historical p0 source plus unprojected diagnostic variants.
P0=source.p0
R=source.raw_blocks.reshape(9,2)
T=source.settled_blocks.reshape(9,2)
L=source.rows
U=np.einsum('ki,kj->kij',source.rays,L).reshape(9,2)
def density(B,Q):
 r=act(B,Q);return r/np.trace(r)
cases={'original_p0':prepare(source.raw_blocks,np.eye(2)/2),
       'altered_p0':prepare(source.raw_blocks,source.altered),
       'settled_p0':prepare(source.settled_blocks,np.eye(2)/2),
       'unprojected_whitened':density(R,np.eye(2)/2),
       'unprojected_unwhitened':density(U,np.eye(2)/2),
       'unprojected_altered':density(R,source.altered)}
# Exact independent loss Gram and signed cycle.
eyeS=S.eye(3); raysS=[S.Matrix([1,1,0])/S.sqrt(2),S.Matrix([1,1,1])/S.sqrt(3),S.Matrix([1,0,0])]
logical=eyeS[:,1:];pS=[eyeS-v*v.T for v in [raysS[2],raysS[0],raysS[1]]]
a,b,c=pS
lossS=[(eyeS-b)*logical,(eyeS-c)*b*logical,(eyeS-a)*c*b*logical]
lS=S.Matrix.vstack(*[ray.T*loss for ray,loss in zip(raysS,lossS)])
CS=S.simplify(lS*(lS.T*lS).inv()*lS.T/2)
CU=S.simplify(lS*lS.T/S.trace(lS.T*lS))
assert CS[0,1]==-S.sqrt(6)/22 and CU[0,1]==0
B=S.zeros(9,3)
for i,n in enumerate(raysS):
 for j in range(3):B[3*i+j,i]=n[j]
exact0=S.simplify(B*CS*B.T)
exactu=S.simplify(B*CU*B.T)
assert np.linalg.norm(np.array(exact0,dtype=complex)-cases['unprojected_whitened'])<1e-12
assert np.linalg.norm(np.array(exactu,dtype=complex)-cases['unprojected_unwhitened'])<1e-12
ks=[S.Matrix([[S.Rational(float(v.real)).limit_denominator(72) for v in row] for row in k]) for k in K]
assert all(np.linalg.norm(np.array(k,dtype=float)-num)<1e-12 for k,num in zip(ks,K))
assert ks==[eyeS-a,(eyeS-b)*a,(eyeS-c)*b*a,(eyeS-a)*c*b*a,a*c*b*a]
# General support proof for original K4: kills third loss ray, first two nonparallel.
ks4=ks[-1];assert ks4*raysS[2]==S.zeros(3,1)
assert S.Matrix.hstack(ks4*raysS[0],ks4*raysS[1]).rank()==2
assert all(k.rank()==1 for k in ks[:-1])
assert all(k[2,0]==k[2,1]==0 for k in ks)
assert all(k[2,2]==0 or k[:,0:2]==S.zeros(3,2) for k in ks[:-1])
assert ks4[:,0]==S.zeros(3,1) and ks4[:,1]==S.Matrix([0,S.Rational(1,2),0]) and ks4[2,2]==S.Rational(2,3)
# Check exact nth PT minor without tiny floating false zero.
JS=[S.kronecker_product(S.eye(3),k) for k in ks]; xr=exact0
exact=[]
for n in range(31):
 assert S.simplify(xr[2,2])==0 and S.simplify(xr[1,5]+S.Rational(1,22*3**n))==0
 # on |z,u> (2), |x,x> (4) with P transposed.
 xp=S.Matrix(9,9,lambda i,j:xr[(j//3)*3+i%3,(i//3)*3+j%3])
 det=S.simplify(xp.extract([2,4],[2,4]).det())
 assert det==-S.Rational(1,484*9**n)
 exact.append(dict(n=n,witness=str(det)))
 xr=sum((k*xr*k.T for k in JS),S.zeros(9))
# Unprojected raw before route: first four rank-one losses are product conditional.
# K4 product on p0 because only |x,n2> survives, and on unwhitened because C_zx=0.
for name in ['original_p0','altered_p0','settled_p0','unprojected_unwhitened']:
 r=cases[name]
 for k in J[:-1]:
  assert negativity(act(k,r))<1e-12
 last=act(J[-1],r)
 assert negativity(last)<1e-12
 # explicit pointer block-diagonality of K4 except settled case (then zero).
 assert np.linalg.norm(last-np.block([[last[3*i:3*i+3,3*j:3*j+3] if i==j else np.zeros((3,3)) for j in range(3)] for i in range(3)]))<1e-12
# Original recorded routing experiment, no selected q.
rows=[]
for name,r in cases.items():
 for route in ['direct']+list(routes):
  if route=='direct':state=r.copy(); component=None
  else:
   mixed=unread(r)
   state=act(routes[route],mixed)
   component=act(routes[route],r)
   # Archived route maps the unmodified raw joint carriers exactly onto z, leaving product with P.
   if route=='archived' and name!='settled_p0':
    assert np.linalg.norm(component-np.kron(pointer(component),np.outer(source.anchor,source.anchor.conj())))<1e-12
    independent=act(routes[route],np.kron(np.eye(3)/3,old(r)))
    assert np.linalg.norm(state-(7*component/8+independent/8))<1e-12
    assert max(np.linalg.norm(independent[3*i:3*i+3,3*j:3*j+3]) for i in range(3) for j in range(3) if i!=j)<1e-12
  # In actual p0-selected source branch (raw, altered, settled), original route keeps
  # at least one occupied label (u) attached to z: controlled u block I or move(d,x)
  # fixes z. Therefore rank-two K4 can preserve only pointer x; rank-one losses product.
  if route!='direct' and name in ['original_p0','altered_p0','settled_p0']:
   assert np.linalg.norm(routes[route]@np.kron(source.u,source.anchor)-np.kron(source.u,source.anchor))<1e-12
   survivor=act(J[-1],component)
   mask=np.kron(np.outer(source.x,source.x.conj()),np.eye(3))
   assert np.linalg.norm(survivor-mask@survivor@mask)<1e-12
   noise=act(routes[route],np.kron(np.eye(3)/3,old(r)))
   assert max(np.linalg.norm(noise[3*i:3*i+3,3*j:3*j+3]) for i in range(3) for j in range(3) if i!=j)<1e-12
   assert np.linalg.norm(state-(7*component/8+noise/8))<1e-12
   assert negativity(step(state))<1e-12
  initial=state.copy();vals=[]
  for n in range(31):
   w=weights(old(state))
   vals.append(dict(n=n,negativity=negativity(state),pt_min=float(np.linalg.eigvalsh(pt(state))[0]),flags=w.tolist(),pointer_error=float(np.linalg.norm(pointer(state)-pointer(initial))),trace=float(np.trace(state).real)))
   assert abs(np.trace(state)-1)<1e-12 and np.linalg.norm(pointer(state)-pointer(initial))<1e-12
   if route=='direct' and name in ['original_p0','altered_p0','settled_p0','unprojected_unwhitened'] and n>0:assert negativity(state)<1e-12
   if route=='archived' and name!='settled_p0':assert negativity(state)<1e-12
   state=step(state)
  rows.append(dict(name=name,route=route,negativity_before_unread=negativity(r),data=vals))
# Exact original caller's known unread optimal hit control and all outputs.
get=lambda name,route:next(z['data'] for z in rows if z['name']==name and z['route']==route)
assert abs(get('original_p0','optimal')[0]['flags'][2]-1/168)<1e-12
out=dict(pins=PINS,exact_loss_rows=[[str(v) for v in lS.row(i)] for i in range(3)],whitened_covariance=[[str(v) for v in CS.row(i)] for i in range(3)],unwhitened_covariance=[[str(v) for v in CU.row(i)] for i in range(3)],exact_unprojected_witnesses=exact,rows=rows,source_checks_max=max(source.errors),receiver_checks_max=max(rn['errors']))
print(json.dumps(out,sort_keys=True))
