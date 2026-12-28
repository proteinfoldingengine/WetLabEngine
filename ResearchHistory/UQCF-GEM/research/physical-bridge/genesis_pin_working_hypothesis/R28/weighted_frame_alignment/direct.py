"""WFA, direct orthonormal coordinates from TFR, arbitrary input order."""
import itertools, sys
from math import sqrt
import numpy as np
I=np.eye(5)
def P(v): return np.outer(v,v.conj())
def unit(v): return v/np.linalg.norm(v)
def near(x,y): assert np.max(abs(np.asarray(x)-y))<1e-7
def rank(X): return int(sum(np.linalg.svd(X,compute_uv=False)>1e-8))
def build(sign):
    t=1 if sign==0 else 15/16
    f=t+1j*sqrt(1-t*t)
    h=sqrt(4*t-3.5)
    b=(sqrt(65)-5)*(1+9j/sqrt(15))/16
    z=sqrt(2)*((7-1j*sqrt(15))/8-f.conjugate())*b/h
    u=(I[0]+b*I[1]+z*I[2])/sqrt(3)
    X=np.column_stack([I[0],(2*I[0]+I[1])/sqrt(5),
                       I[0]/sqrt(2)+sqrt(2)*(f-1)*I[1]+h*I[2]])
    if sign<0: X,u=X.conj(),u.conj()
    q=np.vdot(u,u).real
    s=((99+1j*sqrt(199))/300-q)/(1-q)
    assert 1/3<q<1 and abs(s)<1
    B=[u+sqrt(1-q)*I[3],u+sqrt(1-q)*(s*I[3]+sqrt(1-abs(s)**2)*I[4])]
    V=np.column_stack([*X.T,*B])
    near(abs(V.conj().T@V)**2,np.array([[1,.8,.5,1/3,1/3],[.8,1,.4,1/3,1/3],
           [.5,.4,1,1/3,1/3],[1/3]*3+[1,1/9],[1/3]*3+[1/9,1]]))
    assert rank(V)==5
    return X,B,unit(u),q
def control(X,idx,r,b,z,q):
    x,y,v=X.T[list(idx)]
    a=unit(np.r_[np.cross(x[:3].conj(),y[:3].conj()),0,0])
    if abs(np.vdot(a,r))<1e-8:return 0
    d=unit(np.r_[np.cross(a[:3].conj(),v[:3].conj()),0,0])
    assert abs(np.vdot(d,r))>1e-8
    a,d=[w*(np.vdot(w,r)/abs(np.vdot(w,r))) for w in (a,d)]
    s,t=(a+d)/sqrt(2),(a-d)/sqrt(2)
    near(abs(X.conj().T@s)**2,abs(X.conj().T@t)**2)
    H=np.diag([0,0,0,1,1])
    Y=P(b)-P(z)
    dh=1/2*sum(abs(np.linalg.eigvalsh(H@Y@H)))
    ds=[]
    for w in [s,t]:
        Q=H+P(w)
        near(np.trace((I-Q)@Y),0)
        val=sum(abs(np.linalg.eigvalsh(Q@Y@Q)))/2
        near(val**2,dh**2+(8/9-dh**2)*abs(np.vdot(w,r))**2)
        ds.append(val)
    assert ds[0]>ds[1]+1e-8
    return 1
def run():
    rows=[]
    tested=0
    for sign in [-1,0,1]:
        X,B,r,q=build(sign)
        R=I-2*(np.diag([1,1,1,0,0])-P(r))
        near(R@R,I)
        near(R@np.column_stack(B),np.column_stack(B))
        p=1/(3*q)
        near(1-abs(np.diag(X.conj().T@R@X))**2,4*p*(1-p))
        for swap in [0,1]:
            b,z=B[swap],B[1-swap]
            choices=[]
            for idx in itertools.permutations(range(3)):
                tested+=control(X,idx,r,b,z,q)
                x,y,v=X.T[list(idx)]
                outside=rank(np.column_stack([r,x,y]))==3
                dets=[]; valid=[]
                for t in (0,3,4,5):
                    D=2*P(x)+P(y)+t*P(v)
                    C=np.column_stack([r,D@r,D@D@r])
                    dets.append(np.linalg.det(C[:3]))
                    h=rank(C)
                    D=D/(3+t)
                    near(np.vdot(b,D@b),np.vdot(z,D@z))
                    loss=np.trace(D@D-D@R@D@R).real
                    if t==0 and outside: assert h==3
                    if t and h==3: valid.append(t)
                    rows.append((sign,swap,*idx,t,rank(D),h,int(loss>1e-8)))
                near(dets[0],10*dets[1]-15*dets[2]+6*dets[3])
                if outside:
                    assert valid
                    choices.append((idx,valid[0]))
            assert choices and min(choices)==choices[0]
    assert len(rows)==len(set(rows))==144 and tested>0
    print("WFA 700058c513d18ac52b8aaced75a20e778eb6ae2b 144")
    for row in sorted(rows):print(*row,sep='|')
    print("matched controls",tested,file=sys.stderr)
if __name__=='__main__':run()
