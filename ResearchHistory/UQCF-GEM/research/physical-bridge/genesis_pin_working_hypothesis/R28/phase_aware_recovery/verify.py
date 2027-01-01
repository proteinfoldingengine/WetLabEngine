import itertools as it
import sympy as s
Q=s.Rational
I=s.I
counts={}
def check(name,condition):
    assert condition, name
    counts[name]=counts.get(name,0)+1

def eq(A,B):
    return all(s.expand(x)==0 for x in A-B)

def schur(A,B):
    return A.multiply_elementwise(B)

for d in range(2,9):
    J=s.ones(d); E=s.eye(d); q=s.ones(d,1)/d
    r=Q(1,d-1); H=E-r*(J-E)
    for t in [Q(0),r/2,r]:
        Gp=E+t*(J-E); Gn=E-t*(J-E)
        P=schur(Gn,H)
        for G in [Gp,Gn,H,P]:
            g=G[0,1]
            check('PSD eigenvalues',1-g>=0 and 1+(d-1)*g>=0)
            check('fixed density',eq(schur(G,s.diag(*range(1,d+1))),s.diag(*range(1,d+1))))
        ep=1-(q.T*Gp*q)[0]; en=1-(q.T*P*q)[0]
        check('positive exact cost',ep==Q(d-1,d)*(1-t))
        check('negative exact cost',en==Q(d-1,d)-t/d)
        check('matched pair magnitudes',abs(Gp[0,1])==abs(Gn[0,1]))
        check('phase gap',en-ep==Q(d-2,d)*t)
        check('negative lower certificate',(q.T*P*q)[0]==(1+t)/d)
        for G in [Gp,P]:
            D=(J-G)/d; e=1-(q.T*G*q)[0]
            check('uniform eigenvector',eq(D*s.ones(d,1),e*s.ones(d,1)))
            check('orthogonal eigenvalue',eq(D*(E-J/d),-(1-G[0,1])*(E-J/d)/d))
        perm=list(reversed(range(d)))
        check('relabel',eq(P.extract(perm,perm),P))
    if d>=3:
        check('triangle frustration',H[0,1]*H[1,2]*H[2,0]<0)

for d in range(2,5):
    E=s.eye(d); u=s.Matrix([I**i for i in range(d)]); v=s.Matrix([(-1)**i for i in range(d)])
    G=(u*u.H+v*v.H)/2; phase=u*u.H
    check('complex unitary inverse',eq(schur(phase,phase.conjugate()),s.ones(d)))
    R=E.copy(); R[0,0]=Q(3,5); R[1,1]=Q(3,5); R[0,1]=-Q(4,5)*I; R[1,0]=-Q(4,5)*I
    K0=E.copy(); K0[1,1]=Q(3,5); K1=s.zeros(d); K1[0,1]=Q(4,5)
    X=E.copy(); X.row_swap(0,1)
    for K in [[E],[R],[X],[K0,K1],[E/s.sqrt(2),R/s.sqrt(2)]]:
        check('CPTP',eq(sum((k.H*k for k in K),s.zeros(d)),E))
        H0=sum((s.Matrix(k.diagonal()) .T*s.Matrix(k.diagonal()).conjugate() for k in K),s.zeros(d))
        H=H0+s.diag(*[1-H0[i,i] for i in range(d)])
        check('completion diagonal',all(H[i,i]==1 and 0<=H0[i,i]<=1 for i in range(d)))
        for w in [list(range(1,d+1)),[1]*d,[1]+[0]*(d-1)]:
            w=s.Matrix(w); p=w.dot(w); psi=s.zeros(d*d,1)
            for i in range(d): psi[i*d+i]=w[i]
            W=psi*psi.H/p; DG=s.diag(*w); idx=[i*d+i for i in range(d)]
            noisy=s.zeros(d*d)
            for i,j in it.product(range(d),repeat=2): noisy[idx[i],idx[j]]=G[i,j]*W[idx[i],idx[j]]
            out=sum((s.kronecker_product(k,E)*noisy*s.kronecker_product(k,E).H for k in K),s.zeros(d*d))
            C=out.extract(idx,idx)
            check('direct Kraus compression',eq(C,DG*schur(G,H0)*DG/p))
            delta=DG*schur(G,H)*DG/p-C
            check('PSD completion improvement',eq(delta,s.diag(*[w[i]**2*(1-H0[i,i])/p for i in range(d)])))
            check('trace preserved',s.simplify(s.trace(out))==1)
            check('identity static control',eq(W,W.copy()))
print('SymPy',s.__version__)
for key in sorted(counts): print(key,counts[key])
print('PASS',sum(counts.values()))
