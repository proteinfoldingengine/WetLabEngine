"""Exact sector test on the PR 383 unread family. Python 3 + SymPy, assertions on."""
from sympy import I,eye,zeros,Matrix,Rational as Q,kronecker_product as kron,sqrt,trace
from itertools import product
from math import factorial
# token matrix units (ij), pointer and spectator (k,l)
def idx(i,j,k,l):return 27*i+9*j+3*k+l
M=zeros(36)
pairs=[(i,j) for i in range(3) for j in range(i,3)]
def n(i,j,k,l):return 6*pairs.index(tuple(sorted([i,k])))+pairs.index(tuple(sorted([j,l])))
for i,j,k,l in product(range(3),repeat=4):
 for a,b,c,d in product(range(3),repeat=4):
  L=[i,k,b,d];R=[j,l,a,c]
  if sorted(L)==sorted(R):
   num=1
   for t in range(3):num*=factorial(L.count(t))
   M[n(i,j,k,l),n(a,b,c,d)]=Q(num,360)
def coefficients(a,b):
 W=zeros(81,36)
 for i,j,k,l in product(range(3),repeat=4):
  for m,f in [(n(i,j,k,l),3*(a+b)),(n(i,j,l,k),3*(b-a))]:
   W[idx(i,j,k,l),m]+=6*f
  for s in range(3):
   if k==l:W[idx(i,j,k,l),n(i,j,s,s)]+=6*(8-2*b)
   if i==j:
    W[idx(i,j,k,l),n(s,s,k,l)]-=3*(a+b)
    W[idx(i,j,k,l),n(s,s,l,k)]-=3*(b-a)
    if k==l:
     for t in range(3):W[idx(i,j,k,l),n(s,s,t,t)]-=8-2*b
 return W
def state(a,b):
 W=coefficients(a,b)
 rho=(W*M*W.H/5832).applyfunc(lambda x:x.expand())
 assert trace(rho)==1
 return rho
