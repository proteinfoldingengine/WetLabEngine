"""Exact controls for the fully oriented quartet. Run python3 verify.py."""
import itertools as it
import sympy as s

assert __debug__
I, R = s.I, s.Rational
E, F, O = s.eye(2), s.eye(4), s.zeros(2)
X = s.Matrix([[0,1],[1,0]])
Y = s.Matrix([[0,-I],[I,0]])
Z = s.diag(1,-1)
D = s.diag(E,-E)
P, Q = (F+D)/2, (F-D)/2
A = [X,Y,Z,-(2*X+3*Y+6*Z)/7]
S = [s.diag(v,-v) for v in A]
K = s.kronecker_product(X,Y)
T = s.Matrix([[R(3,5),0,R(4,5),0],[0,I,0,0],[-R(4,5),0,R(3,5),0],[0,0,0,1]])
assert T*T.H == F and T*D != D*T
def jordan(a,b):
    return (a*b+b*a)/2
def theta(a):
    return K*a.T*K.H
def mix(t,a):
    return ((1+t)*a+(1-t)*theta(a))/2
def damp(z,a):
    return P*a*P+Q*a*Q+z*P*a*Q+s.conjugate(z)*Q*a*P
def clean(a):
    return a.applyfunc(s.simplify)
def psd(a):
    assert a.is_hermitian
    return all(x >= 0 for x in a.eigenvals())
def distance2(a,b):
    return s.simplify(sum(abs(r)*n for r,n in (a-b).eigenvals().items())**2)
def perms(states):
    dist = {(a,b):distance2(u,v) for a,u in enumerate(states)
            for b,v in enumerate(states)}
    return [pi for pi in it.permutations(range(len(states))) if
            all(d >= dist[pi[i],pi[j]] for (i,j),d in dist.items())]
def kernel(eqs,mat):
    M,_=s.linear_eq_to_matrix(eqs,list(mat))
    return M.nullspace()
# Direct block positivity test, no physical ancilla.
L = S[0]+I*S[1]
C = I*(S[0]*S[1]-S[1]*S[0])/2
assert C == -D*S[2]
def block(phi):
    return phi(F).row_join(phi(L)).col_join(phi(L.H).row_join(phi(L.H*L)))
assert psd(block(lambda a:a))
assert K*K.H == F and theta(D)==-D and all(theta(a)==a for a in S)
M = s.Matrix(4,4,s.symbols('m:16'))
eqs=[s.trace(M)]
for v in S[:3]:
    eqs += list(jordan(v,jordan(v,M))-M)
ns=kernel(eqs,M)
assert len(ns)==1 and s.Matrix.hstack(ns[0],s.Matrix(list(D))).rank()==1
print('traceless simultaneous Jordan-square fixed space: span(D)')
for p,q in [(R(3,4),R(1,4)),(R(1,2),R(1,2))]:
    B = [s.diag(p*v,-q*v) for v in A]
    rho = [(F+b)/4 for b in B]
    assert all(r.is_positive_definite and r.trace()==1 for r in rho)
    assert sum((a*r for a,r in zip([2,3,6,7],rho)),s.zeros(4))/18 == F/4
    assert perms(rho)==[tuple(range(4))]
    assert len(perms(rho[:3]))==6
    assert perms([T*r*T.H for r in rho])==[tuple(range(4))]
    for a,b in it.combinations(range(4),2):
        assert s.simplify(distance2(rho[a],rho[b])-
               (p+q)**2*(2-s.trace(A[a]*A[b]))/4)==0
    assert B[0]**2 == ((p*p+q*q)*F+(p*p-q*q)*D)/2
    assert (len(kernel(eqs+list((p*p-q*q)*M),M))==1)==(p==q)
    assert all((theta(r)==r)==(p==q) for r in rho)
    if p==q:
        for t in [-1,-R(1,3),0,R(3,5),1]:
            def phi(a): return mix(t,a)
            assert all(phi(r)==r for r in rho)
            assert phi(D)==t*D and phi(C)==t*C
            assert all(phi(D*v)==t*D*v for v in S)
            assert phi(P)==(F+t*D)/2 and psd(phi(P))
            assert phi(L.H*L)-phi(L.H)*phi(L)==2*(t-1)*C
            assert psd(block(phi))==(t==1)
            assert theta(theta(L))==L and theta(theta(P))==P
            assert distance2(phi(P/2),phi(Q/2))==4*t*t
        assert not psd(mix(R(6,5),P))
    print('p,q',p,q,'24 permutations -> identity only; leaf-only 6; transpose fixes quartet',p==q)
# Direct span test for forced images and the transpose endpoint.
# On matrix units stacked columnwise, J_H = (I tensor H + H^T tensor I)/2.
for p,q in [(3,1),(1,1)]:
    def J(v):
        return (s.kronecker_product(F,v)+s.kronecker_product(v.T,F))/2
    # Check the eight block-diagonal basis vectors.
    bs=[F]+S[:3]+[D]+[D*v for v in S[:3]]
    assert s.Matrix.hstack(*[s.Matrix(list(b)) for b in bs]).rank()==8
    if p!=q:
        B=[s.diag(p*v,-q*v) for v in A[:3]]
        derived=[F]+B+[B[0]**2]+[jordan(B[0]**2,b) for b in B]
        assert s.Matrix.hstack(*[s.Matrix(list(b)) for b in derived]).rank()==8
        for b in B:
            assert J(b)*s.Matrix(list(F.T))==s.Matrix(list(b.T))
    else:
        assert all(theta(b)==b for b in bs[:4])
        assert all(theta(b)==-b for b in bs[4:])
print('five balanced coefficients: ordered product and 2x2 block pass only t=1')
# Off-sector damping. Test a coherent projector outside the input family.
v=s.Matrix([1,0,1,0])
R0=v*v.H/2
for z in [0,R(1,2),I,(3+4*I)/5,1,R(6,5)]:
    assert all(damp(z,b)==b for b in bs)
    assert psd(damp(z,R0))==(abs(z)<=1)
    assert (clean(damp(s.conjugate(z),damp(z,R0)))==R0)==(abs(z)==1)
    if abs(z)<=1:
        c0=P+s.conjugate(z)*Q
        c1=s.sqrt(1-z*s.conjugate(z))*Q
        assert clean(c0.H*c0+c1.H*c1)==F
        assert clean(damp(z,R0)-c0*R0*c0.H-c1*R0*c1.H)==s.zeros(4)
print('phase, strict damping and invalid modulus controls passed')
