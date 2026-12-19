"""Exact certificates for collective description rigidity. SymPy, assertions enabled."""
import sympy as s
import io,contextlib
with contextlib.redirect_stdout(io.StringIO()):
    from collective_identity import C,outer
if not __debug__: raise RuntimeError("Enable assertions")
I=s.I
n=s.eye(3)
def projector_cols(cols):
    # Real coordinates of Hermitian matrices.
    def coords(x):
        A=x*x.H/(x.H*x)[0]
        return s.Matrix(list(A.diagonal())+[part(s.expand(A[j,k])) for j,k in
                       [(0,1),(0,2),(1,2)] for part in (s.re,s.im)])
    return s.Matrix.hstack(*map(coords,cols))
# Any minimally dependent quartet after absorbing the dependence coefficients.
V=C[:,:4]
W=C[:,4:]
B=s.Matrix([[1,1,1],[1,-1,-1],[-1,1,-1],[-1,-1,1]])/2
assert V*B==W and B.T*B==n
assert B*B.T==s.eye(4)-s.ones(4)/4
assert V*V.T==W*W.T
assert outer.rank()==6 and outer[:,:4].rank()==4 and outer[:,4:].rank()==3
assert outer*s.Matrix([36]*4+[-10,-3,-131])==s.zeros(9,1)
print("Quartet identity exact. R27 projector rank 6, metric freedom 3.")
# Distinct two bases in a qutrit coefficient space.
omega=(-1+I*s.sqrt(3))/2
F=s.Matrix([[1,1,1],[1,omega,omega.conjugate()],[1,omega.conjugate(),omega]])/s.sqrt(3)
assert s.simplify(F*F.H)==n
A=s.Matrix([[0,1,-1],[1,0,0],[-1,0,0]])
t=s.symbols("t",real=True)
G=n+t*A
assert s.simplify((F.H*G*F).diagonal())==s.ones(1,3)
assert list(G.diagonal())==[1,1,1]
X=s.simplify(projector_cols(n.columnspace()+[F[:,j] for j in range(3)]))
assert X.rank()==5 and X*s.Matrix([1,1,1,-1,-1,-1])==s.zeros(9,1)
assert s.expand(A.charpoly().as_expr())==s.Symbol("lambda")**3-2*s.Symbol("lambda")
assert s.simplify((G/3).det()-(1-2*t**2)/27)==0
print("Two bases: ranks 3+3, joint projector rank 5, metric freedom 4.")
print("Unique shared state determinant",(G/3).det().factor())
# Tight two-ensemble boundary. Each unit ray is normalized from (1,x,y).
data=[(I,1),(0,-I),(-I,-1),(I,-I),(1,-I),(-I,0),(-I,1),(1,0),(0,I),(-I,-I)]
cols=[s.Matrix([1,x,y]) for x,y in data]
D=projector_cols(cols)
coef=s.Matrix([-3,-4,-6,3,6,4,-3,-4,4,3])
assert D.rank()==9 and D*coef==s.zeros(9,1)
for sign in [-1,1]:
    js=[j for j,x in enumerate(coef) if sign*x>0]
    assert len(js)==5 and sum(abs(coef[j]) for j in js)==20
    assert D[:,js].rank()==5 and s.Matrix.hstack(*(cols[j] for j in js)).rank()==3
print("Ten-ray control: 5+5, projector rank 9, metric freedom 0.")
print("Unique signed weights",list(coef/20))
print("PASS")
