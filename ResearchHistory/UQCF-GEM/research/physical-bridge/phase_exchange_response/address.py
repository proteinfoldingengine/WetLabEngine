"""Run with OPENBLAS_NUM_THREADS=1 python address.py [pinned joint_opening_continuation folder]."""
import contextlib, hashlib, io, json, sys
from pathlib import Path
import numpy as np
root=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parent/'stock'
src=(root/'paired.py').read_bytes()
assert hashlib.sha1(f'blob {len(src)}\0'.encode()+src).hexdigest()=='22344bc87078f992bade8ed5ead9e297a0d144b9'
sys.path.insert(0,str(root))
with contextlib.redirect_stdout(io.StringIO()) as stream:
    import paired as p
original=json.loads(stream.getvalue())
print('archived max residual',original['max_residual'])
rng=np.random.default_rng(1591)
z,x,u=np.eye(3,dtype=complex)
V=p.writer(.5)
q=p.unit(z+x)
gX=p.exchanged(x,u,z)[2];gZ=p.exchanged(z,u,x)[2];gU=p.exchanged(u,x,z)[2]
def prep(d):
    chi=np.sqrt(3)*d+np.sqrt(2)*(x if d is z else z)+np.sqrt(6)*u
    S=p.I-p.pr(d)
    r=S@(p.I-p.pr(chi)/11)@S
    return r/np.trace(r)
def D(r,t):return np.linalg.norm(r-t,ord='nuc')/2
def refl(j,g):
    R=p.J-2*p.pr(g)
    return R@j@R
_,s1,j1=p.pair(prep(z),q,.5,V)
_,s2,j2=p.pair(prep(x),q,.5,V)
w1,w2=refl(j1,gX),refl(j2,gZ)
errs=[]
def check(actual,want):
    err=np.linalg.norm(np.asarray(actual)-np.asarray(want))
    assert err<1e-11,err
    errs.append(err)
G=np.stack([gX,gZ,gU],axis=1)
check(G.conj().T@G,p.I)
check(G.conj().T@V,0)
for old,j,out,g in [(z,j1,w1,gX),(x,j2,w2,gZ)]:
    S=p.I-p.pr(old)
    check([p.expect(j,t) for t in G.T],[1/33,1/33,0])
    check(p.red(out),p.transfer(j,g))
    check(p.expect(p.red(out-j),old),2/33)
    target=p.unit(S@q)
    check(p.pr(p.exchanged(target,u,old)[2]),p.pr(g))
    check(p.red(refl(j,gU)),p.red(j))
    # Density-matrix reconstruction, not a one-pair physical operation.
    K=p.W.kraus(p.pr(q),.5)
    Ki=np.linalg.inv(K)
    back=Ki@p.red(j)@Ki
    check(back/np.trace(back),prep(old))
    check(back@np.linalg.pinv(back),S)
    # Trial of the symmetric alternative using every exchange in the chosen triad.
    allR=p.J-2*G@G.conj().T
    change=p.red(allR@j@allR-j)
    check(np.diag(change),[2/33,2/33,-4/33])
    check(allR@V,V)
    check(p.red(p.J@j@p.J),p.red(j))
print('equal line weights x,z,u', [p.expect(j1,t) for t in G.T])
din=D(j1,j2); dout=D(w1,w2); reduced=D(p.red(w1),p.red(w2))
check(din,4*np.sqrt(87)/55)
check(dout,4*np.sqrt(887+198*np.sqrt(2))/165)
assert reduced<din<dout
print('distance input, joint output, carrier output',din,dout,reduced)
print('joint worst-case error floor',(dout-din)/2)
print('equal-prior best single-copy identification',(1+din)/2)
# Unambiguous identification on the two histories. Effects lift by record identity.
fx=p.pr(p.unit(3*x-z))*5/8
fz=p.pr(p.unit(3*z-x))*5/8
assert np.min(np.linalg.eigvalsh(p.I-fx-fz))>-1e-12
for r,f,h in [(s1,fx,fz),(s2,fz,fx)]:
    check(p.tr(f@r),18/55)
    check(p.tr(h@r),0)
print('unambiguous probability',18/55)
# Different priors for a scope control on the carrier-only task.
for eps in [1e-2,1e-4]:
    pair=[]
    for v in [x,z]:
        _,_,j=p.pair((1-eps)*p.pr(u)+eps*p.pr(v),q,.5,V)
        pair.append(j)
    d=D(*pair)
    e=D(p.transfer(pair[0],gX),p.transfer(pair[1],gZ))
    assert e>d
    print('modified weight, input distance, carrier output distance',eps,d,e)
# Recover projected address across random frames with the earlier projector provided.
for _ in range(80):
    U=np.linalg.qr(rng.normal(size=(3,3))+1j*rng.normal(size=(3,3)))[0]
    y,v,b=U.T
    S=p.I-p.pr(b)
    t=rng.uniform(.05,1.5)
    ray=np.cos(t)*y+np.exp(2j*np.pi*rng.random())*np.sin(t)*b
    c=S@p.pr(ray)@S
    check(c/np.trace(c),p.pr(y))
    check(p.pr(p.exchanged(p.unit(S@ray),v,b)[2]),p.pr(p.exchanged(y,v,b)[2]))
print('PASS',len(errs),'checks, max residual',max(errs))
