"""Verify visibility with and without access to holder and leaf names."""
from pathlib import Path
from hashlib import sha1
from contextlib import redirect_stdout
from io import StringIO
import runpy
import numpy as np
if not __debug__: raise RuntimeError('enable assertions')
f=Path(__file__).resolve().parents[1]/'kl_forced_mixing/mixing.py'
b=f.read_bytes()
assert sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()=='4d75dcc3201cceeaf51dfca0a6fabc5f5729d998'
with redirect_stdout(StringIO()):
    m=runpy.run_path(str(f))
I,H,L,Pt,Ps,Pd,s,d,eq,proj,ket,make,check=[m[k] for k in
    ('I','H','L','Pt','Ps','Pd','s','d','eq','proj','ket','make','check')]
r=m['r']
reduced,enc,local=[r[k] for k in ('reduced','enc','local')]
G=[I,H,L,H@L]
J=Ps@H@L
def avg(X):return sum(g@X@g for g in G)/4
def gap(x):return np.linalg.norm(x,ord='nuc')/2
def loc(X):return [reduced(X,e,j) for e in enc for j in range(2)]
def signed(a,b,z):
    return [proj((ket(a)+sign*z*ket(b))/np.sqrt(2)) for sign in (1,-1)]
pairs=[((3,1),(2,3)),((3,2),(1,3))]
def evaluate(name,U,z):
    p,_=check(U)
    eq(p,0)
    eq(U@d,d)
    X,Y=signed(*pairs[0],z)
    eq(X@Y,0)
    eq(X.diagonal(),Y.diagonal())
    for a in loc(X-Y):eq(a,0)
    x,y=[U@a@U.conj().T for a in (X,Y)]
    eq(x@y,0)
    eq(Pt@(x+y),0)
    eq(avg(x-y),avg(X-Y))
    expected=1 if z==1j else .5
    for a in loc(x-y):
        eq(gap(a),expected)
        eq(abs(a.diagonal()).sum()/2,expected)
    eq(gap(np.diag((x-y).diagonal())),1)
    print(name,'p=0, paired local trace distances',*[round(gap(a),6) for a in loc(x-y)])
    print('chart probabilities +/-',*[{str(t):round(float((ket(t)@M@ket(t)).real),6)
        for t in r['single'] if abs(ket(t)@M@ket(t))>1e-10} for M in (x,y)])
    if z==1j:
        eq(avg(X-Y),0)
        eq(x,proj(ket((3,1))))
        eq(y,proj(ket((2,3))))
evaluate('Complex sign',I-Ps+(Ps-1j*J)/np.sqrt(2),1j)
evaluate('Real sign',I-2*proj(s),1)
# Linear constraints on the 25 real parameters of Hermitian differences.
basis=[]
for i,a in enumerate(r['Uset']):
    for j,b in enumerate(r['Uset']):
        if j<i: continue
        Z=np.outer(ket(a),ket(b))
        basis.extend([Z] if i==j else [Z+Z.T,1j*(Z-Z.T)])
def vector(mats):
    x=np.concatenate([a.ravel() for a in mats])
    return np.r_[x.real,x.imag]
A=np.stack([vector(loc(v)) for v in basis],axis=1)
B=np.stack([vector(loc(v)+[v-avg(v)]) for v in basis],axis=1)
assert len(basis)==25 and np.linalg.matrix_rank(A)==21 and np.linalg.matrix_rank(B)==24
print('Hidden Hermitian dimensions: 4 before symmetry, 1 after symmetry')
# Test every basis of the hidden difference space for general symmetric unitaries.
deltas=[]
for pair in pairs:
    for z in (1,1j):
        X,Y=signed(*pair,z)
        deltas.append(X-Y)
deltas.append(J/2)
rng=np.random.default_rng(1612)
for k in range(256):
    C=np.linalg.qr(rng.normal(size=(2,2))+1j*rng.normal(size=(2,2)))[0]
    U=make(C,np.exp(2j*np.pi*rng.random(3)))
    p,b=check(U)
    for Z in deltas:
        c=(s@Z@s).real
        eq(avg(Z),c*J)
        out=U@Z@U.conj().T
        eq(d@out@d,c*p)
        eq(avg(out)-avg(Z),c*(proj(U@s)-proj(s)))
        for a in loc(avg(out)):
            eq(gap(a),abs(c)*np.sqrt(p*(2-p))/2)
        for f in local:eq(f@avg(out).diagonal(),c*p/2)
        eq(gap(avg(out)-avg(Z)),abs(c)*np.sqrt(p))
print('256 general symmetric controls passed all identities on hidden basis and sharp pair')
print('PASS')
