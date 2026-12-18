"""Direct matrix check with NumPy, separate from symbolic inequalities."""
import numpy as np

if not __debug__:
    raise RuntimeError("Enable assertions")

def same(x,y):
    np.testing.assert_allclose(x,y,rtol=0,atol=1e-12)
def marginals(f):
    return f@f.conj().T, f.T@f.conj()
def trace_distance(x,y):
    return np.abs(np.linalg.eigvalsh(x-y)).sum()/2
def gram(flags):
    X=np.stack([v.flatten() for v in flags],axis=1)
    return X.conj().T@X
def pad(M):
    return np.column_stack((M,np.zeros(3)))

p=np.array([8/9,1/24,5/72])
T=np.diag(np.sqrt(p))
X=T@np.array([[1]*4,[1,1,1j,1j],[1j,-1j,1j,-1j]])
original=[pad(np.diag(v)) for v in X.T]
G=gram(original)
L=np.diag(np.exp(-1j*np.angle(G[0])))
H=L.conj().T@G@L
H[1,3],H[3,1]=H[3,1],H[1,3]
H=L@H@L.conj().T
c=np.linalg.solve(X[:,:3].conj().T,H[:3,3])
eta=1-np.vdot(c,c).real
old=pad(np.diag(c))
old[0,3]=np.sqrt(eta)
K=gram(original+[old])
baseE,baseR=marginals(original[0])

# Two roots preserve both spectra in the literal anchors.
for t in np.roots([1,-eta,p[1]*(np.sqrt(p[0])-abs(c[0]))**2]):
    F=pad(np.diag(abs(c)))
    F[0,1],F[1,0]=-np.sqrt(t),np.sqrt(eta-t)
    F=np.diag(c/abs(c))@F
    same(gram(original+[F]),K)
    e,r=marginals(F)
    same(np.linalg.eigvalsh(e),np.sort(p))
    same(np.linalg.eigvalsh(r),np.sort(np.r_[p,0]))
    assert trace_distance(e,baseE)>0 and trace_distance(r,baseR)>0

# Alternative Schmidt axes with all five E states the same.
t=np.arctan2(np.sqrt(2*p[0]*p[1]),p[0]-p[1])
h,j=np.cos(t),np.sin(t)
M=np.array([[h,j,0],[j,-h,0],[0,0,1]])@np.diag([1,np.exp(-1j*np.pi/4),1])
z=M@c
a=abs(z[0])/T[0,0]
b=abs(z[1])/T[1,1]/a
sa,sb=np.sqrt(1-a*a),np.sqrt(1-b*b)
alt=np.diag(z/np.abs(z))@T@np.array([[a,sa,0,0],[-b*sa,b*a,0,sb],[0,0,1,0]])
reflected=[pad(np.diag(v)) for v in (M@X).T]+[alt]
same(gram(reflected),K)
for idx,f in enumerate(reflected):
    e,r=marginals(f)
    same(e,baseE)
    if idx<4:
        same(r,baseR)
D=trace_distance(r,baseR)
assert 0.00053536 < D < 0.00673
print('Reflected R distance %.9f'%D)

# Assemble the five explicit frames using the two-axis Hadamard.
L=np.array([[1,0,1],[0,np.sqrt(2),0],[1,0,-1]])/np.sqrt(2)
rho=L@T@T@L.T
u,v=rho[0,0],rho[0,2]
q=eta*u/(2*p[0]*p[2])
a=np.sqrt(1-q)
re=(c[0]*c[2].conjugate()).real/(2*a*v)
b=re+1j*np.sqrt(q-re**2)
W=np.array([[a,0,b],[0,1,0],[-b.conjugate(),0,a]])
Ds=[np.diag(y/abs(y)) for y in (L@X).T]
w=(L@c)*np.sqrt(np.diag(rho))
Ds.append(np.diag(w/np.diag(W@rho))@W)
O=np.diag([1,1,1j])@L.T@Ds[0].conj().T
blind=[pad(O@U@L@T) for U in Ds]
same(gram(blind),K)
for i in (0,2):
    same(blind[i],original[i])
for f in blind:
    e,r=marginals(f)
    same(r,baseR)
    same(np.linalg.eigvalsh(e),np.sort(p))
assert trace_distance(marginals(blind[1])[0],baseE)>0.1
print('All five R marginals identical, two original flags fixed')
# Reject a substituted flag and contrast with the original visible alternative.
bad=blind.copy()
bad[-1]=bad[1]
assert np.max(abs(gram(bad)-K))>1e-4
assert trace_distance(marginals(old)[1],baseR)>0.024
print('PASS')
