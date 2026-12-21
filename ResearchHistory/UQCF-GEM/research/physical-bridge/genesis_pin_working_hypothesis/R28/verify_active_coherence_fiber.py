"""Exact deterministic author controls for Q02-R28-ACTIVE-COHERENCE-FIBER.
Reconstruct the original PR365 raw source in finite QM. SymPy, no RNG.
No scientific stage execution, fitted parameters, or empirical observation.
"""
import json
import sympy as s

I = s.I
R = s.Rational
sqrt = s.sqrt
z,x,u = [s.eye(3)[:,j] for j in range(3)]
kron = s.kronecker_product
P = lambda a: a*a.H
simp = lambda M: M.applyfunc(s.simplify)
zero = lambda M: simp(M) == s.zeros(*M.shape)
d=(x+u)/sqrt(2)
n=(z+x+u)/sqrt(3)
q=(z+x)/sqrt(2)
K=(s.eye(3)+P(q))/sqrt(2)
B=s.Matrix([[9,-sqrt(12)],[-sqrt(12),5]])/14
A=s.Matrix.hstack(kron(x,n),kron(u,z))
raw=A*B*A.H
T=kron(K,s.eye(3))*A
D=s.simplify(s.trace(T*B*T.H))
rho=simp(T*B*T.H/D)
F=kron(s.eye(3),P(u))/3
m=kron(z,d)
eta=s.simplify((m.H*rho*m)[0])
assert D==R(55,56) and eta==R(3,55)
Q=s.Matrix.hstack(kron(x,z),kron(x,d),kron(u,z),kron(u,d),kron(z,z))
Y=s.Matrix.hstack(kron(x,z),kron(x,x),kron(u,z),kron(u,x),kron(z,z))
C=s.Matrix.hstack(kron(z,x),kron(z,u),kron(x,u),kron(u,u))
assert zero(Q.H*Q-s.eye(5)) and zero(Y.H*C)
assert zero(C.H*C-s.eye(4))
def ptr(M):
    return simp(s.Matrix(3,3,lambda a,b:sum(M[3*a+j,3*b+j] for j in range(3))))
def hit(M): return s.simplify(s.trace(F*M))
def mag(a): return s.simplify(s.sqrt(s.expand_complex(a*s.conjugate(a))))
source=ptr(rho)
assert source[0,1]==R(27,110)
assert s.simplify((kron(z,d).H*rho*kron(z,d))[0])==eta
# Complete the input and output orthonormal bases independently using Gram-Schmidt.
def extend(start, candidates):
    cols=list(start)
    for a in candidates:
        v=simp(a-sum(((b.H*a)[0]*b for b in cols),s.zeros(9,1)))
        norm=s.simplify((v.H*v)[0])
        if norm!=0: cols.append(simp(v/sqrt(norm)))
    assert len(cols)==9
    M=s.Matrix.hstack(*cols)
    assert zero(M.H*M-s.eye(9))
    return M
X=extend([*Q.columnspace(),m], [s.eye(9)[:,j] for j in range(9)])
# Q.columnspace returns original independent columns in their order.
assert zero(X[:,:5]-Q) and zero(X[:,5]-m)
def route(a,b,c,e):
    w=C*s.Matrix([a,b,c,e])
    M=extend([Y[:,j] for j in range(5)]+[w],[C[:,j] for j in range(4)])
    V=simp(M*X.H)
    assert zero(V.H*V-s.eye(9)) and zero(V*Q-Y) and zero(V*m-w)
    out=simp(V*rho*V.H)
    pointer=ptr(out)
    p=hit(out)
    v=pointer[0,1]
    assert s.simplify(p-eta*(1-a*s.conjugate(a))/3)==0
    assert s.simplify(v-eta*(R(3,2)+3*a+b*s.conjugate(c)))==0
    r=mag(a)
    t=(1-r*r)/2
    lower=s.Max(0,abs(R(3,2)-3*r)-t)
    upper=R(3,2)+3*r+t
    h=s.simplify(mag(v)/eta)
    assert s.simplify(h-lower)>=0 and s.simplify(upper-h)>=0
    return V, out, p, h, lower, upper
examples={
    "idle":(1,0,0,0),
    "partial":(1/sqrt(2),1/sqrt(2),0,0),
    "optimal":(0,1,0,0),
    "silent_phase_flip":(-1,0,0,0),
    "silent_quadrature":(I,0,0,0),
    "upper_sharp":(R(3,5),2*sqrt(2)/5,2*sqrt(2)/5,0),
    "near_cancellation":(-R(3,5),2*sqrt(2)/5,2*sqrt(2)/5,0),
    "lower_positive":(-R(4,5),3*sqrt(2)/10,3*sqrt(2)/10,0),
    "zero_coherence":(-R(1,2),sqrt(3)/2,0,0),
    "complex_cross":(I/2, R(1,2), I/2, R(1,2)),
}
res={}
for name, coeff in examples.items():
    V,out,p,h,lo,hi=route(*map(s.sympify,coeff))
    res[name]={"p":str(p),"h":str(h)}
    if name in ("idle","partial","optimal","silent_phase_flip","silent_quadrature"):
        assert ptr(out).diagonal()==source.diagonal()
        assert s.simplify(s.trace(kron(P(z),P(x)+P(u))*out))==eta
    if name=="upper_sharp": assert s.simplify(h-hi)==0
    if name=="lower_positive": assert s.simplify(h-lo)==0
    if name=="zero_coherence": assert h==0 and p==R(3,220)
    if name=="complex_cross":
        # Same physical scalar after pointer permutation and independent axis phases.
        S=s.Matrix([[0,1,0],[0,0,I],[1,0,0]])
        U=kron(S,s.eye(3)); transformed=U*out*U.H
        pp=ptr(transformed)
        assert mag(((S*z).H*pp*(S*x))[0])==mag(ptr(out)[0,1])
        assert s.simplify(s.trace(U*F*U.H*transformed))==p
assert res["idle"]["p"]=="0" and res["partial"]["p"]=="1/110" and res["optimal"]["p"]=="1/55"
assert res["silent_phase_flip"]["h"]==res["optimal"]["h"]=="3/2"
# Premise-removal: actual stationary transport I keeps active source coherence,
# but fails the quiet pointwise constraint and has nonzero third-leg hit.
assert not zero(Q-Y)
assert hit(rho)==R(1,11)
assert mag(source[0,1])==R(27,110)
print(json.dumps({"D":str(D),"eta":str(eta),"source_coherence":str(source[0,1]),"controls":res,
                  "removed_quiet_constraint_identity_hit":str(hit(rho)),
                  "source_active_population_and_joint_weight_match":True,
                  "coordinate_covariance":True},indent=2,sort_keys=True))

