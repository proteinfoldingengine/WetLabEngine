"""Exact fixed analytic controls for the sharp two-error meter bias."""
import sympy as S

Q = S.Rational
I = S.eye(2)
C = S.Matrix([[0, Q(1, 2)], [Q(1, 2), 1]])
D = S.Matrix([[-1, -Q(1, 2)], [-Q(1, 2), 0]])


def require(test, description):
    if not test:
        raise ValueError(description)


def eq(a, b):
    if isinstance(a, S.MatrixBase):
        return all(S.simplify(x) == 0 for x in a - b)
    return S.simplify(a - b) == 0


def point(e, f):
    h = S.sqrt(min((1-e)*f, e*(1-f)))
    if e*f == 0:
        return S.S.Zero
    x = (f-e)*(1-e-f)/(2*(e+f))
    return min(max(x, -h), h)


def factors(g):
    a, x, d = g[0, 0], g[0, 1], g[1, 1]
    if a == 0:
        require(x == 0, "vanishing pivot")
        return S.diag(0, S.sqrt(d))
    return S.Matrix([[S.sqrt(a), x/S.sqrt(a)],
                     [0, S.sqrt(S.simplify(d-abs(x)**2/a))]])


def sign_operator(t):
    eigenvalues = list(t.eigenvals())
    result = S.zeros(2)
    for u in eigenvalues:
        projection = I
        for v in eigenvalues:
            if v != u:
                projection = projection*(t-v*I)/(u-v)
        result += S.sign(u)*projection
    return result.applyfunc(S.simplify)


def witness(e, f, z):
    g = S.Matrix([[1-e, z], [S.conjugate(z), f]])
    a, b = factors(g), factors(I-g)
    require(eq(a.H*a + b.H*b, I), "global isometry")
    a = a.col_join(S.zeros(2))
    b = S.zeros(2).col_join(b)
    ya = sign_operator((a*C*a.H)[:2, :2])
    yb = sign_operator((b*D*b.H)[2:, 2:])
    y = S.diag(ya, yb)
    require(eq(y.H, y) and eq(y**3, y), "Hermitian contraction")
    j = S.ones(2)/2
    zg = S.diag(1, -1)
    k = S.trace(y*(a*j*a.H-b*j*b.H))
    d = S.trace(y*(a*zg*a.H+b*zg*b.H))/2
    return S.simplify(k-d)


def radius(e, f, z):
    x, y = S.re(z), S.im(z)
    return (S.sqrt(f*(1+f-e+2*x)-y*y)
            + S.sqrt(e*(1+e-f-2*x)-y*y))


cases = [("symmetric", Q(9,100), Q(9,100), 0),
         ("interior", Q(1,16), Q(3,4), Q(33,416)),
         ("clipped", Q(1,100), Q(3,4), Q(1,20)),
         ("one zero", 0, Q(1,2), 0),
         ("perfect", 0, 0, 0),
         ("flip", 1, 1, 0)]
for name, e, f, opt in cases:
    e, f, opt = map(S.sympify, (e, f, opt))
    require(eq(point(e,f),opt), "optimizer")
    r = radius(e,f,S.sympify(opt))
    require(eq(witness(e,f,opt),r), "physical contraction saturates")
    require(eq(witness(f,e,-opt),r), "relabeled saturation")
    print(name, opt, S.simplify(r))

e, f, z = Q(1,5), Q(1,4), S.I/10
a = radius(e,f,z)
require(eq(witness(e,f,z),a) and a < radius(e,f,S.S.Zero),
        "complex component lowers fixed-real-coordinate cap")
print("complex Gram:", a)

e = Q(9,100)
k = Q(4,5)*(1-2*e)
old = 2*e + 2*S.sqrt(e*(1-e))
sharp = 2*S.sqrt(e)
require(k < old and eq(k-sharp,Q(7,125)), "nonvacuous receiver floor")
print("rotated control:", k, sharp, k-sharp, "old floor 0")

# A fixed joint coherent-probe state with V=3/5, K=4/5 while the
# original input is routed into an orthogonal hidden port.
t = S.Matrix([1,0,0,0])+S.Matrix([0,0,Q(3,5),Q(4,5)])
rho = t*t.H/2
require(eq(S.trace(rho[:2,:2]),Q(1,2)) and eq(S.trace(rho[2:,2:]),Q(1,2)),
        "global-only routing has balanced source errors")
require(radius(Q(1,2),Q(1,2),S.S.Zero) >= Q(4,5),"silent alternative allowed")
print("global-only routing remains unexcluded; constant success remains required")
