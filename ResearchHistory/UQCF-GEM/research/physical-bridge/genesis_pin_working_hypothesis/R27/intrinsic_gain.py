"""Exact R27 intrinsic contrast checks. Run with SymPy and assertions enabled."""
import contextlib
import io
import sympy as s
if not __debug__:
    raise RuntimeError('Enable assertions')
with contextlib.redirect_stdout(io.StringIO()):
    from private_gaps import K,a,b,S,D,L,Id,f,g,n,zero,score,P
    from intersection_branches import B,V
    from plane_visibility import T,x,y
    from scale_free import T4,J,f4,g4,n4,m4,Xboth,roots

d,p=s.symbols('d p',real=True)
H=p*D-d*L
v=(p-a*d)*g-b*d*n
r2=p**2-2*a*p*d+d**2
assert s.expand((v.H*v)[0]-r2)==0 and zero(H-K*S(f,v))
assert zero(H**3-K**2*r2*H)
assert s.simplify((H*H).trace()-2*K**2*r2)==0 and H.det()==0
assert all(s.simplify(score(Q,f*f.H)-s.Rational(1,2))!=0 for Q in P)
print('Rank-two identity, normalization and seven-ray exclusion PASS')
# H has two simple nonzero eigenrays. Reversal of either indexed gap
# preserves their unordered pair. The expressions are symbolic in d,p.
assert zero((-p)*D-d*(-L)+H) and zero(p*(-D)-(-d)*L+H)
R=s.sqrt(r2)
q=[(f+sign*v/R)/s.sqrt(2) for sign in (1,-1)]
for t,u in zip((1,-1),q):
    assert zero(H*u-t*K*R*u)
assert zero(f.H*v) and s.simplify((f.H*f)[0]-(v.H*v)[0]/r2)==0
print('Symbolic eigenrays and reversal control PASS')
# The local kernel permits a common displacement of the two new scores.
F=V[:,:3]
Delta=s.simplify(F.H.inv()*T*F.inv())
assert s.simplify(Delta.trace())==0
assert all(s.simplify(score(Delta,Q))==0 for Q in P)
vv=(p+d)*B[:,0]+(p-d)*(B[:,2]-s.I*B[:,1])
assert zero(vv-s.sqrt(276)*v)
assert s.simplify((vv.H*Delta*vv)[0]-4*y*(p**2-d**2))==0
assert zero(f.H*Delta*f) and s.simplify(score(Delta,H))==0
print('Common shift of each ray score: y*(p^2-d^2)/(138*r2) PASS')
# Direct replay on the previous six-copy example, including both orientations.
Z=S(f4,g4)
X=(J/4+(Z+(1-10/a)*(Xboth-Z))/400)
Y=J/4+Xboth/400
gap=K/200
C=10*D-L
r=s.sqrt(101-20*a)
unit=C/(K*r)
Aplus=s.simplify((unit**2+unit)/2)
Aminus=s.simplify((unit**2-unit)/2)
for Q in (Aplus,Aminus):
    assert zero(Q*Q-Q) and Q.trace().simplify()==1 and zero(Q-Q.H)
assert zero(Aplus*Aminus)
for j in (0,1):
    for z in roots:
        W=T4**j*f4.row_join(g4).row_join(n4/2+s.sqrt(3)*z*m4/2)
        for state,q0,q1 in [(X,1,10),(Y,1,0)]:
            local=s.simplify(W.H*state*W)
            assert s.simplify(score(local,D)-(-1)**j*q0*gap)==0
            assert s.simplify(score(local,L)-(-1)**j*q1*gap)==0
            contrast=s.simplify(score(local,Aplus)-score(local,Aminus))
            assert s.simplify(contrast-(-1)**j*(10*q0-q1)*gap/(K*r))==0
ratio=s.simplify(10/(K*r))
assert s.simplify(ratio**2-s.Rational(86400,5789))==0
print('Six copies, old gap zero, new gap',s.N(ratio*gap,13))
print('New gap divided by surviving gap',s.N(ratio,13),'squared',ratio**2)
# In the archive witness p:d=10:1, the spectral pair lies outside the
# real-coordinate subgeometry. A nonorthogonal integer pair realizes the same line.
w4,w5,w6=[B[:,i] for i in range(3)]
for u in q:
    coeff=s.simplify(B.inv()*u.subs({p:10,d:1}))
    assert s.simplify(s.im(coeff[1]/coeff[0]))==-s.Rational(9,11)
z=11*w4+9*w6
def project(h):
    return h*h.H/(h.H*h)[0]
integer=project(z+64*w5)-project(z-64*w5)
assert zero(integer-s.Rational(9216,24109)*C)
print('Both spectral rays outside real projective frame. Earlier integer contrast proportional PASS')
print('PASS')
