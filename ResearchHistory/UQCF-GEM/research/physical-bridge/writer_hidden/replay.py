"""Run python replay.py [path to stock]. Do not disable assertions."""
import os
os.environ['OPENBLAS_NUM_THREADS']='1'
from pathlib import Path
import sys,hashlib,contextlib,io
from itertools import combinations,product
from fractions import Fraction as F
import numpy as np
from scipy.linalg import expm
if not __debug__:raise RuntimeError("Enable assertions")
path=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).parent/'stock'
path=path.resolve()
for f,h in [('paired','22344bc87078f992bade8ed5ead9e297a0d144b9'),('atomic_actualization','3861dcad6b21d5f29a2888603fa94bb32e6d3c2c'),('record_dilation','2b722dc944b0c36361265fcdc6e37bc2d841067b'),('weak_ray','1fb8d150a2e1373a094346dcceb8886e7b37ae65')]:
    raw=(path/(f+'.py')).read_bytes()
    assert hashlib.sha1(f'blob {len(raw)}\0'.encode()+raw).hexdigest()==h
sys.path.insert(0,str(path))
with contextlib.redirect_stdout(io.StringIO()):
    import paired as stock
checks=[]
def ck(a,b):
    e=float(np.linalg.norm(np.asarray(a)-b))
    assert e<1.e-11,e
    checks.append(e)
