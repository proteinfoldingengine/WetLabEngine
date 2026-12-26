"""Coordinator corroboration of [267] signed review 7984147757; not independent peer review."""
import sympy as S
import contextlib,io
with contextlib.redirect_stdout(io.StringIO()):
    import actual_prior_floor as a
Q=S.Rational
# Construct row vectors independently at rational-surd test points.
def row(x,u): return S.Matrix([x+u])
def mat(n):
    m=(14-5*n)/9; c=S.sqrt((9-5*n)/(14-10*n)); s=S.sqrt(5*(1-n)/(14-10*n)); t=2-S.sqrt(2-n); v=S.sqrt(2-m-t*t)
    return S.Matrix([[0,0,c*S.sqrt(m),0,0,S.I*s*S.sqrt(n)],[0,1,0,0,0,0],[t,0,v,0,0,0],[0,0,S.I*s*S.sqrt(m),0,0,c*S.sqrt(n)],[0,0,0,0,S.sqrt(2-n),0],[0,0,0,1,0,0]])
def eq(A,B): assert a.simp(A-B)==S.zeros(*A.shape) if isinstance(A,S.MatrixBase) else S.simplify(A-B)==0
for n,ratio in [(Q(1,841),Q(289,841)),(Q(1,25),Q(9,25)),(Q(1,4),(2-S.sqrt(7)/2)**2)]:
    M=mat(n); assert M.rank()==6
    eq(a.pull(M,a.G),S.eye(2))
    a.actual(M);a.harmonics(M)
    eq(a.diagnostic(M,a.B0),a.floor*ratio)
    eq(a.diagnostic(M,a.B1),a.floor*ratio)
    if n in (Q(1,841),Q(1,25)):
        M1=M.copy();M1[0,5]=M1[0,5]/S.I;M1[3,2]=-M1[3,2]/S.I
        eq(a.pull(M1,a.G),S.eye(2)); a.harmonics(M1)
        for B in (a.B0,a.B1):
            assert sum(S.simplify(a.response(M1,h,B)-a.response(a.I6,h,B))!=0 for h in a.H)==8
        eq(a.diagnostic(M1,a.B0),a.floor*ratio)
    if n in (Q(1,25),Q(1,4)):
        M2=M.copy();M2[4,4]=1
        eq(a.pull(M2,a.G),S.diag(1,(23+n)/24))
        eq(a.diagnostic(M2,a.B0),a.floor*ratio)
        assert S.simplify(a.response(M2,a.D,a.Bi)+S.sqrt(3)/2)>0
        assert sum(S.simplify(a.response(M2,h,a.B0)-a.response(a.I6,h,a.B0))!=0 for h in a.H)==(3 if n==Q(1,25) else 4)
print("Corroborated 3 full-rank points, 2 real-mixing rejections, 2 uncompensated row-4 rejections.")
print("n=1/841: ratio 289/841; J",a.floor*Q(289,841))
