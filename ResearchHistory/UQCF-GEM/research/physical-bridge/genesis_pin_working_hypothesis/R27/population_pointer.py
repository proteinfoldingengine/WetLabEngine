"""Reduced logical channel. Symbolic checks on all nine matrix units."""
if not __debug__:
    raise RuntimeError("Run with assertions enabled")
import contextlib
import io
import sympy as s
with contextlib.redirect_stdout(io.StringIO()):
    from writer_strength import S,A,B,Id,check_zero
a,b,k = s.symbols("a b k",real=True)
def sector(ops,X):
    return sum((f*X*f.H for f in ops),s.zeros(3))*3/len(ops)
alpha = 1-a-s.Rational(6,5)*b
beta = -a/2+3*b/10
gamma = a/2+3*b/10
lam_plus = 1-3*a/2-9*b/10
lam_minus = 1-a/2-3*b/2
assert s.expand(alpha+beta-lam_plus)==s.expand(alpha-beta-lam_minus)==0
for i in range(3):
    for j in range(3):
        X = Id[:,i]*Id[:,j].T
        Phi = (1-a-b)*sector(S,X)+a*sector(A,X)+b*sector(B,X)
        check_zero(Phi-alpha*X-beta*X.T-gamma*s.trace(X)*Id)
        original = Phi.subs({a:k/24,b:5*k/72})
        check_zero(original-(1-k/8)*X-k*s.trace(X)*Id/24)
assert s.expand(alpha+beta+3*gamma)==1
assert s.Matrix([lam_plus,lam_minus]).jacobian([a,b]).det()==s.Rational(9,5)
assert s.solve([lam_plus-s.Rational(7,8),lam_minus-s.Rational(7,8)],[a,b]) == {
    a:s.Rational(1,24),b:s.Rational(5,72)}
for val in [1,s.Rational(5,3),s.Rational(847,1048)]:
    print("k",val,"pointer distinguishability factor",1-val/s.Integer(8))
print("All nine units, normalization and response inversion passed.")
