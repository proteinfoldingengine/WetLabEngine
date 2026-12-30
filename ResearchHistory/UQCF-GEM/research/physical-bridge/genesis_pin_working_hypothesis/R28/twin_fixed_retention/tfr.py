"""TFR. Python 3.12 with NumPy. Deterministic finite controls, not the proof."""
import itertools as it
import json, sys
import numpy as np
from math import sqrt
ID='F16/Q02-R28-TWIN-FIXED-RETENTION'
parent='83c19bb6396ce413354f63f3073ad76c761b98ee'
I=np.eye(5)
w=np.array([2.3,2.2,1.9])
gam=np.array([(23-sqrt(465))/200,(13-4*sqrt(10))/100,(29-sqrt(265))/200])
bnd=(45-3*sqrt(97))/(29-sqrt(265))
def adj(X):return X.conj().T
def P(x):return np.outer(x,x.conj())
def unit(x):return x/np.linalg.norm(x)
def near(x,y):assert np.max(abs(np.asarray(x)-np.asarray(y)))<2e-8
def fixture(sign,order,swap,gauge):
    t=1 if not sign else 15/16
    f=t+1j*sqrt(1-t*t)
    X=I[:,:3].astype(complex)
    X[:,1]=(2*I[0]+I[1])/sqrt(5)
    h=sqrt(4*t-3.5)
    X[:,2]=I[0]/sqrt(2)+sqrt(2)*(f-1)*I[1]+h*I[2]
    b=(sqrt(65)-5)*(1+9j/sqrt(15))/16
    z=sqrt(2)*((7-1j*sqrt(15))/8-f.conjugate())*b/h
    u=(I[0]+b*I[1]+z*I[2])/sqrt(3)
    if sign<0:X,u=X.conj(),u.conj()
    q=np.vdot(u,u).real
    s=((99+1j*sqrt(199))/300-q)/(1-q)
    assert abs(s)<1 and q<2/3
    V=np.column_stack([X,u+sqrt(1-q)*I[3],u+sqrt(1-q)*(s*I[3]+sqrt(1-abs(s)**2)*I[4])])
    V=V[:,list(order)+([4,3] if swap else [3,4])]
    if gauge:V=np.diag([1j,-1,1,1j,-1])@V@np.diag([1,1j,-1,1j,-1])
    G=adj(V)@V
    assert np.linalg.eigvalsh(G)[0]>0
    sig=np.sum(abs(G[:3,:3])**2,axis=1)
    V=V[:,[*np.argsort(-sig),3,4]]
    near(abs(adj(V)@V)**2,[[1,.8,.5,1/3,1/3],[.8,1,.4,1/3,1/3],[.5,.4,1,1/3,1/3],
                          [1/3,1/3,1/3,1,1/9],[1/3,1/3,1/3,1/9,1]])
    return V
def valid(K,V):
    near(sum(adj(k)@k for k in K),I)
    for x,y in it.product(V[:,3:].T,repeat=2):
        B=np.outer(x,y.conj())
        near(sum(k@B@adj(k) for k in K),B)
def direct(V):
    X=V[:,:3]
    S=X@adj(X)
    T=X@np.diag(w)@adj(X)
    L=T@np.linalg.pinv(S,hermitian=True)
    A=np.linalg.qr(X)[0]; A=A@adj(A)
    r=unit(A@V[:,3]); R=I-2*(A-P(r))
    near(R@A,A@R);near(R@(I-A),I-A)
    U=[];D=[];mu=[]
    for j,x in enumerate(X.T):
        M=L-w[j]*I
        ev,F0=np.linalg.eigh(adj(M)@M)
        near(ev[0],0);assert ev[1]>0
        u=F0[:,1];near(np.vdot(x,u),0);U.append(u);mu.append(ev[1])
        D.append(unit(np.linalg.solve(adj(V),I[j])))
    for n in (0,1,8,14,20):
        if n==0:K=[I]
        elif n==1:K=[R]
        else:
            K=[]
            for j,(d,u) in enumerate(zip(D,U)):
                a=2.**(-n*(1 if j==2 else 2))
                K.extend([(I-a*P(d))/sqrt(3),sqrt((2*a-a*a)/3)*np.outer(u,d.conj())])
        valid(K,V)
        def phi(B):return sum(k@B@adj(k) for k in K)
        score=0.;delta=[]
        for j,x in enumerate(X.T):
            delta.append(sum(np.linalg.norm((I-P(x))@k@x)**2 for k in K))
            score+=sum(np.linalg.norm((L-w[j]*I)@k@x)**2 for k in K)
        near(delta,[1-np.vdot(x,phi(P(x))@x).real for x in X.T])
        near(score,(np.trace(adj(L)@L@phi(S))-2*np.trace(L@phi(T)).real+np.dot(w,w)).real)
        if n==0:near([score,*delta],0);score=0.;delta=[0.]*3
        if n:assert min(delta)>0 and score>0
        ratio=score/np.dot(gam,delta) if n else 0.
        if n:assert ratio>=bnd-2e-8
        yield n,[*mu,score,*delta,ratio]
