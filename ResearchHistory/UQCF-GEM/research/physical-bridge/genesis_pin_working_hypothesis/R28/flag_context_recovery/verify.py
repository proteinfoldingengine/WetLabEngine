import sympy as S
from itertools import permutations
r=S.Rational; I=S.I; N=5; Id=S.eye(N)
W=S.Matrix([[1,r(4,5),r(1,2),r(1,3),r(1,3)],[r(4,5),1,r(2,5),r(1,3),r(1,3)],[r(1,2),r(2,5),1,r(1,3),r(1,3)],[r(1,3),r(1,3),r(1,3),1,r(1,9)],[r(1,3),r(1,3),r(1,3),r(1,9),1]])
def simp(x): return S.simplify(x.expand())
def clean(M): return M.applyfunc(simp)
def eq(a,b):
    d=a-b
    return all(simp(x)==0 for x in d) if isinstance(d,S.MatrixBase) else simp(d)==0
def gram(g,twist=1,cross=1):
    G=W.applyfunc(S.sqrt)
    G[3,4]=g;G[4,3]=S.conjugate(g)
    G[0,1]*=twist; G[1,0]*=S.conjugate(twist)
    G[0,3]*=cross; G[3,0]*=S.conjugate(cross)
    return G
def groups(w):
    sig=[tuple(sorted(w[i,j] for j in range(N) if j!=i)) for i in range(N)]
    return [i for i in range(N) if sig.count(sig[i])==1],[i for i in range(N) if sig.count(sig[i])==2]
def proj(G,cols):
    U=Id[:,cols]
    return clean(U*G.extract(cols,cols).inv()*U.H*G)
def orthproj(G,cols):
    # Independent Gram-Schmidt, accumulated rank-one projectors.
    P=S.zeros(N)
    for j in cols:
        v=clean((Id-P)*Id[:,j]); P=clean(P+v*v.H*G/(v.H*G*v)[0])
    return P
def density(G,j): return Id[:,j]*Id[:,j].H*G
def Qcalc(G,A,B):
    C=G.extract(A,B); v=Id[:,B[0]]*C[0,1]-Id[:,B[1]]*C[0,0]
    if not eq(G.extract(A,range(N))*v,S.zeros(3,1)): return None
    return clean(v*v.H*G/(v.H*G*v)[0])
