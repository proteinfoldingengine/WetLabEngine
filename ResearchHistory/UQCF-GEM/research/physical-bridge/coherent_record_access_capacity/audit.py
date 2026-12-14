import itertools, math, json
from fractions import Fraction as F
import numpy as np
from scipy.linalg import null_space
rng=np.random.default_rng(20261213)
checks=0; maxerr=0.
def ck(a,b,tol=1e-10):
 global checks,maxerr
 v=float(np.max(np.abs(np.asarray(a)-np.asarray(b))))
 checks+=1; maxerr=max(maxerr,v); assert v<tol,(checks,v)
def dg(x):return x.conj().T
def pr(v):return np.outer(v,v.conj())
def kron(*xs):
 r=np.ones((1,1))
 for x in xs:r=np.kron(r,x)
 return r
def perm(n,d,p):
 return np.eye(d**n).reshape(*([d]*n),d**n).transpose(*p,n).reshape(d**n,d**n)
def perms(n,d):
 p=list(itertools.permutations(range(n))); mats=[perm(n,d,t) for t in p]
 s=sum(mats)/math.factorial(n)
 a=sum((-1)**sum(t[i]>t[j] for i in range(n) for j in range(i+1,n))*M for t,M in zip(p,mats))/math.factorial(n)
 return s,a
# Reconstruct stopped legs using original pinned predictive_consumer.py projectors.
I=np.eye(3);z,x,u=I
P0,P1,P2=[I-pr(v/np.linalg.norm(v)) for v in (z,z+x,z+x+u)]
K=[I-P0,(I-P1)@P0,(I-P2)@P1@P0,(I-P0)@P2@P1@P0,P0@P2@P1@P0]
ck(sum(dg(k)@k for k in K),I); ck(dg(K[2])@K[2],pr(u)/3)
V=np.stack(K); a,b=V[:,0,1][[1,3,4]],V[:,1,1][[1,3,4]]
ck(a,[.5,-.5,0]); ck(b,[.5,0,.5]); ck(V[:,:,0],np.outer(np.eye(5)[0],z)); ck(V[:,:,1][[0,2]],0)
J=np.column_stack([a,b,np.zeros(3)]) # row record L, column carrier
R=J.T@J.conj(); ck(R,np.array([[.5,.25,0],[.25,.5,0],[0,0,0]])); ck(np.linalg.eigvalsh(R),[0,.25,.75])
# x column exact leakage for 0 or 1 accessible record and for 2 accessible records.
def tail(e,d):return sum(sorted(e,reverse=True)[d:])
def lam(n):return [F(3**(n-j),4**n) for j in range(n+1) for _ in range(math.comb(n,j))]
rows=[]
for m in range(2,13):
 l0=tail(lam(m),2**(m-1)); l2=tail([s*t for s in (F(9,16),F(3,16),F(1,16)) for t in lam(m-2)],2**(m-1))
 assert l0>0 and l2>0
 rows.append(dict(participants=m,zero_or_one_record=str(l0),two_records=str(l2),three_records='0' if m>=3 else None))
# Exact full-space carrier eigenvalues, and direct tensor symmetric block projection.
for m in (2,3,4):
 RR=kron(*([R]*m)); ec=np.linalg.eigvalsh(RR); l0=sum(ec[:-2**(m-1)])
 ck(l0,float(F(rows[m-2]['zero_or_one_record'])))
 S,A=perms(2,3); Y=kron(J,J); rs=(S@Y).T@(S@Y).conj(); ra=(A@Y).T@(A@Y).conj()
 ck(np.sort(np.linalg.eigvalsh(rs)[-3:]),[1/16,3/16,9/16]); ck(np.linalg.eigvalsh(ra)[-1],3/16)
 if m>2: rs=kron(rs,*([R]*(m-2))); ra=kron(ra,*([R]*(m-2)))
 ck(sum(np.linalg.eigvalsh(rs)[:-2**(m-1)]),float(F(rows[m-2]['two_records'])))
 ck(sum(np.linalg.eigvalsh(ra)[:-2**(m-1)]),0)
