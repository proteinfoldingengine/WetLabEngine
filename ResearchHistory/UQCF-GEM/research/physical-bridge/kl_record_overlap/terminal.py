"""Two-leaf record overlaps. Replay archived source, then vary the completion."""
from pathlib import Path
from hashlib import sha1
from io import StringIO
from contextlib import redirect_stdout
import runpy
import numpy as np
if not __debug__: raise RuntimeError('enable assertions')
archive=Path(__file__).resolve().parents[1]/'kl_correction_reference_reuse'
for f,h in [('response.py','fc3623572f5104356d576b67b9bae53bce85b728'),
            ('pins.json','6c95f56692f907d87a9663000e1771e8a032b291')]:
    b=(archive/f).read_bytes()
    assert sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()==h
with redirect_stdout(StringIO()):
    stock=runpy.run_path(str(archive/'response.py'))['stock']
S,T,legal,lift,h=[stock[k] for k in ('S','T','legal','lift','h')]
idx=[S.index(t) for t in T]
one=[s for s in S if s.count(3)==1]
d=(3,3)
assert len(S)==9 and len(T)==4 and len(one)==4
I=[S.index(s) for s in one]
def eq(x,y):
    assert np.max(abs(np.asarray(x)-np.asarray(y)))<1e-10
def validate(V,sym):
    m=V.shape[1]
    assert V.shape==(4,m,9)
    prob=(abs(V)**2).sum(axis=1)
    W=np.zeros((9,m,9),complex)
    W[idx]=V
    W=W.reshape(9*m,9)
    eq(W.conj().T@W,np.eye(9))
    B=np.kron(np.eye(9),np.eye(m)[:,:1])
    delta=B-W
    U=np.eye(9*m)-delta@delta.conj().T
    eq(U.conj().T@U,np.eye(9*m))
    eq(U@B,W)
    for i,s in enumerate(S):
        for j,t in enumerate(T):
            if t not in legal[s]:
                eq(prob[j,i],0)
        if s in T: eq(W[:,i],B[:,i])
    if sym:
        for k,f in enumerate([lambda s:s[::-1],lambda s:tuple(3-z if z!=3 else 3 for z in s)]):
            labels=list(range(m))
            if not k: labels[1:3]=[2,1]
            G=np.kron(np.eye(9)[[S.index(f(s)) for s in S]],np.eye(m)[labels])
            eq(U@G,G@U)
    return prob
def inspect(V,sym=True):
    prob=validate(V,sym)
    p=prob[h==1][:,I].sum(axis=0)
    q=prob[h==1,-1].sum()
    assert np.all((p>0)&(p<1))
    G=np.array([R.conj().T@R for R in V])
    effect=G[h==1].sum(axis=0)
    eq(effect[np.ix_(I,I)],np.diag(p))
    z=effect[I,-1]
    eq(G[h==2].sum(axis=0)[I,-1],-z)
    leak=0
    gammas=[]
    for j,t in enumerate(T):
        J=[S.index(s) for s in one if t in legal[s]]
        axes=V[j][:,J]/np.sqrt(prob[j,J])
        eq(axes.conj().T@axes,np.eye(2))
        y=V[j,:,-1]
        lost=y-axes@(axes.conj().T@y)
        leak+=np.vdot(lost,lost).real
        gammas.extend(abs(axes.conj().T@y)/np.linalg.norm(y))
    eq(leak+sum(abs(z)**2/(p*(1-p))),1)
    if V.shape[1]==3: eq(leak,0)
    if sym:
        eq(p,p[0])
        eq(z,z[0])
        if V.shape[1]==3:
            eq(q,1-p[0])
            eq(gammas,np.ones(8)/np.sqrt(2))
            eq(abs(z[0]),np.sqrt(p[0]*(1-p[0]))/2)
        if abs(p[0]-.5)<1e-10 and abs(q-.5)<1e-10:
            eq(2*np.linalg.norm(z),np.sqrt(max(0.,1-leak)))
    return q,z,leak,np.array(gammas),effect

# General construction. A single's same and split components are positive.
def build(p,z,extra=None):
    m=3 if extra is None else 4
    V=np.zeros((4,m,9),complex)
    V[:,0,idx]=np.eye(4)
    for i,s in enumerate(one):
        for t in legal[s]:
            j=T.index(t)
            b=1+s.index(3)
            a=np.sqrt(p[i] if h[j]==1 else 1-p[i])
            V[j,b,I[i]]=a
            V[j,b,-1]=(1 if h[j]==1 else -1)*z[i]/a
    if extra is not None: V[:,3,-1]=extra
    return V

def contrast(effect,v):
    a=np.zeros(9,complex)
    a[I]=v
    dvec=np.eye(9)[-1]
    eq(np.vdot(a,a),1)
    return [np.vdot(w,effect@w).real/2 for w in [a+dvec,a-dvec]]
print('Verified pinned atomic and reversible replays, all 9 inputs, 4 terminals')
for u,v in [(.6,.8),(.8,.6),(2**-.5,2**-.5),(2**-.5,-2**-.5)]:
    V=lift(u,v).reshape(9,3,9)[idx]
    q,z,leak,g,F=inspect(V)
    print('stock p=%.3f q=%.3f |gamma|=%.9f single-pair gap=%.6f collective gap=%.6f'%
          (v*v,q,g[0],2*abs(z[0]),2*np.linalg.norm(z)))
    if abs(u*u-.5)<1e-10: eq(sorted(contrast(F,np.ones(4)/2)),[0,1])
rng=np.random.default_rng(2516)
for i in range(300):
    p=rng.uniform(.02,.98,4)
    c=rng.normal(size=4)+1j*rng.normal(size=4)
    c/=np.linalg.norm(c)
    z=c*np.sqrt(p*(1-p))
    q,zz,leak,g,F=inspect(build(p,z),False)
    eq(z,zz)
    block=F[np.ix_(I+[8],I+[8])]
    eq(np.linalg.eigvalsh(block)[[0,-1]],[0,1])
print('300 asymmetric 3D completions passed the sum rule and extremal cover tests')
p=np.full(4,.5)
for i in range(2):
    z=np.array([.5 if s.index(3)==i else 0 for s in one])/np.sqrt(2)
    q,zz,leak,g,F=inspect(build(p,z),False)
    eq(sorted(g),[0]*4+[1]*4)
    eq(contrast(F,z/.5),[1,0])
print('Same balanced table without exchange symmetry: four overlaps 0, four 1')
for lam in [0,.25,.5,.75,1]:
    V=build(p,np.full(4,lam/4),np.full(4,np.sqrt(1-lam**2)/2))
    q,z,leak,g,F=inspect(V)
    eq(g,np.full(8,lam/np.sqrt(2)))
    eq(contrast(F,np.ones(4)/2),[(1+lam)/2,(1-lam)/2])
    print('4D symmetric lambda=%.2f leak=%.4f |gamma|=%.9f collective gap=%.2f'%
          (lam,leak,g[0],2*np.linalg.norm(z)))
for phase in np.exp(2j*np.pi*np.arange(48)/48):
    V=build(p,np.full(4,phase/4))
    q,z,leak,g,F=inspect(V)
    eq(contrast(F,np.ones(4)/2),[(1+phase.real)/2,(1-phase.real)/2])
print('48 orientations of the 3D model: overlap magnitude fixed, response to fixed signs varies')
print('PASS')
