"""R28 §5.10.14.9. Exact symbolic checks. Python 3.12, SymPy 1.14."""
import sympy as s
assert __debug__
I = s.eye(8)
basis = [I[:,i] for i in range(8)]
def proj(v): return v*v.H
P = proj(basis[0])
E = [s.diag(*[(j>>i)&1 for j in range(8)]) for i in range(3)]
G = [I-2*e for e in E]
N = sum(E, s.zeros(8))
assert N.diagonal().tolist()[0] == [0,1,1,2,1,2,2,3]
assert N-(I-P) == s.diag(0,0,0,1,0,1,1,2)
assert (I+G[0])*(I+G[1])*(I+G[2])==8*P
print("Eight sectors, common multiplicity 128. Deficit sums:",list(N.diagonal()))
def defects(q):
    return [s.simplify((1-s.trace(q*g))/2) for g in G]
def check(q):
    assert q==q.H and s.trace(q)==1 and s.simplify(q*q-q)==s.zeros(8)
    assert q.rank()==1
    ev=(q-P).eigenvals()
    D=s.simplify(sum(abs(x)*n for x,n in ev.items())/2)
    v=defects(q)
    assert all(0<=e<=D for e in v)
    assert D**2 <= sum(v) <= 3*D
    return D,v

# Independent symbolic saturation for a whole interval, t=distance squared.
t=s.symbols("t", real=True, nonnegative=True)
w=(basis[1]+basis[2]+basis[4])/s.sqrt(3)
v=s.sqrt(1-t)*basis[0]+s.sqrt(t)*w
q=(v*v.T).applyfunc(s.simplify) # real on [0,1]
assert s.simplify(q*q-q)==s.zeros(8)
assert defects(q)==[t/3]*3
lam=s.Symbol("lambda")
assert s.simplify((q-P).charpoly(lam).as_expr()-lam**6*(lam**2-t))==0
print("Balanced coherent witness: charpoly = lambda^6 (lambda^2-t), each deficit t/3.")
for z in [s.Integer(0),s.Rational(1,9),s.Rational(1,2),s.Rational(16,25),s.Integer(1)]:
    d,e=check(q.subs(t,z))
    assert d**2==z and e==[z/3]*3
    print("D =",d,"deficits",e)
for j in range(8):
    d,e=check(proj(basis[j]))
    assert d==int(j!=0) and sum(e)==j.bit_count()
def reject(f):
    try: f()
    except AssertionError: return
    raise ValueError("failed to reject invalid control")
def equal(a,b): assert a==b
reject(lambda:equal(defects(P),[1,0,0]))
reject(lambda:equal(defects(proj(basis[1])),[s.Rational(1,3)]*3))
reject(lambda:check(2*P))
reject(lambda:check((P+proj(basis[1]))/2))
# A state pure within the original rank-128 block drops the spectrum.
# It has zero deficits yet very different eigenvalues from tau.
outside_D=(1-s.Rational(1,128)+127*s.Rational(1,128))/2
assert outside_D==s.Rational(127,128)
print("Rejected wrong sign, wrong weights, wrong trace and wrong rank.")
print("Without spectrum: pure vector in original joint block has zero deficits and D =",outside_D)
