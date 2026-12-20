"""Exact R27 exclusion certificates. SymPy, assertions enabled."""
import contextlib,io
import sympy as s
if not __debug__: raise RuntimeError("Enable assertions")
with contextlib.redirect_stdout(io.StringIO()):
    from derived_consistency import X,S,K,I,R,D_t,u,t,r0,tr
def bracket(t0):
    return D_t.subs(t,t0)
def value(z,M):
    return s.simplify((z.H*M*z)[0])
def leading(M):
    return [s.factor(M[:i,:i].det()) for i in (1,2,3)]
z=s.Matrix([1,0,(-46+I)/s.sqrt(2117)])
H=S+I*K/2
Q=bracket(R(1,2))
assert H.det()>0
assert value(z,Q)==0
negative=value(z,X)
assert negative==2*r0-92/s.sqrt(2117)<0
assert s.simplify(value(z,X+u*Q)-negative)==0
assert value(z.conjugate(),X)==negative
print('Same negative quadratic value at every completion coefficient:',negative,s.N(negative,10))
for name,M in [('real part',Q.applyfunc(s.re)),('imaginary part times i',I*Q.applyfunc(s.im))]:
    val=value(z,M)
    assert val!=0
    print(name,val)
assert value(z.conjugate(),Q)!=0
norm=value(z,H.inv())
assert norm>0
print('Unit physical ray and unit trace signed expression:',s.N(negative/(norm*tr),10))
for sign in (1,-1):
    M=X+sign*R(3,4770)*bracket(sign)
    assert min(leading(M))>0
    assert sign*value(z,bracket(sign))>0
    print("Reference parameter",sign,"leading minors",leading(M),"bracket on certificate",value(z,bracket(sign)))
# At 3/5, the same X is already excluded for every u.
for t0 in (R(1,2),R(3,5)):
    T=X+u*bracket(t0)
    best=3*t0/(69**2+9*t0**2)
    det=T.extract([0,2],[0,2]).det()
    assert s.diff(det,u).subs(u,best)==0 and s.diff(det,u,2)<0
    assert det.subs(u,best)<0
    print("Maximum 02 determinant at",t0,det.subs(u,best))
# No vector with real coordinates in the original frame can certify exclusion.
real_restriction=s.expand(H*(X+R(1,1000)*Q)*H).applyfunc(s.re)
assert min(leading(real_restriction))>0
print('Primal real restriction at u=1/1000: positive minors',leading(real_restriction))
# Saturation bound for a perturbation around the signed example.
epsilon= -negative/2
assert value(z,X+epsilon*s.eye(3))==0
print('Dual coefficient identity perturbation threshold for this certificate:',s.N(epsilon,10))
print('PASS')
