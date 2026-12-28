import sympy as s
from itertools import permutations, combinations
R=s.Rational; I=s.I; n=5; E=s.eye(n)
W=s.Matrix([[1,R(4,5),R(1,2),R(1,3),R(1,3)],
 [R(4,5),1,R(2,5),R(1,3),R(1,3)],
 [R(1,2),R(2,5),1,R(1,3),R(1,3)],
 [R(1,3),R(1,3),R(1,3),1,R(1,9)],
 [R(1,3),R(1,3),R(1,3),R(1,9),1]])
CLEAN=lambda X:X.applyfunc(s.simplify)
def eq(x,y):
    z=x-y
    return CLEAN(z)==s.zeros(*z.shape) if isinstance(z,s.MatrixBase) else s.simplify(z)==0
def gram(g,twist=1,twistA=1):
    G=W.applyfunc(s.sqrt)
    G[3,4]=g; G[4,3]=s.conjugate(g)
    G[0,3]=twist/s.sqrt(3); G[3,0]=s.conjugate(twist)/s.sqrt(3)
    G[0,1]*=twistA; G[1,0]*=s.conjugate(twistA)
    return G
def det(A):
    return s.simplify(sum((-1)**sum(p[i]>p[j] for i in range(A.rows) for j in range(i+1,A.rows))*s.prod(A[i,p[i]] for i in range(A.rows)) for p in permutations(range(A.rows))))
def groups(w):
    sig=[tuple(sorted(w[i,j] for j in range(n) if i!=j)) for i in range(n)]
    return [i for i in range(n) if sig.count(sig[i])==1],[i for i in range(n) if sig.count(sig[i])==2]
def density(G,i):
    return E[:,i]*E[:,i].H*G
def compute(G,A,B):
    # Reconstruct K from the cross-nullspace, not from a proposed target difference.
    C=G.extract(A,B)
    # All entries nonzero: null candidate from the first cross row.
    coords=s.Matrix([C[0,1],-C[0,0]])
    if not eq(C*coords,s.zeros(3,1)):return None
    k=E[:,B[0]]*coords[0]+E[:,B[1]]*coords[1]
    return CLEAN(k*k.H*G/(k.H*G*k)[0])
def test(G,name,expected_rank,phase_g=None,allow_negative=False):
    assert G==G.H and eq(G.multiply_elementwise(G.conjugate()),W)
    ds=[det(G[:j,:j]) for j in range(1,6)]
    if not all(x.is_positive is True for x in ds):
        assert allow_negative and any(x.is_negative is True for x in ds), (name,ds)
        print(name,'outside positive domain');return
    A,B=groups(W); assert A==[0,1,2] and B==[3,4]
    Q=compute(G,A,B)
    assert (Q is None)==(expected_rank==2)
    rho=[density(G,j) for j in range(n)]
    F=sum(rho,s.zeros(n)); assert F==G
    D=rho[3]-rho[4]; assert eq(s.trace(D),0) and eq(s.trace(D*D)/2,R(8,9))
    assert eq(D**3,R(8,9)*D)
    if Q is None: print(name,'rank2, inherited full closure');return
    P=E-Q; assert eq(Q*Q,Q) and eq(Q.H*G,G*Q) and eq(s.trace(Q),1)
    assert eq(Q*D*Q,s.zeros(n)) and eq(P*D*P,s.zeros(n))
    g=phase_g; t=s.re(g); u=s.im(g); p=1-R(4,9)/(1-t)
    # independent metric cross norm via tr((QFP)^dagger (QFP))=tr(PFQFP)
    T=CLEAN(Q*F*P); M=CLEAN(I*(Q*F-F*Q))
    assert eq(M.H*G,G*M)
    assert eq(M, -u/(1-t)*D)
    assert eq(s.trace(P*F*Q*F*P),2*u*u*(1-p)/(1-t))
    assert (M==s.zeros(n))==(u==0)
    assert eq(s.trace(M*M)/2,R(8,9)*u*u/(1-t)**2)
    if u!=0:
        assert not eq(M,-M) and not eq(M,-u/(1-t)*(rho[0]-rho[3]))
        # Optimal spectral effects of M within +/- eigenspaces are the unordered Helstrom pair.
        H=CLEAN(M/s.sqrt(s.trace(M*M)/2))
        assert eq(H**3,H)
        plus=CLEAN((H*H+H)/2); minus=CLEAN((H*H-H)/2)
        assert eq(plus*plus,plus) and eq(minus*minus,minus) and eq(plus*minus,s.zeros(n))
        assert eq(s.trace(plus*D)**2,R(8,9)) and eq(s.trace(minus*D),-s.trace(plus*D))
    if name in ('real','imag'):
        # Permutation covariance: reconstruct all twin/singleton identities; reconstruct Q on coordinate-reordered Gram.
        for order in permutations(range(n)):
            wp=W.extract(order,order); AA,BB=groups(wp); assert {order[i] for i in AA}=={0,1,2} and {order[i] for i in BB}=={3,4}
            # Null vector's transported b,z coordinates differ at most in sign because cross columns identical.
            gp=G.extract(order,order); k=E[:,BB[0]]-E[:,BB[1]]
            assert gp.extract(AA,BB)[:,0]==gp.extract(AA,BB)[:,1]
            qp=Q.extract(order,order)
            assert eq(qp*k,k) and eq(gp*qp,(gp*qp).H)
            assert eq(s.trace(qp),1)
        U=s.diag(1,I,-1,-I,(3+4*I)/5); G1=CLEAN(U.H*G*U); Q1=compute(G1,A,B)
        assert eq(Q1,U.H*Q*U)
        assert eq(I*(Q1*G1-G1*Q1),U.H*M*U)
        sw=[0,1,2,4,3]; Gs=G.extract(sw,sw); Qs=compute(Gs,A,B)
        assert eq(I*(Qs*Gs-Gs*Qs),M.extract(sw,sw))
        Gc=G.conjugate(); Qc=compute(Gc,A,B)
        assert eq(I*(Qc*Gc-Gc*Qc),-M.conjugate())
        # At positive singleton block antiunitary conjugation+exchange fixes all frame-label-free data.
        assert eq(Gc.extract(sw,sw),G)
        assert eq(M.conjugate().extract(sw,sw),-M)
        # Antiunitary exchange fixes F and flips D, so all real spectral effects of F blind.
        assert eq(F.conjugate().extract(sw,sw),F) and eq(D.conjugate().extract(sw,sw),-D)
        for j in range(5): assert eq(s.trace((F**j)*D),0)
    print(name,'rank1 p=',s.simplify(p),'nonzero bridge=',u!=0)
for name,g in [('real',R(1,3)),('imag',I/3),('conj',-I/3),('interior',(3+4*I)/15),('interior_conj',(3-4*I)/15)]:
    test(gram(g),name,1,g)
for name,g in [('twistA_real',R(1,3)),('twistA_imag',I/3)]:
    test(gram(g,twistA=(99+20*I)/101),name,1,g,True)
test(gram(R(1,3),(9999+200*I)/10001),'rank2',2)
alpha=(13-4*s.sqrt(5)-2*s.sqrt(2))/3
tstar=1-R(4,9)/alpha
assert eq(R(8,9)-2*alpha*(1-tstar),0)
assert (R(8,9)-2*alpha*(1+R(1,3))).is_negative
print('240 role permutations; gauge, exchange, antiunitary, 5 frame moments; excluded rank4 and negative Schur; wrong sign/target rejected; dropped-S block blindness; identity no event')
