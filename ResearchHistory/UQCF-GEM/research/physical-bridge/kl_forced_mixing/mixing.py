"""A phase-only counterexample and sharp support tests on the original nine charts."""
from pathlib import Path
from io import StringIO
from contextlib import redirect_stdout
from hashlib import sha1
import runpy
import numpy as np
if not __debug__: raise RuntimeError('enable assertions')
f=Path(__file__).resolve().parents[1]/'kl_unresolved_response/unresolved.py'
b=f.read_bytes()
assert sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()=='476c077c3924ad6781b0b46eb9c755760f81c482'
with redirect_stdout(StringIO()):
    r=runpy.run_path(str(f))
I,H,L,Pt,Ps,Pd,s,d,eq,proj,ket,single=[r[x] for x in
    ('I','H','L','Pt','Ps','Pd','s','d','eq','proj','ket','single')]
v=ket((3,1))
G=[I,H,L,H@L]
B=np.stack([g@v for g in G],axis=1)
eq(B@B.T,Ps)
W=np.array([[1,1,1,1],[1,1,-1,-1],[1,-1,1,-1],[1,-1,-1,1]])/2
eq(B@W[:,0],s)
Q=np.column_stack([s,d])
R=B@W[:,1:]
def make(C,ph):
    return Pt+Q@C@Q.T+R@np.diag(ph)@R.T
def check(U):
    eq(U.conj().T@U,I)
    eq(U@Pt,Pt)
    eq(U@H,H@U)
    eq(U@L,L@U)
    p=abs(d@U@s)**2
    b=B.T@U@B
    eq(b.conj().T@b,np.eye(4)-p*np.ones((4,4))/4)
    eq(abs(B.T@U@d)**2,np.full(4,p/4))
    eq(abs(d@U@B)**2,np.full(4,p/4))
    minimum=(1-np.sqrt(max(0,1-p)))/4
    for j in range(4):
        off=np.delete(abs(b[:,j]),j)
        assert sorted(off)[1]+1e-10>=minimum
        if np.max(abs(b.imag))<1e-12: assert min(off)+1e-10>=minimum
    for i in range(4):
        for j in range(i):
            eq(abs(d@U@(B[:,i]+B[:,j]))**2/2,p/2)
            eq(abs(d@U@(B[:,i]-B[:,j]))**2/2,0)
    return p,b
Z=I-2*Pd
plus=(s+d)/np.sqrt(2)
minus=(s-d)/np.sqrt(2)
eq(check(Z)[0],0)
eq(Z@plus,minus)
eq(plus@minus,0)
eq(abs(Z)**2,I)
for e in r['enc']:
    for k in (0,1):
        diff=r['reduced'](proj(plus)-proj(minus),e,k)
        eq(np.linalg.norm(diff,ord='nuc')/2,1/np.sqrt(2))
# A coherent change of single-duplicate populations with no central transfer.
G0=I-2*proj(s)
p,b=check(G0)
eq(p,0)
eq(abs(b)**2,np.full((4,4),.25))
print('Phase-only control: orthogonal state change, unchanged chart probabilities, local trace distance 1/sqrt(2).')
print('Uniform single-sector reflection: all 4 single outcomes at 1/4, central transfer zero.')
rng=np.random.default_rng(2516)
for i in range(512):
    C=np.linalg.qr(rng.normal(size=(2,2))+1j*rng.normal(size=(2,2)))[0]
    check(make(C,np.exp(2j*np.pi*rng.random(3))))
print('512 complex symmetric unitaries passed Gram, transfer, support and all six phase-pair tests.')
for p in (0.0001,.01,.25,.5,.75,.99,1):
    a=np.sqrt(1-p)
    C=np.array([[a,np.sqrt(p)],[-np.sqrt(p),a]])
    for k in range(8):
        z=[(-1)**(k>>i&1) for i in range(3)]
        _,b=check(make(C,z))
        assert (abs(b)>1e-10).all()
    _,b=check(make(C,np.ones(3)))
    eq(abs(b[:,0])[1:],(1-a)/4)
    for j in range(4):
        phi=np.arccos((1-a)/2)
        z=np.array([-1,np.exp(1j*phi),np.exp(-1j*phi)])*W[j,1:]*2
        _,b=check(make(C,z))
        eq(b[j,0],0)
        assert np.count_nonzero(abs(b)<1e-10)==4
        eq(np.sort(abs(b),axis=0)[0],np.zeros(4))
    print('p=%.4f probability bound on two other singles %.10g real supports 8, complex omissions 4'%(p,((1-a)/4)**2))
print('PASS')
