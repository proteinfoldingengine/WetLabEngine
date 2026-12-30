#!/usr/bin/env python3
"""Exact 4D minimal-dilation checks, no physical operation."""
import sympy as S, json
from itertools import product
R=S.Rational; I=S.I
def sm(x): return S.simplify(S.expand_complex(x))
def mat(A): return A.applyfunc(sm)
def eq(A,B): assert mat(A-B)==S.zeros(*A.shape)
def sc(a,b=0): assert sm(a-b)==0
def outer(a): return a*a.H
def comp(P): return S.eye(2)-P
def basis(P,Q):
    # P rank-1; nonzero positive entry (both admitted)
    j=mat(P[:,0]/S.sqrt(P[0,0]))
    a=sm(S.trace(P*Q)); f=mat((S.eye(2)-P)*Q*j/S.sqrt(a*(1-a)))
    B=S.Matrix.hstack(j,f);eq(B.H*B,S.eye(2))
    return B,a
def calc(g,q):
    assert 0<q<1 and S.im(g)!=0
    s=sm((g-q)/(1-q));d2=sm(1-s*S.conjugate(s));assert 0<d2<1
    d=S.sqrt(d2);m=S.sqrt(sm(2*(1-S.re(s))));n=S.sqrt(sm(2*(1+S.re(s))))
    c=S.sqrt(q*(1-q));A=(1-q)*d;sig=c*m;T=S.sqrt(sm(1-g*S.conjugate(g)))
    sc(A*A+sig*sig,T*T)
    # K basis e+,e-,r; row dilation e+,r+,e-,r-
    L=S.Matrix([[1,0,0],[0,0,S.sqrt(2)/2],[0,1,0],[0,0,S.sqrt(2)/2]])
    eq(L.H*L,S.eye(3));F=[S.diag(1,1,0,0),S.diag(0,0,1,1)]
    E=[S.diag(1,0,R(1,2)),S.diag(0,1,R(1,2))]
    for i in range(2): eq(L.H*F[i]*L,E[i])
    h=S.Matrix([m/S.sqrt(2),m/S.sqrt(2),0])
    w=S.Matrix([(d+I*S.im(s))*S.sqrt(2)/m,(-d+I*S.im(s))*S.sqrt(2)/m,0])
    u=mat((w+h)/2);v=mat((w-h)/2)
    sc((u.H*u)[0],1);sc((v.H*v)[0],1);sc((u.H*v)[0],s)
    eq(outer(u)-outer(v),d*S.diag(1,-1,0))
    r=S.Matrix([0,0,1]);b=mat(S.sqrt(q)*r+S.sqrt(1-q)*u);z=mat(S.sqrt(q)*r+S.sqrt(1-q)*v)
    sc((b.H*z)[0],g);sc((L*b).dot((L*z).conjugate()),S.conjugate(g))
    J=[];V=[]
    for i in range(2):
        eps=1-2*i;a=(1+A/T)/2;x=a*(T-A)
        # independently form compressed atoms then lift by inverse restricted L
        beta=x*x/(2*sig*sig*a)
        k=eps*x*h[i]/(c*m*m)
        j=S.Matrix([[a,k],[S.conjugate(k),beta]])
        v0=S.Matrix([[R(1,2),w[i]/(2*n)],[S.conjugate(w[i])/(2*n),R(1,4)]])
        D=S.diag(1,S.sqrt(2));P=mat(D*j*D);Q=mat(D*v0*D)
        for X in (P,Q):
            eq(X.H,X);eq(X*X,X);sc(S.trace(X),1)
            assert mat(X).rank()==1
        Ji=S.zeros(4);Vi=S.zeros(4);Ji[2*i:2*i+2,2*i:2*i+2]=P;Vi[2*i:2*i+2,2*i:2*i+2]=Q
        # compression on K equals inherited row atom
        embed=lambda X:S.Matrix(3,3,lambda a,b: X[(i,2).index(a),(i,2).index(b)] if a in (i,2) and b in (i,2) else 0)
        eq(L.H*Ji*L,embed(j));eq(L.H*Vi*L,embed(v0))
        J.append(P);V.append(Q)
    return J,V,sm(2*c*d/(n*T))
def records():
    rows=[]
    for gs,q in product((1,-1),(R(1,6),R(1,4),R(1,3))):
        J,V,t=calc(gs*I/3,q);assert 0<t<1
        ref=None
        for fj,fv in product((0,1),repeat=2):
            P=[comp(x) if fj else x for x in J];Q=[comp(x) if fv else x for x in V]
            X,a=basis(P[0],Q[0]);Y,b=basis(P[1],Q[1]);sc(a,b)
            assert 0<a<1 and a!=R(1,2)
            U=mat(Y*X.H);eq(U.H*U,S.eye(2));eq(U*P[0]*U.H,P[1]);eq(U*Q[0]*U.H,Q[1])
            for i in range(2): assert mat(P[i]*Q[i]-Q[i]*P[i])!=S.zeros(2)
            # row-only relabel would have trace overlap 1-a, not a
            sc(S.trace(comp(P[1])*Q[1]),1-a);assert sm(2*a-1)!=0
            # graph is invariant to global labels; compare induced map on matrix units
            graph=[mat(U*S.eye(2)[:,i]*S.eye(2)[:,j].T*U.H) for i,j in product(range(2),repeat=2)]
            if ref is None: ref=graph
            else:
                for x,y in zip(graph,ref):eq(x,y)
            sc(2*a-1,(-1)**(fj+fv)*t)
            rows.append({"g":gs,"q":str(q),"jflip":fj,"vflip":fv,"overlap_bias2":str(sm((2*a-1)**2)),"bias_sign":(-1)**(fj+fv)})
    for g,q in ((I/3,0),(R(1,3),R(1,3)),(I/3,R(9,10))):
        try:calc(g,q)
        except AssertionError:pass
        else:raise AssertionError("boundary admitted")
    # identical projectors leave continuum of relative phases, unlike noncommuting pair
    D=S.diag(1,0);U=S.diag(1,I);eq(U*D*U.H,D);assert mat(U*S.Matrix([[0,1],[1,0]])*U.H)!=S.Matrix([[0,1],[1,0]])
    return rows
if __name__=="__main__":print(json.dumps(records(),sort_keys=True,separators=(",",":")))
