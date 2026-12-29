"""HOR. Adapted WFA coordinate fixture, then explicit optimal trace norms."""
import itertools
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

def solve(vs,c):
    return unit(np.linalg.lstsq(np.array(vs).conj(),c,rcond=None)[0])
def phased(x,y):
    a=np.vdot(x,y)
    return y*(a.conjugate()/abs(a))
def models(x,Y):
    yield 'full',0*I
    C=np.array([np.vdot(x,y).real for y in Y])
    yield 'one',P(solve([x]+Y,np.r_[1,C/(1+np.sqrt(1-C*C))]))
    for i in range(4):
        keep=[v for j,v in enumerate(Y) if j!=i]
        e=np.linalg.svd(np.array([x]+keep).conj())[2][-1].conj()
        Q=P(e)
        if i<2:
            R=[unit(v-x*np.vdot(x,v)) for v in keep]
            u=solve(R,np.ones(3))
            a=np.vdot(R[0],u).real
            assert 0<a<1
            Q=P(a*x+sqrt(1-a*a)*e)+P(u)
        yield 'drop'+str(i),Q
    effects=[0*I,I]
    for y,t in itertools.product(Y,[.5,2/3]):
        E=P(np.linalg.eigh(t*P(x)-(1-t)*P(y))[1][:,-1])
        effects.extend([E,I-E])
    yield 'convex',effects

def score(model,a,b,t):
    D=t*P(a)-(1-t)*P(b)
    if isinstance(model,list):
        return 1-t+max(np.trace(E@D).real for E in model)
    near(model@model,model)
    return .5*(1+sum(abs(np.linalg.eigvalsh(K@D@K)).sum() for K in (model,I-model)))

def optimum(a,b,t):
    return .5*(1+sqrt(1-4*t*(1-t)*abs(np.vdot(a,b))**2))

for s in [-1,0,1]:
    X,B,_,_=build(s)
    for idx,swap in itertools.product(itertools.permutations(range(3)),[0,1]):
        x,y,w=X.T[list(idx)]
        Y=[phased(x,j) for j in [y,w,B[swap],B[1-swap]]]
        b,z=Y[2:]
        for name,M in models(x,Y):
            masks=[]
            for t in (.5,2/3):
                gaps=[optimum(x,j,t)-score(M,x,j,t) for j in Y]
                assert all(abs(d)<1e-10 or d>1e-8 for d in gaps)
                masks.append(''.join(str(int(abs(d)<1e-10)) for d in gaps))
            v=score(M,b,z,.5)
            if name=='full': near(v,optimum(b,z,.5))
            else: assert .5+1e-8<v<optimum(b,z,.5)-1e-8
            print(s,*idx,swap,name,*masks,format(v,'.12f'),sep='|')
