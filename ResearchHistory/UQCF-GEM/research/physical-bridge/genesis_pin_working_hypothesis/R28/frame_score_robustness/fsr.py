"""Deterministic prospective FSR controls. Two independent methods in one file."""
import itertools as it
import json, sys
from fractions import Fraction as F
from math import sqrt
import numpy as np
SOURCE='67d956f62d98622d6a6624a7a05304e4c6f617d5'
W=np.array([[1,.8,.5,1/3,1/3],[.8,1,.4,1/3,1/3],[.5,.4,1,1/3,1/3],
            [1/3,1/3,1/3,1,1/9],[1/3,1/3,1/3,1/9,1]])
I=np.eye(5)
ATOL=2e-8
names=('id','Hsign','pinch','reset','swap','atten','mix','halfpinch')
products=(1j/3,-1j/3,(3+4j)/15,(3-4j)/15,(-1+1j*sqrt(99))/30,
          (-1-1j*sqrt(99))/30,(99+1j*sqrt(199))/300)
def adj(a): return a.conj().T
def P(a): return np.outer(a,a.conj())
def near(a,b): assert np.max(np.abs(np.asarray(a)-np.asarray(b)))<ATOL
def unit(v): return v/np.linalg.norm(v)
def psqrt(a):
    d,U=np.linalg.eigh(a)
    assert min(d)>0
    return (U*np.sqrt(d))@adj(U)
def gram(i,order,gauge,swap,ind=False):
    G=np.sqrt(W).astype(complex)
    if i==6:
        # Independently obtain the lowest eigenvector via the eigenvalue/adjugate.
        A=G[:3,:3].real
        if ind:
            lam=min(np.linalg.eigvalsh(A))
            B=A-lam*np.eye(3)
            n=np.cross(B[1],B[2]); n=unit(n)
        else: n=np.linalg.eigh(A)[1][:,0]
        n*=np.sign(n[0])
        m,h,k=abs(n)
        xx=(m*m+h*h-k*k)/(2*m*h)
        y=xx+1j*sqrt(1-xx*xx)
        u=np.array([1,y,(m-h*y)/k])
        near(abs(u),1); near(np.vdot(n,u),0)
        G[:3,3:]=u[:,None]/sqrt(3); G[3:,:3]=adj(G[:3,3:])
    G[3,4]=products[i]; G[4,3]=products[i].conjugate()
    ix=list(order)+([4,3] if swap else [3,4])
    G=G[np.ix_(ix,ix)]
    X=psqrt(G) if ind else adj(np.linalg.cholesky(G))
    if gauge:
        X=np.diag([1j,-1,1j,(3+4j)/5,1])@X@np.diag([1,-1j,-1,1j,1])
    near(abs(adj(X)@X)**2,W[np.ix_(ix,ix)])
    return X
def comparison(V,name,ind=False):
    X=V[:,:3]
    if ind:
        A=X@np.linalg.solve(adj(X)@X,adj(X))
    else:
        Q=np.linalg.qr(X)[0]; A=Q@adj(Q)
    r=unit(A@V[:,3]); h=unit((I-A)@V[:,3]); a=X[:,0]
    R=[np.outer(h,e) for e in I] # reset trace of arbitrary input
    F=[P(r),I-P(r)]
    if name=='id': return [I]
    if name=='Hsign': return [2*A-I]
    if name=='pinch': return F
    if name=='reset': return R
    if name=='swap': return [I-P(a)-P(h)+np.outer(a,h.conj())+np.outer(h,a.conj())]
    if name=='atten': return [I/sqrt(2)]
    if name=='mix': return [I/sqrt(2)]+[k/sqrt(2) for k in R]
    if name=='halfpinch': return [k/sqrt(2) for k in F]
    raise ValueError(name)
def trace_budget(K):
    Q=I-sum(adj(k)@k for k in K)
    assert np.max(abs(Q-adj(Q)))<ATOL and np.linalg.eigvalsh(Q)[0]>-ATOL
    return Q
def general_min(N,H):
    Z=psqrt(H); R=np.linalg.solve(Z,I[:len(H),:len(H)])
    return float(np.linalg.eigvalsh(R@N@R)[0])
