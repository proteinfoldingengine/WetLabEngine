import sympy as s
I=s.I
phases=[1,-1,I,-I,(3+4*I)/5]
ts=[0,s.Rational(1,4),s.Rational(1,2),s.Rational(3,4),1]
counts=dict(states=0,ordered_pairs=0,interior_algebras=0,covariance=0,stationary=0)
def eq(a,b):
    if isinstance(a,s.MatrixBase):
        assert all(s.simplify(x)==0 for x in a-b)
    else: assert s.simplify(a-b)==0
for d in [3,4,9]:
    eye=s.eye(d); v=eye[:,0]; w=eye[:,1]; Q=v*v.H; P=eye-Q; W=w*w.H; S=Q+W; R=eye-S
    U=eye.copy(); U[0,0]=U[2,2]=s.Rational(3,5); U[0,2]=-s.Rational(4,5); U[2,0]=s.Rational(4,5)
    eq(U.H*U,eye)
    for t in ts:
        a=s.sqrt(t*(1-t))/(d-1)
        def rho(z):
            u=s.sqrt(t)*v+s.sqrt(1-t)*z*w
            return s.simplify((eye-u*u.H)/(d-1))
        rs=[rho(z) for z in phases]
        for z,A in zip(phases,rs):
            counts['states']+=1
            eq(s.trace(A),1); eq(A*A,A/(d-1))
            eq(P*A*P,P*rs[0]*P); eq(Q*A*Q,Q*rs[0]*Q)
            eq(eye*A*eye,A); counts['stationary']+=1
            C=P*A-A*P; eq(C.H*C,a*a*S)
            B=eye+(z-1)*W; eq(B.H*B,eye); eq(B*P*B.H,P); eq(B*rs[0]*B.H,A)
            P2=U*P*U.H; A2=U*A*U.H; C2=P2*A2-A2*P2
            eq(C2.H*C2,a*a*U*S*U.H); counts['covariance']+=1
            if a!=0:
                X=Q*A*P; Y=P*A*Q
                eq(X*Y,a*a*Q); eq(Y*X,a*a*W)
                basis=[Q,W,X,Y,R]
                assert s.Matrix.hstack(*[x.reshape(d*d,1) for x in basis]).rank()==5
                eq(R*A*R,R/(d-1)); eq(S*A*R,s.zeros(d)); eq(S*P*R,s.zeros(d))
                counts['interior_algebras']+=1
            for zp,A2 in zip(phases,rs):
                eq(s.trace(Q*A*P*A2),a*a*s.conjugate(z)*zp)
                D=A-A2; eq(D*D,a*a*(z-zp)*s.conjugate(z-zp)*S)
                eq(s.trace((U*Q*U.H)*(U*A*U.H)*(U*P*U.H)*(U*A2*U.H)),a*a*s.conjugate(z)*zp)
                counts['ordered_pairs']+=1
print(counts)
print('PASS: no extra register; block-algebra theorem, relative-phase invariant, absolute-phase gauge, covariance and idle controls.')