def predicted(sign,n):
    # Rebuild Gram from invariants. The cross column is independent of |theta|.
    t=1 if sign==0 else 15/16
    phase=t+1j*sign*sqrt(1-t*t)
    G=np.array([[1,sqrt(.8),sqrt(.5)],[sqrt(.8),1,sqrt(.4)*phase],
                [sqrt(.5),sqrt(.4)*phase.conjugate(),1]])
    b=(sqrt(65)-5)*(1+9j/sqrt(15))/16
    c=np.array([1,(2+b)/sqrt(5),(1+((-1-1j*sqrt(15))/4)*b)/sqrt(2)])/sqrt(3)
    if sign<0:c=c.conj()
    g=(99+1j*sqrt(199))/300
    F5=np.block([[G,np.column_stack((c,c))],[np.vstack((c.conj(),c.conj())),np.array([[1,g],[g.conjugate(),1]])]])
    h=np.linalg.inv(F5).diagonal().real
    B=np.linalg.inv(G);q=np.vdot(c,B@c).real;p=1/(3*q)
    def norm2(y):return np.vdot(y,G@y).real
    E=0.;delta=[];mu=[]
    for j in range(3):
        a,b0=[w[k]-w[j] for k in range(3) if k!=j]
        v=[.4,.5,.8][j]
        Q=[.005+.032*t,.054-.024*t,-.051+.096*t][j]
        C=(1-v)*(a*b0)**2
        lam=2*C/(Q+sqrt(Q*Q-4*(.8*t-.7)*C))
        mu.append(lam)
        if n==0:delta.append(0.)
        elif n==1:
            delta.append(4*p*(1-p));E+=4*p*norm2((w-w[j])*(B@c))/q
        else:
            a=2.**(-n*(1 if j==2 else 2))
            z=w*B[:,j]/sqrt(h[j])
            res=norm2(z)+w[j]**2-2*w[j]*z[j].real/sqrt(h[j])
            delta.append((a*a*(1-1/h[j])+2*a-a*a)/(3*h[j]))
            E+=(a*a*res+(2*a-a*a)*lam)/(3*h[j])
    return [*mu,E,*delta,E/np.dot(gam,delta) if n else 0.]
def produce():
    rows=[]
    for s,o,b,g in it.product((-1,0,1),it.permutations(range(3)),range(2),range(2)):
        for n,vals in direct(fixture(s,o,b,g)):
            rows.append([ID,parent,s,*o,b,g,n,*map(float,vals)])
    return rows
def verify(rows):
    keys={(ID,parent,s,i,j,k,b,g,n) for i,j,k in it.product(range(3),repeat=3)
          if len({i,j,k})==3 for b,g,s,n in it.product(range(2),range(2),range(-1,2),(0,1,8,14,20))}
    R={tuple(r[:9]):r[9:] for r in rows}
    assert len(rows)==len(R)==len(keys) and R.keys()==keys
    for key,row in R.items():
        assert len(row)==8
        expected=predicted(key[2],key[-1])
        near(row,expected)
        if key[-1]:
            assert all(abs(x/y-1)<2e-7 for x,y in zip(row[3:],expected[3:]))
        if key[-1]==20:
            v=[R[key[:-1]+(n,)][-1] for n in [8,14,20]]
            assert v[0]>v[1]>v[2]
            if key[2]==0:assert v[-1]<1.78466
def reject(fn):
    try:fn()
    except AssertionError:return 1
    raise AssertionError("accepted corrupted control")
def check(rows):
    verify(rows)
    variants=[rows[1:],rows[:-1]+[rows[0]]]
    for k,x in [(2,99),(-1,7),(1,'bad')]:
        r=rows[0].copy();r[k]=x;variants.append([r]+rows[1:])
    rejected=sum(reject(lambda:verify(bad)) for bad in variants)
    V=fixture(0,(0,1,2),0,0)
    rejected+=reject(lambda:valid([2*I],V))+reject(lambda:valid([I-2*P(V[:,0])],V))
    print(len(rows),'joint comparisons,',len(rows)//5,'representations,',rejected,'rejections')
    print('sharp ratio %.10f'%bnd)
    for n in (1,8,14,20):
        row=next(r for r in rows if r[2]==0 and r[8]==n)
        print('case',n,'E %.12g, delta'%row[12],*[format(x,'.10g') for x in row[13:16]],'ratio %.10f'%row[-1])
if __name__=='__main__':
    if sys.argv[1]=='produce':print(json.dumps(produce(),separators=(',',':'),allow_nan=False))
    elif sys.argv[1]=='verify':check(json.load(open(sys.argv[2])))