def pr(v):return np.outer(v,v.conj())
def act(m,y):return m@y@m.conj().T
def td(a):return np.linalg.norm(a,ord='nuc')/2
def red(y,keep):
    order=list(keep)+[j for j in range(4) if j not in keep]
    m=3**len(keep)
    return np.trace(y.reshape([3]*8).transpose(order+[j+4 for j in order]).reshape(m,81//m,m,81//m),axis1=1,axis2=3)
k=np.kron
I=np.eye(3)
z,x,u=I
O=np.column_stack([stock.op(np.outer(i,j)) for i,j in product(I,repeat=2)])
W=k(O,I)
ck(W.conj().T@W,np.eye(27))
V=W.conj().T@stock.writer(.5)
g=stock.exchanged(x,u,z)[2]
R=W.conj().T@(np.eye(27)-2*pr(g))@W
ck(R@V,V)
def input_pair(v):
    # L,D,B = row,column,pointer; D is retained outside the active system.
    A=(V@v).reshape(3,3,3).transpose(0,2,1).reshape(9,3)
    ck(A,np.stack([3*k(v,j)+7*k(j,v) for j in I],axis=1)/np.sqrt(216))
    return A@A.conj().T
for i,j in product(I,repeat=2):
    y=act(V,np.outer(i,j))
    ck(np.einsum('aiaj->ij',y.reshape(9,3,9,3)),7/8*np.outer(i,j)+(i@j)*I/24)
def wire(a,c,R):
    return k(I,R@np.stack([k(k(a,v),c) for v in I],axis=1))
def branches(v,a=u,c=z,R=R):
    y=input_pair(v)
    phase=k(I,I-2*pr(x))
    m=wire(a,c,R)
    return act(m,y),act(m,(y+act(phase,y))/2)
Y,Z=branches(x)
delta=Y-Z
ck(Z,np.diag(np.diag(Y)))
ck(td(delta),7/36)
sites=list(range(4))
pairs=list(combinations(sites,2))
for n in (1,2,3):
    for keep in combinations(sites,n):ck(red(delta,keep),0)
def index(t):return np.ravel_multi_index(t,(3,)*4)
for j in [0,2]:
    q=(1,2,j,0); r=(j,0,1,2)
    ck(Y[index(q),index(r)],7/72)
    for flags in product([0,1],repeat=3):
        if not any(flags):continue
        bits=(0,)+flags
        m=index(tuple((a,b)[f] for a,b,f in zip(q,r,bits)))
        n=index(tuple((b,a)[f] for a,b,f in zip(q,r,bits)))
        ck(Y[m,m]*Y[n,n],0)
print('All 14 nonempty proper reductions match. Global active distance 7/36.')
print('Two coherence witnesses, seven bipartitions each: PASS')
swaps=[np.eye(81,dtype=np.int64).reshape([3]*8).swapaxes(i,j).reshape(81,81) for i,j in pairs]
H=sum(swaps)
p0,p1,p2=[I-pr(v)/np.vdot(v,v) for v in (z,z+x,z+x+u)]
legs=[I-p0,(I-p1)@p0,(I-p2)@p1@p0,(I-p0)@p2@p1@p0,p0@p2@p1@p0]
def tags(r):return np.array([np.trace(act(l,r)).real for l in legs])
ck(sum(l.T@l for l in legs),I)
# Integer spectral projectors of the uniform exchange. No eigenvalue fit.
E=np.eye(81,dtype=np.int64)
spectrum=(-2,0,2,6)
projectors={}
for h in spectrum:
    A=E.copy(); den=1
    for l in spectrum:
        if l!=h:A=A@(H-l*E);den*=h-l
    assert np.all(H@A==h*A)
    assert 384%den==0
    projectors[h]=A*(384//den)
assert np.array_equal(sum(projectors.values()),384*E)
def exact(d,pattern,signs,v,a,c):
    # Construct the integer cross terms directly, without rounding any input.
    M=np.zeros((81,81),dtype=np.int64)
    for j in range(3):
        if j==1 or (v!=1 and j!=v):continue
        m=index((1,a,j,c)); n=index((j,c,1,a))
        M[m,n]=M[n,m]=21
    ck(M,d*216)
    fourier={m:np.zeros_like(E) for m in range(-8,9,2)}
    for a,P in projectors.items():
        for b,Q in projectors.items():fourier[a-b]+=P@M@Q
    for m,U in fourier.items():
        # sin^4(s) coefficients in exp(-ims)
        weight={0:6,2:-4,4:1}.get(abs(m),0)
        for i,sgn in enumerate(signs):
            want=sgn*7*np.diag(pattern)*weight*(384**2//16)
            assert np.array_equal(red(U,[i]),want),(m,i)
for v,pattern in [(x,[1,-2,1]),(z,[0,-1,1]),(u,[1,-1,0])]:
    a,b=branches(v)
    for t in combinations(sites,3):ck(red(a-b,t),0)
    exact(a-b,np.array(pattern),[1,-1,1,-1],int(v.argmax()),2,0)
    a,b=branches(v,z,u)
    exact(a-b,np.array(pattern),[1,-1,1,-1],int(v.argmax()),0,2)
print('Exact local Fourier identities: all three basis inputs and both endpoint orders PASS')
for s in np.linspace(0,np.pi,25):
    U=expm(-1j*s*H)
    for i,sgn in enumerate([1,-1,1,-1]):
        loc=red(act(U,delta),[i])
        ck(loc,sgn*7/216*np.sin(s)**4*np.diag([1,-2,1]))
        ck(td(loc),7/108*np.sin(s)**4)
        ck(td(np.diag(tags(loc))),175/3888*np.sin(s)**4)
        if np.isclose(s,np.pi/2):
            vals=[tags(red(act(U,r),[i]))[0] for r in (Y,Z)]
            print('L A B C'.split()[i],'tag 0, actual and control:',*[F(float(t)).limit_denominator(100000) for t in vals])
for S in swaps:
    U=expm(-.41j*S)
    for i in sites:ck(red(act(U,delta),[i]),0)
for a,c in product(I,repeat=2):
    A,B=branches(x,a,c)
    hidden=all(np.linalg.norm(red(A-B,t))<1e-11 for t in combinations(sites,3))
    assert hidden==((a@u and c@z) or (a@z and c@u))
print('Endpoint scan: 2/9 basis pairs hide the whole difference.')
A,B=branches(x,R=np.eye(27))
ck(td(red(A-B,[0,2])),7/36)
# Same intact token and pointer cannot be the producer via this reflection alone.
ck(g.conj()@stock.writer(.5),0)
print('No exchange: distinction remains on L,B. Same intact writer: R V = V.')
# Existing first face, both outputs retained, no feedback from its flag.
f,l=stock.A.minimal_face_path(p0,1.)
seed=(z+u)/np.sqrt(2)
U=expm(-1j*np.pi/2*H)
for K,v in [(l,z),(f,u)]:
    w=K@seed
    ck(pr(w),pr(v)/2)
    A,B=branches(w/np.linalg.norm(w))
    ck(td(A-B),7/72)
    for j in sites:
        a,b=[tags(red(act(U,r),[j])) for r in (A,B)]
        ck(a[0]-b[0],(u@v)*(-1)**j*7/216)
        if j==0:print('First face',('z' if v is z else 'u'),'probability 1/2. L tag 0 raw/control',*[F(float(t)).limit_denominator(100000) for t in (a[0],b[0])])
print('PASS',len(checks),'floating checks, max residual %.3g'%max(checks))
