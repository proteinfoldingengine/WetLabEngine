"""Conditional guarded record-mediator construction. Not a native runtime import."""
import json, numpy as np
from scipy.linalg import expm
rng=np.random.default_rng(20261214)
I=np.eye(3); z,x,u=I; Ir=np.eye(5); R0=Ir[:,0]; R3=Ir[:,3]
dag=lambda a:a.conj().T
p=lambda v:np.outer(v,v.conj())/np.vdot(v,v)
errors=[]
def ck(a,b,tol=2e-10):
 e=float(np.max(np.abs(np.asarray(a)-np.asarray(b))))
 assert e<tol,e
 errors.append(e)
def rank(a): return int(np.linalg.matrix_rank(a,tol=1e-10))
def support(m):
 a,s,_=np.linalg.svd(m,full_matrices=False); a=a[:,s>1e-10]; return a@dag(a)
def pinvsqrt(m):
 s,v=np.linalg.eigh((m+dag(m))/2); w=np.zeros_like(s); w[s>1e-10]=1/np.sqrt(s[s>1e-10]); return (v*w)@dag(v)
P0,P1,P2=[I-p(v) for v in (z,z+x,z+x+u)]
K=np.array([I-P0,(I-P1)@P0,(I-P2)@P1@P0,(I-P0)@P2@P1@P0,P0@P2@P1@P0],complex)
r,t=1/np.sqrt(2),1/np.sqrt(3)
Rz=np.array([[r,r,0],[-r,r,0],[0,0,1]])
Rx=np.array([[t,t,t],[-t,(1+t)/2,(t-1)/2],[-t,(t-1)/2,(1+t)/2]])
Au=np.array([[1,0,0],[0,r,r],[0,-r,r]])
U=np.array([Rz,Au@Rx,Au],complex)
# Order O,R,C throughout. Writer maps O,input C -> O,R,C.
def build(K,z,P0,U,ob):
 W=K.reshape(15,3); ck(dag(W)@W,I)
 E=Ir-support((P0@K).reshape(5,9))
 A=P0@K@P0; cm=np.vstack([a@b-b@a for a in A for b in A]); X=P0-support(dag(cm)); D=p(z)+X
 ck(E@E,E);ck(X@X,X);ck(D@D,D);assert rank(E)==2 and rank(X)==1
 # Canonical identification: no fine record labels or vector in X chosen.
 B=E@np.kron(Ir,z.conj()[None,:])@W@D
 J=B@pinvsqrt(dag(B)@B)
 ck(dag(J)@J,D);ck(J@dag(J),E)
 # Complete guarded swap, using the partial isometry J:D->E.
 S=np.eye(15,dtype=complex)-np.kron(E,D)
 for j in range(5):
  for k in range(3):
   S+=np.outer(np.kron(J[:,k],dag(J)[:,j]),np.kron(Ir[:,j],I[:,k]).conj())
 ck(dag(S),S);ck(S@S,np.eye(15));ck(S@np.kron(Ir-E,I),np.kron(Ir-E,I))
 # Plane rotation G_i from z to a_i: a_i's phase is given by the pinned U.
 G=[]; Aors=[]
 for ui in U:
  a=ui@z; ck(D@a,a);co=np.vdot(z,a).real; ck(np.vdot(z,a).imag,0)
  # rank-one rotation with no external chosen x-vector; Kato direct rotation
  P,Q=p(z),p(a); d=I-(P-Q)@(P-Q)
  gi=(Q@P+(I-Q)@(I-P))@pinvsqrt(d)
  ck(gi@z,a); ck(dag(gi)@gi,I);ck(gi@D,D@gi);G.append(gi)
  ai=Ir-E+J@gi@dag(J);ck(dag(ai)@ai,Ir);Aors.append(ai)
 M=sum(np.kron(p(ob[:,i]),np.kron(Aors[i],I)) for i in range(3))
 L=np.kron(I,S); Wjoint=np.kron(I,W)
 V=sum(np.kron(p(ob[:,i]),np.kron(E,U[i])+np.kron(Ir-E,I)) for i in range(3))@Wjoint
 out=L@M@L@Wjoint;ck(out,V)
 N=np.kron(I,np.kron(Ir-E,I))@Wjoint
 ck(L@N,N);ck(M@N,N)
 ck(dag(L)@L,np.eye(45));ck(dag(M)@M,np.eye(45));ck(dag(out)@out,np.eye(9))
 # Actual transformation, full pure input and reference.
 ref=rng.normal(size=9*4)+1j*rng.normal(size=9*4);ref/=np.linalg.norm(ref)
 ck(np.kron(out,np.eye(4))@ref,np.kron(V,np.eye(4))@ref)
 return E,X,D,B,J,S,G,Aors,L,M,Wjoint,V
E,X,D,B,J,S,G,Aors,L,M,Wjoint,V=build(K,z,P0,U,I)
ck(E,np.diag([1,0,0,1,0]));ck(X,p(x));ck(B[:,0],R0);ck(B[:,1],-R3/2);ck(np.linalg.svd(B,compute_uv=False),[1,.5,0]);ck(J[:,0],R0);ck(J[:,1],-R3)
q=(2*x-3*u)/np.sqrt(13); W=K.reshape(15,3); vq=W@q
assert rank(vq.reshape(5,3))==3
ck(np.kron(E,I)@vq,0)
for i in range(3):
 a=np.kron(I[:,i],vq); ck(L@a,a);ck(M@a,a);ck(L@M@L@a,a)
