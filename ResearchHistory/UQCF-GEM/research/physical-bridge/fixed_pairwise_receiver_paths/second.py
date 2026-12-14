"""Python 3 with mpmath, numpy and scipy. Run without -O."""
from mpmath import iv as I
from itertools import permutations
import numpy as np
from scipy.linalg import expm
I.dps=45
t=-I.atan2(I.sqrt(2),I.mpf(1))/(2*I.pi)
s=I.mpf(-1)/8
P=[-3,1,3];X=[i+t for i in [-3,2,4]]
M=[-1,0];N=[-2-t,1-t]; Z=[i+s for i in [-4,-1,2,3]];J=[-3-s,-s]
D=sum(N)-sum(M);d1=sum(X)-sum(P)-D;d2=D-d1;delta=d2-d1
v=(sum((n-d1)**2 for n in N)-1-delta**2)/(2*delta);u=-1-v
m=I.sqrt(u*v)
def prod(xs):
 out=I.mpf(1)
 for x in xs:out=out*x
 return out
r=[I.sqrt(-prod(p-x+d1 for x in X)/prod(p-y for y in P if y!=p)/delta) for p in P]
def cross(x,y):return [x[i-2]*y[i-1]-x[i-1]*y[i-2] for i in range(3)]
j=cross(r,[1,0,0]);j=[x/I.sqrt(sum(y*y for y in j)) for x in j];l=cross(r,j)
ang=I.mpf('3.4');C=I.cos(ang);B=I.sin(ang)
R=[[C*x+B*y for x,y in zip(j,l)],r,[C*y-B*x for x,y in zip(j,l)]]
(a,f,g),(_,b,h),(_,_,c)=[[sum(x*y*p for x,y,p in zip(row,col,P)) for col in R] for row in R]
S=sum(J)+1;w=sum(Z)-sum(P)-2*S
# Real determinant at eigenvalue e, k=x+iy. Expand on final row/column.
def F(V):
 d,x,y=V;out=[]
 for e in Z[:3]:
  A=a+d-e;T=b+S-d-e;U=c+d-e;W=w+S-d-e
  Q=A*T-(f+x)**2-y**2
  out.append(W*(U*Q-A*h*h-T*g*g+2*(f+x)*g*h)-(x*x+y*y)*Q)
 return out
def jac(V):
 # exact differentiation of polynomials of degree <=4
 cols=[]
 for i in range(3):
  def ev(step):return F([z+step*(i==j) for j,z in enumerate(V)])
  cols.append([(a1-8*b1+8*c1-d0)/12 for a1,b1,c1,d0 in zip(ev(-2),ev(-1),ev(1),ev(2))])
 return I.matrix(cols).T
def fl(x):return float(x.mid)
center=[I.mpf(z) for z in ('-2.202943157511362','0.45814082393793953','0.7150781651461167')]
mid=np.array([[fl(x) for x in row] for row in jac(center).tolist()])
L=I.matrix(np.linalg.inv(mid).tolist())
radius=I.mpf('0.000001')
box=[z+I.mpf([-1,1])*radius for z in center]
E=I.eye(3)-L*jac(box);res=L*I.matrix(F(center))
for i in range(3):
 norm=sum(abs(E[i,j]) for j in range(3))
 print('row',i,'derivative bound',float(norm.b),'displacement bound',float(abs(res[i]).b))
 assert norm<1 and abs(res[i])+radius*norm<radius
d,x,y=box;k=I.sqrt(x*x+y*y);n2=(u+d)*(v+S-d)-J[0]*J[1]
assert (m-k)**2<n2 and n2<(m+k)**2
print('strict triangle and contraction verified')
def midF(V):return np.array([fl(z) for z in F(list(map(I.mpf,V.tolist())))])
V=np.array(list(map(fl,center)))
for _ in range(5):V-=np.linalg.solve(mid,midF(V))
assert max(abs(V-np.array(list(map(fl,center)))))<1e-6
d,x,y=V;k=x+1j*y
S,w,u,v,m,a,b,c,f,g,h,d1,d2,t=map(fl,(S,w,u,v,m,a,b,c,f,g,h,d1,d2,t))
n2=(u+d)*(v+S-d)-fl(J[0]*J[1])
off=m*np.exp(1j*(np.angle(k)+np.arccos((n2-m*m-abs(k)**2)/(2*m*abs(k)))))
A=np.array([[a,f,0,0,g,0],[f,b,0,0,h,0],[0,0,u,off,0,0],[0,0,off.conjugate(),v,0,0],[g,h,0,0,c,0],[0,0,0,0,0,w]])
drives=[np.array([[d,k],[k.conjugate(),S-d]]),np.diag([d1,d2]),np.zeros((2,2))]
np.set_printoptions(precision=16)
print('A',A,'drives',drives)
eye=np.eye(3);z,x0,spare=eye
Y=1j*(np.outer(x0,z)-np.outer(z,x0))
basis=np.column_stack([(z+1j*x0)/np.sqrt(2),(z-1j*x0)/np.sqrt(2),spare])
embed=np.column_stack([np.kron(np.eye(5)[j],col) for col in basis.T for j in (0,3)])
P0,P1,P2=[eye-np.outer(q,q)/(q@q) for q in (z,z+x0,z+x0+spare)]
K=[eye-P0,(eye-P1)@P0,(eye-P2)@P1@P0,(eye-P0)@P2@P1@P0,P0@P2@P1@P0]
W=np.vstack(K);H=np.zeros((45,45),complex);T=np.zeros((45,9),complex)
r=1/np.sqrt(2);q=1/np.sqrt(3)
Au=np.array([[1,0,0],[0,r,r],[0,-r,r]])
rot=[np.array([[r,r,0],[-r,r,0],[0,0,1]]),Au@np.array([[q,q,q],[-q,(1+q)/2,(q-1)/2],[-q,(q-1)/2,(1+q)/2]]),Au]
for i,drive in enumerate(drives):
 block=A+np.kron(eye,drive)
 print(i,np.linalg.eigvalsh(block))
 sl=slice(15*i,15*i+15)
 H[sl,sl]=2*np.pi*embed@block@embed.conj().T
 T[sl,3*i:3*i+3]=np.vstack([rot[i]@op if j in (0,3) else op for j,op in enumerate(K)])
print('writer error',err:=np.linalg.norm(expm(-1j*H)@np.kron(eye,W)-T,2))
assert err<1e-11 and np.allclose(H,H.conj().T)
assert np.count_nonzero(H@np.kron(eye,np.kron(np.diag([0,1,1,0,1]),eye)))==0
print('guard verified')
# Independent assembly in (O,R,C) order.
from scipy.linalg import block_diag
Rmap=np.eye(5)[:,[0,3]]
RC=embed@A@embed.conj().T
OR=block_diag(*[Rmap@b0@Rmap.T for b0 in drives])
assert np.max(abs(H-2*np.pi*(np.kron(eye,RC)+np.kron(OR,eye))))<1e-12
cut=A.copy();cut[4,:2]=0;cut[:2,4]=0
Hcut=2*np.pi*(np.kron(eye,embed@cut@embed.conj().T)+np.kron(OR,eye))
W9=np.kron(eye,W)
print('removed coupling error',np.linalg.norm(expm(-1j*Hcut)@W9-T,2))
print('1% longer error',np.linalg.norm(expm(-1.01j*H)@W9-T,2))
for time in [0.1,1.0]:
 out=expm(-1j*time*H)@W9[:,0]
 print('guarded spare probability, pointer z input z, duration',time,np.linalg.norm(out[[2,11]])**2)