def audit(G,name):
    assert eq(G.multiply_elementwise(G.conjugate()),W) and G==G.H
    A,B=groups(W); assert A==[0,1,2] and B==[3,4]
    a=G.extract(A,A); assert a[0,0].is_positive and (a[:2,:2].det()).is_positive and simp(a.det()).is_positive
    C=G.extract(A,B); sch=clean(G.extract(B,B)-C.H*a.inv()*C)
    assert sch[0,0].is_positive and simp(sch.det()).is_positive
    Q=Qcalc(G,A,B); assert Q is not None
    b,z=B; g=G[b,z]; t=S.re(g); u=S.im(g)
    Delta=density(G,b)-density(G,z); M=clean(I*(Q*G-G*Q)); assert eq(M,-u/(1-t)*Delta)
    Pfull=proj(G,A); assert eq(Pfull,orthproj(G,A))
    alpha=simp(S.trace(Pfull*density(G,b)))
    if u==0:
        assert eq(M,S.zeros(N)) and eq(Q*Delta*Q,S.zeros(N)) and eq((Id-Q)*Delta*(Id-Q),S.zeros(N))
        print(name,"real phase: fixed original algebra blind; no normalized detector");return
    for cols in [[0],[1],[2],A]:
        P=proj(G,cols); H=Id-P
        assert eq(P*P,P) and eq(P.H*G,G*P)
        assert eq(P*Id[:,b],P*Id[:,z])
        q=simp(S.trace(P*density(G,b))); assert eq(q,S.trace(P*density(G,z)))
        assert q.is_positive and simp(1-q).is_positive
        assert eq(P*Delta*P,S.zeros(N))
        d2=simp((r(8,9)-2*q*(1-t))/(1-q)**2)
        overlap=simp((Id[:,b].H*G*H*Id[:,z])[0]/(1-q))
        assert eq(overlap,(g-q)/(1-q))
        assert eq(d2,1-overlap*S.conjugate(overlap))
        assert d2.is_positive and simp(1-d2).is_positive
        D=clean(H*Delta*H/(1-q))
        assert eq(S.trace(D),0) and eq(S.trace(D*D)/2,d2)
        K=clean(H*M*H)
        assert eq(K,-u/(1-t)*(1-q)*D)
        assert eq(K.H*G,G*K) and eq(P*K,S.zeros(N)) and eq(K*P,S.zeros(N))
        lam2=simp(S.trace(K*K)/2)
        assert eq(lam2,u*u/(1-t)**2*(1-q)**2*d2) and lam2.is_positive
        # E=(Id+K/sqrt(lam2))/2 fixed on both contexts. Compute squared gap without radicals.
        assert eq(S.trace(K*D)**2/(4*lam2),d2)
        assert eq(S.trace(K*P*density(G,b)*P),0) and eq(S.trace(K*P*density(G,z)*P),0)
        assert not eq(d2,0) and not eq(d2,1)
        # Earlier fixed FAR binary effect, pinched once, also discriminates:
        assert eq(S.trace(M*D),-u/(1-t)*2*(1-q)*d2)
        if len(cols)==1: assert eq(q,r(1,3)) and eq(d2,(1+3*t)/2)
        else: assert eq(q,alpha)
        # Deliberately wrong overlap formula omits removed q (nonzero correction in tested cases).
        assert not eq(overlap,g/(1-q))
    # Null support: any vector in A orthogonal to common A component; q=0 is missing, not a blind conditioned state.
    v=Pfull*Id[:,b]; w=clean(Id[:,0]-v*(v.H*G*Id[:,0])[0]/(v.H*G*v)[0])
    assert not eq(w,S.zeros(N,1))
    P0=clean(w*w.H*G/(w.H*G*w)[0])
    assert eq(P0*Id[:,b],S.zeros(N,1)) and eq(P0*Id[:,z],S.zeros(N,1))
    if name=="imag":
        for order in permutations(range(N)):
            gp=G.extract(order,order); AA,BB=groups(W.extract(order,order))
            assert {order[j] for j in AA}==set(A) and {order[j] for j in BB}==set(B)
            pp=Pfull.extract(order,order)
            # Projection range equals unique singleton span, metric self-adjointness transports.
            assert all(pp[j,k]==0 for j in BB for k in range(N))
            assert all(pp[:,j]==Id[:,j] for j in AA)
            assert eq(gp*pp,(gp*pp).H)
        U=S.diag(1,I,-1,-I,(3+4*I)/5); G1=clean(U.H*G*U)
        assert eq(proj(G1,A),U.H*Pfull*U)
        Q1=Qcalc(G1,A,B); assert eq(Q1,U.H*Q*U)
        assert eq(I*(Q1*G1-G1*Q1),U.H*M*U)
        sw=[0,1,2,4,3]; Gs=G.extract(sw,sw)
        assert eq(proj(Gs,A),Pfull.extract(sw,sw))
        assert eq(I*(Qcalc(Gs,A,B)*Gs-Gs*Qcalc(Gs,A,B)),M.extract(sw,sw))
        Gc=G.conjugate(); assert eq(proj(Gc,A),Pfull.conjugate())
        assert eq(I*(Qcalc(Gc,A,B)*Gc-Gc*Qcalc(Gc,A,B)),-M.conjugate())
    print(name,"four cuts exact; singleton q=1/3; A supports neutral blind/nonzero imperfect contrast; zero mass rejected")
for name,g in [("real",r(1,3)),("imag",I/3),("conj",-I/3),("interior",(3+4*I)/15),("interior_conj",(3-4*I)/15)]:
    audit(gram(g),name)
audit(gram(I/3,(99+20*I)/101),"singleton_phase")
G=gram(r(1,3),cross=(9999+200*I)/10001)
A,B=groups(W); assert Qcalc(G,A,B) is None
pa=proj(G,A); assert not eq(pa*Id[:,3],pa*Id[:,4])
assert all(simp(G[:i,:i].det()).is_positive for i in range(1,6))
# Exact boundary and negative control, positive singleton A.
a=(13-4*S.sqrt(5)-2*S.sqrt(2))/3
tstar=1-r(4,9)/a
assert eq(r(8,9)-2*a*(1-tstar),0)
assert (r(8,9)-2*a*(1+r(1,3))).is_negative
print("rank2 outside aligned-equality theorem; boundary zero Schur and negative real infeasible")
print("PASS: 5 nonreal rank1 fixtures x 4 cuts; one real blind control; 120 role permutations, gauge/exchange/conjugacy; no physical history")
