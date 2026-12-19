"""Exact R27 channel and mixture checks. Python with SymPy, assertions enabled."""
import contextlib,io
import sympy as s
from itertools import combinations
if not __debug__:
    raise RuntimeError("Assertions required")
with contextlib.redirect_stdout(io.StringIO()):
    from writer_strength import original,S,A,B,check_zero
R=s.Rational
I=s.eye(3)
Q=original/s.sqrt(72)
p=Q[:,0]
P=p*p.H
N=I-P
scalar=s.diag(1,0,0)
branches=[P,scalar*N,(I-scalar)*N]
check_zero(sum((m.H*m for m in branches),s.zeros(3))-I)
def prob(Y):
    return Y.applyfunc(lambda v:s.expand(v*s.conjugate(v)))
L=[prob(m*Q) for m in branches]
D=sum(L,s.zeros(3,4))
F=s.Matrix.vstack(*[s.ones(1,3)*l for l in L])
G=s.Matrix.hstack(*[(Q[:,j]*Q[:,j].H).reshape(9,1) for j in range(4)])
assert G.rank()==4 and D.rank()==F.rank()==3
assert all(D[:,j].rank()==3 for j in combinations(range(4),3))
w=s.Matrix([1637,-1947,-1736,2046])/3683
z=s.Matrix([-5,-5,8,2])/10
assert D*w==F*z==s.zeros(3,1)
assert F*w==s.Matrix([-720,640,80])/99441
assert D*z==s.Matrix([0,2,-2])/27
assert D.col_join(F[2,:]).rank()==4
T=(G*w).reshape(3,3)
poly=T.charpoly().as_poly()
assert T==T.H and T.trace()==0 and T.det()>0
assert poly.eval(R(83957783,10**9))<0<poly.eval(R(83957784,10**9))
print("Ranks input, pointer, old flags, pointer plus click:",G.rank(),D.rank(),F.rank(),D.col_join(F[2,:]).rank())
print("Pointer-null contrast",list(3683*w),"source distance in (0.083957783,0.083957784)")
print("Flag differences",list(F*w),"reverse control",list(D*z))
# Diagonal output effects and extremal spectral widths.
effects=[P*I[:,i]*I[i,:]*P+N*I[:,i]*I[i,:]*N for i in range(3)]
widths=[]
for i,E in enumerate(effects):
    b=P[i,i]
    assert E.eigenvals()=={0:1,b:1,1-b:1}
    widths.append(max(b,1-b))
    for j in range(4):
        assert s.simplify((Q[:,j].H*E*Q[:,j])[0]-D[i,j])==0
assert max(widths)==R(23,24)
cap=max(widths)*R(7,2304)
print("Widths",widths,"relay bound",cap)
# Direct lifted 27-dimensional branch calculation on all nine coefficient
# matrix units. Each 3x3 slice is vectorized for the maximally entangled probe.
def sector(j,ops):
    slots=[s.zeros(3) for _ in range(9)]
    for i,f in enumerate(ops):
        slots[j+i]=s.sqrt(R(3,len(ops)))*f
    return s.Matrix.vstack(*slots)
J=[sector(0,S),sector(1,A),sector(4,B)]
V=sum((p[i]*J[i] for i in range(3)),s.zeros(27,3))
H=V*V.H
Ns=s.eye(27)-H
s0=s.diag(I,s.zeros(24))
ops=[H,s0*Ns,(s.eye(27)-s0)*Ns]
def Choi(U,W):
    def vec(T,h):return T[h:h+3,:].reshape(9,1)
    return sum((vec(U,h)*vec(W,h).H for h in range(0,27,3)),s.zeros(9))/3
states=[Choi(j,j) for j in J]
for i,j in combinations(range(3),2):check_zero(states[i]*states[j])
for i in range(3):
    assert states[i].trace()==1
    for j in range(3):
        actual=sum((Choi(o*J[i],o*J[j]) for o in ops),s.zeros(9))
        target=sum((E[j,i]*M for E,M in zip(effects,states)),s.zeros(9))
        check_zero(actual-target)
print("All nine lifted Choi blocks match. Sector Choi states have orthogonal supports.")
# Recheck the inherited second stage without assuming its depolarizing form.
for i in range(9):
    X=s.eye(9)[:,i].reshape(3,3)
    stream=V*X*V.H
    token=sum((stream[k::3,k::3] for k in range(3)),s.zeros(9))
    Y=s.kronecker_product(token,I/3)
    out=H*Y*H+Ns*Y*Ns
    dest=sum((out[k:k+3,k:k+3] for k in range(0,27,3)),s.zeros(3))
    kappa=R(-7,2304)
    check_zero(dest-kappa*X-(1-kappa)*X.trace()*I/3)
gap=sum(abs(v) for v in D[:,0]-D[:,1])/2
print("All nine second stage units verified. A,B distances",s.sqrt(1-R(3844,5184)),gap,abs(kappa)*gap)
# Only the old branches of ONE preparation, with their actual weights.
groups={}
for j in range(4):
    active=[i for i in range(3) if F[i,j]>0]
    assert s.Matrix.hstack(*(L[i][:,j] for i in active)).rank()==len(active)
    for size in range(1,len(active)+1):
        for C in combinations(active,size):
            d=sum((L[i][:,j] for i in C),s.zeros(3,1))/sum(F[i,j] for i in C)
            groups.setdefault(tuple(d),[]).append((j,C))
duplicates=[v for v in groups.values() if len(v)>1]
assert len(duplicates)==2
assert all(all(c==target for j,c in rows) for rows,target in zip(duplicates,[(0,),(1,)]))
print("Nonempty branch groups",sum(map(len,groups.values())),"distinct outputs",len(groups),"duplicates only P or SQ alone")
