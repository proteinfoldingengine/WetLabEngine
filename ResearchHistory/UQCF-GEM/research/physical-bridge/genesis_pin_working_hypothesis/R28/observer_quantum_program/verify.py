import sympy as s
from itertools import product
I=s.I
R=s.Rational

def proj(v): return v*v.conjugate().T

def eq(a,b): return (a-b).applyfunc(s.simplify).is_zero_matrix

def unitary(A): return eq(A.H*A,s.eye(A.rows))

counts=dict(fixtures=0, distinct_channels=0, finite_copy_overlap=0, covariance=0, mixed_support=0, retained_support=0, identity=0, orthogonal_control=0, contrast=0)
for d,(c,h) in product((3,4,9),((R(3,5),R(4,5)),(R(5,13),R(12,13)),(R(8,17),R(15,17)))):
    eye=s.eye(d); a,b=eye[:,0],eye[:,1]
    q=R(4,5)*a+R(3,5)*b; t=R(4,5)*a-R(3,5)*b
    Q,T=proj(q),proj(t)
    g=eye.copy(); g[0,0]=g[1,1]=c;g[0,1]=-h;g[1,0]=h
    assert unitary(g) and (q.T*t)[0]==R(7,25)
    def gate(Q,T):
        A=Q+T; k=s.sqrt(s.trace(Q*T)); E=A*(A-(1-k)*eye)/(2*k*(1+k)); assert eq(E*E,E)
        return eye+(I-1)*E
    U,V=gate(Q,T),gate(proj(g*q),proj(g*t))
    assert unitary(U) and unitary(V); counts['fixtures']+=1
    assert eq(V,g*U*g.H) and eq(U,gate(T,Q)); counts['covariance']+=1
    rho=(eye-proj(a))/(d-1)
    assert not eq(U*rho*U.H,V*rho*V.H);counts['distinct_channels']+=1
    ov=s.simplify((q.T*g*q)[0]*(t.T*g*t)[0]);assert ov==c*c
    for k in range(1,9):
        assert 0<ov**k<1;counts['finite_copy_overlap']+=1
    # Unordered program mixtures have nonorthogonal support: one positive term suffices.
    p=s.kronecker_product(q,t); pp=s.kronecker_product(g*q,g*t)
    assert s.simplify((p.H*pp)[0])==ov
    counts['mixed_support']+=1
    # Actual retained corank-one states have overlapping supports, unlike classical labels.
    r1=(eye-Q)/(d-1);r2=(eye-proj(g*q))/(d-1)
    assert s.trace(r1*r2)==(d-2+c*c)/(d-1)**2>0;counts['retained_support']+=1
    # Exact identity is stationary and works for every reference program.
    assert eq(eye*rho*eye,rho);counts['identity']+=1
    # Classical two-label processor is a block diagonal unitary, retaining the program.
    C=s.diag(U,V); assert unitary(C)
    for j,W in enumerate((U,V)):
        z=s.eye(2)[:,j]; x=s.kronecker_product(z,a)
        assert eq(C*x,s.kronecker_product(z,W*a))
    counts['orthogonal_control']+=1
    # Prior contrast construction: unequal overlaps become equal with a fixed reference pair.
    x=R(3,5)*a+R(4,5)*b; state=(eye-proj(x))/(d-1)
    changed=U*state*U.H
    assert s.trace((Q-T)*state)!=0 and s.simplify(s.trace((Q-T)*changed))==0
    assert eq(U.H*changed*U,state);counts['contrast']+=1
print('exact rational and Gaussian-rational fixtures; assertions enabled')
for key,value in counts.items():print(f'{key}={value}')
print('all checks passed; no physical occurrence simulated')
