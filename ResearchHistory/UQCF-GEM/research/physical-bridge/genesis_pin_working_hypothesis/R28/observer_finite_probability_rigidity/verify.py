import sympy as S
from itertools import combinations
R=S.Rational; I=S.eye(3); z=S.zeros(3); e=I[:,0]; n=I[:,2]
T=S.Matrix([[-R(1,3),-2*S.sqrt(2)/3,0],[2*S.sqrt(2)/3,-R(1,3),0],[0,0,1]])
h=T*e; b=T*h; y=S.Matrix([R(1,4),-R(1,3),S.sqrt(119)/12]); w=T*y
simp=lambda M: M.applyfunc(S.simplify)
proj=lambda v:simp(v*v.T)
f=lambda a,b:S.simplify((a.T*b)[0]**2)
base=[f(e,h),f(e,y),f(h,y),f(h,b),f(h,w),f(b,w)]
count=0
def check(x):
    global count
    assert x
    count+=1
for c,s in [(1,0),(0,1),(R(3,5),R(4,5)),(R(4,5),R(3,5)),(R(5,13),R(12,13))]:
    K=S.Matrix([[0,-h[2],h[1]],[h[2],0,-h[0]],[-h[1],h[0],0]])
    U=simp(c*I+(1-c)*h*h.T+s*K)
    B=simp(U*b); W=simp(U*w); rays=[e,h,y,B,W]
    check(simp(U.T*U)==I); check(simp(U*h)==h)
    for v in rays: check(f(v,v)==1)
    for a,v in combinations(rays,2): check(f(a,v)!=1)
    vals=[f(e,h),f(e,y),f(h,y),f(h,B),f(h,W),f(B,W)]
    for a,v in zip(vals,base): check(S.simplify(a-v)==0)
    P=proj(n); Q=proj(simp(U*n))
    for a,v,t,E in [(e,h,y,P),(h,B,W,Q)]:
        A=S.Matrix.hstack(a,v); check(A.rank()==2)
        N=A.T.nullspace(); check(len(N)==1)
        L=simp(N[0]*N[0].T/(N[0].T*N[0])[0]); check(L==E)
        p=S.simplify((t.T*E*t)[0]); check(p>0)
        check(S.simplify((a.T*E*a)[0])==0); check(S.simplify((v.T*E*v)[0])==0)
        check(S.simplify((t.T*L*t)[0]/p)==1)
        check(simp(E*E)==E)
        # no-site control and unused dimension nonuniqueness
        check(z*a==S.zeros(3,1) and z*v==S.zeros(3,1))
        E0=S.diag(E,0); E1=S.diag(E,1); check(E0!=E1)
        for x in [a,v,t]:
            X=x.col_join(S.zeros(1,1)); check(S.simplify((X.T*(E0-E1)*X)[0])==0)
    C=simp(P*Q-Q*P); check(S.simplify(S.trace(C.T*C)-2*c*c*s*s)==0)
    if c in (0,1):
        G=[simp(P*Q),simp(P*(I-Q)),simp((I-P)*Q),simp((I-P)*(I-Q))]
        check(sum(G,z)==I); check(G[0]+G[1]==P); check(G[0]+G[2]==Q)
        for g in G: check(g==g.T and simp(g*g)==g)
    else:
        check(S.Matrix.hstack(n,U*n).rank()==2)
        # G++ must be zero; I-P-Q has negative expectation on sum of normals
        v=simp(n+U*n); check(S.simplify((v.T*(I-P-Q)*v)[0])<0)
    for E in (P,Q):
        a=(I[:,0]+S.I*I[:,1])/S.sqrt(2); b0=S.conjugate(a)
        check(S.simplify((a.H*E*a-b0.H*E*b0)[0])==0)
    check(S.simplify((a.H*b0)[0])==0)
    # static and identity controls: same pair data and same global Gram
    A=S.Matrix.hstack(*rays); check(simp(A.T*I.T*I*A)==simp(A.T*A))
    print(f'c={c}, s={s}, sharp_joint={c in (0,1)}, site_weights={[S.simplify((y.T*P*y)[0]),S.simplify((W.T*Q*W)[0])]}')
print(f'assertions={count}; failures=0')
