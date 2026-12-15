"""Reconstruction of archived paired.py at 76ae1c1f...; NumPy only.
Derive an event-adaptive exchange line and test its scope. No stock caller.
"""
import numpy as np
from collections import Counter
from math import sqrt
I=np.eye(3,dtype=complex); z,x,u=I
P=lambda v: np.outer(v,v.conj()); dg=lambda a:a.conj().T
unit=lambda v:v/np.linalg.norm(v)
F=[I/sqrt(3),np.diag([1,-1,0])/sqrt(2),np.diag([1,1,-2])/sqrt(6)]
for i,j in ((0,1),(0,2),(1,2)):
    H=np.outer(I[i],I[j]);F.extend([(H+dg(H))/sqrt(2),1j*(H-dg(H))/sqrt(2)])
F=np.array(F)
op=lambda A:np.einsum('aij,ij->a',F.conj(),A)
unop=lambda v:np.einsum('a,aij->ij',v,F)
# pinned eta=.5
K=lambda q:(I+P(q))/sqrt(2)
token=lambda q:op((2*P(q)-I/3)/sqrt(3))
M=np.array([sqrt(3*(1-3/24)+1/24)*F[0],*[f/sqrt(24) for f in F[1:]]]);V=np.vstack(M)
red=lambda a:np.einsum('aiaj->ij',a.reshape(9,3,9,3))
act=lambda a,r:a@r@dg(a)
c=Counter();err=0.
def ck(name,a,b):
    global err
    e=float(np.max(np.abs(np.asarray(a)-np.asarray(b))));assert e<1e-10,(name,e)
    err=max(err,e);c[name]+=1

def support(r):
    e,b=np.linalg.eigh(r);return b[:,e>1e-10]@dg(b[:,e>1e-10])

def derive(q,sigma):
    # Mathematical access to the state support, not a one-copy procedure.
    k=K(q); ki=np.linalg.inv(k); S=support(act(ki,sigma)); a=S@q;b=(I-S)@q
    if min(np.linalg.norm(a),np.linalg.norm(b))<1e-10:return None,S
    xx=unit(a);zz=unit(b); e,basis=np.linalg.eigh(S-P(xx));uu=basis[:,-1]
    g=(np.kron(op(np.outer(uu,xx.conj())),zz)-np.kron(op(np.outer(zz,xx.conj())),uu))/sqrt(2)
    return (P(g),xx,uu,zz),S

def test(q,rho,expected=None):
    k=K(q);d=np.trace(act(k,rho)).real;sigma=act(k,rho)/d;t=token(q)
    # Recover event ray from token density via the *supplied* operator/slot map.
    T=P(t);w,b=np.linalg.eigh(T);a=unop(b[:,-1]);tr=np.trace(a);a=a*(tr.conj()/abs(tr))
    qP=(sqrt(3)*a+I/3)/2;ck('token decode',qP,P(q))
    e,b=np.linalg.eigh(qP);qd=b[:,-1]
    ans,S=derive(qd,sigma);ck('pre-event support recovery',S,support(rho))
    if ans is None:return None
    G,xx,uu,zz=ans; ck('writer quiet',G@V,0);ck('projector',G@G,G)
    R=np.eye(27)-2*G;ck('unitary',R@dg(R),np.eye(27))
    j=np.kron(P(t),sigma);out=red(act(R,j));gain=np.trace((I-S)@(out-sigma)).real
    a2=np.vdot(q,S@q).real;b2=1-a2
    exact=(2/3)*a2*b2*np.vdot(uu,rho@uu).real/d
    ck('gain formula',gain,exact);ck('trace',np.trace(out),1)
    if expected is not None:ck('focused archived gain',gain,expected)
    # Coordinate-free projector under a common carrier basis transformation
    # and induced record conjugation; independently randomized phase of u.
    rr=np.random.default_rng(13); U=np.linalg.qr(rr.normal(size=(3,3))+1j*rr.normal(size=(3,3)))[0]
    A=np.column_stack([op(U@f@dg(U)) for f in F]);lift=np.kron(A,U)
    an,_=derive(U@qd,act(U,sigma));ck('common frame covariance',an[0],act(lift,G))
    return gain,G,sigma,d
