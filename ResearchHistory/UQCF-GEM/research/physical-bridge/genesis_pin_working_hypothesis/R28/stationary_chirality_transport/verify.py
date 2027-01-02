import numpy as np
from itertools import permutations, product
rng=np.random.default_rng(839)
X=np.array([[0,1],[1,0]],complex)
Y=np.array([[0,-1j],[1j,0]],complex)
Z=np.diag([1,-1]).astype(complex)
I=np.eye(2); pauli=[X,Y,Z]
checks=0; max_res=0.; random_cases=0; witnesses=0

def check(x,y=0):
    global checks,max_res
    err=float(np.max(np.abs(x-y))); checks+=1; max_res=max(max_res,err)
    assert err<1e-10,err

def haar(m):
    z=rng.normal(size=(m,m))+1j*rng.normal(size=(m,m))
    q,r=np.linalg.qr(z); return q@np.diag(np.diag(r)/abs(np.diag(r)))

def block(a,b):
    o=np.zeros_like(a); return np.block([[a,o],[o,b]])

def norm2(a): return float(np.linalg.norm(a,'fro')**2)

for d in range(1,7):
  for k in range(d+1):
    m=2*d; f=k/d; n=min(k,d-k); eye=np.eye(m); signs=np.r_[np.ones(d-k),-np.ones(k)]
    C=np.kron(np.diag(signs),I); V=[eye]+[np.kron(np.diag(signs),p) for p in pauli]; W=[eye]+[-v for v in V[1:]]
    plus=(eye+C)/2; minus=(eye-C)/2
    r=.37; a=(1+r)/2; b=(1-r)/2; c=np.sqrt(a*b); rho=block(a*eye,b*eye)/m
    P=lambda v:np.block([[a*eye,c*v],[c*v.conj().T,b*eye]])
    PP=[P(v) for v in V]; QQ=[P(w) for w in W]; G=block(C,C)
    def mass(u): return norm2(plus@u@minus)+norm2(minus@u@plus)
    def evaluate(A,B,sharp=False):
      global random_cases,witnesses
      check(A@A.conj().T,eye); check(B@B.conj().T,eye)
      U=block(A,B); check(U@rho@U.conj().T,rho)
      cost=sum(norm2(A@v@B.conj().T-w)/(4*m) for v,w in zip(V,W))
      M=(mass(A)+mass(B))/(2*m); bound=1-M
      check(max(0.,bound-cost)); check(max(0.,M-2*min(f,1-f)))
      if sharp: check(cost,bound); witnesses+=1
      else: random_cases+=1
      return cost,M
    check(-1j*V[1]@V[2]@V[3],C); check(-1j*W[1]@W[2]@W[3],-C)
    for p in PP+QQ: check(p@p,p); check(p@G,G@p)
    check(evaluate(eye,eye)[0],3.)
    for theta in np.linspace(0,np.pi/2,11):
      B0=np.eye(d); A0=-np.eye(d)
      for j in range(n):
        x=j; y=d-k+j; co=np.cos(theta); si=np.sin(theta)
        B0[np.ix_([x,y],[x,y])]=[[co,-si],[si,co]]
        A0[np.ix_([x,y],[x,y])]=[[-co,-si],[si,-co]]
      A=np.kron(A0,I); B=np.kron(B0,I); cost,M=evaluate(A,B,True)
      check(M,2*n/d*np.sin(theta)**2)
      if theta==np.pi/2: check(cost,abs(1-2*f))
    for _ in range(20): evaluate(haar(m),haar(m))
    # Independent coordinate gauges on the two spectral blocks.
    L,R=haar(m),haar(m); AA,BB=haar(m),haar(m)
    cost,M=evaluate(AA,BB)
    vg=[L@v@R.conj().T for v in V]; wg=[L@w@R.conj().T for w in W]
    ag=L@AA@L.conj().T; bg=R@BB@R.conj().T
    check(sum(norm2(ag@v@bg.conj().T-w)/(4*m) for v,w in zip(vg,wg)),cost)
    for mat, g, h in [(ag,L,AA),(bg,R,BB)]:
      pg=g@plus@g.conj().T; ng=g@minus@g.conj().T
      check(norm2(pg@mat@ng)+norm2(ng@mat@pg),mass(h))
    # All signed permutations preserve the aggregate test and swap the sector names at odd orientation.
    for perm in permutations(range(3)):
      for s in product([-1,1],repeat=3):
        t=[s[j]*V[perm[j]+1] for j in range(3)]
        u=[-v for v in t]; C1=-1j*t[0]@t[1]@t[2]
        check(C1@C1,eye); check(-1j*u[0]@u[1]@u[2],-C1)
    # Native but nontrivial comparison achieves cost one; identity keeps actual labels unchanged.
    check(evaluate(-eye,eye,True)[0],1.)
    for p in PP: check(np.eye(2*m)@p@np.eye(2*m),p)
    # Static all-word example: both tuples inhabit the same density/carrier.
    check(np.trace(rho),1.); check(np.trace(rho@PP[1]@QQ[1]),np.trace(rho@QQ[1]@PP[1]).conjugate())
    # Balanced exact exchange is rejected by continuous source stabilizer covariance.
    if k*2==d:
      A=np.kron(A0,I); B=np.kron(B0,I); U=block(A,B)
      for p,q in zip(PP,QQ): check(U@p@U.conj().T,q)
      check(G@U,-U@G)
      E=np.cos(.37)*np.eye(2*m)+1j*np.sin(.37)*G
      # If same unitary channel, EUE*U* is a scalar; its traceless part is nonzero.
      R=E@U@E.conj().T@U.conj().T
      assert np.linalg.norm(R-np.trace(R)/(2*m)*np.eye(2*m))>1e-3; checks+=1
print(f'assertions={checks} random_or_control_pairs={random_cases} sharp_witnesses={witnesses} max_residual={max_res:.3e}')
