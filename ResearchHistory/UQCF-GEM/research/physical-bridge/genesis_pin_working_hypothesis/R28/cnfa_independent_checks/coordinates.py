"""CNFA independent coordinate challenge. Python 3.12, NumPy. No imported author code."""
import itertools as it
import numpy as np
from numpy.linalg import cholesky, eigh, eigvalsh, norm, qr, svd
from math import sqrt

EPS = 1e-8
KEY = "cae428db715d1f2412809b585e137cc8d5db162c"
GVALS = (1j/3, -1j/3, (3+4j)/15, (3-4j)/15,
         (-1+1j*sqrt(99))/30, (-1-1j*sqrt(99))/30)
W=np.array([[1,.8,.5,1/3,1/3],[.8,1,.4,1/3,1/3],[.5,.4,1,1/3,1/3],
            [1/3,1/3,1/3,1,1/9],[1/3,1/3,1/3,1/9,1]])
def adj(x): return x.conj().T
def out(x): return np.outer(x,x.conj())
def project(M):
    Q=qr(M)[0]
    return Q@adj(Q)
def basis(P,n):
    e,U=eigh(P)
    assert np.count_nonzero(e>.5)==n
    return U[:,-n:]
def close(a,b): assert np.max(np.abs(a-b)) < EPS
def unit(x): return x/norm(x)
def gram(g):
    G=np.sqrt(W).astype(complex)
    G[3,4]=g
    G[4,3]=g.conjugate()
    close(abs(G)**2,W)
    assert eigvalsh(G).min()>EPS
    return G
def effect(M):
    close(M,adj(M))
    e=eigvalsh(M)
    assert e.min()>-EPS and e.max()<1+EPS
def check(i,perm,swap,phase):
    G=gram(GVALS[i])
    D=np.diag([1,1j,-1,(3+4j)/5,-1j]) if phase else np.eye(5)
    X=D@adj(cholesky(G))
    close(adj(X)@X,G)
    As=X[:,perm]
    pair=X[:,[4,3] if swap else [3,4]]
    A=project(As)
    S=project(pair)
    rb=A@pair[:,0]
    close(rb,A@pair[:,1])
    q=norm(rb)**2
    r=unit(rb)
    u=unit(r-S@r)
    d=abs(np.vdot(u,r))**2
    s=unit(S@r)
    eta=sqrt(d*(1-d))
    close(r,sqrt(d)*u+sqrt(1-d)*s)
    close(q,(13-4*sqrt(5)-2*sqrt(2))/3)
    assert norm(As@adj(As)-A,2)>.5
    T=basis(A-out(r),2)
    TK=adj(T)
    y=basis(S-out(s),1)[:,0]
    K=np.stack((u,s,y),axis=1)
    close(K@adj(K)+T@TK,np.eye(5))
    cs=abs(adj(As)@r)**2
    close(q*cs,np.full(3,1/3))
    # Choose proportional allocation from the two available effect budgets.
    c=cs[0]
    b1=1-c*d
    b0=1-c*(1-d)
    p=b0/(b0+b1)
    L=np.vstack((adj(K),sqrt(p)*TK,sqrt(1-p)*TK))
    E=np.diag([1,0,0,1,1,0,0])
    close(adj(L)@L,np.eye(5))
    close(E@L@u,L@u)
    close(E@L@pair,np.zeros((7,2)))
    assert norm(E@L@adj(L)-L@adj(L)@E,2)>EPS
    aggregate=np.diag([d,1-d,0,1,1,1,1])
    effect(aggregate)
    close(aggregate@E,E@aggregate)
    close(norm(adj(L)@aggregate@L-A,2),eta)
    plus=[]; minus=[]; results=[]
    for a in As.T:
        z=adj(K)@a
        w=TK@a
        close(z[2],0)
        test=out(np.r_[z[0],0,0,w/sqrt(p),0,0])+out(np.r_[0,z[1],0,0,0,w/sqrt(1-p)])
        close(test@E,E@test)
        delta=abs(z[0]*z[1])
        t=unit(T@w)
        # Candidate saturation compression with most generous allowed tt.
        P=out(np.array([z[0],z[1],norm(w)]))
        P[0,1]=P[1,0]=0
        P[2,2]+=delta
        reject=eigvalsh(P)[0] < -EPS
        # Classification comes from direct eigenvalues, never from the scalar threshold.
        good=eigvalsh(test)[-1]<=1+EPS and norm(adj(L)@test@L-out(a),2)<=delta+EPS
        assert good != reject
        results.append(int(good))
        if good:
            effect(test)
            err=adj(L)@test@L-out(a)
            close(norm(err,2),delta)
            close(err@u,-delta*s)
            close(err@s,-delta*u)
            assert eigvalsh(aggregate-test)[0]<-EPS
            plus.append(adj(L@T)@test@L@u)
            minus.append(adj(L@T)@test@L@s)
    assert len(set(results))==1
    if results[0]:
        for columns in (plus,minus):
            assert svd(np.stack(columns,axis=1),compute_uv=False)[1]>EPS
    return (KEY,i,tuple(perm),swap,phase,tuple(results))

def validate(rows):
    # Reconstruct keys by indexing a separately declared permutation table.
    orders=((0,1,2),(0,2,1),(1,0,2),(1,2,0),(2,0,1),(2,1,0))
    expected={(KEY,i,o,s,p,(int(i<4),)*3) for i in range(6) for o in orders
              for s in range(2) for p in range(2)}
    assert len(rows)==len(expected) and set(rows)==expected
def must_fail(f):
    try: f()
    except AssertionError: return
    raise RuntimeError("invalid control accepted")
rows=[check(*v) for v in it.product(range(6),it.permutations(range(3)),range(2),range(2))]
validate(rows)
for alternative in [rows[:-1],rows[:-1]+[rows[0]],rows[1:]+[(KEY,9,*rows[0][2:])],
                    rows[1:]+[(*rows[0][:-1],(0,1,1))],rows[1:]+[("wrong",*rows[0][1:])]]:
    must_fail(lambda:validate(alternative))
must_fail(lambda:gram(-1/3))
print("ordered configurations",len(rows),"singleton checks",len(rows)*3)
print("common 7D constructions",sum(r[-1][0] for r in rows),
      "strict saturation obstructions",sum(1-r[-1][0] for r in rows))
print("both residual ranks 2 on passing families; aggregate and domination checks passed")
print("rejected missing, duplicate, substituted key, wrong result, wrong source, invalid Gram")
