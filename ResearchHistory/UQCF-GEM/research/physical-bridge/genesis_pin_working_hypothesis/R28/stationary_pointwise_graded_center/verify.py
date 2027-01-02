import sympy as s
I=s.I
checks=0
def ck(x):
    global checks
    assert x
    checks+=1

def comm(gs,N):
    # Column-vectorization, exact complex rational arithmetic.
    M=s.Matrix.vstack(*[s.kronecker_product(s.eye(N),g)-s.kronecker_product(g.T,s.eye(N)) for g in gs])
    return [s.Matrix(N,N,lambda i,j:v[i+N*j]) for v in M.nullspace()]
def diag(*xs): return s.diag(*xs)
def link(c):
    n=c.rows
    return s.BlockMatrix([[s.zeros(n),c],[c.H,s.zeros(n)]]).as_explicit()
def case(name,cs,S,target):
    n=cs[0].rows; N=2*n; G=diag(s.eye(n),-s.eye(n)); hs=[link(c) for c in cs]
    # B' then (B' union A)' = B intersect A'. Project onto odd part.
    bp=comm([G]+hs,N); z=comm(bp+hs,N)
    odd=[(a-G*a*G)/2 for a in z]
    support=s.Matrix.hstack(*odd).rank()
    ck(s.Rational(support,N)==target)
    ck(S==S.H); ck(G*S+S*G==s.zeros(N)); ck(S**3==S)
    ck(all(S*h==h*S for h in hs)); ck(all(S*b==b*S for b in bp))
    K=s.eye(N)-S*S; A=S-K; B=S+K
    ck(A*A.H==B*B.H==s.eye(N)); ck(all(A*h==h*A and B*h==h*B for h in hs))
    q=(s.trace((A-G*A*G).H*(A-G*A*G))+s.trace((B-G*B*G).H*(B-G*B*G)))/(8*N)
    ck(q==target)
    sig=[s.eye(2),s.Matrix([[0,1],[1,0]]),s.Matrix([[0,-I],[I,0]]),diag(1,-1)]
    aa=s.kronecker_product(s.eye(2),A); bb=s.kronecker_product(s.eye(2),B); m=2*N
    vs=[s.eye(m)]+[s.kronecker_product(t,G) for t in sig[1:]]
    ws=[vs[0]]+[-v for v in vs[1:]]
    D=sum(s.trace((aa*v*bb.H-w).H*(aa*v*bb.H-w))/(4*m) for v,w in zip(vs,ws))
    ck(D==1-target)
    U=diag(aa,bb); rho=diag(3*s.eye(m),s.eye(m))/(4*m)
    ck(U*rho*U.H==rho); ck(U.H*U==s.eye(2*m))
    ck(all(s.eye(N)*h==h for h in hs)); ck(all((I*s.eye(N))*h==h*(I*s.eye(N)) for h in hs))
    print(name,'odd support',support,'/',N,'q',q,'D',D)
for n in (1,2,3):
    eye=s.eye(n)
    for k in range(n+1):
        C=diag(*([1]*k+[0]*(n-k)))
        case(f'single n={n} k={k}',[C],link(C),s.Rational(k,n))
    case(f'phase conflict n={n}',[eye,I*eye],s.zeros(2*n),s.S.Zero)
    for k in range(n+1):
        C=diag(*([1]*k+[0]*(n-k)))
        case(f'partial phase conflict n={n} k={k}',[eye,I*(eye-C)],link(C),s.Rational(k,n))
n=3; E=lambda i,j:s.eye(n)[:,i]*s.eye(n)[:,j].T
cs=[E(0,1)+E(1,0),E(0,2)+E(2,0)]
case('singular symmetric pencil',cs,s.zeros(2*n),s.S.Zero)
cs=[E(0,1)-E(1,0),E(0,2)-E(2,0),E(1,2)-E(2,1)]
case('singular skew pencil',cs,link(I*s.eye(n)),s.S.One)
case('skew pencil phase conflict',cs+[I*c for c in cs],s.zeros(2*n),s.S.Zero)
case('one skew link phase rotated',cs[:2]+[I*cs[2]],link(diag(-1,1,1)),s.S.One)
print('exact assertions',checks)
