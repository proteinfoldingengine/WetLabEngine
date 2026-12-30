"""Exact finite-dimensional source model replay for Q02-R28-SOURCE-ORBIT-QUIET-CERTIFICATE.
No random draws, samples, original experimental claim, or C3."""
import sympy as s
Q=s.Rational; I=s.eye(3); z,x,u=[I[:,i] for i in range(3)]
N=0
def ck(v):
    global N
    assert bool(v)
    N+=1
def simp(A):return A.applyfunc(s.simplify)
def eq(A,B):return simp(A-B)==s.zeros(*A.shape)
def pr(v):return v*v.H
def kron(*a):return s.kronecker_product(*a)
F=s.Matrix([[0,0,0],[0,Q(1,4),-Q(1,6)],[0,-Q(1,6),Q(5,9)]])
n=(z+x+u)/s.sqrt(3)
A=s.Matrix.hstack(kron(x,n),kron(u,z))
h=s.simplify((n.H*F*n)[0]);ck(h==Q(17,108));ck(eq(F*z,s.zeros(3,1)));ck(eq(A.H*A,s.eye(2)))
# Inherited stacked writer in Hermitian Hilbert-Schmidt basis.
basis=[I/s.sqrt(3),s.diag(1,-1,0)/s.sqrt(2),s.diag(1,1,-2)/s.sqrt(6)]
for i,j in ((0,1),(0,2),(1,2)):
    H=I[:,i]*I[:,j].T
    basis.extend([(H+H.H)/s.sqrt(2),s.I*(H-H.H)/s.sqrt(2)])
K=[s.sqrt(Q(8,3))*basis[0]]+[v/s.sqrt(24) for v in basis[1:]]
ck(eq(sum((k.H*k for k in K),s.zeros(3)),I))
for i in range(3):
    for j in range(3):
        M=I[:,i]*I[:,j].H
        ck(eq(sum((k*M*k.H for k in K),s.zeros(3)),Q(7,8)*M+s.trace(M)*I/24))
W=s.Matrix.vstack(*[kron(k,I)*A for k in K]); ck(eq(W.H*W,s.eye(2)))
def token(q):
    T=(6*pr(q)-I)/(3*s.sqrt(3))
    return s.Matrix([s.simplify(s.trace(f.H*T)) for f in basis])
def selected_op(q):
    v=token(q);return simp(sum((3*s.conjugate(v[i])*K[i] for i in range(9)),s.zeros(3)))
f=(z+x)/s.sqrt(2);g=(z+u)/s.sqrt(2)
for q in [z,x,u,f,g,(x+s.I*u)/s.sqrt(2)]:
    ck(s.simplify((token(q).H*token(q))[0])==1)
    ck(eq(selected_op(q),(I+pr(q))/s.sqrt(2)))
a=Q(9,14); b=1-a
B=s.Matrix([[a,-s.sqrt(3)/7],[-s.sqrt(3)/7,b]])
B2=s.Matrix([[a,-Q(3,7)],[-Q(3,7),b]])
B3=s.Matrix([[Q(1,3),s.I/5],[-s.I/5,Q(2,3)]])
for M in [B,B2,B3]:ck(M.det()>0)
def gauged(U):return kron(s.eye(9),U,I)*W
def C(T):
    return s.Matrix.hstack(*[s.Matrix([T[9*r+3*p+o,k] for r in range(9) for o in range(3) for k in range(2)]) for p in range(3)])
# Choi equality direct with small exact matrices. C_B = C_A U^T.
C0=C(W); Ch=C0*C0.H
def unread(T,M,P=pr(z)):
    # Sum record blocks explicitly, no normalization.
    return s.simplify(sum(s.trace(kron(P,F)*T[9*r:9*r+9,:]*M*T[9*r:9*r+9,:].H) for r in range(9)))
