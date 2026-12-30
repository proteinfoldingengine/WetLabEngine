"""Exact deterministic controls for the signed two-prior norm subproblem."""
import sympy as s
q=s.Rational; I=s.I; eta=1/s.sqrt(3); a,b=q(9,14),q(5,14)
D=s.diag(a,b); Dh=s.diag(s.sqrt(a),s.sqrt(b)); sx=s.Matrix([[0,1],[1,0]])
J=s.Matrix([[1,1],[1,-1]])/s.sqrt(2); P=s.diag(1,1,0)
K=2*eta*s.sqrt(a*b)*s.Matrix([[0,0],[1,0]])
n=0
def sm(A): return A.applyfunc(s.simplify) if isinstance(A,s.MatrixBase) else s.simplify(A)
def eq(A,B):
    global n
    x=sm(A-B); assert x==(s.zeros(*x.shape) if isinstance(x,s.MatrixBase) else 0),x
    n+=1
def yes(x):
    global n
    assert bool(x),x
    n+=1
def norm(A):return sm(s.trace(A.H*A))
def pair(H,K):return sm(s.re(s.trace(H.H*K)))
def dual(C,E,H):return sm(norm(C*H)+norm(E*H.H))
def pairK(C,E,U,V):return sm(C.H*U+V.H*E)
def cost_pm(C,E,H,j):return sm(norm((C*H)[:,j])+norm((E*H.H)[:,j]))
def groupmap(C,E,j):
    # C=P C, U in span(e1,e2).  With z=conj(v), the
    # output is C†u e_j^T+e_j z^T E (complex-linear).
    e=s.eye(2)[:,j]; columns=[]
    for i in range(2):columns.append(s.Matrix(C.H*s.eye(3)[:,i]*e.T).reshape(4,1))
    for i in range(3):columns.append(s.Matrix(e*s.eye(3)[:,i].T*E).reshape(4,1))
    return s.Matrix.hstack(*columns)
def prior_norms(U,V):
    G=sm(U.H*U+V.H*V)
    eq(s.trace(G),1);eq(s.trace(sx*G),0)
    eq(norm((U*J)[:,0])+norm((V*J)[:,0]),q(1,2))
    eq(norm((U*J)[:,1])+norm((V*J)[:,1]),q(1,2))
eq(J.H*J,s.eye(2));eq(J.H*sx*J,s.diag(1,-1))
# Actual inherited stock/plane/relaxed Gram example, not a full quartet.
p,r=q(1,20),q(1,15)
R=s.Matrix([[s.sqrt(a-p),I*s.sqrt(p)],[0,0],[0,0]])
S=s.Matrix([[0,0],[0,0],[I*s.sqrt(r),s.sqrt(b-r)]])
eq(norm(R),a);eq(norm(S),b)
for M in [R.H*R,S.H*S,R.H*S+S.H*R]:eq(s.trace(sx*M),0)
eq(R.H*S,s.zeros(2));eq(P*R,R);eq((P*(q(3,2)*R+eta*S)).rank(),1)
C=P*(R+eta*S);E=S+eta*R
T=sm(24*D-22*(R.H*R+S.H*S)-21*eta*(R.H*S+S.H*R))
eq(s.trace(T),2);eq(T[0,0],q(193,210));eq(T[1,1],q(227,210))
eq(T.det(),-q(167039,7350)+121*s.sqrt(10126)/525)
yes(T[0,0]>0);yes(T.det().is_positive)
F=sm(norm(C[:,1])+norm(E[:,0]));tau2=norm(K)
eq(F,q(11,35));eq(tau2,q(15,49));eq(F-tau2,q(2,245))
# Full K zero xx allows an exact dual probe with same target pairing.
A=C.H*C;B=E.H*E;h=sm(-A[0,1]/(A[0,0]+B[0,0]))
H=s.Matrix([[h,0],[1,0]])
eq(pair(H,K)**2,tau2);g=dual(C,E,H)
eq(g,q(4699,16800));eq(tau2-g,q(3107,117600));yes(g<tau2)
Hp=J.H*H*J;Cp=C*J;Ep=E*J;Kp=J.H*K*J
eq(pair(Hp,Kp),pair(H,K));eq(cost_pm(Cp,Ep,Hp,0)+cost_pm(Cp,Ep,Hp,1),g)
# By (sqrt(c0)+sqrt(c1))^2/2 <= c0+c1, this probe
# necessarily rejects the exact two-prior criterion as well.
for j in range(2):
    M=groupmap(Cp,Ep,j);yes(M.rank()<=3);yes(len(M.nullspace())>=2)
print('Actual mixed anchor: stock/plane/T PSD; single-entry F=',F,'required=',tau2)
print('Full signed norm dual=',g,'strict deficit=',tau2-g)
# Inherited original identity and M0: positive signed/means examples
# for own K, identity lacks silence and M0 has reversed K.
i6=s.eye(6);i3=s.eye(3);z,x,u=[i3[:,i] for i in range(3)]
gp=(1+I*s.sqrt(2))/s.sqrt(3);gm=s.conjugate(gp)
M0=i6[:,[4,1,0,5,2,3]]*s.diag(1,1,1,gp,gm,1)
L=s.Matrix.hstack(x,u);PP=L*L.H
for M,silent in [(i6,False),(M0,True)]:
    R0,R,U,R3,V,S=[s.Matrix.hstack(M[j,:3].T,M[j,3:].T)*Dh for j in range(6)]
    C=PP*(R+eta*S);E=S+eta*R
    eq(PP*U,U);prior_norms(U,V)
    actual=pairK(C,E,U,V)
    eq(actual,K.H if silent else K)
    eq((PP*(q(3,2)*R+eta*S)).rank(),1 if silent else 2)
    # Direct adjoint identity in arbitrary complex test, common pointer covariance.
    H=s.Matrix([[1+I,2-I],[-I,3]])
    eq(pair(H,actual),sm(s.re(s.trace((C*H).H*U)+s.trace((E*H.H).H*V))))
    Q=s.Matrix([[0,I,0],[1,0,0],[0,0,-1]])
    eq(pairK(Q*C,Q*E,Q*U,Q*V),actual);eq(dual(Q*C,Q*E,H),dual(C,E,H))
    for j in range(2):
        mm=groupmap(C*J,E*J,j);yes(mm.rank()<=3)
# Synthetic premise-removal controls in the +/- chart (not actual anchors):
# total norm 1 can realize K=diag(1,0) with C=e1<+|, E=0;
# equal prior budgets cannot (test H=K). Kernel filler allows equality
# for K=diag(1/sqrt(2),0).
C=s.Matrix([[1,0],[0,0],[0,0]]);E=s.zeros(3,2);Ksynt=s.diag(1,0)
eq(dual(C,E,Ksynt),1);eq(cost_pm(C,E,Ksynt,0),1);eq(cost_pm(C,E,Ksynt,1),0)
yes(q(1,2)<1)
U=s.Matrix([[1/s.sqrt(2),0],[0,1/s.sqrt(2)],[0,0]]);V=s.zeros(3,2)
eq(pairK(C,E,U,V),s.diag(1/s.sqrt(2),0))
eq(norm(U[:,0])+norm(V[:,0]),q(1,2));eq(norm(U[:,1])+norm(V[:,1]),q(1,2))
for j in range(2):yes(len(groupmap(C,E,j).nullspace())>=2)
print('Inherited I6 and M0 signed/mean controls, complex covariance and singular kernel-fill control.')
print('Exact assertions:',n,'; no numerical search or full silent quartet claimed.')