def row_direct(V,K):
    Q=trace_budget(K); X=V[:,:3]; G=adj(X)@X
    w=np.sum(abs(G)**2,axis=1)
    S=X@adj(X); T=X@np.diag(w)@adj(X); R=np.linalg.pinv(S,hermitian=True)
    L=T@R
    near(L@X,X@np.diag(w))
    def phi(M):return sum(k@M@adj(k) for k in K)
    E=float((np.trace(adj(L)@L@phi(S))+np.trace(T@R@T)-2*np.trace(L@phi(T)).real).real)
    deficits=[]; partial=[]; exact=[]; uniform=[]
    for j,x in enumerate(X.T):
        ix=[k for k in range(3) if k!=j]; Y=X[:,ix]; D=np.diag(w[ix]-w[j])
        C=adj(Y)@Y; H=adj(Y)@(I-P(x))@Y; N=D@C@D
        exact.append(min(w[j]**2,general_min(N,H)))
        uniform.append(min(w[j]**2,general_min(N,C)))
        rho=phi(P(x))
        assert np.linalg.eigvalsh(rho)[0]>-ATOL
        loss=1-float(np.trace(rho).real); delta=1-float(np.vdot(x,rho@x).real)
        deficits.append(delta)
        v=sum(np.linalg.norm((L-w[j]*I)@k@x)**2 for k in K)+w[j]**2*loss
        partial.append(v)
        assert v+ATOL>=exact[-1]*delta and exact[-1]+ATOL>=uniform[-1]>=0
        near(loss,np.vdot(x,Q@x).real)
    near(E,sum(partial))
    assert E+ATOL>=np.dot(uniform,deficits)
    return [E,*deficits,*partial,*exact,*uniform]
def roots_min(N,H):
    # generalized characteristic det(N-lambda H).
    t=float(np.trace(np.linalg.solve(H,N)).real)
    d=float((np.linalg.det(N)/np.linalg.det(H)).real)
    assert t>0 and d>0
    return 2*d/(t+sqrt(max(0,t*t-4*d)))
def row_ind(V,K):
    Q=trace_budget(K); X=V[:,:3]; G=adj(X)@X; w=np.sum(abs(G)**2,axis=1)
    left=np.linalg.solve(G,adj(X)); A=X@left
    E=[]; Deltas=[]; Exact=[]; Uniform=[]
    for j in range(3):
        ix=[k for k in range(3) if k!=j]
        C=G[np.ix_(ix,ix)]; g=G[ix,j]; H=C-np.outer(g,g.conj())
        D=np.diag(w[ix]-w[j]); N=D@C@D
        Exact.append(min(w[j]**2,roots_min(N,H)))
        a,b=w[ix]-w[j]; c2=abs(C[0,1])**2
        t=(a*a+b*b-2*a*b*c2)/(1-c2); d=a*a*b*b
        Uniform.append(min(w[j]**2,2*d/(t+sqrt(t*t-4*d))))
        x=X[:,j]; delta=0.; score=0.; tr=0.
        for K_i in K:
            y=K_i@x; coeff=left@y; z=(I-A)@y; zh=np.vdot(z,z).real
            proj=x.conj()@y
            tr+=np.vdot(y,y).real
            delta+=float((coeff[ix].conj()@H@coeff[ix]).real)+zh
            near(np.vdot(y,y).real,abs(proj)**2+float((coeff[ix].conj()@H@coeff[ix]).real)+zh)
            score+=float((coeff[ix].conj()@N@coeff[ix]).real)+w[j]**2*zh
        loss=1-tr
        near(loss,np.vdot(x,Q@x).real)
        Deltas.append(delta+loss); E.append(score+w[j]**2*loss)
        assert E[-1]+ATOL>=Exact[-1]*Deltas[-1]
    assert sum(E)+ATOL>=np.dot(Uniform,Deltas)
    return [sum(E),*Deltas,*E,*Exact,*Uniform]
def keys():
    return [(i,*o,g,s,n) for i in range(7) for o in it.permutations(range(3)) for g in range(2) for s in range(2) for n in names]