# Explicit m=3 attaining construction, with accessible record on target.
# Rank-ordered carrier eigenbasis -> desired quiet subspace then its orthogonal complement.
# Build unitary mapping largest carrier modes into target z, others z/x.
m=3; d=3**m; quiet=np.column_stack([kron(z,v,w).reshape(-1) for v in (z,x) for w in (z,x)])
Q=quiet@dg(quiet); Fbasis=np.column_stack([quiet]+[kron(z,v,w).reshape(-1,1) for v,w in ((u,z),(u,x),(z,u),(x,u),(u,u))]); Fbasis=np.column_stack([Fbasis,null_space(dg(Fbasis))]); ck(dg(Fbasis)@Fbasis,np.eye(d))
def optimal(M):
 e,v=np.linalg.eigh(M); v=v[:,::-1]; e=e[::-1]
 U=Fbasis@dg(v); ck(dg(U)@U,np.eye(d)); return U,float(sum(e[4:]))
Y=kron(J,J,J); RR=kron(R,R,R)
U0,l0=optimal(RR); ck(np.trace((np.eye(d)-Q)@U0@RR@dg(U0)),5/32)
S2,A2=perms(2,3); pair=kron(J,J)
Ms=kron((S2@pair).T@(S2@pair).conj(),R); Ma=kron((A2@pair).T@(A2@pair).conj(),R)
Us,ls=optimal(Ms); Ua,la=optimal(Ma); ck(ls+la,1/16)
# m=3 all records: central projectors are sufficient to attain zero.
S3,A3=perms(3,3); H3=np.eye(d)-S3-A3
Ps=[S3,H3,A3]; U3=[]
for P in Ps:
 M=(P@Y).T@(P@Y).conj(); U,L=optimal(M); ck(L,0); U3.append(U)
# Coarse target record L is protected; input target z belongs to distinct tag0 sector where coupling is identity.
# Common unknown G rotates every L record. Test actual coherent tensor and omitted-access controls.
for _ in range(40):
 G=np.linalg.qr(rng.normal(size=(3,3))+1j*rng.normal(size=(3,3)))[0]
 YG=kron(G@J,G@J,G@J)
 y0=YG@U0.T; ck(np.linalg.norm(y0@ (np.eye(d)-Q).T)**2,5/32)
 y2=(kron(S2,I)@YG)@Us.T+(kron(A2,I)@YG)@Ua.T
 ck(np.linalg.norm(y2@(np.eye(d)-Q).T)**2,1/16)
 y3=sum((P@YG)@U.T for P,U in zip(Ps,U3)); ck(np.linalg.norm(y3@(np.eye(d)-Q).T)**2,0); ck(np.linalg.norm(y3)**2,1)
 # Global inverse and covariance preserve complex logical/reference cross terms with the untouched tag0 branch.
 back=sum((P@y3)@U.conj() for P,U in zip(Ps,U3)); ck(back,YG)
 # Target x column attains leakage with target exactly anchored; all leakage in exactly one earlier u.
 for out,leak in ((y0,5/32),(y2,1/16),(y3,0)):
  T=out.reshape(27,3,3,3)
  ck(np.sum(abs(T[:,1:,:,:])**2),0)
  ck(np.sum(abs(T[:,:,2,:])**2)+np.sum(abs(T[:,:,:,2])**2),leak)
  ck(np.sum(abs(T[:,:,2,2])**2),0)
 # Full protected target-vacuum column, no read of target's logical value.
 # On target record tag0 identity is applied; the L sector undergoes the fixed unitary.
 yvac=kron(np.outer(np.ones(1),z),G@J,G@J) # 9 rows, 27 carrier columns
 # Embed tag0 and L into disjoint target record sectors (1+3)*9 rows.
 A=np.vstack([yvac,np.zeros_like(YG)]); B=np.vstack([np.zeros_like(yvac),YG])
 coeff=rng.normal(size=(2,2))+1j*rng.normal(size=(2,2)); coeff/=np.linalg.norm(coeff)
 initial=A[:,:,None]*coeff[0]+B[:,:,None]*coeff[1]
 for out,Uroute in ((y2,'two'),(y3,'three')):
  Bout=np.vstack([np.zeros_like(yvac),out]); output=A[:,:,None]*coeff[0]+Bout[:,:,None]*coeff[1]
  ck(np.linalg.norm(output)**2,1)
  ck(np.einsum('abr,abs->rs',output.conj(),output),np.einsum('abr,abs->rs',initial.conj(),initial))
  if Uroute=='three':
   ck(np.linalg.norm(np.einsum('ab,ibr->iar',np.eye(d)-Q,output))**2,0)
