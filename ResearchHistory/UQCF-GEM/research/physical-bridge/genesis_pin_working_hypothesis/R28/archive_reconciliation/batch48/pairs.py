"""Exact branch, purity and normalization controls for the fixed-label comparison."""
from itertools import combinations, product
import json
import sympy as s

Q = s.Rational
I = s.I
checks = 0

def check(expr):
    global checks
    if not expr:
        raise AssertionError(expr)
    checks += 1

def equal(a,b):
    if isinstance(a, s.MatrixBase):
        check((a-b).applyfunc(s.simplify).is_zero_matrix is True)
    else:
        check(s.simplify(a-b) == 0)

pairs = list(combinations(range(3),2))
def audit(matrices, law, targets):
    equal(sum(matrices, s.zeros(3)), s.eye(3))
    for m,p in zip(matrices,law,strict=True):
        equal(m,m.H)
        equal(m.diagonal(), s.Matrix([[p]*3]))
        for ids in pairs+[(0,1,2)]:
            check(s.simplify(m.extract(ids,ids).det())>=0)
    for (i,j),target in zip(pairs,targets,strict=True):
        diff=s.zeros(3)
        diff[i,j]=diff[j,i]=1
        blocks=[m.multiply_elementwise(diff) for m in matrices]
        equal(sum(blocks,s.zeros(3)),s.zeros(3))
        distance=0
        for block in blocks:
            equal(block.trace(),0)
            # Half the trace norm of the two-dimensional traceless block.
            v=s.sqrt(s.simplify((block*block).trace()/2))
            equal(s.simplify(v**2),s.simplify(abs(block[i,j])**2))
            distance+=v
        equal(distance,target)

a,b=Q(99,300),Q(67,300)
law=[a,b,b,b]
u=[99,-67,-16+I*s.sqrt(4233),-16-I*s.sqrt(4233)]
for pair in pairs:
    for scale in [0,Q(1,2),1]:
        mats=[p*s.eye(3) for p in law]
        i,j=pair
        for h,v in zip(mats,u):
            h[i,j]=v*scale/s.Integer(300)
            h[j,i]=s.conjugate(h[i,j])
        audit(mats,law,[scale if z==pair else 0 for z in pairs])

omega=(-1+I*s.sqrt(3))/2
U=s.Matrix([[1,1,1],[1,omega,omega.conjugate()],[1,omega.conjugate(),omega]])/s.sqrt(3)
equal(U.H*U,s.eye(3))
cyclic=s.Matrix([[0,1,0],[0,0,1],[1,0,0]])
equal(U*cyclic*U.H,s.diag(1,omega.conjugate(),omega))
rows=[[297,0,0],[0,201,0],[0,0,201],[3,99,99]]
common=[(U*s.diag(*row)*U.H/300).applyfunc(s.simplify) for row in rows]
audit(common,law,[Q(53,60)]*3)
signs=[s.Matrix([1,x,y]) for x,y in product([-1,1],repeat=2)]
audit([v*v.H/4 for v in signs],[Q(1,4)]*4,[1]*3)
# All other branches are allowed to have arbitrary rank.
eps=Q(1,150)
x=(Q(1,3)-a+4*eps/3)/b
equal(x,Q(11,201))
cap=Q(4,67)
check(0<x<cap<Q(1,2))
limit=1/(6*b)
equal(limit,Q(50,67))
product_floor=limit*(1-cap-limit)
equal(product_floor,Q(650,67**2))
coherence_cap=2*cap*(1-cap)
equal(coherence_cap,Q(504,67**2))
upper=1-2*(product_floor-coherence_cap)
lower=Q(1,3)+Q(2,3)*((b-eps)/b)**2
equal(upper,1-Q(292,67**2))
equal(lower,1-Q(176,67**2))
check(upper<lower)
# In a two-label example the largest radius sets the shorter closing length.
equal(2*(1-Q(3,4)),Q(1,2))
print(json.dumps(dict(exact_checks=checks,law=list(map(str,law)),single_pair_maximum=1,
    common_witness='53/60',common_strict_upper_bound=str(1-eps),
    impossible_purity_floor=str(lower),incompatible_purity_ceiling=str(upper),
    uniform_four_label_control=1),indent=2))