def make(ind=False):
    rows=[]
    for i,a,b,c,g,s,n in keys():
        V=gram(i,(a,b,c),g,s,ind)
        K=comparison(V,n,ind)
        r=row_ind(V,K) if ind else row_direct(V,K)
        rows.append([SOURCE,i,a,b,c,g,s,n,*[round(float(x),11) for x in r]])
    return rows
def verify(rows,reference):
    # compare exact keys including origin plus values to independently rebuilt rows
    a={tuple(r[:8]):r[8:] for r in rows}; b={tuple(r[:8]):r[8:] for r in reference}
    assert len(rows)==len(a)==len(b)==len(reference) and a.keys()==b.keys()
    for k in b: near(a[k],b[k])
def rejects(fn):
    try:fn()
    except AssertionError:return 1
    raise AssertionError('invalid control accepted')
def extras():
    # exact rational lower bounds via product/trace of two positive roots
    w=[F(23,10),F(22,10),F(19,10)]
    W2=[[1,F(4,5),F(1,2)],[F(4,5),1,F(2,5)],[F(1,2),F(2,5),1]]
    cert=[]
    for j in range(3):
        k,l=[i for i in range(3) if i!=j]; a,b=w[k]-w[j],w[l]-w[j]; z=W2[k][l]
        tau=(a*a+b*b-2*a*b*z)/(1-z); det=a*a*b*b; low=det/tau
        assert a*b!=0 and tau>0 and tau*tau>=4*det and low<w[j]**2
        cert.append((str(tau),str(det),str(low)))
    # Singleton Gram phase approaching singularity, not asserted to be a full fixture.
    for denominator in (10,100,1000,10000):
        cos=F(7,8)+F(1,denominator)
        assert -1<cos<1
        t=float(cos)+1j*sqrt(1-float(cos)**2)
        G=np.array([[1,sqrt(.8),sqrt(.5)],[sqrt(.8),1,sqrt(.4)*t],[sqrt(.5),sqrt(.4)*t.conjugate(),1]])
        near(np.linalg.det(G).real,float(F(4,5)*cos-F(7,10)))
        assert np.linalg.eigvalsh(G)[0]>0
        for j in range(3):
            ix=[i for i in range(3) if i!=j]; c=G[np.ix_(ix,ix)]; g=G[ix,j]; H=c-P(g); a=np.array([float(w[i]-w[j]) for i in ix]); N=np.diag(a)@c@np.diag(a)
            assert roots_min(N,H)+ATOL>=float(F(cert[j][2]))
    # Equal row weights: reflection fixes S,T and moves individual projectors.
    X=np.vstack([psqrt((np.eye(3)+np.ones((3,3)))/2),np.zeros((2,3))]); S=X@adj(X)
    v=unit(X.sum(axis=1)); U=I-2*P(v)
    weights=np.sum(abs(adj(X)@X)**2,axis=1)
    near(weights,1.5)
    T=X@np.diag(weights)@adj(X)
    near(T,1.5*S); near(U@S@U,S); near(U@T@U,T)
    L=T@np.linalg.pinv(S,hermitian=True)
    near(np.trace(adj(L)@L@U@S@U)-2*np.trace(L@U@T@U).real+np.trace(L@T),0)
    near(1-abs(np.diag(adj(X)@U@X))**2,8/9)
    assert rejects(lambda:trace_budget([2*I]))==1
    return cert
if __name__=="__main__":
    if sys.argv[1]=="produce":
        print(json.dumps(make(),separators=(',',':'),allow_nan=False))
    elif sys.argv[1]=="verify":
        rows=json.load(open(sys.argv[2])); ref=make(True); verify(rows,ref)
        bad=[rows[1:],rows[:-1]+[rows[0]],rows[1:]+[[*rows[0][:1],9,*rows[0][2:]]],
             rows[1:]+[[*rows[0][:8],float(rows[0][8])+1,*rows[0][9:]]],
             rows[1:]+[['bad',*rows[0][1:]]]]
        rejected=sum(rejects(lambda:verify(b,ref)) for b in bad)
        print('representations',len(rows)//len(names),'maps',len(rows),'per-ray checks',len(rows)*3)
        print('exact tau, determinant, lower bound by ray:',extras())
        print('rejected corrupt records',rejected,'invalid trace budget rejected; weight tie and near-singular controls passed')