# Carriers-only plus pointwise protection of the target z column: Q has full support
# from Schmidt rank 4 on the two earlier pairs; fixing Q forbids incoming x-space into Q.
# A target-anchor unitary fixing Q and routing four x-D-D basis vectors to one-u slots attains 1/2.
Xsub=np.column_stack([kron(x,v,w).reshape(-1) for v in (z,x) for w in (z,x)])
Bsub=Fbasis[:,4:8]; Uprotect=np.eye(27)-Xsub@dg(Xsub)-Bsub@dg(Bsub)+Xsub@dg(Bsub)+Bsub@dg(Xsub)
ck(dg(Uprotect)@Uprotect,np.eye(27)); ck(Uprotect@Q,Q)
protected=YG@Uprotect.T
ck(np.linalg.norm(protected@(np.eye(d)-Q).T)**2,.5)
ck(np.sum(abs(protected.reshape(27,3,3,3)[:,1:,:,:])**2),0)
# Erase third record orientation while retaining its carrier. Sym^3 branch multiplicity density.
# Partial trace S3 over its last record = 5/3*S2 (then I/3 ->5/9).
partial=np.einsum('abicdi->abcd',S3.reshape(3,3,3,3,3,3)).reshape(9,9)
ck(partial,5*S2/3)
Ms3=(S3@Y).T@(S3@Y).conj()
Mlost=5*Ms/9
# Explicit contraction over inaccessible third record and supplied randomized record output.
# rho_A on record+carrier first two pure pairs, third carrier marginal R.
# For each basis record state and eigencarrier of R, form amplitude matrix.
vals,vecs=np.linalg.eigh(R); Ml2=np.zeros((27,27),complex)
for i in range(3):
 for j in range(3):
  if vals[j]>1e-12:
   Z=kron(pair,np.outer(np.eye(3)[i],vecs[:,j])*np.sqrt(vals[j]/3))
   Zp=S3@Z; Ml2+=Zp.T@Zp.conj()
ck(Ml2,Mlost)
noise=[]
for p in np.linspace(0,1,21):
 M=(1-p)*Ms3+p*Mlost
 eig=np.linalg.eigvalsh(M); t=float(sum(eig[:-4])); formula=min(5*p/48,(1+11*p/9)/64)
 ck(t,formula)
 noise.append(dict(erasure_probability=float(p),symmetric_sector_leakage_floor=formula))
# Source-level reconstruction, not import; exact rational controls above, independent of tolerance.
res=dict(checks=checks,max_residual=maxerr,participants_table=rows,three_participant_x_column_leakage={'0_or_1_records':5/32,'2_records':1/16,'3_records':0},carrier_only_with_pointwise_target_vacuum_protection=.5,independent_third_record_erasure_floor=noise,common_complex_frame_trials=40,source_scope='reconstructed original stopped projectors; supplied covariance, record access, distinguished target and authored unitary; no participant exchange symmetry')
print(json.dumps(res,indent=2,sort_keys=True))