def selected(T,M,q):
    Z=simp(3*kron(token(q).H,s.eye(9))*T);post=simp(Z*M*Z.H)
    d=s.simplify(s.trace(post));p=s.simplify(s.trace(kron(pr(z),F)*post)/d)
    return d,p
Ulist=[('identity',I),('swap_z_u',s.Matrix([[0,0,1],[0,1,0],[1,0,0]])),
       ('swap_z_x',s.Matrix([[0,1,0],[1,0,0],[0,0,1]])),
       ('real_rotation',s.Matrix([[Q(3,5),Q(4,5),0],[-Q(4,5),Q(3,5),0],[0,0,1]])),
       ('complex_rotation',s.Matrix([[Q(3,5),s.I*Q(4,5),0],[s.I*Q(4,5),Q(3,5),0],[0,0,1]]))]
for name,U in Ulist:
    T=gauged(U);ck(eq(U.H*U,I));ck(eq(T.H*T,s.eye(2)));ct=C(T);ck(eq(ct,C0*U.T));ck(eq(ct*ct.H,Ch))
    t=s.simplify(abs((z.H*U*x)[0])**2)
    for M in [B,B2,B3]:
        d,p=selected(T,M,g);J=unread(T,M); alpha=M[0,0]
        ck(d==Q(1,2)+Q(3,4)*(1-alpha));ck(p==alpha*h*t/(2*d));ck(J==alpha*h*(Q(1,24)+Q(7,8)*t))
        ck(J==alpha*h/24+Q(7,4)*d*p)
        ck(J>=alpha*h/24);ck(J<=alpha*h*Q(11,12))
    d,p=selected(T,B,g);df,pf=selected(T,B,f);J=unread(T,B)
    ck(df==Q(55,56));ck(d==Q(43,56))
    print(name,'t',t,'J',J,'quiet',p,'focus',pf)
J0=unread(W,B);ck(J0==Q(17,4032))
ck(selected(W,B,f)[1]==Q(17,1320))
ck(unread(gauged(Ulist[1][1]),B)==J0);ck(selected(gauged(Ulist[1][1]),B,f)[1]==0)
Jmax=unread(gauged(Ulist[2][1]),B);ck(Jmax==22*J0)
# No-event identity on raw plane, with a stationary fixed record, is isometric
# but fails the complete record+old channel premise and gives J=0.
stationary=kron(I[:,0].col_join(s.zeros(6,1)),A)
ck(eq(stationary.H*stationary,s.eye(2)));ck(unread(stationary,B)==0)
ck(not eq(C(stationary)*C(stationary).H,Ch))
# Same record+old channel with dimension enlarged by one blank pointer direction,
# move all source output to the three orthogonal coordinates outside z; E kills it.
S=s.Matrix([[0,0,0],[1,0,0],[0,1,0],[0,0,1]])
T4=kron(s.eye(9),S,I)*W;ck(eq(T4.H*T4,s.eye(2)))
C4=s.Matrix.hstack(*[s.Matrix([T4[12*r+3*p+o,k] for r in range(9) for o in range(3) for k in range(2)]) for p in range(4)])
ck(eq(C4*C4.H,Ch));ck(eq(kron(s.eye(9),s.diag(1,0,0,0),F)*T4,s.zeros(108,2)))
# Co-permute pointer frame and effect; J invariant.
Pswap=Ulist[2][1];ck(unread(gauged(Pswap),B,Pswap*pr(z)*Pswap.H)==J0)
# silent transported old tag: replace n by z; both old tags killed, despite pointer depolarization.
At=s.Matrix.hstack(kron(x,z),kron(u,z));Wt=s.Matrix.vstack(*[kron(k,I)*At for k in K])
ck(eq(Wt.H*Wt,s.eye(2)));ck(unread(Wt,B)==0);ck(not eq(C(Wt)*C(Wt).H,Ch))
print('source quiet identity',J0,'max',Jmax,'quiet-error slope',Q(7,4)*Q(43,56))
print('PASS',N,'exact assertions')
