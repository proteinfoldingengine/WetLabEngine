"""Deterministic symbolic checks; no original archive execution or RNG."""
import sympy as s
R=s.Rational
I=s.eye(3); z,x,u=[I[:,j] for j in range(3)]
P=lambda q:q*q.H
hs=lambda A,B:s.trace(A.H*B)
kr=s.kronecker_product
F=[I/s.sqrt(3),s.diag(1,-1,0)/s.sqrt(2),s.diag(1,1,-2)/s.sqrt(6)]
for a,b in ((z,x),(z,u),(x,u)):
    H=a*b.H
    F.extend([(H+H.H)/s.sqrt(2),s.I*(H-H.H)/s.sqrt(2)])
op=lambda M:s.Matrix([hs(f,M) for f in F])
v=lambda q:op((2*P(q)-I/3)/s.sqrt(3))
q=lambda a,b,t:(a+t*b)/s.sqrt(2)
fR=q(x,z,1); fI=q(x,z,s.I)
quiet=[z,x,u,q(x,u,1),q(x,u,s.I),q(z,u,1),q(z,u,s.I)]
count=0
def eq(a,b):
    global count
    if isinstance(a,s.MatrixBase):
        assert a.shape==b.shape and all(s.simplify(t)==0 for t in a-b),(a,b)
    else: assert s.simplify(a-b)==0,(a,b)
    count+=1
def ck(a):
    global count
    assert bool(a)
    count+=1
eq(s.Matrix(9,9,lambda i,j:hs(F[i],F[j])),s.eye(9))
Q=s.Matrix.hstack(*map(v,quiet))
ck(Q.rank()==7)
PS=Q*(Q.H*Q).inv()*Q.H
X=s.eye(9)-PS
r=v(fR)-(v(x)+v(z))/2
t=v(fI)-(v(x)+v(z))/2
eq(X*v(fR),r);eq(X*v(fI),t)
eq((r.H*r)[0],R(2,3));eq((t.H*t)[0],R(2,3));eq((r.H*t)[0],0)
er=r/s.sqrt(R(2,3));ei=t/s.sqrt(R(2,3))
eq(X,P(er)+P(ei));eq(Q.H*er,s.zeros(7,1));eq(Q.H*ei,s.zeros(7,1))
a,b,h=R(9,14),R(5,14),R(17,108)
n=(x+u+z)/s.sqrt(3);p=I-P(z)
L=p*(I-P(n))*(I-P(q(x,z,1)))*p
O=L.H*L;E=kr(P(z),O)
eq((n.H*O*n)[0],h);eq(O*z,s.zeros(3,1))
A=s.Matrix.hstack(kr(x,n),kr(u,z))
kappa=R(1,24)
K=[s.sqrt(3*(1-3*kappa)+kappa)*F[0]]+[s.sqrt(kappa)*f for f in F[1:]]
eq(sum((k.H*k for k in K),s.zeros(3)),I)
W=[kr(k,I)*A for k in K]
eq(sum((w.H*w for w in W),s.zeros(2)),s.eye(2))
def project(W,w):
    return sum((s.conjugate(w[i])*X for i,X in enumerate(W)),s.zeros(9,2))
def weight(C,B):return s.simplify(s.trace(E*C*B*C.H))
def total(W,B):return s.simplify(sum(weight(C,B) for C in W))
m=R(17,12096);N=R(17,4032)
# Phase permutations and independent co-rotation of axes produce the same scalar formula.
rays=quiet+[fR,fI,q(x,z,-1),q(x,z,-s.I),q(x,z,(3+4*s.I)/5),(z+s.I*x+2*u)/s.sqrt(6)]
for qq in rays:
    C=project(W,v(qq))
    Kq=(I+P(qq))/s.sqrt(2)
    eq(3*C,kr(Kq,I)*A)
    eq((v(qq).H*v(qq))[0],1)
    for c in (-s.sqrt(12)/14,-R(6,14),s.I/7):
        B=s.Matrix([[a,c],[s.conjugate(c),b]])
        ck(B.det()>0)
        value=a*h*abs((x.H*qq)[0]*(z.H*qq)[0])**2/18
        eq(weight(C,B),value)
        if qq in quiet:eq(value,0)
        if qq in [fR,fI]:eq(value,m)
        if qq==rays[-1]:eq(value,R(17,108864))
        eq(total(W,B),N)
        eq(weight(project(W,er),B),N/2);eq(weight(project(W,ei),B),N/2)
# Exact co-rotation, including arbitrary complex relative phase and axis permutation.
for phase in (1,s.I,-1,-s.I,(3+4*s.I)/5):
    g=q(x,z,phase);gperp=q(x,z,s.I*phase)
    g1=X*v(g);g2=X*v(gperp)
    eq((g1.H*g1)[0],R(2,3));eq((g2.H*g2)[0],R(2,3));eq((g1.H*g2)[0],0)
    eq((P(g1)+P(g2))*R(3,2),X)
# Actual globally isometric countercontrols, not only abstract T.
# Extra hidden imaginary x,u record lies in S, but misses all six real named rays.
j=op(s.I*(x*u.H-u*x.H)/s.sqrt(2))
eq((j.H*j)[0],1);eq(X*j,s.zeros(9,1))
for qq in [x,u,z,q(x,u,1),q(z,u,1),fR,fI]:eq((v(qq).H*j)[0],0)
def extend(first):
    out=list(first)
    for v0 in [s.eye(9)[:,i] for i in range(9)]:
        g=v0
        for f in out:g=g-f*(f.H*g)[0]
        g=g.applyfunc(s.simplify);n2=s.simplify((g.H*g)[0])
        if n2!=0:out.append(g/s.sqrt(n2))
    eq(s.Matrix.hstack(*out).H*s.Matrix.hstack(*out),s.eye(9))
    return out
zero=s.zeros(9,1)
for label,flags,alphas in [
    ("one_quadrature",[er],[R(1,48)]),
    ("two_quadratures",[er,ei],[R(1,48),R(1,48)]),
    ("hidden_without_complex_quiet",[er,ei,j],[R(1,48)]*3),
    ("silent",[],[])]:
    basis=extend(flags);alpha=sum(alphas);blocks=[s.Matrix.hstack(s.sqrt(t)*kr(z,n),zero) for t in alphas]
    blocks.append(s.Matrix.hstack(s.sqrt(1-alpha)*kr(x,n),kr(u,z)))
    eq(sum((C.H*C for C in blocks),s.zeros(2)),s.eye(2))
    Wc=[sum((basis[i][k]*C for i,C in enumerate(blocks)),s.zeros(9,2)) for k in range(9)]
    for c in (-s.sqrt(12)/14,-R(6,14),s.I/7):
        B=s.Matrix([[a,c],[s.conjugate(c),b]])
        eq(total(Wc,B),a*h*alpha);eq(weight(project(Wc,v(fR)),B),0 if label=="silent" else m)
        eq(weight(project(Wc,v(fI)),B),m if label in ("two_quadratures","hidden_without_complex_quiet") else 0)
        for qq in quiet:
            val=weight(project(Wc,v(qq)),B)
            eq(val,m if label=="hidden_without_complex_quiet" and qq==quiet[4] else 0)
    print(label,"unread",s.simplify(a*h*alpha))
B=s.Matrix([[a,-s.sqrt(12)/14],[-s.sqrt(12)/14,b]])
eq(weight(A,B),0)
print("quiet rank",Q.rank(),"residual norms squared",R(2,3),R(2,3),"orthogonality",(r.H*t)[0])
print("selected products",m,m,"per direction",N/2,"exact unread trace",N)
print("exact assertions",count)
