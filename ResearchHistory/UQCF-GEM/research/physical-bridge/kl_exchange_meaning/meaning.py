"""Exact model identities checked with finite matrices. No dynamics simulated."""
from pathlib import Path
from hashlib import sha1
from contextlib import redirect_stdout
from io import StringIO
from itertools import product
import runpy
import numpy as np
if not __debug__: raise RuntimeError('enable assertions')
f=Path(__file__).resolve().parents[1]/'kl_distinction_invariance/distinction.py'
b=f.read_bytes()
assert sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()=='819de75ce2409458a7146a17e9893f6fc579bbfa'
with redirect_stdout(StringIO()):
    r=runpy.run_path(str(f))
G,ket,eq,loc,Ps,avg,gap,J=[r[k] for k in ('G','ket','eq','loc','Ps','avg','gap','J')]
def block(x,y):
    a,b=ket(x),ket(y)
    z=np.outer(a,b)
    return np.outer(a,a)+np.outer(b,b), z+z.T, 1j*(z.T-z)
P,X,Y=block((3,1),(2,3))
Q,U,V=block((3,2),(1,3))
A,B,C,D=P-Q,X-U,Y+V,Y-V
K=3*B+2*C+2*D
eq(K@K,25*P+9*Q)
for g in G:
    signs=[]
    for W in (A,B,C,D):
        sig=round(np.trace(W@g@W@g).real/4)
        eq(g@W@g,sig*W)
        signs.append(sig)
    assert signs[0]==signs[1] and np.prod(signs[1:])==1
    print("A B C D signs",*signs)
def expect(M,rho):
    return float(np.trace(M@rho).real)
def moment(rho,k):
    return sum(Z if k==1 else
               (np.kron(Z,Z) if k==2 else np.kron(Z,np.kron(Z,Z)))
               for g in G for Z in [(g@rho@g)[np.ix_(ids,ids)]])/4
ids=np.flatnonzero(Ps.diagonal())
def compare(name,states,order,orth):
    a,b=states
    for W in states:
        eq(W,W.conj().T)
        eq(np.trace(W),1)
        eq(Ps@W,W)
        assert np.linalg.eigvalsh(W).min()>-1e-12
    for m in loc(a-b):eq(m,0)
    eq(a.diagonal(),b.diagonal())
    eq(gap(a-b),1 if orth else .8)
    distances=[gap(moment(a,k)-moment(b,k)) for k in (1,2,3)]
    assert [x>1e-9 for x in distances]==[k>=order for k in (1,2,3)]
    assert any(np.linalg.norm(a-g@b@g)<1e-10 for g in G)==(order==4)
    print(name,'global %.6f'%gap(a-b),'joint degrees 1,2,3',*['%.6f'%x for x in distances])
    return distances
compare('relabeled',r['signed']((3,1),(2,3),1j),4,True)
compare('linear',[(Ps+t*J)/4 for t in (1,-1)],1,True)
pair=[(5*P+3*Q+t*K)/16 for t in (1,-1)]
compare('quadratic',pair,2,True)
for t,w in zip((1,-1),pair):
    eq(avg(w),Ps/4)
    eq(expect(A,w)*expect(B,w),t*3/16)
print('AB invariant +3/16 vs -3/16')
mixed=[Ps/4+t*K/20 for t in (1,-1)]
compare('cubic',mixed,3,False)
for t,w in zip((1,-1),mixed):
    eq(expect(B,w)*expect(C,w)*expect(D,w),t*12/125)
print('BCD invariant +12/125 vs -12/125')
# Exhaust hidden orthogonal pairs from integer real part x and two imaginary parts y,z.
# Orthogonal states are positive/negative parts of the difference, normalized.
count=[0,0]
for x,y,z in product(range(-4,5),repeat=3):
    if x==y==z==0:continue
    a,b=np.hypot(x,y),np.hypot(x,z)
    M=x*B+y*Y+z*V
    R,S=[(a*P+b*Q+t*M)/(2*(a+b)) for t in (1,-1)]
    eq(R@S,0)
    eq(avg(R-S),0)
    same=any(np.linalg.norm(R-g@S@g)<1e-10 for g in G)
    second=gap(moment(R,2)-moment(S,2))
    assert same==(second<1e-10)==(x==0 or y*y==z*z)
    count[int(not same)]+=1
print('integer controls: relabeled',count[0],'distinct quadratic',count[1])
print('PASS')
