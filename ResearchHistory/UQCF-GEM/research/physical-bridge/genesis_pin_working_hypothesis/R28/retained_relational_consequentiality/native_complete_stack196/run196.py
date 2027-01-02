"""§196: unchanged PR348 stopped coherent stack and PR365 complete receiver."""
import numpy as np,sympy as S,ast,hashlib,pathlib,types,json
import predictive_consumer as pc, event_geometry as geom, record_dilation as D
PINS={'predictive_consumer.py':'9ecbd92ccde7c8e60b245d5939551ed02e384ae0','receiver.py':'288277a5e2e6e2054342d177aa748f68d029cc7d','event_geometry.py':'c1dd465dcf8e7cb9f4dacc4c3e7a798ae870185f','record_dilation.py':'2b722dc944b0c36361265fcdc6e37bc2d841067b'}
for fn,pin in PINS.items():
 data=pathlib.Path(fn).read_bytes()
 assert hashlib.sha1(f'blob {len(data)}\0'.encode()+data).hexdigest()==pin
eye=np.eye(3,dtype=complex);p0,p1,p2=pc.active_event_projectors()
nodes=ast.parse(pathlib.Path('receiver.py').read_text()).body
node=next(n for n in nodes if isinstance(n,ast.Assign) and any(isinstance(t,ast.Name) and t.id=='legs' for t in n.targets))
ns=dict(eye=eye,p0=p0,p1=p1,p2=p2,source=types.SimpleNamespace(consumer=pc))
exec(compile(ast.Module(body=[node],type_ignores=[]),'original_legs','exec'),ns)
K=ns['legs'];assert np.linalg.norm(sum(k.conj().T@k for k in K)-eye)<1e-12
ks=[S.Matrix([[S.Rational(float(v.real)).limit_denominator(72) for v in line] for line in k]) for k in K]
assert all(np.linalg.norm(np.array(k,dtype=float)-n)<1e-12 for k,n in zip(ks,K))
I=S.eye(3);normals=[S.Matrix([1,0,0]),S.Matrix([1,1,0]),S.Matrix([1,1,1])]
a,b,c=[I-r*r.T/r.dot(r) for r in normals]
assert ks==[I-a,(I-b)*a,(I-c)*b*a,(I-a)*c*b*a,a*c*b*a]
assert [k.rank() for k in ks]==[1,1,1,1,2]
assert sum((k.T*k for k in ks),S.zeros(3))==I
# Exact source order from PR348 README: B, N1, N2, N0.
J=eye[:,1:];B=K[4]@J;N1=K[1]@J;N2=K[2]@J;N0=K[3]@J
V=D.isometry_from_kraus((B,N1,N2,N0))
assert np.linalg.norm(V.conj().T@V-np.eye(2))<1e-12
JS=I[:,1:];VS=S.Matrix.vstack(*(ks[i]*JS for i in (4,1,2,3)))
assert VS.T*VS==S.eye(2) and np.linalg.norm(np.array(VS,dtype=float)-V)<1e-12
# Full prior independence: fixed existing amplitude vectors in record coordinates (B,N1,N2,N0).
zs=I[:,0];xs=I[:,1];us=I[:,2]
x_x=VS[[1,4,7,10],0];x_u=VS[[1,4,7,10],1];u_x=VS[[2,5,8,11],0];u_u=VS[[2,5,8,11],1]
assert x_x==S.Matrix([1,1,0,0])/2
assert x_u==S.Matrix([-1,0,1,0])/3
assert u_x==S.zeros(4,1) and u_u==S.Matrix([2,0,1,0])/3
r=S.Matrix([-1,1,2,0])/S.sqrt(6);s=S.Matrix([2,0,1,0])/S.sqrt(5)
rsmall=S.Matrix([-1,0,2,0])/S.sqrt(5)
assert S.simplify(r.dot(r))==1 and S.simplify(s.dot(s))==1 and S.simplify(r.dot(u_u))==0 and S.simplify(r.dot(x_x))==0
assert S.simplify(r.dot(x_u))==1/S.sqrt(6)
# Exact adjoint even for complex input.
def dual(o):return sum((k.T*o*k for k in ks),S.zeros(3))
assert dual(us*us.T)==S.Rational(5,9)*us*us.T
assert dual(us*xs.T)==us*xs.T/3-us*us.T/9
p,A,C=S.symbols('p A C',real=True)
Q=S.Matrix([[1-p,A+S.I*C],[A-S.I*C,p]])
rho=VS*Q*VS.T
RX=S.kronecker_product(r,xs);RU=S.kronecker_product(r,us);SX=S.kronecker_product(s,xs);SU=S.kronecker_product(s,us)
def exp(v,rr,w):return S.simplify((v.T*rr*w)[0])
assert exp(RU,rho,RU)==0
assert S.simplify(exp(RX,rho,SU)-S.sqrt(30)*p/18)==0
assert exp(RX,rho,SU).subs(p,S.Rational(1,2))==S.sqrt(30)/36
assert exp(S.kronecker_product(rsmall,xs),rho,SU).subs({p:S.Rational(1,2),A:0,C:0})==S.Rational(1,6)
# PT eigen minor: fixed r,s witness det -5 p^2/(54*9^n); for I/2 use stronger rsmall det -1/(36*9^n).
nchecked=[]
for n in range(31):
 d=-S.Rational(5,54*9**n)*p**2
 dsmall=-S.Rational(1,36*9**n)
 nchecked.append(dict(n=n,universal_minor=str(d),uniform_stronger_minor=str(dsmall)))
