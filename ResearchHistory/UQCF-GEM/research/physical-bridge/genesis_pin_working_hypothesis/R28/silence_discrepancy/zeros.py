"""Exact counterexample with correct off-diagonal entries and only forbidden diagonals."""
import sympy as s
if not __debug__:
    raise RuntimeError("Enable assertions.")
q=s.Rational
root=s.sqrt
a,b=q(9,14),q(5,14)
D=s.diag(a,b)
e=1/root(3)
tau=2*e*root(a*b)
r=root(a)*s.Matrix([[root(15),-1]])/4
t=root(b)*s.Matrix([[1,root(3)]])/2
u=s.Matrix([[-q(3,10),-q(1,20)]])
def clean(M):
    return M.applyfunc(s.radsimp).applyfunc(s.expand)
def eq(A,B):
    if isinstance(A,s.MatrixBase):
        assert clean(A-B)==s.zeros(*A.shape)
    else:
        assert s.simplify(A-B)==0
target=s.Matrix([[-q(1,4),0],[tau,q(1,4)]])
E=(e*r).col_join(t)
V=clean(E.T.inv()*(u.T*r-target.T))
G=clean(u.T*u+V.T*V)
gap=s.simplify(1-G.trace())
c=s.simplify((u*V[0,:].T)[0])
Q=clean(24*D-22*(r.T*r+t.T*t)-G-s.diag(gap,0))
det=s.simplify(Q.det())
eq(r*r.T,s.Matrix([[a]]))
eq(t*t.T,s.Matrix([[b]]))
eq(r.T*u-V.T*E,target)
eq(s.I*s.diag(1,-s.I)*target*s.diag(1,s.I),s.Matrix([[-s.I/4,0],[tau,s.I/4]]))
eq(Q.trace(),1)
# SymPy's algebraic comparison is checked also by rational interval bounds below.
def interval(expr):
    if expr.is_Rational:
        return expr,expr
    if expr.is_Pow and expr.exp==q(1,2) and expr.base.is_Integer and expr.base>0:
        from math import isqrt
        N=10**12
        w=isqrt(int(expr.base)*N*N)
        return q(w,N),q(w+1,N)
    if expr.is_Add:
        pairs=[interval(z) for z in expr.args]
        return sum(i for i,j in pairs),sum(j for i,j in pairs)
    if expr.is_Mul:
        lo,hi=1,1
        for z in expr.args:
            L,H=interval(z)
            all4=(lo*L,lo*H,hi*L,hi*H)
            lo,hi=min(all4),max(all4)
        return lo,hi
    raise TypeError(expr)
def between(w,L,H):
    lo,hi=interval(s.expand(s.radsimp(w)))
    assert q(L,1000)<lo<=hi<q(H,1000), (lo,hi,w)
between(gap,42,43)
between(c,11,12)
between(det,58,59)
assert q(42,1000)>2*q(12,1000) and q(59,1000)<a*b
# Real filler e2 in first column of U and V.
g,h=s.symbols('g h',real=True)
xi=(root(g-2*h)+root(g+2*h))/2
zeta=(root(g-2*h)-root(g+2*h))/2
eq(xi**2+zeta**2,g)
eq(xi*zeta,-h)
print("Both off-diagonal entries exact, diagonal errors -i/4, +i/4.")
print("Filler budget (0.042,0.043), cross (0.011,0.012), det Q (0.058,0.059).")
print("All [276] conditions except the two signed diagonal zeros follow.")
