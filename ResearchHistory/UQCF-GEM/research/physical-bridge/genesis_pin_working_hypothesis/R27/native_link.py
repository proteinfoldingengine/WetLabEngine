"""R27 writer tensor contractions. Exact SymPy checks."""
import sympy as s
import io,contextlib
if not __debug__:raise RuntimeError("Use assertions")
with contextlib.redirect_stdout(io.StringIO()):
    from writer_strength import S,A,B,basis,check_zero,original
I=s.eye(3)
R=s.Rational
def sector(start,b):
    slots=[s.zeros(3) for _ in range(9)]
    for i,f in enumerate(b):slots[start+i]=s.sqrt(R(3,len(b)))*f
    return s.Matrix.vstack(*slots)
J=s.Matrix.hstack(sector(0,S),sector(1,A),sector(4,B))
def kron(a,b):return s.kronecker_product(a,b)
W=J*kron(original[:,0]/s.sqrt(72),I)
H=J*J.H
Q=s.eye(27)-H
def tok(X):return sum((X[i::3,i::3] for i in range(3)),s.zeros(9))
def link(X):
    return (Q*kron(tok(W*X*W.H),I)*J).applyfunc(s.expand)
check_zero(link(I))
L=[link(x) for x in A+B]
check_zero(J.H*J-s.eye(9))
assert H.rank()==9 and Q.rank()==18
print("Occupied 9, orthogonal complement 18. Identity-input cross block is zero.")
U=[v*J.H*W for v in L]
for j,u in enumerate(U):
    check_zero(u-R(7,8)/s.sqrt(24)*Q*kron(s.eye(9)[:,j+1],I))
frame=sum((u*u.H for u in U),s.zeros(27))
check_zero(frame-R(49,1536)*Q)
assert s.Matrix.hstack(*U).rank()==18
print("Eight traceless slices of the original writer span 18. Frame = (49/1536) Q.")
# For arbitrary X the same formula follows by linearity.
check_zero(s.Matrix([[s.expand((v.H*u).trace()) for u in U] for v in U])-
           R(49,1536)*s.diag(*([2]*3+[R(12,5)]*5)))
# Build simultaneous rotation Casimir.
C=s.zeros(27)
for g in A:
    r=-s.I*s.sqrt(2)*g
    t=s.Matrix([[(f.H*(r*h-h*r)).trace().expand() for h in basis] for f in basis])
    G=kron(t,I)+kron(s.eye(9),r)
    check_zero(G*J-J*kron(I,r))
    C-=G*G
assert C.eigenvals()=={0:1,2:9,6:10,12:7}
print("Casimir",C.eigenvals())
check_zero((C-2*s.eye(27))*H)

# Token-spectator marginal of the actual Bell input, lifted with pointer identity.
# In spectator block order its ij block is tok(W |i><j| W*) tensor I / 3.
blocks=[[kron(tok(W*I[:,i]*I[:,j].T*W.H),I)/3 for j in range(3)] for i in range(3)]
D=s.Matrix.vstack(*[s.Matrix.hstack(*row) for row in blocks])
psi=s.Matrix.vstack(*[W[:,i] for i in range(3)])/s.sqrt(3)
check_zero(D*psi-psi/3)
check_zero(kron(I,Q)*psi)
bridge=kron(I,Q)*D*kron(I,H)
check_zero(bridge*psi)
print("Bell marginal cross-block rank",bridge.rank(),"but its action on Bell encoding is zero.")
for j in range(3):
    chi=s.Matrix.vstack(*[J[:,3*j+i] for i in range(3)])/s.sqrt(3)
    check_zero(bridge*chi)
print("All three Bell-encoded sector vectors annihilated.")
assert (bridge.H*bridge).eigenvals()=={R(1,100):5,0:73,R(11,1296):3}
print("Nonzero squared singular values 1/100 (5), 11/1296 (3).")
bell=s.Matrix.hstack(*[s.Matrix.vstack(*[J[:,3*j+i] for i in range(3)])/s.sqrt(3) for j in range(3)])
check_zero(bell.H*bell-I)
check_zero(D*bell-bell*(bell.H*D*bell))
print("Lifted marginal preserves the complete three-dimensional Bell sector span.")
