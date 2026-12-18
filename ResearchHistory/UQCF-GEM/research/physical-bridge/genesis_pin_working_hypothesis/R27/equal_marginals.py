"""All four original marginals. Counterexample to universal phase equality."""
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
 assert abs(angles[0])<R('0.109') and abs(angles[2])>R('0.135')
 F=[sq(g)-R(z)/5184 for g,z in zip(G,(3844,4770,3490,3490,4770,3844))]
 cols=[]
 for Z in D:
    H=[dot(Z[i],Q[j])+dot(Q[i],Z[j]) for i,j in edges]
    cols.append([2*(cj(g)*h).real for g,h in zip(G,H)])
 return iv.matrix(F),iv.matrix(cols).T,angles
# Numerical seed from scipy least_squares with a default_rng(2725)
# uniform(-pi,pi,6) start, minimizing 100 times the six residuals.
x=list(map(R,'-1.9577707277628946 4.442112160518164 -0.34471099992600424 1.1256435082028728 -7.896245035016481 3.316468652315291'.split()))
width=R('1e-9')
F,J,angles=system(x)
_,H,_=system([y+R([-1,1])*width for y in x])
Y=iv.matrix(np.linalg.inv([[float(t.mid) for t in row] for row in J.tolist()]).tolist())
E=iv.eye(6)-Y*H
ratio=max(abs(t).b for t in Y*F)/width+max(sum(abs(E[i,j]) for j in range(6)).b for i in range(6))
assert ratio<1
print('ratio',float(ratio.b),'angles',*[float(q.mid) for q in angles])
