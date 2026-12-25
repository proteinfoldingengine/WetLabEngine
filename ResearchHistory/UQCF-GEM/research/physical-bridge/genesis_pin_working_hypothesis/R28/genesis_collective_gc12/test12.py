"""Numerical stress test only. Requires numpy."""
import numpy as np
from itertools import combinations
from math import sqrt, sin, cos, acos
dot=np.dot
def norm(x): return np.linalg.norm(x)
def unit(x): return x/norm(x)
def rot(axis,c,s):
    a,b,d=unit(axis)
    k=np.array([[0,-d,b],[d,0,-a],[-b,a,0]])
    return np.eye(3)+s*k+(1-c)*(k@k)
def oriented(x,y):
    n=unit(np.cross(x,y))
    return np.stack((x,np.cross(n,x),n),axis=1)
def tri(x,y,a,b,sign=1):
    z=np.stack([x,y],axis=1)@np.linalg.solve([[1,dot(x,y)],[dot(x,y),1]],[a,b])
    return z+sign*sqrt(1-dot(z,z))*unit(np.cross(x,y))
I=np.eye(3)
P=I[0]
e=.01
opts=[(-e,0),(0,e),(-e,e)]
missing=[e,-e,0]
alpha=.0001
sina=sin(alpha)
cosa=cos(alpha)
h=.5
r=sqrt(1-h*h)
A=unit(I[0]+I[1])
B=unit(-I[0]+I[1])
x=r*A+h*I[2]
edges=[(0,2),(0,3),(1,2),(1,3),(2,3)]
def diamond(k,d,loss):
    lo,hi=opts[k]
    a=(lo+hi)/2/r
    b=(hi-lo)/(2*h)
    y=a*A+sqrt(1-a*a-b*b)*B+b*I[2]
    if loss is None:
        assert d in opts[k]
        return np.stack([x,y if d==hi else y-2*b*I[2],I[0],I[1]])
    out=[P,d*P+sqrt(1-d*d)*I[1],None,None]
    if loss==4:
        for j in (0,1): out[2+j]=tri(*out[:2],x[j],y[j],(-1)**j)
    else:
        i,j=edges[loss]
        l=5-j
        out[l]=tri(*out[:2],x[l-2],y[l-2])
        out[j]=tri(out[1-i],out[l],(x,y)[1-i][j-2],0,-1)
    return np.stack(out)
def fit(loss):
    branch,local=divmod(loss,7)
    d=missing[branch]
    R=d*P+sqrt(1-d*d)*I[1]
    V=[P,R]
    E=[]
    for k in range(3):
        omit=local if k==branch else None
        val=opts[k][0] if omit in (5,6) else d
        D=diamond(k,val,omit if omit in range(5) else None)
        if omit in (5,6):
            i=6-omit
            pivot=(P,R)[i]
            axis=unit(np.cross(pivot,I[2]))
            M=rot(axis,cosa,sina)@rot(pivot,0,1)@oriented(pivot,I[2])@oriented(D[i],D[1-i]).T
        else:
            # Rotate P by alpha around a tangent axis, solve both remaining dots
            theta=[.6,1.3,2.1][k]
            X=cosa*P+sina*(cos(theta)*I[1]+sin(theta)*I[2])
            Y=tri(X,R,d,cosa,(-1)**k)
            M=oriented(X,Y)@oriented(D[0],D[1]).T
        j=len(V)
        V.extend(D@M.T)
        for z,(u,v) in enumerate(edges+[(0,-1),(1,-2)]):
            if z==omit: continue
            orig=diamond(k,opts[k][0],None)
            E.append((j+u,j+v if v>=0 else -1-v,dot(orig[u],orig[v]) if v>=0 else cosa))
    V=np.array(V)
    J=[]
    for i,j,t in E:
        assert abs(dot(V[i],V[j])-t)<1e-10
        row=np.zeros_like(V)
        row[i]=V[j]-t*V[i]
        row[j]=V[i]-t*V[j]
        J.append(row.flatten())
    assert len(J)==20 and max(abs(norm(z)-1) for z in V)<1e-10
    return min(norm(V[i]-V[j]) for i,j in combinations(range(14),2)),np.linalg.svd(J,compute_uv=False)[-1]
a=np.array([fit(z) for z in range(21)])
print(a.min(axis=0))
assert (a>1e-9).all()
def ray(b):
    x0,y0,z0=b
    return unit(np.array([1+z0,x0+1j*y0,0]))
def frame(x0,y0):
    z=np.vdot(x0,y0)
    y0=y0*np.conj(z)/abs(z)
    return np.stack([x0,unit(y0-x0*abs(z))],axis=1)
def full():
    P0,R0=I[:2]
    V=[ray(P0),ray(R0)]
    E=[]
    for k in range(3):
        theta=[.6,1.3,2.1][k]
        X=cosa*P0+sina*(cos(theta)*I[1]+sin(theta)*I[2])
        Y=tri(X,R0,0,cosa,(-1)**k)
        D=diamond(k,0 if k!=2 else e,None)
        j=len(V)
        if k<2:
            M=oriented(X,Y)@oriented(D[0],D[1]).T
            V.extend(map(ray,D@M.T))
        else:
            u=2/(4998+sqrt(4998**2+4*(32499-10000*sqrt(6))))
            yp=(1+u)*D[1,:2]+u
            yz=(u-dot(x[:2],yp))/h
            b=np.r_[yp,yz]
            assert abs(norm(b)-1)<1e-12
            S=np.array(list(map(ray,D)))
            S[1]=(ray(b)+sqrt(u)*I[2])/sqrt(1+u)
            F=frame(S[0],S[1])
            G=frame(ray(X),ray(Y))
            U=G@F.conj().T+np.outer(I[2],np.cross(F[:,0],F[:,1]))
            assert norm(U.conj().T@U-I)<1e-10
            V.extend(S@U.T)
        for u,v in edges+[(0,-1),(1,-2)]:
            E.append((j+u,j+v if v>=0 else -1-v,dot(D[u],D[v]) if v>=0 else cosa))
    V=np.array(V)
    J=[]
    for i,j,t in E:
        c=np.vdot(V[i],V[j])
        assert abs(2*abs(c)**2-1-t)<1e-10
        g=np.zeros_like(V)
        g[i]=4*(np.conj(c)*V[j]-abs(c)**2*V[i])
        g[j]=4*(c*V[i]-abs(c)**2*V[j])
        J.append(np.r_[g.real.flatten(),g.imag.flatten()])
    assert len(J)==21
    return min(1-abs(np.vdot(V[i],V[j]))**2 for i,j in combinations(range(14),2)), np.linalg.svd(J,compute_uv=False)[-1]
print(full())
assert min(full())>1e-12
