"""Exact author controls: original PR365 focus, no RNG, SymPy 1.14.0."""
import json
import sympy as s

I = s.I
R = s.Rational
rt = s.sqrt
z, x, u = [s.eye(3)[:,j] for j in range(3)]
d = (x+u)/rt(2)
n = (z+x+u)/rt(3)
kron = s.kronecker_product
a0 = kron(x,n)
b0 = kron(u,z)
A = a0.row_join(b0)
B = s.Matrix([[9,-rt(12)],[-rt(12),5]])/14
q = (z+x)/rt(2)
K = (s.eye(3)+q*q.H)/rt(2)
raw = kron(K,s.eye(3))*A*B*A.H*kron(K,s.eye(3)).H
D = s.simplify(s.trace(raw))
rho = s.simplify(raw/D)
F = kron(s.eye(3),u*u.H)/3
assert D == R(55,56)
def clean(M):
    return M.applyfunc(s.simplify)
def same(A,B):
    if isinstance(A,s.MatrixBase):
        assert clean(A-B)==s.zeros(*A.shape),(A,B)
    else:
        assert s.simplify(A-B)==0,(A,B)
def ptr(M):
    return clean(s.Matrix(3,3,lambda i,j:sum(M[3*i+k,3*j+k] for k in range(3))))
# A full orthonormal source frame. Old e=(x-u)/sqrt2 is silent on the
# occupied span and has no influence on selected input. Q is first five columns.
e=(x-u)/rt(2)
S=s.Matrix.hstack(kron(z,z),kron(x,z),kron(x,d),kron(u,z),kron(u,d),
                  kron(z,d),kron(z,e),kron(x,e),kron(u,e))
Q=S[:,:5]
m=S[:,5]
fixed=s.Matrix.hstack(kron(z,z),kron(x,z),kron(x,x),kron(u,z),kron(u,x))
E=s.Matrix.hstack(kron(z,x),kron(z,u),kron(x,u),kron(u,u))
same(S.H*S,s.eye(9))
same(fixed.H*E,s.zeros(5,4))
def extension(v):
    frame=[s.Matrix(v)]
    same((frame[0].H*frame[0])[0],1)
    for col in [s.eye(4)[:,j] for j in range(4)]:
        y=clean(col-sum((b*(b.H*col)[0] for b in frame),s.zeros(4,1)))
        norm=s.simplify((y.H*y)[0])
        if norm!=0:
            frame.append(clean(y/rt(norm)))
    U=s.Matrix.hstack(*frame)
    V=clean(fixed.row_join(E*U)*S.H)
    same(V.H*V,s.eye(9));same(V*Q,fixed);same(V*m,E*s.Matrix(v))
    return V
def formula(v):
    a,b,g,d=map(s.sympify,v)
    ab=lambda v: v*s.conjugate(v)
    c=9+18*a+6*b*s.conjugate(g)
    f=-4+6*b*s.conjugate(d)
    j=-12+6*g*s.conjugate(d)
    return clean(s.Matrix([[9-6*(ab(g)+ab(d)),c,f],
             [s.conjugate(c),81+6*ab(g),j],[s.conjugate(f),s.conjugate(j),20+6*ab(d)]]))
def J(T):
    return s.simplify(T.det()+R(22,3)*s.trace(T*T))
# Independent polynomial elimination in real and imaginary coordinates.
ar,ai=s.symbols('ar ai',real=True)
T=formula([ar+I*ai,0,0,0])
r2=ar*ar+ai*ai
same(s.trace(T*T),7524+648*(r2+ar))
same(T.det(),11232-6480*r2-4752*ar)
same(J(T),66408-1728*r2)
# Exact full-state controls; neither formula nor spectral invariant used to
# calculate direct receiver probability.
controls={
 'idle': [1,0,0,0],
 'partial': [1/rt(2),1/rt(2),0,0],
 'optimal': [0,1,0,0],
 'phase_flip': [-1,0,0,0],
 'phase_complex_silent': [R(4,9)+I*rt(65)/9,0,0,0],
 'population_lost_gamma': [0,0,1,0],
 'population_lost_delta': [0,0,0,1],
 'complex_retention': [3*I/5,R(4,5),0,0],
 'complex_general': [R(1,2),I/2,-R(1,2),I/2],
}
results={}
matrices={}
for name,v in controls.items():
    V=extension(v)
    out=clean(V*rho*V.H)
    T=110*ptr(out)
    same(T,formula(v))
    same(s.trace(T),110)
    same(s.trace(out*out),s.trace(rho*rho))
    p=s.simplify(s.trace(F*out))
    rr=s.simplify(s.sympify(v[0])*s.conjugate(s.sympify(v[0])))
    same(p,(1-rr)/55)
    j=J(T)
    if T[0,0]==9:
        same(p,(j-64680)/(1728*55))
    if p==0:
        same(j,64680)
    # Simultaneous coordinate permutation and rephasing; no quadrature supplied.
    P=s.Matrix([[0,0,1],[1,0,0],[0,I,0]])
    same(J(clean(P*T*P.H)),j)
    matrices[name]=T
    results[name]={'p':str(p),'z_population':str(T[0,0]/110),'h':str(s.simplify(abs(T[0,1])/6)),
                   'trace_T_squared':str(s.simplify(s.trace(T*T))),'det_T':str(T.det()),'J':str(j)}
# Optimal and phase flip: same magnitude and populations but different spectrum.
assert results['optimal']['h']==results['phase_flip']['h']
same(matrices['optimal'].diagonal(),matrices['phase_flip'].diagonal())
assert J(matrices['optimal'])!=J(matrices['phase_flip'])
# Full spectral collision outside retention: all characteristic coefficients.
same(s.Matrix(matrices['population_lost_gamma'].charpoly().all_coeffs()),
     s.Matrix(matrices['phase_complex_silent'].charpoly().all_coeffs()))
assert results['population_lost_gamma']['p']!='0' and J(matrices['population_lost_gamma'])==64680
# Uncalibrated identity: even the entire pointer is identical to idle.
T0=110*ptr(rho)
same(T0,matrices['idle'])
same(s.trace(F*rho),R(1,11))
print(json.dumps({'sympy':s.__version__,'D':str(D),'controls':results,
 'uncalibrated_identity_p':str(s.trace(F*rho)),
 'isospectral_characteristic_coefficients':[str(c) for c in matrices['population_lost_gamma'].charpoly().all_coeffs()]},
 sort_keys=True,indent=2))
