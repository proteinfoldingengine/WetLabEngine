"""Participation witnesses with original marginals. Run without -O."""
from mpmath import iv
from itertools import combinations
import numpy as np
iv.dps=45
R,C=iv.mpf,iv.mpc
def cj(x):return C(x.real,-x.imag)
def sq(x):return x.real**2+x.imag**2
p=[iv.sqrt(R(x)/72) for x in (64,3,5)]
def dot(x,y):return sum(cj(a)*b for a,b in zip(x,y))
def system(t):
 Q=[p.copy() for _ in range(4)]
 D=[[[0]*3 for _ in range(4)] for _ in range(6)]
 for c in range(6):
    i,j=1+c//2,1+c%2
    Q[i][j]*=C(iv.cos(t[c]),iv.sin(t[c]))
    D[c][i][j]=C(0,1)*Q[i][j]
 edges=list(combinations(range(4),2))
 G=[dot(Q[i],Q[j]) for i,j in edges]
 L,N,V,M,W,U=G
 loops=[L*M*cj(N),L*W*cj(V),N*U*cj(V),M*U*cj(W)]
 angles=[iv.atan2(x.imag,x.real) for x in loops]
 assert all(x.real>0 and 0 not in x.imag for x in loops)

 F=[sq(g)-R(z)/5184 for g,z in zip(G,(3844,4770,3490,3490,4770,3844))]
 cols=[]
 for Z in D:
    H=[dot(Z[i],Q[j])+dot(Q[i],Z[j]) for i,j in edges]
    cols.append([2*(cj(g)*h).real for g,h in zip(G,H)])
 return iv.matrix(F),iv.matrix(cols).T,angles
seeds=[list(map(R,"-1.9577707277628946 4.442112160518164 -0.34471099992600424 1.1256435082028728 -7.896245035016481 3.316468652315291".split())),list(map(R,"2.0882692059914407 -1.6832174860356903 0.45017288442670217 1.1335698510807306 -4.6450889856148505 -2.8167873371164225".split()))]
for j,x in enumerate(seeds):
 width=R('1e-9')
 F,J,_=system(x)
 _,H,angles=system([y+R([-1,1])*width for y in x])
 Y=iv.matrix(np.linalg.inv([[float(t.mid) for t in row] for row in J.tolist()]).tolist())
 E=iv.eye(6)-Y*H
 ratio=max(abs(t).b for t in Y*F)/width+max(sum(abs(E[i,k]) for k in range(6)).b for i in range(6))
 assert ratio<1
 ds=[72**3-72*(3844+4770+3490)+2*iv.sqrt(R(3844*4770*3490))*iv.cos(t) for t in reversed(angles)]
 assert all(t>0 for t in ds)
 shares=[t/sum(ds) for t in ds]
 print('contraction bound',float(ratio.b))
 print('shares',*[str(y) for y in shares])
 if j==1:
    assert max(y.a for y in shares)>R('0.361329')
    assert min(y.b for y in shares)<R('0.138671')
 else:
    assert shares[0]<R('0.196') and shares[3]>R('0.304')
 Q=np.tile(np.sqrt([64,3,5]).astype(complex),(4,1))
 Q[1:,1:]*=np.exp(1j*np.array([float(t.mid) for t in x]).reshape(3,2))
 U,S,Vh=np.linalg.svd(Q.T,full_matrices=True)
 c=Vh[-1].conj()
 assert max(abs(Q.T@c))<1e-12
 assert all(float(z) in y for z,y in zip(abs(c)**2,shares))
 print('SVD',abs(c)**2)
