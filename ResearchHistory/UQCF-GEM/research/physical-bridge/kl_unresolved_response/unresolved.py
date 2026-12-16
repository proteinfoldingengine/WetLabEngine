"""Chart-only reversible response and two independent links to archived matrices."""
from pathlib import Path
from hashlib import sha1
from contextlib import redirect_stdout
from io import StringIO
from itertools import product, combinations
import runpy
import numpy as np

if not __debug__: raise RuntimeError("enable assertions")
base=Path(__file__).resolve().parents[1]/'kl_correction_reference_reuse'
for f,h in [('response.py','fc3623572f5104356d576b67b9bae53bce85b728'),
            ('pins.json','6c95f56692f907d87a9663000e1771e8a032b291')]:
    b=(base/f).read_bytes()
    assert sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()==h
with redirect_stdout(StringIO()):
    stock=runpy.run_path(str(base/'response.py'))['stock']
S,T,rows,a,lift=[stock[k] for k in ('S','T','rows','a','lift')]
P=(-1,0,0)
I=np.eye(9)
def eq(x,y):
    assert np.max(np.abs(np.asarray(x)-np.asarray(y)))<1e-11
def ket(x):return I[:,S.index(x)]
def dag(M):return M.conj().T
def proj(x):return np.outer(x,x.conj())
def perm(f):return np.stack([ket(f(x)) for x in S],axis=1)
def flip(x):return tuple(3-i if i!=3 else i for i in x)
H=perm(flip)
L=perm(lambda x:x[::-1])
Uset=[x for x in S if 3 in x]
single=[x for x in Uset if x.count(3)==1]
D=(3,3)
d=ket(D)
s=sum(map(ket,single))/2
Ps=sum(proj(ket(x)) for x in single)
Pd=proj(d)
Popen=Ps+Pd
Pt=I-Popen
# Replay each software predicate on all nine basis charts.
A=np.zeros((9,9))
n=np.zeros(9)
trigs=np.zeros(9)
cover=np.zeros(9)
for i,x in enumerate(S):
    cover[i]=a.h(P,rows(x))
    for j,v in product(range(2),(1,2)):
        try: r=a.atomic(P,rows(x),j,v)
        except ValueError as e:
            assert str(e) in ('leaf','same union')
            continue
        y=next(t for t in S if rows(t)==tuple(map(tuple,r['after'])))
        A[S.index(y),i]=1
        n[i]+=1
        trigs[i]+=r['trigger']
eq(n,np.diag(2*Ps+4*Pd))
eq(trigs,np.diag(Ps))
eq(cover[[S.index(x) for x in Uset]],1)
eq(A.sum(),12)
print('Stock arrows',int(A.sum()),'unresolved charts',len(Uset))
print('All unresolved charts have h=1. Single duplicates have 2 legal, 1 triggering. 33 has 4 legal, 0 triggering.')
# All forward descendants, and then also all reverses (not mixed paths).
F=(I+A+A@A)>0
C=F|F.T
for x in S:
    if x==D: continue
    overlaps=C[:,S.index(x)]&C[:,S.index(flip(x))]
    eq(overlaps.astype(int),d)
for x in T:
    support=[u for u in single if C[S.index(x),S.index(u)]]
    u,v=support
    g=L if x[0]==x[1] else H@L
    eq(g@ket(u),ket(v))
    eq(g@ket(x),ket(x))
    common=C[:,S.index(u)]&C[:,S.index(v)]
    eq(common.astype(int),d+ket(x))
print('Verified four holder pairs and four terminal collisions for the comparable-support obstruction.')
# Direct construction uses only nine chart coordinates.
N=Popen@A@Popen
eq(N,2*np.outer(s,d))
J=(N-N.T)/2
eq(J@J,-proj(s)-Pd)
def turn(u,v):
    return I+u*J+(1-v)*J@J
U=turn(1,0)
eq(U@s,-d)
eq(U@d,s)
eq(U.T@U,I)
eq(U@Pt,Pt)
eq(U@H,H@U)
eq(U@L,L@U)
assert np.count_nonzero((abs(U)>1e-12)&~C)==12
print('Direct 9D unitary verified. Nonzero incomparable entries:',np.count_nonzero((abs(U)>1e-12)&~C))
# Compare to mathematical compressions of the archived maps. No such map is
# applied to the input states in the chart-only calculation.
V0=lift(0,1)
V1=lift(1,0)
M=V0.T@V1
eq(M,Pt+J)
eq(U,M+I-M.T@M)
eq(stock['W']@stock['ready']@Popen,stock['ready']@Popen)
print('Archive overlap equals terminal projector + J. Archived W alone fixes unresolved blanks.')
def polar(X):
    A,r,B=np.linalg.svd(X)
    assert min(r)>1e-8
    return A@B
