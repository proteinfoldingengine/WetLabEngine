#!/usr/bin/env python3
"""Exact bounded 3D matrix replay for NJER; no numerical campaign."""
import json
import sympy as S
from itertools import product
R=S.Rational
I=S.I
simp=S.simplify
def eq(x,y=0): return simp(x-y)==0
def require_mat(A,B): assert all(eq(x) for x in A-B)
r=S.Matrix([1,0,0]); Q=r*r.T
p=[S.diag(0,1,0),S.diag(0,0,1)]
E=[P+Q/2 for P in p]
patterns={"single":((R(1),),(R(1),)),"unequal":((R(1,3),R(2,3)),(R(1),)),"zero_split":((R(1,4),R(3,4),R(0)),(R(1,6),R(1,3),R(1,2)))}
def vec_prob(J,u): return simp(S.expand_complex((u.conjugate().T*J*u)[0]))
def tv(a,b): return simp(sum(S.Abs(simp(x-y)) for x,y in zip(a,b))/2)
def pos(J,i):
    other=2-i
    assert all(eq(J[other,k]) and eq(J[k,other]) for k in range(3))
    require_mat(J,J.conjugate().T)
    a=simp(J[i+1,i+1]); b=simp(J[0,0])
    return bool(a>=0 and b>=0 and simp(a*b-J[i+1,0]*J[0,i+1])>=0)
def coords(g,q):
    assert 0<q<1 and S.im(g)!=0
    s=simp((g-q)/(1-q)); d2=simp(1-s*S.conjugate(s)); assert 0<d2<1
    d=S.sqrt(d2); m2=simp(2*(1-S.re(s))); n2=simp(2*(1+S.re(s)))
    k=S.sqrt(m2/2); h=S.Matrix([0,k,k])
    w=S.Matrix([0,d/k+I*S.im(s)/k,-d/k+I*S.im(s)/k])
    u=(w+h)/2; v=(w-h)/2
    assert eq((u.conjugate().T*u)[0],1) and eq((v.conjugate().T*v)[0],1)
    assert eq((u.conjugate().T*v)[0],s)
    require_mat(u*u.conjugate().T-v*v.conjugate().T,d*(p[0]-p[1]))
    b=S.sqrt(q)*r+S.sqrt(1-q)*u; z=S.sqrt(q)*r+S.sqrt(1-q)*v
    assert eq((b.conjugate().T*z)[0],g)
    c=S.sqrt(q*(1-q)); A=(1-q)*d; sig2=simp(c*c*m2); T=S.sqrt(simp(1-g*S.conjugate(g)))
    assert eq(T*T,A*A+sig2)
    return u,v,b,z,h,w,d,m2,n2,c,A,sig2,T
def build(data,mode):
    u,v,b,z,h,w,d,m2,n2,c,A,sig2,T=data; out=[]
    for j in (1,-1):
        col=[]
        for i,P in enumerate(p):
            sign=1-2*i
            if mode=="J":
                a=(1+j*A/T)/2; x=a*(j*T-A); beta=x*x/(2*sig2*a)
                hi=P*h; off=sign*x/(c*m2)*(hi*r.T+r*hi.conjugate().T)
            else:
                a=R(1,2); beta=R(1,4); wi=P*w/S.sqrt(n2)
                off=j*(wi*r.T+r*wi.conjugate().T)/2
            col.append((a*P+beta*Q+off).applyfunc(simp))
        out.append(col)
    return out
def controls(data):
    J=build(data,"J");u,v,b,z,*_=data
    assert all(pos(J[j][i],i) for i,j in product(range(2),repeat=2))
    wrong=J[0][0].copy();wrong[1,0]*=2;wrong[0,1]*=2
    assert not pos(wrong,0)
    assert not eq(vec_prob(J[0][0],u),vec_prob(J[0][0],v)) # asymmetric split adds a one-row outcome
    assert not eq(vec_prob(E[0],u),vec_prob(E[0],v)) # copy into witness
def record(gsign,q,pattern,mode):
    data=coords(gsign*I/3,q);u,v,b,z,h,w,d,m2,n2,c,A,sig2,T=data
    J=build(data,mode); split=[(weight*J[j][0],weight*J[j][1]) for j,ws in enumerate(patterns[pattern]) for weight in ws]
    for i in range(2):
        require_mat(sum((col[i] for col in split),S.zeros(3)),E[i]); assert all(pos(col[i],i) for col in split)
    U=[];Z=[];VB=[];PVB=[]
    for L,Rr in split:
        B=L+Rr; a=simp(L[1,1]); assert eq(a,Rr[2,2])
        assert eq(vec_prob(B,u),vec_prob(B,v)) and eq(vec_prob(B,b),vec_prob(B,z))
        for i,Jij in enumerate((L,Rr)):
            assert eq(vec_prob(Jij,u),a*vec_prob(E[i],u)) and eq(vec_prob(Jij,v),a*vec_prob(E[i],v))
            U.append(vec_prob(Jij,b)); Z.append(vec_prob(Jij,z))
            br=Q*b/S.sqrt(q); zr=Q*z/S.sqrt(q)
            require_mat(br,zr); assert eq(vec_prob(Jij,br),vec_prob(Jij,zr))
        VB.append(vec_prob(B,b));PVB.append(simp(q*vec_prob(B,r)+(1-q)*vec_prob(B,u)))
    assert eq(sum(U),1) and eq(sum(Z),1) and eq(sum(VB),1) and eq(sum(PVB),1)
    jt=tv(U,Z); vis=tv(VB,PVB); assert eq(jt,tv(Z,U)) and eq(vis,tv(PVB,VB))
    exchange=[k for j in range(len(split)) for k in (2*j+1,2*j)]
    assert eq(jt,tv([U[k] for k in exchange],[Z[k] for k in exchange]))
    if mode=="J":
        assert eq(jt,T) and eq(vis,c*c*d/T)
    else:
        C=2*c*d/S.sqrt(n2)
        assert eq(jt,max(A,C)) and eq(vis,c*S.sqrt(n2)/2)
    return {"g":gsign,"q":str(q),"pattern":pattern,"mode":mode,"outcomes":len(split),"joint2":str(simp(jt**2)),"visibility2":str(simp(vis**2))}
def main():
    for g,q in product((1,-1),(R(1,6),R(1,4),R(1,3))): controls(coords(g*I/3,q))
    for g,q in ((I/3,R(0)),(R(1,3),R(1,3)),(I/3,R(9,10))):
        try: coords(g,q)
        except AssertionError: pass
        else: raise AssertionError("invalid context admitted")
    records=[record(g,q,p,m) for g,q,p,m in product((1,-1),(R(1,6),R(1,4),R(1,3)),patterns,("J","V"))]
    print(json.dumps(records,sort_keys=True,separators=(",",":")))
if __name__=="__main__": main()