def red(r,d):return sum((r[j::d,j::d] for j in range(d)),zeros(r.rows//d))
def tail(r,d):return sum((r[j:j+d,j:j+d] for j in range(0,r.rows,d)),zeros(d))
bell=eye(3).reshape(9,1)
S=Matrix(9,9,lambda i,j:int(i==3*(j%3)+j//3))
# Replay R25 writer in the orthonormal Hermitian operator slots.
# Optional argument: path to the pinned four_arm.py for source cross-check.
import sys,runpy
F=[eye(3)/sqrt(3),Matrix.diag(1,-1,0)/sqrt(2),Matrix.diag(1,1,-2)/sqrt(6)]
for i,j in [(0,1),(0,2),(1,2)]:
 E=eye(3)[:,i]*eye(3)[j,:]
 F.extend([(E+E.T)/sqrt(2),I*(E-E.T)/sqrt(2)])
V=Matrix.vstack(sqrt(Q(8,3))*F[0],*(f/sqrt(24) for f in F[1:]))
assert V.H*V==eye(3)
As=Matrix.diag(*[eye(3) if f.T==-f else zeros(3) for f in F])
Sc=Matrix.diag(eye(3),zeros(24))
Bs=eye(27)-Sc-As
if len(sys.argv)>1:
 assert runpy.run_path(sys.argv[1])['make_writer']()==(V,Sc,As,Bs)
 print('Pinned make_writer matched.')
# Build the joint read of relay.run by applying its reshape to all nine columns.
P=V*V.H
cols=[]
for j in range(9):
 y=V*eye(9)[:,j].reshape(3,3)
 m=Matrix(27,3,lambda r,k:y[3*(r//3)+k,r%3])
 cols.append((P*m).reshape(81,1))
L=Matrix.hstack(*cols)
effect=L.H*L
assert effect==Q(221,288)*eye(9)+Q(7,96)*S
# Direct compression of the old token slots to every monomial coefficient.
change=Matrix.hstack(*(f.reshape(9,1) for f in F))
assert change.H*change==eye(9)
for a,b in product([1,I],[I,-I]):
 stack=(Sc+a*As+b*Bs)*V
 blocks=change*stack.reshape(9,9)
 W=zeros(81,36)
 for i,j,k,l in product(range(3),repeat=4):
  # 3 |token><token| tensor I, with a normalized Bell spectator.
  for s in range(9):
   entry=blocks[s,3*k+l]
   if entry==0:continue
   t1=[(i,j,6)]+([(t,t,-1) for t in range(3)] if i==j else [])
   h,g=divmod(s,3)
   t2=[(g,h,6)]+([(t,t,-1) for t in range(3)] if h==g else [])
   for u,v,c in t1:
    for r,t,d in t2:
     W[idx(i,j,k,l),n(u,v,r,t)]+=c*d*entry*sqrt(5832)/(9*sqrt(3))
 assert (W-coefficients(a,b)).applyfunc(lambda z:z.expand())==zeros(81,36)
print('All four raw token contractions agree with Haar polynomial coefficients.')
from sympy import symbols,Poly,LeviCivita,im,expand,conjugate
from itertools import combinations
states=[state(a,b) for a,b in product([1,I],[I,-I])]
R=[red(s,3) for s in states]
Z=sum(R,zeros(27))*1215
x=symbols('x')
polys=[Poly(e,x,domain='QQ') for e in [x-170,x-182,(x-155)*(x-197),x**3-552*x**2+99990*x-5948375]]
char=Z.charpoly()
assert char.all_coeffs()==(polys[0]*polys[1]**7*polys[2]**5*polys[3]**3).all_coeffs()
def sector(g,h):
    k=(g.invert(h)*g).rem(g*h)
    t=zeros(27)
    for a in k.all_coeffs():
        t=(t*Z+eye(27)*a).expand()
    return t
Ps=[sector(polys[(i+1)%4]*polys[(i+2)%4]*polys[(i+3)%4],p) for i,p in enumerate(polys)]
assert sum(Ps,zeros(27))==eye(27)
v=Matrix([LeviCivita(i,j,k) for i,j,k in product(range(3),repeat=3)])
assert Ps[0]==v*v.H/6
def words(initial):
    # Exact echelon reduction over Gaussian rationals, closed under right products.
    pivots={}
    queue=[]
    def add(M):
        M=M.expand()
        for k,p in pivots.items():
            if M[k]:M=(M-M[k]*p).expand()
        if M.is_zero_matrix:return
        j=next(i for i,y in enumerate(M) if y!=0)
        M=(M/M[j]).expand()
        pivots[j]=M
        queue.append(M)
    add(initial)
    for M in queue:
        for r in R:add(M*r)
    return queue
for p,n,d in zip(Ps,[1,7,10,9],[1,1,4,9]):
    assert p.H==p==p*p and trace(p)==n
    assert p==p.conjugate()
    assert all((p*r-r*p).expand()==zeros(27) for r in R)
    basis=words(p)
    assert len(basis)==d
    # One-dimensional center in each summand.
    cs=[Matrix.vstack(*[(m*r-r*m).expand().reshape(729,1) for r in R]) for m in basis]
    assert Matrix.hstack(*cs).rank()==d-1
    print('sector rank',n,'algebra dimension',d,'center dimension 1')
# Exact real and imaginary rational products separately for speed.
def split(M):
    return M.applyfunc(lambda a:a.as_real_imag()[0]),M.applyfunc(im)
def antisym(vals):
    A=zeros(4)
    for (i,j),a in zip(combinations(range(4),2),vals):A[i,j]=a
    return A-A.T
B=antisym([0,-10,-10,42,-14,-48])/1215
Wswap=antisym([0,-10,10,14,-14,4])/405
assert Wswap*Matrix.ones(4,1)==zeros(4,1)
assert B*Matrix.ones(4,1)==Matrix([-20,28,-80,72])/1215
big=[kron(p,eye(3)) for p in Ps]
for a,D in zip([1,I],[states[0]-states[1],states[2]-states[3]]):
    assert tail(D,9)==zeros(9)
    X,Y=split(D)
    for i,L in enumerate(big):
        for j in range(i,4):
            N=big[j]
            C=tail(L*X*N,9)+I*tail(L*Y*N,9)
            assert C.H==-C
            assert red(C,3)==tail(C,3)==zeros(3)
            assert (bell.T*C*bell)[0]/3==I*B[i,j]
            assert trace(S*C)==I*Wswap[i,j]
            if i==j:assert C==zeros(9)
    # The silent rank-one reflection is not stationary on the full contrast.
    cross=big[0]*D*(eye(81)-big[0])
    assert not cross.is_zero_matrix
    print('a =',a,': all ten independent blocks verified')
for bits in product([0,1],repeat=3):
    if not any(bits):continue
    q=Matrix([0,*bits])
    assert (q.T*B*Matrix.ones(4,1))[0]!=0
    assert (q.T*Wswap*Matrix.ones(4,1))[0]==0
for i,j in combinations(range(4),2):
    k,l=[m for m in range(4) if m not in (i,j)]
    assert (Wswap[k,l]==0)==((i,j)==(2,3))
def gap(M,z):
    return -2*sum(M[i,j]*im(z[i]*conjugate(z[j])) for i,j in combinations(range(4),2))
assert gap(B,[I,1,1,1])==Q(8,243)
assert Q(7,96)*gap(Wswap,[I,1,-1,1])==-Q(7,972)
print('7 binary partitions silent for second writer, 5 of 6 ternary partitions active')
print('PASS')
