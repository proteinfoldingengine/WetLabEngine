import itertools as it
import numpy as np

H=np.array([[1,1,1,1],[1,1,-1,-1],[1,-1,1,-1],[1,-1,-1,1]])
I=np.eye(2,dtype=complex)
S=[I,np.array([[0,1],[1,0]],complex),np.array([[0,-1j],[1j,0]],complex),np.diag([1,-1]).astype(complex)]
E=[I]+[1j*v for v in S[1:]]
odd=[np.array(v) for v in it.product([0,1],repeat=4) if sum(v)%2]
rng=np.random.default_rng(20270102)
checks=0; residual=0.; admitted=0; rejected=0; random_cases=0

def eq(a,b,tol=2e-12):
    global checks,residual
    error=float(np.max(np.abs(np.asarray(a)-np.asarray(b))))
    residual=max(residual,error); checks+=1
    assert error<tol, (a,b,error)

def ok(v):
    global checks
    checks+=1
    assert bool(v)

def dag(a): return a.conj().T

def norm2(a): return float(np.vdot(a,a).real)

def defects(A,B,markers):
    m=len(A)
    return np.array([norm2(A@v-v@B)/(4*m) for v in markers])

def unitary(m):
    q,_=np.linalg.qr(rng.normal(size=(m,m))+1j*rng.normal(size=(m,m)))
    return q

def construct(y,d):
    t=H@(1-2*y)/4; L=np.sum(abs(t))
    if L<1e-14: A=I; B=1j*I
    else:
        w=abs(t)/L
        A=sum(np.sqrt(w[k])*E[k] for k in range(4))
        B=np.exp(1j*np.arccos(min(1.,L)))*sum(np.sign(t[k])*np.sqrt(w[k])*E[k] for k in range(4))
    return np.kron(A,np.eye(d)),np.kron(B,np.eye(d))

def block(A,B):
    z=np.zeros_like(A)
    return np.block([[A,z],[z,B]])

def direct(A,B,markers,r):
    m=len(A); U=block(A,B); a=(1+r)/2; b=(1-r)/2; c=np.sqrt(1-r*r)/2
    def P(v): return np.block([[a*np.eye(m),c*v],[c*dag(v),b*np.eye(m)]])
    rho=(P(markers[0])+P(-markers[0]))/(2*m)
    eq(U@dag(U),np.eye(2*m)); eq(U@rho@dag(U),rho)
    p=[P(v) for v in markers]
    for z in p: eq(z@z,z)
    y=np.array([norm2(U@z@dag(U)-z)/(8*m*c*c) for z in p])
    eq(y,defects(A,B,markers)); eq(y[0],(1-np.trace(p[0]@U@p[0]@dag(U)).real/m)/(1-r*r))
    ref=rng.normal(size=4*m)+1j*rng.normal(size=4*m); ref/=np.linalg.norm(ref)
    ur=np.kron(U,I); eq(dag(ur)@ur@ref,ref)
    return y

# Exact integer grid: y=q/4, t=H@(2-q)/8. Independent odd-corner test.
for q in it.product(range(5),repeat=4):
    q=np.array(q); y=q/4; exact=np.sum(abs(H@(2-q)))<=8
    corner=all(np.sum(abs(q-4*v))>=4 for v in odd)
    ok(exact==corner)
    z=y[1:]; lo=max(0.,sum(z)-2,*(2*z-sum(z))); hi=min(1.,sum(z),*(2+2*z-sum(z)))
    ok(exact==(lo<=y[0]<=hi))
    if not exact: rejected+=1; continue
    admitted+=1
    for d in [1,2,3]:
        A,B=construct(y,d); markers=[np.kron(v,np.eye(d)) for v in S]
        for r in [3/5,5/13]: eq(direct(A,B,markers,r),y)

for d in [1,2,3]:
    m=2*d; markers=[np.kron(v,np.eye(d)) for v in S]
    for _ in range(100):
        A,B=unitary(m),unitary(m); y=direct(A,B,markers,3/5)
        ok(np.sum(abs(H@(1-2*y)/4))<=1+1e-12)
        ok(all(np.sum(abs(y-v))>=1-1e-12 for v in odd))
        T=unitary(m); eq(defects(T@A@dag(T),T@B@dag(T),[T@v@dag(T) for v in markers]),y)
        random_cases+=1
    D=unitary(d); A=np.kron(I,D); eq(defects(A,A,markers),np.zeros(4)); eq(defects(np.eye(m),np.eye(m),markers),np.zeros(4))
    for perm in it.permutations(range(4)):
        # parity region is symmetric in all four coordinates; witness reconstructed, not a physical relabeling law
        y=np.array([.6,.8,.1,.1])[list(perm)]; A,B=construct(y,d); eq(defects(A,B,markers),y)
    # static odd corner: image of P is Q, images of X,Y,Z are original anchors.
    # Direct matrix distances alone realize it on the same active space.
    r=3/5; a=(1+r)/2; b=(1-r)/2; c=np.sqrt(1-r*r)/2
    def P(v): return np.block([[a*np.eye(m),c*v],[c*dag(v),b*np.eye(m)]])
    p=[P(v) for v in markers]; images=[P(-markers[0]),*p[1:]]
    y=np.array([norm2(u-v)/(8*m*c*c) for u,v in zip(p,images)])
    eq(y,[1,0,0,0]); ok(np.sum(abs(H@(1-2*y)/4))>1)
    # paired permanent assignment: literally identical matrices, all labeled words through length 3
    rho=(p[0]+images[0])/(2*m); first=p+images; static=p+images
    for length in range(4):
        for ids in it.product(range(8),repeat=length):
            f=g=np.eye(2*m,dtype=complex)
            for j in ids: f=f@first[j]; g=g@static[j]
            eq(f,g); eq(np.trace(rho@f),np.trace(rho@g))
print(f'grid=625 admitted={admitted} rejected={rejected} random_complex_cases={random_cases} assertions={checks} max_residual={residual:.6e}')
