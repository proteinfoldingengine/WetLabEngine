"""R27 shared invariant spaces. Exact checks, using only SymPy."""
import contextlib,io
import itertools as it
import sympy as s
with contextlib.redirect_stdout(io.StringIO()):
    from intrinsic_planes import X,plane,R,N,b,c,M,floor
pairs=[[(0,i),tuple(k for k in (1,2,3) if i!=k)] for i in (1,2,3)]
choices=list(it.combinations(range(3),2))
def equations(mats):
    I=s.eye(mats[0].rows)
    return s.Matrix.vstack(*[s.kronecker_product(A,I)-s.kronecker_product(I,A.T) for A in mats])
def clean(A):
    return A.applyfunc(s.simplify)
def exact_rank(A):
    return A.applyfunc(s.expand).rank()
planes=[[plane(X[:,list(e)]) for e in edges] for edges in pairs]
comm=[clean(P*Q-Q*P) for P,Q in planes]
leak=[]
for i,D in enumerate(comm):
    L=plane(D.nullspace()[0])
    for j in range(3):
        if i==j:continue
        vals=[s.simplify((L*P*(s.eye(3)-L)*P).trace()) for P in planes[j]]
        assert vals[0]==vals[1]>0
        leak.extend(vals)
        print('Active plane',i+1,'tested by pairing',j+1,'squared norms',*vals,flush=True)
assert min(leak)==R(1648320,77035729)
for i,j in choices:
    assert exact_rank(equations(planes[i]+planes[j]))==8
    assert exact_rank(equations([comm[i],comm[j]]))==8
print('Rank 3 archived case: each pair of pairings has scalar commutant, even for the two commutators alone.',flush=True)
# Rank four. Use the ray basis whose metric is the positive real Gram
# from intrinsic_planes. Reduce in the quadratic extensions modulo a prime.
for p in s.primerange(101,2000):
    if any((N-v)%p==0 for v in (3844,b,c)):continue
    y,z=s.sqrt_mod(b,p),s.sqrt_mod(c,p)
    if y is not None and z is not None:break
else:raise AssertionError
G=s.Matrix([[72,62,y,z],[62,72,z,y],[y,z,72,62],[z,y,62,72]])
assert G.det()%p!=0
def modular_plane(e):
    F=s.eye(4)[:,list(e)]
    return (F*(F.T*G*F).inv_mod(p)*F.T*G)%p
from sympy.polys.matrices import DomainMatrix
for i,j in choices:
    V=equations([modular_plane(e) for e in pairs[i]+pairs[j]])
    assert DomainMatrix.from_Matrix(V).convert_to(s.GF(p)).rank()==15
print('Rank 4 real Gram: all three commutant systems have rank 15 modulo',p,'roots',y,z)
# Conservative analytic all-six bound in occupied rank three.
h=(1-R(c,N))*floor
bound=h*(1-R(b,N))/32
assert bound<2*h/27 and 32*bound/h<R(c,N)
print('Rank 3 all-six squared operator norm lower bound',bound)
print('PASS')
