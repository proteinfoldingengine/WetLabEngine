"""HOR second calculation. WFA Gram fixture. No producer imports or eigenvalue solver."""
from pathlib import Path
import itertools,sys
from math import sqrt
import numpy as np
def geometry(s):
    f=1 if s==0 else (15+1j*sqrt(31))/16
    g=sqrt(.4)*f
    G=np.array([[1,sqrt(.8),sqrt(.5)],[sqrt(.8),1,g],[sqrt(.5),np.conj(g),1]])
    c=(sqrt(65)-5)*(1+9j/sqrt(15))/16
    a=np.array([1,(2+c)/sqrt(5),1/sqrt(2)-sqrt(2)*(1+1j*sqrt(15))*c/8])/sqrt(3)
    if s==-1:G=G.conj();a=a.conj()
    G5=np.eye(5,dtype=complex)
    G5[:3,:3]=G
    G5[:3,3:]=a[:,None]
    G5[3:,:3]=a.conj()
    G5[3,4]=(99+1j*sqrt(199))/300
    G5[4,3]=G5[3,4].conjugate()
    np.linalg.cholesky(G5)
    return G5

def distance(G,i,j,t):
    return sqrt(max(0,(t*G[i,i].real+(1-t)*G[j,j].real)**2-4*t*(1-t)*abs(G[i,j])**2))
def algebra(G):
    # B is the Gram contribution of one block. No basis for that block is used.
    yield 'full',G*0
    c=G[0,1:].real
    d=np.r_[1,(1-np.sqrt(1-c*c))/c]
    yield 'one',np.outer(d,d)/np.vdot(d,np.linalg.solve(G,d)).real
    for j in range(1,5):
        keep=[i for i in range(5) if i!=j]
        W=G[np.ix_(keep,keep)]
        C=G[:,keep]
        T=np.zeros_like(G)
        T[j,j]=1/np.linalg.inv(G)[j,j].real
        if j<=2:
            r=np.r_[0,np.sqrt(1-G[0,keep[1:]].real**2)]
            a=np.linalg.solve(W,r)
            p=1/np.vdot(r,a).real
            # The phase of the missing direction affects the dropped edge.
            # Only compare required edges and demand failure on at least one omitted weight.
            t=sqrt(p)*G[:,0].copy()
            t[j]+=sqrt((1-p)*T[j,j].real)
            v=sqrt(p)*(C@a)
            T=np.outer(t,t.conj())+np.outer(v,v.conj())
        yield 'drop'+str(j-1),T
def convex(G):
    # Diagonal expectations of the analytic positive projector on each pair plane.
    gain=0
    for j,t in itertools.product(range(1,5),[.5,2/3]):
        L=[0,j]
        low=(2*t-1-distance(G,0,j,t))/2
        inv=np.linalg.inv(G[np.ix_(L,L)])
        def value(k):
            proj=(G[k,L]@inv@G[L,k]).real
            return (t*abs(G[0,k])**2-(1-t)*abs(G[j,k])**2-low*proj)/distance(G,0,j,t)
        gain=max(gain,abs(value(3)-value(4)))
    return (1+gain)/2

def expected():
    for s in [-1,0,1]:
        A=geometry(s)
        for idx,b in itertools.product(itertools.permutations(range(3)),[0,1]):
            perm=list(idx)+[3+b,4-b]
            G=A[np.ix_(perm,perm)]
            ph=G[0].conj()/abs(G[0])
            G=ph.conj()[:,None]*G*ph
            for name,B in algebra(G):
                def norm(i,j,t): return distance(B,i,j,t)+distance(G-B,i,j,t)
                masks=[]
                for t in [.5,2/3]:
                    masks.append(''.join(str(int(abs(norm(0,j,t)-distance(G,0,j,t))<1e-8)) for j in range(1,5)))
                yield (s,*idx,b,name),masks,(1+norm(3,4,.5))/2
            yield (s,*idx,b,'convex'),['1111','1111'],convex(G)
truth=list(expected())
def verify(data):
    assert len(data)==len(truth)==252
    for row,(key,masks,v) in zip(data,truth):
        a=row.split('|')
        assert len(a)==9 and a[:6]==list(map(str,key))
        assert all(len(m)==4 and set(m)<=set('01') for m in a[6:8])
        assert abs(float(a[-1])-v)<1e-7
        name=key[-1]
        if name.startswith('drop'):
            j=int(name[-1])
            assert any(m[j]=='0' for m in a[6:8])
            for i in range(4):
                if i!=j: assert a[6][i]==a[7][i]==masks[0][i]==masks[1][i]=='1'
        else:
            assert a[6:8]==masks and a[6]=='1111'
            if name=='one': assert a[7]=='0000'
        if name=='full': assert abs(v-(1+sqrt(8/9))/2)<1e-8
        else: assert .5+1e-8<v<(1+sqrt(8/9))/2-1e-8
rows=Path(sys.argv[1]).read_text().splitlines()
verify(rows)
print('252 rows verified by independent Gram formulas. Dropped-edge test checks joint failure only.')
for bad in [rows[:-1],rows[::-1],[rows[0].replace('1111','1011')]+rows[1:],
            [rows[0].rsplit('|',1)[0]+'|0.5']+rows[1:]]:
    try: verify(bad)
    except AssertionError: continue
    raise ValueError('accepted mutation')
print('Rejected missing row, reversed order, wrong mask and false score.')
