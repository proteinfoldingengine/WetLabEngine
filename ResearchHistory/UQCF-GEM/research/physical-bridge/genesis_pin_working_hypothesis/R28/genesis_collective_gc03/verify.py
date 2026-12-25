"""GC03. Exact identities and finite tests, Python 3 + SymPy. Run with assertions."""
from itertools import product
from math import gcd
from sympy import S, Matrix, eye, sqrt, symbols, simplify, diff
if not __debug__:
    raise RuntimeError("enable assertions")

# Missing edge, forced collision and lift
a = 1/sqrt(3)
v = Matrix([-a]*3)
assert v.dot(v) == 1
for i in range(3):
    w = v.copy()
    w[i] *= -1
    assert w != v and w.dot(w)==1
    assert all(w[j]==v[j] for j in range(3) if j!=i)
r = (1-a)/(1+a)
assert 0 < r < 1 and simplify(r*(1+a)-(1-a))==0
print("Twin lift and three deletion reflections PASS")

c,x,y,h,k = symbols("c x y h k",real=True)
# Equal spokes S.Half. Rim fidelity of the three-component lift
A = (1 + 2*sqrt((S.Half-x)*(S.Half-y)))/2
F = A**2 + x*y + 2*c*A*sqrt(x*y)
# Use positive square-root branches at y=x, 0<x<S.Half.
def diag(expr):
    return simplify(expr.subs(y,x).subs(sqrt(x**2),x).subs(
        sqrt((S.Half-x)**2),S.Half-x).subs(abs(2*x-1),1-2*x))
assert simplify(diag(F)-(1-2*x*(1-x)*(1-c)))==0
X=(1-sqrt(-c/(1-c)))/2
assert simplify(1-2*X*(1-X)*(1-c)-S.Half)==0
# Half the derivative on the diagonal is either endpoint derivative by symmetry
assert simplify(diff(diag(F),x)/2+(1-2*x)*(1-c))==0
B=h**2+(1-h**2)*c
assert simplify(B.subs(h**2,-c/(1-c)))==0
assert simplify(diff(B,h)/2-h*(1-c))==0
print("Two lift identities and endpoint derivatives PASS")
for n in range(4,16):
    D = eye(n)
    for i in range(n):
        D[i,(i+1)%n]=1
    closures=sum(sum(signs)%4==0 for signs in product([-1,1], repeat=n))
    assert D.det()==2*(n%2)
    assert bool(closures)==(n%2==0)
    if n%2:
        assert gcd(n,(n-1)//2)==1
        # Break rim at each vertex. Spoke inequalities separate coinciding
        # path directions after the perturbation in the proof.
        for j in range(n):
            path=[(j+i)%n for i in range(1,n)]
            assert len(set(path))==n-1 and j not in path
            assert all((b-a)%n==1 for a,b in zip(path,path[1:]))
    print(n, "rim edges, det",D.det(),"signed closures",closures)
print("PASS")