rho=np.array([[0,0,0],[0,9/14,-sqrt(12)/14],[0,-sqrt(12)/14,5/14]],complex)
# Archived raw loss pointer density has off-diagonal -sqrt(12)/14.
q=unit(x+z); gain,G,sigma,d=test(q,rho,2/33)
ck('focused density',d,55/56)
print('archived focus density',d,'gain',gain)
# Verify focused line lies in the pinned forbidden coordinate sector.
Z=np.diag([float(np.linalg.norm(m[l,:])<1e-12) for m in M for l in range(3)])
ck('focused line in Z',Z@G,G)
# For focus q, all operators in I, A0, VV†, Z, token projector and local
# carrier coordinate projectors leave the target missing vector a invariant
# or annihilate it. Thus no polynomial transfers into a from its complement.
a=np.kron(op(np.outer(u,x.conj())),z); b=np.kron(op(np.outer(z,x.conj())),u)
for name,A in [('writer',V@dg(V)),('slot0',np.kron(P(np.eye(9)[0]),I)),('Z',Z),('token',np.kron(P(token(q)),I)), *[(f'carrier{i}',np.kron(np.eye(9),P(v))) for i,v in enumerate(I)]]:
    ck('missing line invariant '+name,A@a,np.vdot(a,A@a)*a)
    ck('no incoming coupling '+name,np.vdot(a,A@b),0)
ck('reflection transfers to missing line',abs(np.vdot(a,(np.eye(27)-2*G)@b)),1)
# Quiet full-rank rank-2 posterior families, all with the SAME q token.
# Any pure y is contained in a q-containing plane; use nine quiet states
# near informationally complete pure-state projectors for finite check.
qb=np.column_stack([q,unit(x-z),u]);ys=[qb[:,i] for i in range(3)]
for i,j in ((0,1),(0,2),(1,2)):
    ys.extend([unit(qb[:,i]+qb[:,j]),unit(qb[:,i]+1j*qb[:,j])])
quiet=[]
for y in ys:
    v=q-y*np.vdot(y,q)
    if np.linalg.norm(v)<1e-10:v=qb[:,1]
    v=unit(v);s=.875*P(y)+.125*P(v)
    ki=np.linalg.inv(K(q));r=act(ki,s);r/=np.trace(r)
    an,ps=derive(q,s);assert an is None;ck('quiet plane contains q',ps@q,q)
    quiet.append(s)
A=np.column_stack([s.reshape(-1) for s in quiet]);ck('quiet span rank',np.linalg.matrix_rank(A),9)
coef=np.linalg.solve(A,sigma.reshape(-1));ck('active state quiet linear reconstruction',A@coef,sigma.reshape(-1));ck('real coefficients',coef.imag,0)
print('finite quiet span rank',np.linalg.matrix_rank(A),'l1 coefficients',sum(abs(coef)), 'finite quiet probability error lower bound',gain/sum(abs(coef)))
# random complex full rank on a plane, generic q; positive gain for each.
rng=np.random.default_rng(20261214)
for _ in range(100):
    U=np.linalg.qr(rng.normal(size=(3,3))+1j*rng.normal(size=(3,3)))[0];a=rng.normal(size=(2,2))+1j*rng.normal(size=(2,2));r=a@dg(a);r/=np.trace(r);r=U[:,:2]@r@dg(U[:,:2]);q0=unit(rng.normal(size=3)+1j*rng.normal(size=3));ans=test(q0,r);assert ans[0]>0
    for qquiet in (U[:,0],U[:,2]):
        k=K(qquiet);s=act(k,r);s/=np.trace(s);an,ps=derive(qquiet,s);assert an is None;ck('quiet original support',ps,support(r))
print('checks',sum(c.values()),'max residual',err)
print(dict(c))