# Original PR348 controlled loss-to-anchor transfer with identity survivor.
z,x,u=eye;n1=(z+x)/np.sqrt(2);n2=(z+x+u)/np.sqrt(3)
proj=lambda a:np.outer(a,a.conj())
G=[eye,geom.canonical_transport(proj(n1),proj(z)),geom.canonical_transport(proj(n2),proj(z)),eye]
U=sum(np.kron(proj(np.eye(4)[i]),g) for i,g in enumerate(G))
assert np.linalg.norm(U.conj().T@U-np.eye(12))<1e-12
assert np.linalg.norm(G[1]@N1-np.outer(z,np.array([1/np.sqrt(2),0])))<1e-12
assert np.linalg.norm(G[2]@N2-np.outer(z,np.array([0,1/np.sqrt(3)])))<1e-12
assert np.linalg.norm(U[:3,:3]-eye)<1e-12
# Exact structural check: transformed losses all z; K4 kills every loss, one record label survivor remains.
assert all(np.linalg.norm(K[4]@(G[i]@w))<1e-12 for i,w in enumerate([B,N1,N2,N0]) if i!=0)
# Direct E of pure-x source: zero u so K4 has rank1 on span(z,x), all branches separable.
assert all(k[2,0]==k[2,1]==0 for k in ks)
assert ks[4][:,0:2].rank()==1
priors={'uniform':np.eye(2)/2,'pure_x':np.diag([1.,0.]),'pure_u':np.diag([0.,1.]),
'diagonal_small_u':np.diag([.99,.01]),'diagonal_large_u':np.diag([.2,.8]),
'real_plus':np.array([[.5,.5],[.5,.5]]),'real_cancel_small_witness':np.array([[.8,.4],[.4,.2]]),
'imag_plus':np.array([[.5,-.5j],[.5j,.5]]),'mixed_complex':np.array([[.6,.2+.1j],[.2-.1j,.4]])}
def act(k,r):return k@r@k.conj().T
def dephase(r):return np.block([[r[3*i:3*i+3,3*j:3*j+3] if i==j else np.zeros((3,3)) for j in range(4)] for i in range(4)])
def old(r):return np.einsum('aiaj->ij',r.reshape(4,3,4,3))
def record(r):return np.einsum('aibi->ab',r.reshape(4,3,4,3))
def pt(r):return r.reshape(4,3,4,3).transpose(2,1,0,3).reshape(12,12)
def neg(r):return float(-np.linalg.eigvalsh(pt(r)).clip(max=0).sum())
Aops=[np.kron(np.eye(4),k) for k in K]
def step(r):return sum(act(k,r) for k in Aops)
def read(r):return np.array([[np.trace(k@r[3*i:3*i+3,3*i:3*i+3]@k.conj().T).real for k in K] for i in range(4)])
def vec(a):return np.array(a,dtype=complex).reshape(-1)
rv,sv,rx,ru,sx,su=map(vec,[r,s,RX,RU,SX,SU])
smallx=vec(S.kronecker_product(rsmall,xs));smallu=vec(S.kronecker_product(rsmall,us))
rows=[]
for name,q in priors.items():
 assert abs(np.trace(q)-1)<1e-12 and np.linalg.eigvalsh(q).min()>-1e-12
 direct=act(V,q);trans=act(U,direct);loss=direct.copy();loss[:3,:]=0;loss[:,:3]=0;lossprob=np.trace(loss).real;loss/=lossprob
 # old absorbing marginal identity inherited PR348
 expect=B@q@B.conj().T+proj(z)*(1-np.trace(B@q@B.conj().T))
 assert np.linalg.norm(old(trans)-expect)<1e-12
 for route,initial in [('full_direct',direct),('full_label_dephased',dephase(direct)),('full_controlled_reset',trans),('loss_only_unwhitened',loss)]:
  st=initial.copy();classical=dephase(initial);vals=[]
  for n in range(31):
   assert abs(np.trace(st)-1)<1e-11 and np.linalg.norm(record(st)-record(initial))<1e-11
   diagread=read(st);classread=read(classical)
   assert np.max(abs(diagread-classread))<1e-12 and np.linalg.norm(old(st)-old(classical))<1e-12
   minor=None;small=None;cross_error=None
   if route=='full_direct':
    pnum=q[1,1].real
    cross=np.vdot(rx,st@su);uu=float(np.vdot(ru,st@ru).real)
    expc=np.sqrt(30)*pnum/(18*3**n)
    cross_error=float(abs(cross-expc))
    assert cross_error<1e-12 and abs(uu)<1e-12
    witness=np.array([[np.vdot(v,pt(st)@w) for w in [ru,sx]] for v in [ru,sx]])
    minor=float(np.linalg.det(witness).real)
    assert abs(minor+5*pnum*pnum/(54*9**n))<1e-12
    if name=='uniform':
     small=float(np.linalg.det(np.array([[np.vdot(v,pt(st)@w) for w in [smallu,sx]] for v in [smallu,sx]])).real)
     assert abs(small+1/(36*9**n))<1e-12
    if name=='pure_x' and n>0:assert neg(st)<1e-12
   if route=='full_controlled_reset' and n>0:assert neg(st)<1e-12
   if route=='full_label_dephased':assert neg(st)<1e-12
   # Loss only diagonal priors have C12=0, rank-two survivor branches separable after first call.
   if route=='loss_only_unwhitened' and abs(q[0,1])<1e-12 and n>0:assert neg(st)<1e-12
   vals.append(dict(n=n,negativity=neg(st),pt_min=float(np.linalg.eigvalsh(pt(st))[0]),total=float(np.trace(st).real),flag_pair_read=diagread.tolist(),read_dephased_max=float(np.max(abs(diagread-classread))),carrier_dephased_error=float(np.linalg.norm(old(st)-old(classical))),record_marginal_error=float(np.linalg.norm(record(st)-record(initial))),witness_minor=minor,uniform_stronger_minor=small,universal_cross_error=cross_error))
   st=step(st);classical=step(classical)
  rows.append(dict(prior=name,route=route,p=float(q[1,1].real),loss_probability=float(lossprob),values=vals))
print(json.dumps(dict(pins=PINS,source_stack_order=['B','N1','N2','N0'],exact_amplitude_x_x=[str(v) for v in x_x],exact_amplitude_x_u=[str(v) for v in x_u],exact_amplitude_u_u=[str(v) for v in u_u],exact_minors=nchecked,rows=rows),sort_keys=True))
