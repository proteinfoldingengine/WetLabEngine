"""Exact named controls for inherited same-plane raw probe. No RNG."""
from fractions import Fraction as F
import sympy as s
I=s.eye(3); z,x,u=[I[:,j] for j in range(3)]
n=(z+x+u)/s.sqrt(3); A=s.Matrix.hstack(s.kronecker_product(x,n),s.kronecker_product(u,z))
P=lambda v:v*v.H
K=lambda q:(I+P(q))/s.sqrt(2)
E=s.kronecker_product(P(z),I)
a,b,q,h=map(s.Rational,("9/14","5/14","1/24","17/108"))
count=0
def eq(v,w):
    global count
    if isinstance(v,s.MatrixBase):
        assert v.shape==w.shape and all(s.simplify(e)==0 for e in v-w)
    else: assert s.simplify(v-w)==0
    count+=1
def yes(v):
    global count
    assert v
    count+=1
eq(A.H*A,s.eye(2))
for c in (-s.sqrt(12)/14,-s.Rational(6,14),s.I/7):
    B=s.Matrix([[a,c],[s.conjugate(c),b]])
    yes(B.det()>0)
    S=A*B*A.H
    for name,r,pop,normalizer in (("x",x,s.Rational(36,41),s.Rational(41,28)),("u",u,s.Rational(9,29),s.Rational(29,28)),("z",z,a,s.Rational(1,2))):
        T=s.kronecker_product(K(r),I)
        post=T*S*T.H
        eq(s.trace(post),normalizer)
        post=post/normalizer
        pulled=A.H*post*A
        eq(pulled[0,0],pop)
        eq(A*pulled*A.H,post)
        eq(s.trace(E*post),0)
        yes(pulled.det()>0)
    for r in ((x+z)/s.sqrt(2),(u+z)/s.sqrt(2),(x+u)/s.sqrt(2),(x+s.I*u)/s.sqrt(2)):
        T=s.kronecker_product(K(r),I)
        post=T*S*T.H
        yes(s.simplify(s.trace((s.eye(9)-A*A.H)*post))>0)
# Alternative old settled tags change A (same pointer support, not same joint plane).
settled=s.Matrix.hstack(s.kronecker_product(x,z),s.kronecker_product(u,z))
yes(A*A.H!=settled*settled.H)
for d,lo,hi,threshold in ((s.Rational(36,41),s.Rational(7,492),s.Rational(7,123),s.Rational(9,328)),(s.Rational(9,29),s.Rational(7,348),s.Rational(7,87),s.Rational(9,232))):
    vals=[]
    for alpha in (0,q,q/a):
        beta=(q-a*alpha)/b
        t=d*alpha+(1-d)*beta
        eq(alpha,q+b*(t-q)/(d-a))
        vals.append(t)
    eq(min(vals),lo);eq(max(vals),hi)
    eq(abs(vals[0]-q),threshold)
    yes(lo>0) # the actually evaluated pre-unread pointer mass zero is not this calibration
    for delta in (threshold-s.Rational(1,10**6),threshold,threshold+s.Rational(1,10**6)):
        alpha=max(0,q-b*delta/abs(d-a))
        beta=(q-a*alpha)/b
        t=d*alpha+(1-d)*beta
        yes(abs(t-q)<=delta);yes(alpha>=0 and beta>=0)
        yes((alpha>0)==(delta<threshold))
    print("d",d,"feasible t",lo,hi,"silent threshold",threshold)
eq(a*0+b*(q/b),q);eq(a*(q/a)+b*0,q) # same-population endpoint ambiguity
print("same-plane x,u,z; all four mixed-ray controls leave raw plane; pre-unread pointer-z mass zero")
print("exact assertions",count)
