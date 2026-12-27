import sympy as s
from itertools import combinations
Q=s.Rational
I=s.I
W=s.eye(5)
for i,j in combinations(range(5),2): W[i,j]=W[j,i]=Q(1,3)
for i,j,w in [(0,1,Q(4,5)),(0,2,Q(1,2)),(1,2,Q(2,5)),(3,4,Q(1,9))]: W[i,j]=W[j,i]=w
def norm(v):
    v=s.Matrix(v)
    return v/s.sqrt((v.H*v)[0])
def gram(vs):
    V=s.Matrix.hstack(*(norm(v) for v in vs))
    return s.simplify(V.H*V)
def mags(G): return G.applyfunc(lambda x:s.simplify(x*s.conjugate(x)))
anchors=[[1,0,0],[2,1,0],[1,0,1]]
G=gram(anchors+[[1,I,I],[1,-I,I]])
M=gram(anchors+[[1,I,I],[1,-I,-I]])
perm=[0,1,2,4,3]
assert mags(G)==mags(M)==W
assert G.rank()==M.rank()==3
assert G.extract(perm,perm)!=G and G.extract(perm,perm)!=G.conjugate()
assert M.extract(perm,perm)==M.conjugate() and M.extract(perm,perm)!=M
# Rephasing & relabel: root triangle products invariant.
def T(A,i,j,k): return s.simplify(A[i,j]*A[j,k]*A[k,i])
def K(A,j): return s.simplify(s.im(T(A,0,1,j))*s.im(T(A,0,2,j)))
assert (K(G,3),K(G,4))==(Q(1,45),-Q(1,45))
assert K(M,3)==K(M,4)==Q(1,45)
D=s.diag(1,I,-1,-I,1)
assert mags(D.H*G*D)==W and K(D.H*G*D,3)==K(G,3)
assert K(G.extract(perm,perm),3)==K(G,4)
# Rank-two obstruction from the Bloch Gram principal block, not a numerical search.
B=2*W-s.ones(5)
assert B[:4,:4].det()==Q(32,75)
# Real anchor triangle: sign of third edge forced by PSD.
A=W[:3,:3].applyfunc(s.sqrt)
Aneg=A.copy();Aneg[1,2]=Aneg[2,1]=-Aneg[1,2]
assert A.det()==Q(1,10) and Aneg.det()==-Q(3,2)
# Real sibling projection: in root-positive coordinates, u=-2+sqrt(5), v=-1+sqrt(2).
u=s.sqrt(5)-2;v=s.sqrt(2)-1
assert s.simplify((2+u)**2)==5 and s.simplify((1+v)**2)==2
assert (-2-s.sqrt(5))**2>2 and (-1-s.sqrt(2))**2>2
assert 0<u**2+v**2<1
n=s.simplify((1+u**2+v**2)/3)
assert Q(1,3)<n<Q(2,3)
# In a one-dimensional complement, equal residual norms force +/- alignment.
assert -Q(1,3)<2*n-1<Q(1,3)
# Both signs of the required inner product are considered; only +1/3 feasible
# since the lower endpoint is 2*n-1 > -1/3. Real Gram with all positive entries
# is positive definite; via Schur complement its 2x2 residual eigenvalues are positive.
R=W.applyfunc(s.sqrt)
assert mags(R)==W
S=s.simplify(R[3:,3:]-R[3:,:3]*A.inv()*R[:3,3:])
assert s.simplify(S[0,0]-(1-n))==0
assert s.simplify(S[0,1]-(Q(1,3)-n))==0
assert s.simplify(1-n+Q(1,3)-n)>0 and s.simplify(1-n-(Q(1,3)-n))>0
assert R.rank()==5
# Removing b,z mutual comparison permits rank-four real table (duplicate siblings).
R4=R.copy();R4[3,4]=R4[4,3]=1
assert R4.rank()==4 and all(x>=0 for x in [1-n,2*(1-n)])
print("same W: complex rank 3 robust and conjugate-swap alternatives; K=+/-1/45 versus +1/45,+1/45")
print("Bloch rank-two rejection: 4x4 minor=32/75")
print("real anchors: determinants 1/10,-3/2; 1/3<n<2/3")
print("real residual lower bound: rank>=5; rank-five exact PSD Gram; removing mutual edge admits rank four")
