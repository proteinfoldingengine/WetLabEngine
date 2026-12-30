"""Exact same-writer projection bound controls, no random numbers or archive execution."""
import sympy as s
from itertools import combinations
R=s.Rational
I=s.eye(3); z,x,u=[I[:,i] for i in range(3)]
P=lambda v:v*v.H
T=lambda q:(2*P(q)-I/3)/s.sqrt(3)
vec=lambda m:s.Matrix(9,1,list(m))
token=lambda q:vec(T(q))
q=(x+z)/s.sqrt(2); blind=(u+z)/s.sqrt(2); mixed=(x+u)/s.sqrt(2)
named=[x,u,z,q,blind,mixed]
count=0
def eq(v,w):
    global count
    if isinstance(v,s.MatrixBase):
        assert v.shape==w.shape and all(s.simplify(e)==0 for e in v-w),(v,w)
    else: assert s.simplify(v-w)==0,(v,w)
    count+=1
def yes(v):
    global count
    assert bool(v)
    count+=1
for p in named:
    for r in named:
        eq((token(p).H*token(r))[0],(4*abs((p.H*r)[0])**2-1)/3)
f=token(q)-(token(x)+token(z))/2
eq((f.H*f)[0],R(2,3))
for r in [x,u,z,blind,mixed]:
    eq((token(r).H*f)[0],0)
# Residual norm for every subset of the three archived axes.
a,b,p0,q0,h=map(R,("9/14","5/14","1/8","1/24","17/108"))
z0=R(17,12096)
expect={():1,(0,):R(8,9),(1,):R(8,9),(2,):R(8,9),
        (0,1):R(5,6),(0,2):R(2,3),(1,2):R(5,6),(0,1,2):R(2,3)}
for n in range(4):
    for subset in combinations(range(3),n):
        if subset:
            U=s.Matrix.hstack(*[token(named[i]) for i in subset])
            residual=token(q)-U*(U.H*U).inv()*U.H*token(q)
        else: residual=token(q)
        eq((residual.H*residual)[0],expect[subset])
        print("quiet axes",subset,"residual",expect[subset],"bound",z0/expect[subset])
# Independently reconstruct original source effect and named post branch weights.
n=(x+u+z)/s.sqrt(3)
p,zx,zu=I-P(z),I-P((x+z)/s.sqrt(2)),I-P(n)
O=(p*zu*zx*p).H*(p*zu*zx*p)
eq((n.H*O*n)[0],h);eq(O*z,s.zeros(3,1))
A=s.Matrix.hstack(s.kronecker_product(x,n),s.kronecker_product(u,z))
E=s.kronecker_product(P(z),O)
def trace_weight(B,C):return s.simplify(s.trace(E*C*B*C.H))
for c in [-s.sqrt(12)/14,-R(6,14),s.I/7]:
    B=s.Matrix([[a,c],[s.conjugate(c),b]])
    yes(B.det()>0)
    for r in named:
        K=(I+P(r))/s.sqrt(2)
        L=s.kronecker_product(K,I)*A
        w=trace_weight(B,L)
        eq(w,a*h*abs((z.H*K*x)[0])**2)
        eq(w,R(17,1344) if r==q else 0)
        if r==q:
            D=s.trace(L*B*L.H)
            eq(D,R(55,56));eq(w/D,R(17,1320));eq(w/9,z0)
    N=R(7,8)*A*B*A.H+s.kronecker_product(I/24,a*P(n)+b*P(z))
    eq(s.trace(E*N),R(17,4032))
# A seven-flag isometry on the original encoded plane with f0 as z/n flag.
# Independently orthogonalize a deterministic basis; no sample or RNG.
def extend(first):
    basis=[first/s.sqrt((first.H*first)[0])]
    for j in range(9):
        g=s.eye(9)[:,j]
        for t in basis:g=g-t*(t.H*g)[0]
        g=g.applyfunc(s.simplify)
        norm=s.simplify((g.H*g)[0])
        if norm!=0:basis.append(g/s.sqrt(norm))
    eq(s.Matrix.hstack(*basis).H*s.Matrix.hstack(*basis),s.eye(9))
    return basis
def flag_family(alpha,first):
    beta=(q0-a*alpha)/b
    yes(0<=alpha<=p0 and 0<=beta<=p0)
    e=extend(first)[:7]
    zero=s.zeros(9,1)
    col=lambda v,t:s.kronecker_product(v,t)
    def block(l,r):return s.Matrix.hstack(l,r)
    W=[block(s.sqrt(alpha)*col(z,n),zero),
       s.sqrt(R(7,8))*A,
       block(s.sqrt((p0-alpha)/2)*col(x,n),zero),
       block(s.sqrt((p0-alpha)/2)*col(u,n),zero),
       block(zero,s.sqrt(beta)*col(z,z)),
       block(zero,s.sqrt((p0-beta)/2)*col(x,z)),
       block(zero,s.sqrt((p0-beta)/2)*col(u,z))]
    eq(sum((w.H*w for w in W),s.zeros(2)),s.eye(2))
    return e,W
def partial(M,old):
    return s.Matrix(3,3,lambda i,j:sum(M[3*k+i,3*k+j] if old else M[3*i+k,3*j+k] for k in range(3)))
def outputs(e,W,B,rays):
    raw=sum((w*B*w.H for w in W),s.zeros(9))
    mass=s.simplify(s.trace(E*raw))
    pairs=[]
    for r in rays:
        C=sum(((token(r).H*f)[0]*w for f,w in zip(e,W)),s.zeros(9,2))
        pairs.append(trace_weight(B,C))
    return raw,mass,pairs
for label,alpha,first in [("strong",R(1,48),f),("focus_only",R(1,72),token(q)),("silent",0,f)]:
    e,W=flag_family(alpha,first)
    for d,c in [(a,-s.sqrt(12)/14),(a,-R(6,14)),(a,s.I/7),(R(1,3),R(1,8)),(1,0),(0,0)]:
        B=s.Matrix([[d,c],[s.conjugate(c),1-d]])
        raw,mass,pairs=outputs(e,W,B,named)
        eq(mass,d*alpha*h);eq(partial(raw,True),d*P(n)+(1-d)*P(z))
        if d==a:
            eq(partial(raw,False),R(7,8)*partial(A*B*A.H,False)+I/24)
            if label=="strong":
                eq(mass,R(17,8064));eq(pairs[3],z0)
                for j in (0,1,2,4,5):eq(pairs[j],0)
            elif label=="focus_only":
                eq(mass,z0);eq(pairs[3],z0)
                for j in (0,1,2):yes(pairs[j]>0)
            else:
                eq(mass,0)
                for v in pairs:eq(v,0)
    print("seven flag",label,"alpha",alpha,"beta",s.simplify((q0-a*alpha)/b))
# Source P_z=0, pre-unread identity (not a valid positive-focus common map).
B=s.Matrix([[a,-s.sqrt(12)/14],[-s.sqrt(12)/14,b]])
eq(trace_weight(B,A),0)
print("focus unnormalized",R(17,1344),"record subweight",z0,"sharp restricted lower",R(17,8064),"archived N",R(17,4032))
print("exact assertions",count)
