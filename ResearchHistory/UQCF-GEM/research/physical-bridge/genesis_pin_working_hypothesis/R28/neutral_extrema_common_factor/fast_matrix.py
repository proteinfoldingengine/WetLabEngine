#!/usr/bin/env python3
"""Budget-bounded exact direct row-matrix supplementary production.
Check shared pair algebra via its projection identities rather than a radical
intertwiner. Universal uniqueness and isometry proof is analytic.
"""
import sympy as S,json
from itertools import product
R=S.Rational;I=S.I
def sm(x):return S.simplify(S.expand(x))
def eq(x,y=0):assert sm(x-y)==0
def meq(A,B):assert all(sm(x)==0 for x in A-B)
def mat(A):return A.applyfunc(sm)
def comp(P):return S.eye(2)-P
def build(g,q):
    assert 0<q<1 and S.im(g)!=0
    s=(g-q)/(1-q);sr=S.re(s);si=S.im(s)
    d2=sm(1-sr*sr-si*si);assert 0<d2<1
    d=S.sqrt(d2);m2=2*(1-sr);n2=2*(1+sr);c2=q*(1-q);T2=1-sm(g*S.conjugate(g))
    A2=(1-q)**2*d2;sig2=c2*m2;eq(A2+sig2,T2)
    a=(1+S.sqrt(A2/T2))/2;T=S.sqrt(T2);x=sig2/(2*T);c=S.sqrt(c2)
    L=S.Matrix([[1,0,0],[0,0,S.sqrt(2)/2],[0,1,0],[0,0,S.sqrt(2)/2]])
    meq(L.H*L,S.eye(3))
    P=[];B=[]
    for i in range(2):
        e=1-2*i;E=S.diag(1,0,R(1,2)) if i==0 else S.diag(0,1,R(1,2))
        F=S.diag(1,1,0,0) if i==0 else S.diag(0,0,1,1)
        meq(L.H*F*L,E);meq(E-E*E,S.diag(0,0,R(1,4)))
        h=S.sqrt(m2/2);w=(e*d+I*si)/h
        eq(w*S.conjugate(w),n2/2)
        k=e*x*h/(c*m2);beta=x*x/(2*sig2*a)
        J=S.Matrix([[a,k],[k,beta]])
        C=S.Matrix([[R(1,2),w/(2*S.sqrt(n2))],[S.conjugate(w)/(2*S.sqrt(n2)),R(1,4)]])
        D=S.diag(1,S.sqrt(2));p=mat(D*J*D);b=mat(D*C*D)
        for X in (p,b):
            meq(X.H,X);meq(X*X,X);eq(S.trace(X),1)
            assert X.det().expand().simplify()==0
        pp=S.zeros(4);bb=S.zeros(4);pp[2*i:2*i+2,2*i:2*i+2]=p;bb[2*i:2*i+2,2*i:2*i+2]=b
        def embed(X):return S.Matrix(3,3,lambda a,b:X[(i,2).index(a),(i,2).index(b)] if a in (i,2) and b in (i,2) else 0)
        meq(L.H*pp*L,embed(J));meq(L.H*bb*L,embed(C))
        P.append(p);B.append(b)
    return P,B
def main():
    rows=[]
    for gs,q in product((1,-1),(R(1,6),R(1,4),R(1,3))):
        P,B=build(gs*I/3,q)
        for fj,fv in product((0,1),repeat=2):
            p=[comp(x) if fj else x for x in P];b=[comp(x) if fv else x for x in B]
            a=[sm(S.trace(x*y)) for x,y in zip(p,b)]
            eq(a[0],a[1]);assert 0<a[0]<1 and a[0]!=R(1,2)
            for X,Y in zip(p,b):
                meq(X*Y*X,a[0]*X);meq(Y*X*Y,a[0]*Y)
                meq(X+Y-X*Y-Y*X,(1-a[0])*S.eye(2))
                assert mat(X*Y-Y*X)!=S.zeros(2)
            eq(S.trace(comp(p[1])*b[1]),1-a[0]);assert sm(2*a[0]-1)!=0
            bias=sm(2*a[0]-1)
            assert S.sign(bias)==(-1)**(fj+fv)
            rows.append(dict(g=gs,q=str(q),jflip=fj,vflip=fv,overlap_bias2=str(sm(bias*bias)),bias_sign=(-1)**(fj+fv)))
    for g,q in ((I/3,0),(R(1,3),R(1,3)),(I/3,R(9,10))):
        try:build(g,q)
        except AssertionError:pass
        else:raise AssertionError("boundary admitted")
    D=S.diag(1,0);U=S.diag(1,I);meq(U*D*U.H,D);assert U*S.Matrix([[0,1],[1,0]])*U.H!=S.Matrix([[0,1],[1,0]])
    print(json.dumps(rows,sort_keys=True,separators=(",",":")))
if __name__=="__main__":main()
