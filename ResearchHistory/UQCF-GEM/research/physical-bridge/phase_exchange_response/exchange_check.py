"""Run with OPENBLAS_NUM_THREADS=1 python exchange_check.py [pinned joint_opening_continuation folder]."""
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
a,b,g=p.exchanged(x,u,z)
assert set(np.flatnonzero(abs(g)>1e-12))=={3*7,3*8,3*3+2,3*4+2}
zero=set(np.flatnonzero(np.linalg.norm(V,axis=1)<1e-12))
assert zero=={5,11,14,16,19,21,24}
err=[]
def check(t,s):
    residual=np.linalg.norm(t-s)
    assert residual<1e-11,residual
    err.append(float(residual))
def delta(j,h):
    return np.diag(p.transfer(j,h)-p.red(j)).real
def phases():
    return np.kron(np.exp(2j*np.pi*rng.random(9)),np.exp(2j*np.pi*rng.random(3)))
def joint(r,q):
    den,post,t=p.pair(r,q,.5,V)
    return den*t
def orbit(r,prob):
    return sum(joint(r,np.sqrt(prob)*[1,1j**i,1j**j]) for i in range(4) for j in range(4))/16
def expected(r,prob):
    return (2*prob[1]/3)*(prob[0]*(1+2*prob[2])*r[2,2].real-prob[2]*(1+2*prob[0])*r[0,0].real)
nodes,ws=np.polynomial.legendre.leggauss(4)
raw=p.pr(np.array([0,1,0]))*9/14+p.pr(u)*5/14-np.sqrt(12)/14*(np.outer(x,u)+np.outer(u,x))
rays=[raw,p.pr(z),p.pr(x),p.pr(u)]
for _ in range(4):
    B=rng.normal(size=(3,3))+1j*rng.normal(size=(3,3))
    r=B@B.conj().T
    rays.append(r/np.trace(r))
for r in rays:
    intact=V@r@V.conj().T
    avg=np.zeros((27,27),complex)
    for s,w in zip((nodes+1)/2,ws/2):
        for t,v in zip((nodes+1)/2,ws/2):
            prob=[s,(1-s)*t,(1-s)*(1-t)]
            j=orbit(r,prob)
            avg+=2*(1-s)*w*v*j
            check(delta(j,phases()*g),expected(r,prob)*np.array([1,0,-1]))
    check(p.red(avg),p.red(intact))
    d=(r[2,2].real-r[0,0].real)*7/90
    for _ in range(32):
        h=phases()*g
        check(h.conj()@V,np.zeros(3))
        check(p.transfer(intact,h),p.red(intact))
        check(delta(avg,h),d*np.array([1,0,-1]))
        _,out=p.pinched(avg,h)
        check(np.diag(out-p.red(avg)),d*np.array([1,0,-1])/2)
    print('initial populations',np.round(np.diag(r).real,6),'Haar gain z',round(d,10))
# Focus is a real ray. Invert the sign of its only occupied exchange slot.
q=(x+z)/np.sqrt(2)
_,_,focus=p.pair(raw,q,.5,V)
h=g.copy();h[11]*=-1
check(delta(focus,g)[0],2/33)
check(delta(focus,h)[0],2/33)
_,_,complex_focus=p.pair(raw,(z+np.exp(1j*np.pi/4)*x)/np.sqrt(2),.5,V)
h[11]=1j*g[11]
check(delta(complex_focus,h)[0],4/33)
h[11]=-1j*g[11]
check(delta(complex_focus,h)[0],0)
check(delta(orbit(raw,[.5,.5,0]),h)[0]/(55/56),2/33)
for _ in range(100):
    h=phases()*g
    check(delta(focus,h)[0],2/33)
    check(p.expect(focus,h),1/33)
    _,pin=p.pinched(focus,h)
    check(p.expect(pin-p.red(focus),z),1/33)
print('focus gain 2/33, complex control extremes 0 and 4/33')
print('PASS',len(err),'checks, maximum residual',max(err))
