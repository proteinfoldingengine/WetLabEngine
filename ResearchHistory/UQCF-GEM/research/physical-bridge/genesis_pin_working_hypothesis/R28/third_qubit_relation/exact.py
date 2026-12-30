"""Third-qubit exact controls. SymPy 1.14.0. Run with assertions enabled."""
import sympy as s
from itertools import product

if not __debug__:
    raise RuntimeError("Enable assertions")
K, z, j = s.kronecker_product, s.zeros, s.I
I, X, Z = s.eye(2), s.Matrix([[0,1],[1,0]]), s.diag(1,-1)
Y = j*X*Z
E, L = s.eye(8), [X,Y,Z]
Q0 = (E-sum((K(p,p,I) for p in L),z(8)))/4
H0 = E/6-2*Q0/3
def d(a):
    return s.simplify(sum(abs(t)*m for t,m in a.eigenvals().items())/2)
def trace_out(a,k):
    def ix(m,b):
        q = [m//2,m%2]
        q.insert(k,b)
        return 4*q[0]+2*q[1]+q[2]
    return s.Matrix(4,4,lambda m,n:sum(a[ix(m,b),ix(n,b)] for b in (0,1)))
def ds(a):
    return tuple(d(trace_out(a,k)) for k in (2,1,0))
def comm(a,b):
    return a*b-b*a
def axes(a):
    return 3-s.Matrix.hstack(*(comm(a,K(I,I,p)).reshape(64,1) for p in L)).rank()
def relation(v):
    return sum((x*K(p,I,p) for x,p in zip(v,L)),z(8))
def move(g,c,u):
    assert s.simplify(u.H*u-E)==z(8) and s.simplify(comm(g,u))==z(8)
    return s.simplify(u*c*u.H)
def flip(a):
    f=K(Y,Y,Y)
    return f*a.T*f
one=s.S(1)
third=s.Rational(1,3)
assert Q0**2==Q0 and Q0.rank()==2 and ds(H0)==(1,0,0) and axes(H0)==3

# Normal forms, including a phase-only W, and the spin identity.
for c in [one,s.Rational(4,5),one/2,s.S(0)]:
    W=j*(c*I+j*s.sqrt(1-c*c)*X)
    q=z(8)
    q[:2,:2]=q[6:,6:]=I/2
    q[:2,6:],q[6:,:2]=W/2,W.H/2
    h=E/6-2*q/3
    assert q*q==q and q.rank()==2
    assert q+flip(q)==K(trace_out(q,2),I)
    assert ds(h)==((one+max(one,2*c))/3,0,0)
    assert axes(h)==(3 if c==1 else 1)
    assert comm(q,K(I,I,X))==z(8)
    if c==1:
        assert q==K(trace_out(q,2),I/2)
    else:
        assert q!=K(trace_out(q,2),I/2)
print("4 silent normal forms, spin support and residual axes passed")

# Zero and one direction. Without equivariance the aligned swap preserves ZZ too.
r1=relation((0,0,1))
S=(E+relation((1,1,1)))/2
assert S*S==E and comm(S,r1)==z(8) and axes(r1)==1
assert ds(move(r1,H0,S))==(0,0,1)
assert comm(S,K(I,I,Z))!=z(8)
assert axes(move(r1,H0,S))==0
for c in [one,s.Rational(4,5),one/2,s.S(0)]:
    u=s.sqrt((1+c)/2)*E+j*s.sqrt((1-c)/2)*r1
    assert ds(move(r1,H0,u))==((one+max(one,2*c))/3,0,0)
print("rank 1 sharp at 2/3, noncovariant swap retains R and reaches 0")

# Spectral reflection. Polynomial projector independent of eigenvector phases.
for coeff in [(1,1,0),(4,1,0),(1,1,1),(5,3,1),(-2,-1,-1),(2,1,-1)]:
    r=relation(coeff)
    assert axes(r)==0 and ds(move(r,H0,E))==(1,0,0)
    ev=r.eigenvals()
    v=max(ev,key=lambda a:(abs(a),-a))
    assert ev[v]==2
    P=E
    for w in ev:
        if w!=v:
            P=P*(r-w*E)/(v-w)
    assert P*P==P and P.rank()==2
    T=E-2*P
    assert T*T==E and T.H==T
    assert ds(move(r,H0,T))==(0,0,1)
    for a,b in [(one,0),(s.Rational(3,5),s.Rational(4,5)),(0,one)]:
        assert ds(move(r,H0,a*E+j*b*T))==(a*a,0,b*b)
    assert all(trace_out(comm(T,H0),k)==z(4) for k in range(3))
print("6 rank 2/3 tensors, 18 interpolations, both determinant signs passed")

# A changed spectrum permits hidden C dependence with no residual C axis.
rho=(E-Q0)/6
delta=z(8)
delta[0,7]=delta[7,0]=one/12
alt=rho+delta
assert alt.eigenvals()=={one/4:1,one/12:1,one/6:4,s.S(0):2}
assert all(trace_out(delta,k)==z(4) for k in range(3))
assert ds(alt-Q0/2)==(1,0,0) and axes(alt)==0
assert s.trace(alt**2)-s.trace(rho**2)==one/72
print("changed-spectrum control: every proper marginal fixed, zero C axes, purity +1/72")

# Canonical hidden input, without supplying R. r is the AB-vector overlap.
def trace_two(t,l):
    return s.Matrix(2,2,lambda a,b:sum(t[(2*a+k if l else 2*k+a),(2*b+k if l else 2*k+b)] for k in (0,1)))
e=s.eye(4)
plus,minus=(e[:,0]+e[:,3])/s.sqrt(2),(e[:,0]-e[:,3])/s.sqrt(2)
proj=lambda x:x*x.H
P=proj(plus)
V=K(X,X,X)
Zpair=K(Z,Z,I)
for r in [s.S(0),third,one/2,s.Rational(3,5),one]:
    a,b=s.sqrt((1+r)/2),s.sqrt((1-r)/2)
    q=sum((K(proj(a*plus+sign*j*b*minus),proj(I[:,k]))
           for k,sign in enumerate((1,-1))),z(8)).applyfunc(s.simplify)
    h=E/6-2*q/3
    g=trace_out(q,2).applyfunc(s.simplify)
    assert s.simplify(g-(1+r)*P-(1-r)*proj(minus))==z(4)
    assert ds(h)==((one+max(one,2*r))/3,0,0)
    assert all(comm(q,u)==z(8) for u in (V,Zpair,K(I,I,Z)))
    if r==0:
        # Conditional rays at this endpoint are phase-shifted Bell states.
        A=s.diag(1,j)
        q=K(A,I,I)*q*K(A,I,I).H
        assert all(comm(q,u)==z(8) for u in (K(X,X,I),K(Z,Z,I),K(Z,I,X),K(I,I,Z)))
        continue
    if r==1:
        assert axes(q)==3 and comm(q,K(X,X,I))==z(8)
        continue
    outputs=[]
    for ph in [j,-j]:
        u=K(e+(ph-1)*P,I)
        out=move(K(g,I),h,u)
        assert s.simplify(trace_out(out,2)-trace_out(h,2))==z(4)
        m=2*s.sqrt(1-r*r)/3
        assert ds(out)==(ds(h)[0],m,m)
        assert all(trace_two(trace_out(out,k),l)==z(2) for k,l in [(2,1),(2,0),(0,0)])
        outputs.append(out)
    assert s.simplify(outputs[0]+outputs[1]-2*K(trace_out(h,2),I/2))==z(8)
print("hidden-phase controls: 3 interiors x both signs, 2 endpoint stabilizers passed")
