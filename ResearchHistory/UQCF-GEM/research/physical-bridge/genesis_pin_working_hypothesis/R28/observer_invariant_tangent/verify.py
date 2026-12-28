import itertools as it
import sympy as s
I=s.I

def eq(A,B): return all(s.simplify(x)==0 for x in A-B)
def norm2(x): return s.simplify((x.H*x)[0])
def projector(x): return x*x.H/norm2(x)
def realmat(M,anti):
    R=M.applyfunc(s.re); J=M.applyfunc(s.im)
    return R.row_join(J if anti else -J).col_join(J.row_join(-R if anti else R))
def ascomplex(x):
    k=len(x)//2
    return s.Matrix([x[j]+I*x[k+j] for j in range(k)])
def audit(name,raw,expected):
    v=[s.Matrix(x) for x in raw]; d=len(v[0]); h=v[0]; P=projector(h); Q=s.eye(d)-P
    # Canonical representatives: P_j h / <h|P_j|h>.
    x=[s.simplify(projector(z)*h/(h.H*projector(z)*h)[0]) for z in v]
    X=s.Matrix.hstack(*x); G=s.simplify(X.H*X); n=len(x)
    assert X.rank()==d
    W=s.Matrix(n,n,lambda i,j:s.simplify(s.trace(projector(v[i])*projector(v[j]))))
    sig=[tuple(sorted(W.row(i))) for i in range(n)]
    assert sig.count(sig[0])==1
    inds=X.rref()[1]; B=X[:,list(inds)]; mats=[]; flags=[]
    for perm0 in it.permutations(range(1,n)):
        perm=(0,)+perm0; Y=X[:,list(perm)]
        for anti in (False,True):
            C=X.conjugate() if anti else X
            if not eq(Y.H*Y,G.conjugate() if anti else G):continue
            U=s.simplify(Y[:,list(inds)]*C[:,list(inds)].inv())
            assert eq(U*C,Y) and eq(U.H*U,s.eye(d)) and eq(U*h,h)
            mats.append(realmat(U[1:,1:],anti));flags.append(anti)
    R=s.simplify(sum(mats,s.zeros(2*(d-1)))/len(mats)); assert eq(R,R.T) and eq(R*R,R)
    assert (len(mats),sum(flags),R.rank())==expected
    for M in mats: assert eq(M*R,R) and eq(M.T*M,s.eye(2*(d-1)))
    # Compare exact twirled antipodal differences against fixed-tangent formula.
    checks=0
    for e in [s.eye(R.rows)[:,j] for j in range(R.rows)]+[s.ones(R.rows,1)]:
        u=ascomplex(e); u=s.Matrix([0,*u]); u=u/s.sqrt(norm2(u)); ue=s.Matrix([s.re(z) for z in u[1:]]+[s.im(z) for z in u[1:]])
        t=s.Matrix([0,*ascomplex(R*ue)]); Delta=h*u.H+u*h.H
        mean=s.zeros(d)
        for M in mats:
            w=s.Matrix([0,*ascomplex(M*ue)]);mean+=h*w.H+w*h.H
        mean=s.simplify(mean/len(mats));assert eq(mean,h*t.H+t*h.H)
        if norm2(t)!=0:
            t=t/s.sqrt(norm2(t)); E=projector(h+t)
            assert eq(E*E,E) and s.simplify(s.trace(E*Delta)-s.sqrt((ue.T*R*ue)[0]))==0
        else: assert eq(mean,s.zeros(d))
        assert eq(s.eye(d)*Delta*s.eye(d),Delta);checks+=1
    # Phase and nonanchor permutation controls (canonical Gram up to perm).
    xp=[s.simplify(projector(I*z)*h/(h.H*projector(I*z)*h)[0]) for z in v]
    assert all(eq(a,b) for a,b in zip(x,xp)); assert eq(G[::-1,::-1],X[:,::-1].H*X[:,::-1])
    print(name, 'symmetries',len(mats),'antiunitary',sum(flags),'fixed_rank',R.rank(),'/',R.rows,'probes',checks)

if __name__=='__main__':
    audit('real',[(1,0),(1,1),(1,2)],(2,1,1))
    audit('conjugation exchange',[(1,0),(1,1),(1,2*I),(1,-2*I)],(2,1,1))
    audit('unitary-only swap',[(1,0,0),(1,1,0),(1,2*I,0),(1,0,3),(1,0,-3)],(2,0,2))
    audit('asymmetric complex',[(1,0,0),(1,1,0),(1,2*I,0),(1,0,3)],(1,0,4))
    print('PASS; exact finite controls, not physical dynamics')