# Important false-start control: first swap is idle even on actual failure tag 0, carrier z.
for i in range(3):
 v=np.kron(I[:,i],np.kron(R0,z));ck(L@v,v);ck(L@M@L@v,np.kron(I[:,i],np.kron(R0,U[i]@z)))
# On another component the first contact moves the logical carrier; no-failure sector stays quiet.
v=np.kron(R3,z);ck(abs(np.vdot(v,S@v)),0)
for n in range(100):
 def unitary(d):return np.linalg.qr(rng.normal(size=(d,d))+1j*rng.normal(size=(d,d)))[0]
 br,bc,bo=unitary(5),unitary(3),unitary(3); eta=np.exp(1j*rng.uniform(-np.pi,np.pi))
 kr=np.array([sum(br[j,k]*bc@K[k]@dag(bc) for k in range(5)) for j in range(5)])
 er,xr,dr,_,jr,sr,gr,ar,lr,mr,wr,vr=build(kr,eta*bc@z,bc@P0@dag(bc),np.array([bc@ui@dag(bc) for ui in U]),bo)
 ck(er,br@E@dag(br));ck(xr,bc@X@dag(bc));ck(dr,bc@D@dag(bc));ck(jr,eta.conjugate()*br@J@dag(bc))
 frame=np.kron(bo,np.kron(br,bc)); ck(lr,frame@L@dag(frame));ck(mr,frame@M@dag(frame));ck(vr,frame@V@dag(np.kron(bo,bc)))
# Optional simultaneous supplied pair Hamiltonian: no time switching, not the exact target.
# h_RC=(I-S)/2 has no effect on R complement E; h_OR contains rotation generators within E.
# Units hbar=1 and exchange scale=1 are arbitrary diagnostic choices.
angles=np.array([-np.pi/4,-np.arctan(np.sqrt(2)),0.]); Y=1j*(np.outer(x,z)-np.outer(z,x))
# exp(-i theta Y) z=cos theta z+sin theta x
for i in range(3):ck(expm(-1j*angles[i]*Y),G[i])
hRC=np.kron(I,(np.eye(15)-S)/2)
hOR=sum(np.kron(p(I[:,i]),np.kron(angles[i]*J@Y@dag(J),I)) for i in range(3))
h=hRC+hOR;ck(dag(h),h)
N=np.kron(I,np.kron(Ir-E,I))@Wjoint
ck(h@N,0);ck(hRC@N,0);ck(hOR@N,0)
# Old-pointer sector z, x, u, reached failure |record0,z>.
# hRC alone annihilates this state; hOR starts a record motion; carrier-x probability begins at t^4 theta^2/16.
rows=[]
for i in range(3):
 v=np.kron(I[:,i],np.kron(R0,z)); f=np.kron(I,np.kron(Ir,p(x)))
 ck(hRC@v,0);ck(f@h@v,0)
 # factor t^2/2 from exponential and coupling amplitude 1/2 from exchange.
 ck(np.linalg.norm(f@h@h@v)**2/4,angles[i]**2/16)
 for dt in (.001,.002,.005,.01):
  a=expm(-1j*dt*h)@v; prob=float(np.vdot(a,f@a).real)
  if i!=2: assert abs(prob/dt**4-angles[i]**2/16)<2e-5
  else: ck(prob,0)
  rows.append(dict(sector=i,parameter=dt,pass_x_probability=prob,leading_coefficient=angles[i]**2/16))
# Exact form of each guarded simultaneous two-qubit block in Y eigenbasis.
# Equal-Y states have energies +/- beta; the mixed block is kappa I-kappa X+beta Z.
# If arbitrary record states must return intact while carrier z rotates, the
# off-diagonal mixed-block term must vanish. For kappa!=0 this forces a scalar
# mixed block, inconsistent with target eigenphases exp(+/- i theta) for theta !=0 mod pi.
ys,yv=np.linalg.eigh(Y); yp=yv[:,ys>.5][:,0]; ym=yv[:,ys<-.5][:,0]
F2=np.column_stack([np.kron(J@a,b) for a,b in ((yp,yp),(yp,ym),(ym,yp),(ym,ym))])
for i in range(3):
 beta=angles[i]; kappa=.5
 hi=h[i*15:(i+1)*15,i*15:(i+1)*15]
 H2=dag(F2)@hi@F2
 exact=np.array([[beta,0,0,0],[0,kappa+beta,-kappa,0],[0,-kappa,kappa-beta,0],[0,0,0,-beta]])
 ck(H2,exact)
 target=np.kron(Ir,G[i]); expected=np.diag([np.exp(-1j*beta),np.exp(1j*beta),np.exp(-1j*beta),np.exp(1j*beta)])
 ck(dag(F2)@target@F2,expected)
 if i<2: assert abs(expected[1,1]-expected[2,2])>1
print(json.dumps(dict(comparisons=len(errors),max_abs_residual=max(errors),frame_trials=100,quiet_contacts_fix_nonfailure=True,coherent_writer_residual=float(np.max(abs(L@M@L@Wjoint-V))),failure_map_singular_values=np.linalg.svd(B,compute_uv=False).tolist(),simultaneous_generator_control=rows,scope='reconstructed pinned equations; supplied pair contact access, operators and exact sequence, or supplied continuous Hamiltonian/scale; not a native launch'),indent=2))
