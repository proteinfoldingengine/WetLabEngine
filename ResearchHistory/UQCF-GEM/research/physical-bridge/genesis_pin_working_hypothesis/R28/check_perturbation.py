"""Two non-universal perturbation examples, using the verified §5.5 matrices."""
from pathlib import Path
from hashlib import sha1
import runpy
from sympy import symbols, sin, cos, simplify, sqrt, Rational, eye
src = Path(__file__).resolve().parent / 'complete_receiver_phase.py'
buf = src.read_bytes()
assert sha1(b'blob %d\0'%len(buf)+buf).hexdigest() == '3505138302d4ae2aa0899c393d65398df16af4b1'
env = runpy.run_path(str(src))
K,old,W,V,D,T,tr,eq,p,z,x,u = (env[name] for name in ('K','old','W','V','D','T','tr','eq','p','z','x','u'))
e,t=symbols('eps theta', real=True)
# In the mixture T can be extended from the span of the two inputs to a unitary.
# D is supported on that span, so all extensions give the same contrast.
B = (1-e)*old(W*D*W.H) + e*old(T*D*T.H)
gap=simplify(tr(K[1]*B*K[1].H))
assert gap == Rational(7,16)*e
print('K1 mixture gap:', gap)
# The last phase in the pinned loop is i. A real z,x rotation on the old qutrit
# keeps the pointer fixed and mixes the previously undetectable block.
L = V*W
eq(L.H*L,eye(9))
rot = cos(t/2)*(p(z)+p(x)) + sin(t/2)*(x*z.H-z*x.H) + p(u)
eq(rot.H*rot,eye(3))
R = old(L*D*L.H)
tilt = simplify(tr(K[0]*rot*R*rot.H*K[0].H))
print('K0 tilt gap:',tilt)
assert simplify(tilt + 7*sqrt(22)*sin(t)/44)==0
# Negative control. Rotate the pointer instead of the old carrier. This can
# change the logical output while leaving every old-carrier output identical.
k, Q, C = (env[name] for name in ('k','Q','C'))
A = k(rot,eye(3))*L
eq(A.H*A,eye(9))
eq(old(A*D*A.H),R)
assert (A* C*Q - L*C*Q).diff(t).subs(t,0) != 0*C
for leg in K:
    eq(leg*R*leg.H,0*R)
print('Both example gaps and the silent pointer control verified')
