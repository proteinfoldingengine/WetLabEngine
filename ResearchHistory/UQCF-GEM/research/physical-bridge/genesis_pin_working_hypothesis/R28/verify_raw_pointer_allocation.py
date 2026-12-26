"""Exact fixed-population pointer allocation controls; no numerical sweep."""
import sympy as s
Q=s.Rational
I=s.eye(3);z,x,u=[I[:,i] for i in range(3)]
ket=lambda x:x*x.H
k=s.kronecker_product
n=(z+x+u)/s.sqrt(3)
A=s.Matrix.hstack(k(x,n),k(u,z))
a,b,p,q,h=Q(9,14),Q(5,14),Q(1,8),Q(1,24),Q(17,108)
O=s.Matrix([[0,0,0],[0,Q(1,4),-Q(1,6)],[0,-Q(1,6),Q(5,9)]])
J=k(ket(z),O);P=k(ket(z),I)
F=lambda d:d*ket(n)+(1-d)*ket(z)
B=lambda d,c:s.Matrix([[d,c],[s.conjugate(c),1-d]])
tr=lambda E,R:s.simplify(s.trace(E*R))
ptr=lambda R:s.Matrix(3,3,lambda i,j:s.simplify(sum(R[3*i+l,3*j+l] for l in range(3))))
old=lambda R:s.Matrix(3,3,lambda i,j:s.simplify(sum(R[3*l+i,3*l+j] for l in range(3))))
N=lambda M:(1-p)*A*M*A.H+p*k(I,F(M[0,0]))/3
count=0
def eq(l,r):
    global count
    if isinstance(l,s.MatrixBase):
        assert l.shape==r.shape and all(s.simplify(v)==0 for v in l-r),(l,r)
    else: assert s.simplify(l-r)==0,(l,r)
    count+=1
def yes(v):
    global count
    assert v
    count+=1
eq(a+b,1);eq(p,3*q);eq(O*z,s.zeros(3,1));eq(tr(O,ket(n)),h)
# Check the exact analytic affine construction at named rational points incl. endpoints.
def build(alpha):
    beta=(q-a*alpha)/b
    weights=[(alpha,(p-alpha)/2,(p-alpha)/2),(beta,(p-beta)/2,(p-beta)/2)]
    yes(all(v>=0 for w in weights for v in w))
    Ks=[s.sqrt(1-p)*A]
    for j,T in enumerate([n,z]):
        for r,v in zip(weights[j],[z,x,u]):
            Ks.append(s.sqrt(r)*k(v,T)*s.eye(2)[j,:])
    V=s.Matrix.vstack(*Ks)
    eq(V.H*V,s.eye(2))
    return beta,Ks,V
def apply(Ks,M):return sum((K*M*K.H for K in Ks),s.zeros(9))
probes=[B(a,-s.sqrt(12)/14),B(a,-Q(6,14)),B(a,s.I/7),B(a,0)]
other=[B(Q(1,2),0),B(Q(2,5),Q(1,4)+s.I/6),ket(s.eye(2)[:,0]),ket(s.eye(2)[:,1])]
for alpha in [Q(0),q/2,q,q/a]:
    beta,Ks,V=build(alpha)
    eq(a*alpha+b*beta,q)
    for M in probes+other:
        R=apply(Ks,M)
        eq(old(R),F(M[0,0]))
        eq(tr(J,R),M[0,0]*alpha*h)
        eq(tr(P,R),M[0,0]*alpha+M[1,1]*beta)
        eq(V.H*(V*M*V.H)*V,M)
        if M[0,0]==a:
            eq(ptr(R),ptr(N(M)));eq(old(R),old(N(M)))
    if alpha==q:
        for M in probes+other: eq(apply(Ks,M),N(M))
    # Co-rotate both supplied observable/reference bases.
    U=s.Matrix([[0,0,s.I],[1,0,0],[0,1,0]])
    W=s.Matrix([[0,1,0],[0,0,s.I],[1,0,0]])
    T=k(U,W);M=probes[2];R=apply(Ks,M)
    eq(ptr(T*R*T.H),U*ptr(N(M))*U.H)
    eq(old(T*R*T.H),W*old(N(M))*W.H)
    eq(tr(T*J*T.H,T*R*T.H),a*alpha*h)
    eq(tr(T*P*T.H,T*R*T.H),q)
# Exact allocation interval and one-scalar calibration.
eq(q/a,Q(7,108));eq(q/b,Q(7,60));yes(q/a<p);yes(q/b<p)
eq(q*h,Q(17,2592));eq(a*q*h,Q(17,4032))
eq(q/(2*a),Q(7,216));eq(q/(2*b),Q(7,120));eq(q/(2*b)-q,Q(1,60))
t=s.symbols('t',real=True)
sol=s.solve([a*s.Symbol('alpha')+b*s.Symbol('beta')-q,(s.Symbol('alpha')+s.Symbol('beta'))/2-t],[s.Symbol('alpha'),s.Symbol('beta')],dict=True)[0]
eq(sol[s.Symbol('alpha')],Q(7,2)*q-Q(5,2)*t)
eq(sol[s.Symbol('alpha')].subs(t,q),q)
eq(sol[s.Symbol('alpha')].subs(t,Q(7,120)),0)
for delta in [Q(0),Q(1,100),Q(1,60),Q(1,50)]:
    alpha=max(0,q-Q(5,2)*delta)
    beta,Ks,V=build(alpha)
    t2=tr(P,apply(Ks,other[0]))
    yes(abs(t2-q)<=delta)
    eq(tr(J,apply(Ks,probes[0])),a*h*alpha)
# Identity matches the old channel but not the actual fixed pointer masses.
eq(old(A*probes[0]*A.H),F(a));eq(tr(P,A*probes[0]*A.H),0)
print("pure old tags and full fixed-pop pointer marginals: sharp J interval [0, 17/2592]")
print("source N J=17/4032; silent third pointer mass=7/120")
print("B2=I/2 exact feasible mass interval [7/216, 7/120]; threshold delta=1/60")
print("sharp J lower bound a*h*max(0, 1/24 - 5*delta/2)")
print("exact assertions:",count)
