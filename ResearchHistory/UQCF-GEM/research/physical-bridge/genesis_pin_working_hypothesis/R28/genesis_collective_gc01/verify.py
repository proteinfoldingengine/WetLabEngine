"""GENESIS-COLLECTIVE GC01. Run python3 verify.py with SymPy 1.14.0."""
from itertools import combinations, permutations, product
from sympy import Matrix, Rational as Q, eye, ones, sqrt, simplify, zeros
if not __debug__:
    raise RuntimeError("Assertions must be enabled")


def triple(a, b, c):
    mid = 1-a*a-b*b-c*c
    lo, hi = mid-2*a*b*c, mid+2*a*b*c
    return lo, hi, ('impossible' if hi < 0 else 3 if lo > 0 else 2)


for s, expected in [('1/3 1/3 1/3',3), ('1/2 1/2 1/2',2),
                    ('1/5 1/3 2/5',3), ('3/5 7/10 4/5',2),
                    ('9/10 4/5 1/10','impossible')]:
    abc = list(map(Q, s.split()))
    result = triple(*abc)
    assert result[2] == expected and all(triple(*p)==result for p in permutations(abc))
    print(s, result)
assert triple(*([Q(1,3)]*3))[0]/(1-Q(1,9)) == Q(2,3)


def table(n, entries):
    m = eye(n)
    for (i,j),v in zip(combinations(range(n),2),entries,strict=True):
        m[i,j] = m[j,i] = v
    return m


def qubit(B):
    return B.is_positive_semidefinite and B.rank() <= 3


L, H = Q(53,100), Q(56,100)
assert 1-2*(1-2*L**2)>0 and 1+3*(2*H**2-1)<0
assert 1-L-3*(H-L)>0 and 1-3*L<0
for edges in product([L,H],repeat=6):
    M = table(4,edges)
    B = 2*M.multiply_elementwise(M)-ones(4)
    assert M.is_positive_definite and sum(2*eye(4)-M)<0 and sum(B)<0
    for ids in combinations(range(4),3):
        assert qubit(B.extract(ids,ids))
print('4 rays: 64 box corners, 256 deletions passed')
assert qubit((4*eye(4)-ones(4))/3)
assert not qubit(eye(4))
# Algebraic weights. For fifth roots z != 1, z+z^-1 solves x^2+x-1=0.
s = (1+sqrt(Q(7,15)))/2
t = sqrt(s*s-Q(8,15))
p,q,r = (s+t)/2,1-s,(s-t)/2
assert all(v.is_positive for v in [p,q,r])
assert simplify(p+q+r)==1 and simplify(p*r)==simplify(q*(p+r))==Q(2,15)
for x in [(-1+sqrt(5))/2,(-1-sqrt(5))/2]:
    assert simplify(p*p+q*q+r*r+q*(p+r)*x+p*r*(x*x-2))==Q(1,3)
B = (4*eye(5)-ones(5))/3
assert sum(B)==-Q(5,3) and not qubit(B)
for k in range(1,5):
    for ids in combinations(range(5),k):
        assert qubit(B.extract(ids,ids))
assert -Q(5,3)+40*Q(1,24)==0
print('5 rays: both root classes, all 30 proper nonempty subsets passed')
# No single completion realizes every four at rank <=2:
# the explicit realization has every three independent (Vandermonde).
print('PASS')
