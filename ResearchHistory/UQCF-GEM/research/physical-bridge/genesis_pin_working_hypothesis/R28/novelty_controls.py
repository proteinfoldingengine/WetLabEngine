"""LIT-R28-01. Algebraic cross-checks, not priority tests. Python 3 + SymPy."""
import sympy as s
from itertools import combinations
if not __debug__:
    raise RuntimeError("Enable assertions")
# Column incidences of labels 2,3,4 in the commuting control.
a=[{0,1},{0,2},{1,2},set()]
b=[{0,1,2},{0},{1},{2}]
for k in range(3):
    for subset in combinations(range(3),k):
        count=lambda L:sum(set(subset)<=S for S in L)
        assert count(a)==count(b)
assert all(len(x)%2==0 for x in a) and all(len(x)%2 for x in b)
assert [4+sum(bool(x) for x in L) for L in (a,b)]==[7,8]
print("Even/odd [2]-trade, occupied ranks 7 and 8 PASS")
# cq Choi condition equals the direct sum of exclusion-dual inequalities.
x,y,z=s.symbols('x y z',real=True)
H=s.Matrix([[x,z],[z,y]])
states=[s.diag(1,0),s.ones(2)/2,s.diag(0,1)]
assert s.diag(*states)-s.kronecker_product(s.eye(3),H)==s.diag(*(r-H for r in states))
print("Noncommuting cq Choi block identity PASS")
# Joint qubit observables, generic biased effects. Sign reflection by X.
X=s.Matrix([[0,1],[1,0]])
Z=s.diag(1,-1)
Y=s.I*X*Z
def effect(t,a,b,c): return (t*s.eye(2)+a*X+b*Y+c*Z)/2
t,a,b,c,k,d,e,f=s.symbols('t a b c k d e f',real=True)
E=effect(t,a,b,c)
F=effect(k,d,e,f)
# Simultaneous random conjugation and outcome relabelling retains X and Z.
group=[(s.eye(2),1,1),(X,1,-1),(Y,-1,-1),(Z,-1,1)]
def twirl(A,i):
    return sum((U*(A if sign[i]==1 else s.eye(2)-A)*U for U,*sign in group),s.zeros(2))/4
assert s.simplify(twirl(E,0)-effect(1,a,0,0))==s.zeros(2)
assert s.simplify(twirl(F,1)-effect(1,0,0,f))==s.zeros(2)
assert s.simplify((a*X+f*Z)**2-(a*a+f*f)*s.eye(2))==s.zeros(2)
print("Joint Pauli symmetrization keeps target components, unit disk PASS")
