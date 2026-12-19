"""Exact R27 local access checks. Python 3, SymPy, assertions enabled."""
if not __debug__:
    raise RuntimeError("Run without -O")
import contextlib
import io
import sympy as s
with contextlib.redirect_stdout(io.StringIO()):
    from writer_strength import S,A,B,Id,check_zero,original

R,I,rt = s.Rational,s.I,s.sqrt
def sector(start,ops):
    slots = [s.zeros(3) for _ in range(9)]
    for i,f in enumerate(ops):
        slots[start+i] = f*rt(R(3,len(ops)))
    return s.Matrix.vstack(*slots)

J = [sector(0,S),sector(1,A),sector(4,B)]
L = s.Matrix.hstack(*J)
check_zero(L.H*L-s.eye(9))
def lift(q):
    return sum((q[i]*J[i] for i in range(3)),s.zeros(27,3))
def outer(w):
    return w*w.H
def ptr(Y):
    return sum((Y[i:i+3,i:i+3] for i in range(0,27,3)),s.zeros(3))
def norm(w):
    return s.simplify((w.H*w)[0])
def apply(w,X):
    return ptr(w*X*w.H)
E = s.eye(3)
e = E[:,0]
t = (rt(3)*E[:,1]+rt(5)*E[:,2])/rt(8)
p = (rt(8)*e+t)/3
v = (e-rt(8)*t)/3
assert norm(p)==norm(v)==1 and (p.H*v)[0]==0
P = outer(lift(p))
Q = s.eye(27)-P
scalar = s.diag(s.eye(3),s.zeros(24))
ops = [P,scalar*Q,(s.eye(27)-scalar)*Q]
check_zero(sum((outer(d.H) for d in ops),s.zeros(27))-s.eye(27))
W = [lift(original[:,j]/rt(72)) for j in range(4)]
check_zero(W[0]-lift(p))
# Products of three independent range projectors span nine operators.
cols = original[:,:3]
assert s.simplify(cols.det()*s.conjugate(cols.det())) == 7680
projs = [outer(cols[:,i])/72 for i in range(3)]
assert s.Matrix.hstack(*[(a*b).reshape(9,1) for a in projs for b in projs]).rank()==9
print("Occupied dimension 9, generated algebra dimension 9, logical commutant dimension 9.")

# Common unitary across all four arms, preserving every flagged branch map.
U = P-Q
check_zero(U.H*U-s.eye(27))
for d,sign in zip(ops,[1,-1,-1]):
    check_zero(d*U-sign*d)
for w in W:
    for y in W:
        check_zero((U*w).H*U*y-w.H*y)
X = s.diag(1,-1,0)
rates=[]
for w in [W[1],U*W[1]]:
    out = apply(w,X)
    rate = s.simplify(out[0,0])
    check_zero(out-rate*X)
    rates.append(abs(rate))
assert rates[0]==R(7,8) and rates[1]!=rates[0]
print("All four arms: common reflection, identical flagged maps. Arm B pointer distances",rates)

# Distinguish the preparations themselves at one fixed logical input.
rho = s.diag(1,0,0)
check_zero(apply(W[0],rho)-apply(W[1],rho))
check_zero(apply(U*W[0],rho)-apply(U*W[1],rho)-R(961,2592)*(rho-Id/3))
print("Pointer A vs B, same input: 0 and 961/3888.")
# A single prepared arm. The phase variable ranges over the whole unit circle.
c,h = s.symbols("c h",real=True)
z = c+I*h
def circle(expr):
    return s.simplify(s.expand(expr).subs(h**2,1-c**2))
def test(M):
    assert all(circle(x)==0 for x in M)
w = lift((rt(8)*p+z*v)/3)
k = 16*(1-c)/9
test(w.H*w-Id)
ref = lift(e)
for d,prob in zip(ops,[R(8,9),R(1,81),R(8,81)]):
    test(d*w-(1 if d==P else z)*d*ref)
    test((d*w).H*(d*w)-prob*Id)
for i in range(3):
    for j in range(3):
        M = E[:,i]*E[:,j].T
        test(apply(w,M)-(1-k/8)*M-k*M.trace()*Id/24)
        after = sum((apply(d*ref,M) for d in ops),s.zeros(3))
        check_zero(after-R(7,9)*M-R(2,27)*M.trace()*Id)
print("All nine matrix units: pre-test retention (7+2c)/9, post-test retention 7/9.")
print("Flag probabilities 8/9, 1/81, 8/81. All three stock strengths attainable.")
for val in [1,R(5,3),R(847,1048)]:
    assert -1<1-R(9,16)*val<1
    print("k",val,"cosine",1-R(9,16)*val,"retention",1-val/s.Integer(8))
print("PASS")
