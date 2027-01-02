import itertools
import numpy as np
rng=np.random.default_rng(835836)
I=np.eye(2,dtype=complex); X=np.array([[0,1],[1,0]],complex); Y=np.array([[0,-1j],[1j,0]]); Z=np.diag([1,-1]).astype(complex)
pauli=[X,Y,Z]; count=0; mx=0.; trials=0; witnesses=0; cases=0

def eq(a,b):
 global count,mx
 e=float(np.max(np.abs(np.asarray(a)-np.asarray(b)))); mx=max(mx,e); count+=1; assert e<1e-10,e

def ge(a,b):
 global count
 count+=1; assert a>=b-1e-10,(a,b)

def diag(blocks):
 n=len(blocks); R=np.zeros((2*n,2*n),complex)
 for j,x in enumerate(blocks): R[2*j:2*j+2,2*j:2*j+2]=x
 return R

def markers(signs): return [np.eye(2*len(signs))]+[diag([s*p for s in signs]) for p in pauli]
def defects(A,B,V,W): return np.array([np.linalg.norm(A@v@B.conj().T-w,'fro')**2/(4*len(A)) for v,w in zip(V,W)])
def randu(n):
 q,r=np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n))); return q@np.diag(np.diag(r)/abs(np.diag(r)))
def proj(v):
 n=len(v); a=.7;b=.3;c=np.sqrt(a*b); J=np.eye(n);return np.block([[a*J,c*v],[c*v.conj().T,b*J]])
def block_pair(s,t,q):
 if s==t:return I,I
 B=q[0]*I+1j*sum((q[j+1]*p for j,p in enumerate(pauli)),np.zeros_like(I)); A=-q[0]*I+1j*sum((q[j+1]*p for j,p in enumerate(pauli)),np.zeros_like(I));return A,B
for d in range(1,7):
 m=2*d; J=np.eye(m);rho=np.diag([.7/m]*m+[.3/m]*m); identity=np.eye(2*m)
 for k,l in itertools.product(range(d+1),repeat=2):
  cases+=1; s=[-1]*k+[1]*(d-k); t=[-1]*l+[1]*(d-l); V=markers(s);W=markers(t);f=abs(k-l)/d
  for q in list(np.eye(4))+[np.ones(4)/2]+[np.sqrt(rng.dirichlet(np.ones(4))) for _ in range(3)]:
   pairs=[block_pair(si,ti,q) for si,ti in zip(s,t)]; A=diag([p[0] for p in pairs]);B=diag([p[1] for p in pairs]);
   eq(A@A.conj().T,J);eq(B@B.conj().T,J);eq(defects(A,B,V,W),f*q*q); U=np.block([[A,np.zeros_like(A)],[np.zeros_like(B),B]]);eq(U@rho@U.conj().T,rho);eq(U.conj().T@U,identity)
   # Inverse on arbitrary joint vector with a two-dimensional reference.
   C=np.kron(U,np.eye(2));z=rng.normal(size=4*m)+1j*rng.normal(size=4*m);z/=np.linalg.norm(z);eq(C.conj().T@(C@z),z);witnesses+=1
  for _ in range(5):
   A=randu(m);B=randu(m); ge(sum(defects(A,B,V,W)),f); trials+=1
  # independently scramble source and target bases and reference marker
  G,H,L,M=[randu(m) for _ in range(4)]; VV=[G@v@H.conj().T for v in V];WW=[L@w@M.conj().T for w in W];q=np.ones(4)/2;pairs=[block_pair(si,ti,q) for si,ti in zip(s,t)]; A=L@diag([p[0] for p in pairs])@G.conj().T;B=M@diag([p[1] for p in pairs])@H.conj().T;eq(defects(A,B,VV,WW),f*q*q)
 for k in range(d+1):
  s=[-1]*k+[1]*(d-k);V=markers(s);O=-1j*V[1]@V[2]@V[3];eq(O@O,J);eq(O.conj().T,O);eq(np.trace(O)/m,1-2*k/d)
  for eta in [-1,1]:
   R=[J]+[eta*O@v for v in V[1:]]
   eq(-1j*R[1]@R[2]@R[3],eta*J);eq([np.trace(v.conj().T@w)/m for v in V for w in V],[np.trace(v.conj().T@w)/m for v in R for w in R]);
   eq(defects(J,J,V,R),np.array([0,1,1,1])*(k/d if eta==1 else 1-k/d));
   for i,j in itertools.product(range(4),repeat=2):eq(np.trace(rho@proj(V[i])@proj(V[j])),np.trace(rho@proj(R[i])@proj(R[j])))
   for perm in itertools.permutations(range(1,4)):
    parity=(-1)**sum(perm[i]>perm[j] for i in range(3) for j in range(i+1,3));O2=-1j*V[perm[0]]@V[perm[1]]@V[perm[2]];eq(O2,parity*O)
    eq([eta*parity*O2@V[j] for j in perm],[R[j] for j in perm])
   if 0<k<d:ge(sum(defects(J,J,V,R)),3/d)
# Rejecting control: chirality-incompatible pair with same pairwise trace Gram.
V=markers([1,-1]);W=markers([1,1]);eq([np.trace(v.conj().T@w) for v in V for w in V],[np.trace(v.conj().T@w) for v in W for w in W]);eq(sum(defects(np.eye(4),np.eye(4),V,W)),1.5)
print(f'cases={cases} random_comparisons={trials} sharp_witnesses={witnesses} assertions={count} max_equality_residual={mx:.3e}')
