"""Coordinator cross-check. Exact independent linear test on all 256 map entries.
The linear system bounds the image on A. It does not impose cone positivity.
Run python3 check_jordan.py with SymPy and assertions enabled.
"""
import sympy as s
I = s.I
x = s.Matrix([[0,1],[1,0]])
y = s.Matrix([[0,-I],[I,0]])
z = s.diag(1,-1)
h = -(2*x+3*y+6*z)/7
eye = s.eye(4)
# Order coordinates by Pauli first, sector second (opposite to frozen packet).
def vec(m):
    return s.Matrix(list(m))
def basis(j):
    e = s.zeros(4)
    e[j//4,j%4] = 1
    return e
units = [basis(j) for j in range(16)]
algebra = [j for j in range(16) if (j//4)%2 == (j%4)%2]
assert len(algebra)==8
def jordan(b):
    return s.Matrix.hstack(*(vec(b*m+m*b) for m in units))
for p,q in [(3,1),(1,1)]:
    # Labels scaled by four or two. Nonzero scale leaves intertwining unchanged.
    b=[s.kronecker_product(a,s.diag(p,-q)) for a in (x,y,z,h)]
    # Delta is the complex-linear difference Phi-id on the 16-dimensional space.
    d=s.Matrix(16,16,s.symbols('d:256'))
    eqs=list(d*vec(eye))+list(vec(eye).T*d)
    for v in b:
        j=jordan(v)
        eqs.extend(d*vec(v))
        eqs.extend(d*j-j*d)
    mat,_=s.linear_eq_to_matrix(eqs,list(d))
    null=mat.nullspace()
    assert null
    restricted=s.Matrix.hstack(*(vec(s.Matrix(16,16,list(v))[:,algebra]) for v in null))
    rank=restricted.rank()
    comm=I*(b[0]*b[1]-b[1]*b[0])
    effect=s.Matrix.hstack(*(s.Matrix(16,16,list(v))*vec(comm) for v in null))
    assert effect.rank()==rank==(1 if p==q else 0)
    assert all(restricted*v==s.zeros(128,1) for v in effect.nullspace())
    print('ratio',p,q,'dimension of linear freedom on A',rank,'after fixing commutator 0')