for t in [0,.1,.25,.75,1,2,10]:
    v=1/np.sqrt(1+t*t)
    u=t*v
    eq(polar(I+t*N),turn(u,v))
    eq(polar(V0.T@lift(u,v)),turn(u,v))
print('Seven nonsingular polar controls verified.')
# The two tensor descriptions are used independently, never as extra registers.
enc=[list(S),[rows(x) for x in S]]
def reduced(rho,e,j):
    labels=sorted({x[j] for x in e})
    B=np.zeros((len(labels),len(labels)),complex)
    for i,x in enumerate(e):
        for k,y in enumerate(e):
            if x[1-j]==y[1-j]:
                B[labels.index(x[j]),labels.index(y[j])]+=rho[i,k]
    return B
def equal_inputs(R,Q):
    eq(R.diagonal(),Q.diagonal())
    eq(R@Q,0)
    for e,j in product(enc,range(2)):
        eq(reduced(R,e,j),reduced(Q,e,j))
invisible=[]
for x,y in combinations(Uset,2):
    if all(e[S.index(x)][j]!=e[S.index(y)][j] for e,j in product(enc,range(2))):
        invisible.append((x,y))
print('Pairs invisible in all individual row and leaf reductions:',invisible)
assert len(invisible)==2
rho=[]
for sign in (1,-1):
    r=proj((ket((3,1))+sign*ket((2,3)))/np.sqrt(2))
    rho.append(r)
equal_inputs(*rho)
sym=[(Ps+sign*Ps@H@L)/4 for sign in (1,-1)]
for r,q in zip(rho,sym):
    eq(q,(r+H@r@H)/2)
    eq(H@q@H,q)
    eq(L@q@L,q)
equal_inputs(*sym)
local=[np.array([x[j]==3 for x in S],float) for j in range(2)]
local.extend(np.array([len(rows(x)[j])==3 for x in S],float) for j in range(2))
def check(R,Q,B,p):
    eq(dag(B)@B,I)
    eq(B@Popen,Popen@B)
    eq(B@H,H@B)
    eq(B@L,L@B)
    Y,Z=[B@r@dag(B) for r in (R,Q)]
    eq(Y@Z,0)
    eq(Pt@Y,0)
    eq(Pt@Z,0)
    a,b=Y.diagonal().real,Z.diagonal().real
    eq([a[-1],b[-1]],[p/2,0])
    eq([a@trigs,b@trigs],[1-p/2,1])
    eq([a@n,b@n],[2+p,2])
    eq([a@cover,b@cover],[1,1])
    return a,b
for pair in (rho,sym):
    a1,b1=check(*pair,U,1)
    for f in local:
        eq([a1@f,b1@f],[.75,.5])
    eq(U@np.diag(pair[0].diagonal())@U.T,U@np.diag(pair[1].diagonal())@U.T)
    eq(U.T@(U@pair[0]@U.T)@U,pair[0])
print('Pure and permutation-invariant controls: P(33) 1/2 vs 0, P(any trigger) 1/2 vs 1.')
print('Either leaf duplicated, or either holder full: 3/4 vs 1/2. Expected legal count 3 vs 2.')
print('Zero terminal weight. Dephasing before U removes contrast. Inverse restores the inputs.')
# General symmetric unitaries with arbitrary phases on the other three characters.
other=[(Ps@(I+x*H)@(I+y*L))/4 for x,y in [(1,-1),(-1,1),(-1,-1)]]
code=np.stack([s,d],axis=1)
gen=np.random.default_rng(2516)
for j in range(300):
    B2=np.linalg.qr(gen.normal(size=(2,2))+1j*gen.normal(size=(2,2)))[0]
    p=abs(B2[1,0])**2
    B=Pt+code@B2@code.T+sum(z*M for z,M in zip(np.exp(2j*np.pi*gen.random(3)),other))
    check(*rho,B,p)
    a1,b1=check(*sym,B,p)
    for f in local:
        eq([a1@f,b1@f],[.5+p/4,.5])
    delta=B@(sym[0]-sym[1])@dag(B)
    for e,k in product(enc,range(2)):
        eq(np.linalg.norm(reduced(delta,e,k),ord="nuc")/2,np.sqrt(p*(2-p))/4)
    for x in single:
        q=sum(abs(ket(y)@B@ket(x))**2 for y in single if y!=x)
        assert q+1e-12>=3*(1-np.sqrt(1-p))**2/16
print('300 seeded covariance tests passed: gap p/2, local gap p/4 and local trace distance sqrt(p(2-p))/4.')
print('PASS')
