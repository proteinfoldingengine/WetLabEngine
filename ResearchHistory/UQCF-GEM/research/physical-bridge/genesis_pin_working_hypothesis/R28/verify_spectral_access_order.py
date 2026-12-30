"""Exact symbolic and fixed algebraic controls; no RNG. SymPy 1.14.0."""
import itertools
import json
import sympy as s

R = s.Rational
I = s.I
eye = s.eye
kron = s.kronecker_product
a,b = s.symbols("a b", real=True)

def same(a,b):
    if isinstance(a,s.MatrixBase):
        assert (a-b).applyfunc(s.simplify)==s.zeros(*a.shape)
    else:
        assert s.simplify(a-b)==0,(a,b)

def T(alpha):
    return s.Matrix([[9,9+18*alpha,-4],[9+18*s.conjugate(alpha),81,-12],[-4,-12,20]])

def p(alpha):
    return (1-alpha*s.conjugate(alpha))/55

def P(v):
    """Independent exact pointer matrix on full quiet fiber."""
    h,j,g,d=v
    ab=lambda x:x*s.conjugate(x)
    c=9+18*h+6*j*s.conjugate(g)
    f=-4+6*j*s.conjugate(d)
    k=-12+6*g*s.conjugate(d)
    return s.Matrix([[9-6*(ab(g)+ab(d)),c,f],
                     [s.conjugate(c),81+6*ab(g),k],
                     [s.conjugate(f),s.conjugate(k),20+6*ab(d)]])

def prob(v):
    return p(v[0])

# Odd/even permutation tensor operators, independently enumerated.
def permutation(pi):
    n=len(pi)
    universe=list(itertools.product(range(3),repeat=n))
    assert len(set(universe))==3**n
    index={x:i for i,x in enumerate(universe)}
    M=s.zeros(len(universe))
    for i,x in enumerate(universe):
        M[index[tuple(x[j] for j in pi)],i]=1
    same(M.T*M,eye(len(universe)))
    return M

def expect(H,rho,n):
    return s.simplify(s.trace(H*kron(*([rho]*n))))

# H2 reference-dependent: tr(A rho)=alpha, with z=0, x=1.
A=-eye(3)/2
A[1,0]=R(55,9)
H2=(eye(9)-(kron(A,A.H)+kron(A.H,A))/2)/55
same(H2,H2.H)
same(s.trace(A*T(a+I*b)/110),a+I*b)
# Direct symbolic 2-copy expectation.
same(expect(H2,T(a+I*b)/110,2),p(a+I*b))
# H3 basis-independent via Newton identity.
S=sum((permutation(pi) for pi in ((1,0,2),(2,1,0),(0,2,1))),s.zeros(27))/3
C=sum((permutation(pi) for pi in ((1,2,0),(2,0,1))),s.zeros(27))/2
den=1728*55
c0=R(110**3,6)-64680
c2=-R(143,3)*110**2
c3=R(110**3,3)
H3=(c0*eye(27)+c2*S+c3*C)/den
same(H3,H3.H)
rho=T(a+I*b)/110
same((c0+c2*s.trace(rho*rho)+c3*s.trace(rho**3))/den,p(a+I*b))
# Exact group projectors, sign support and multiplicities.
sym=(eye(27)+3*S+2*C)/6
anti=(eye(27)-3*S+2*C)/6
mix=eye(27)-sym-anti
sectors=[("symmetric",sym,1,1),("antisymmetric",anti,-1,1),("mixed",mix,0,-R(1,2))]
eig={}
for name,Q,swap,cycle in sectors:
    same(Q,Q.H);same(Q*Q,Q)
    e=(c0+c2*swap+c3*cycle)/den
    same(H3*Q,e*Q)
    eig[name]=[str(e),int(s.trace(Q))]
assert any(R(x[0])<0 for x in eig.values())
same(sym+anti+mix,eye(27));same(sym*anti,s.zeros(27));same(sym*mix,s.zeros(27))
# Affine midpoint control: every fixed one-copy effect satisfies same equality.
same(T(0),(T(1)+T(-1))/2)
same(p(0),R(1,55))
same(p(1),0);same(p(-1),0)
minors=[s.det(T(-1)[:j,:j]) for j in (1,2,3)]
assert all(m>0 for m in minors)
# Direct spectra/purity collision at invariant two-copy order.
same(s.trace(T(-1)**2),s.trace(T(0)**2))
assert T(-1).det()!=T(0).det()
# Test all preregistered fixed cases including complex and non-retaining.
controls={
 "idle":[1,0,0,0], "optimal":[0,1,0,0], "phase_flip":[-1,0,0,0],
 "imaginary_silent":[I,0,0,0],
 "complex_active":[3*I/5,R(4,5),0,0],
 "complex_silent":[(4+I*s.sqrt(65))/9,0,0,0],
 "population_lost_gamma":[0,0,1,0],
 "population_lost_delta":[0,0,0,1],
 # Supplemental exact premise-removal diagnostic after initial replay.
 "population_lost_mixed":[0,1/s.sqrt(2),1/s.sqrt(2),0],
}
answers={}
U=s.Matrix([[0,0,1],[I,0,0],[0,1,0]])
same(U.H*U,eye(3))
U2=kron(U,U);U3=kron(U,U,U)
same(U3.H*H3*U3,H3)
for permutation_test in itertools.permutations(range(3)):
    V=permutation(permutation_test)
    same(V.T*H3*V,H3)
for name,v in controls.items():
    same(sum(s.sympify(x)*s.conjugate(s.sympify(x)) for x in v),1)
    M=P(v)
    r=M/110
    same(s.trace(r),1)
    e2=expect(H2,r,2);e3=expect(H3,r,3)
    same(e3,(M.det()+R(22,3)*s.trace(M*M)-64680)/den)
    same(expect(U2*H2*U2.H,U*r*U.H,2),e2)
    if M[0,0]==9:
        same(M,T(v[0]));same(e2,prob(v));same(e3,prob(v))
    answers[name]={"p":str(s.simplify(prob(v))),"H2":str(e2),"H3":str(e3),
              "z_population":str(M[0,0]/110),"purity_T":str(s.trace(M*M))}
same(P(controls["population_lost_gamma"]).charpoly().as_expr(),
     P(controls["complex_silent"]).charpoly().as_expr())
assert answers["population_lost_gamma"]["H3"]=="0"
assert answers["population_lost_delta"]["H3"].startswith("-")
assert answers["population_lost_mixed"]["H2"] != answers["population_lost_mixed"]["p"]
# Ref208 uncalibrated identity: pointer exactly idle, actual p=1/11.
same(expect(H2,T(1)/110,2),0)
same(expect(H3,T(1)/110,3),0)
print(json.dumps({"sympy":s.__version__,"controls":answers,
 "silent_positive_leading_minors":[str(x) for x in minors],
 "H3_sectors_eigenvalue_rank":eig,"H3_coefficients":[str(x/den) for x in (c0,c2,c3)],
 "one_copy_minimax_absolute_error":"1/110",
 "uncalibrated_identity_actual_p":"1/11","uncalibrated_identity_H2_H3":"0"},sort_keys=True,indent=2))
