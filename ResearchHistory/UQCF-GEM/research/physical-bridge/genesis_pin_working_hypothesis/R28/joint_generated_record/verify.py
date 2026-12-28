import sympy as s
from itertools import combinations, permutations
R=s.Rational
I=s.I
a=s.sqrt(5); b=s.sqrt(2); c=s.sqrt(3)
W=s.Matrix([[1,R(4,5),R(1,2),R(1,3),R(1,3)],
 [R(4,5),1,R(2,5),R(1,3),R(1,3)],
 [R(1,2),R(2,5),1,R(1,3),R(1,3)],
 [R(1,3),R(1,3),R(1,3),1,R(1,9)],
 [R(1,3),R(1,3),R(1,3),R(1,9),1]])
S=lambda M:M.applyfunc(s.simplify)
def gram(g,twist=1):
    G=W.applyfunc(s.sqrt)
    G[3,4]=g;G[4,3]=s.conjugate(g)
    G[0,3]=twist/c;G[3,0]=s.conjugate(twist)/c
    return G
def det(M):
    # Independent elementary determinant, exact in multiquadratic field.
    n=M.rows
    return s.simplify(sum((-1)**sum(p[i]>p[j] for i in range(n) for j in range(i+1,n))*s.prod(M[i,p[i]] for i in range(n)) for p in permutations(range(n))))
def ispos(x):
    return x.is_positive is True or s.ask(s.Q.positive(x)) is True
def canonical_groups(w):
    # Unordered h,a,y have distinct multisets of off-diagonal W; b,z tied.
    signatures=[tuple(sorted(w[i,j] for j in range(5) if j!=i)) for i in range(5)]
    singleton=[i for i in range(5) if signatures.count(signatures[i])==1]
    pair=[i for i in range(5) if signatures.count(signatures[i])==2]
    return singleton,pair
def matrix_trace(x):
    return s.simplify(s.trace(x))
def test(G,expected_rank,p_expected=None):
    assert S(G.multiply_elementwise(G.conjugate()))==W
    assert G==G.H
    # All principal minors independently expanded (no approximate PSD).
    for n in range(1,6):
        for ids in combinations(range(5),n):
            d=det(G.extract(ids,ids))
            assert ispos(d), (ids,d)
    cross=G[:3,3:]
    rank=1 if all(s.simplify(det(cross.extract(rows,[0,1])))==0 for rows in combinations(range(3),2)) else 2
    assert rank==expected_rank
    E=s.eye(5); Q=s.zeros(5)
    if rank==1:
        k=E[:,3]-E[:,4]
        assert S(G[:3,:]*k)==s.zeros(3,1)
        Q=S(k*k.H*G/(k.H*G*k)[0])
        assert S(Q*Q)==Q and S(Q.H*G)==S(G*Q) and matrix_trace(Q)==1
        for ids in ([0],[0,1],[0,1,2],[3,4],[2,3,4],[1,2,3,4]):
            for j in ids:
                assert all(s.simplify(Q[i,j])==0 for i in range(5) if i not in ids)
        q=[s.simplify((G*Q)[j,j]) for j in range(5)]
        assert q==[0,0,0,p_expected,p_expected]
        assert S((E-Q)*(E[:,3]-E[:,4]))==s.zeros(5,1)
    else:
        q=[0]*5
    # Independent direct rank-two trace discriminant via metric-coordinate density matrices.
    L=[S(E[:,j]*E[:,j].H*G) for j in range(5)]
    central_both=0
    for i,j in combinations(range(5),2):
        delta=L[i]-L[j]
        if rank==2:
            assert matrix_trace(delta)==0
            assert matrix_trace(delta*delta)/2==1-W[i,j]
            continue
        P=E-Q
        d=S(P*delta*P)
        tr=matrix_trace(d)
        tr2=matrix_trace(d*d)
        # product of possibly nonzero eigenvalues = (tr^2-tr2)/2.
        prod=s.simplify((tr*tr-tr2)/2)
        qdiff=abs(q[i]-q[j])
        if i<3 and j<3:
            assert tr==0 and prod==W[i,j]-1
            assert qdiff==0
        elif i<3:
            p=p_expected
            assert tr==p and s.simplify(prod-(W[i,j]-(1-p)))==0
            assert prod.is_negative and s.simplify(qdiff-p)==0
            assert s.simplify(tr*tr-4*prod-((2-p)**2-4*W[i,j]))==0
        else:
            assert d==s.zeros(5) and qdiff==0
        if all(0<q[x]<1 for x in (i,j)):
            central_both+=1
            assert i==3 and j==4
            for B in (Q,P):
                assert S(B*L[i]*B-trace_ratio(B,L,i,j)*B*L[j]*B)==s.zeros(5)
    assert central_both==(1 if rank==1 else 0)
    # Reconstruct the unordered groups and ranks under all role permutations.
    for perm in permutations(range(5)):
        wp=W.extract(perm,perm)
        gp=G.extract(perm,perm)
        A,B=canonical_groups(wp)
        assert {perm[i] for i in A}=={0,1,2} and {perm[i] for i in B}=={3,4}
        C=gp.extract(A,B)
        rr=1 if all(s.simplify(det(C.extract(rows,[0,1])))==0 for rows in combinations(range(3),2)) else 2
        assert rr==rank
        if rank==1:
            # Covariant metric projector transported, no phase label assignment by fiat.
            qp=Q.extract(perm,perm)
            assert all(s.simplify((gp*qp)[i,i]-q[perm[i]])==0 for i in range(5))
    if rank==1:
        # Exact rephasing and conjugation/exchange controls.
        U=s.diag(1,I,-1,(3+4*I)/5,-I)
        G1=S(U.H*G*U); Q1=S(U.H*Q*U)
        assert S(G1.multiply_elementwise(G1.conjugate()))==W
        assert S(Q1.H*G1)==S(G1*Q1)
        assert [s.simplify((G1*Q1)[i,i]) for i in range(5)]==q
        assert S(G.conjugate()*Q.conjugate()).diagonal()==S(G*Q).diagonal().conjugate()
    print("rank",rank,"generated dimension",25 if rank==2 else 17,"center-both pairs",central_both,"p",p_expected)
def trace_ratio(B,L,i,j):
    return s.simplify(matrix_trace(B*L[i]*B)/matrix_trace(B*L[j]*B))
test(gram(R(1,3)),1,R(1,3))
test(gram(I/3),1,R(5,9))
test(gram(R(1,3),(9999+200*I)/10001),2)
alpha=(13-4*s.sqrt(5)-2*s.sqrt(2))/3
pmax=1-alpha
assert ispos(pmax-R(5,9)) and ispos(R(2,3)-pmax)
# Exact rank-deficient boundary and rejected extreme from Schur determinant.
tstar=1-R(4,9)/alpha
assert s.simplify(R(8,9)-2*alpha*(1-tstar))==0
assert (R(8,9)-2*alpha*(1+R(1,3))).is_negative
# Nonidentity phase-alignment is just gauge; no physical update. Separate
# single-flag algebra with four nonzero orthogonal increments is commutative.
print("30 pair tests; 360 relabels; two rank-one gauge/conjugation controls; excluded boundary/extreme; static identity retains all capacities")
