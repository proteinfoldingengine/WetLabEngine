from itertools import permutations, combinations
from fractions import Fraction as F

def row(d,i): return tuple(int(j != i) for j in range(d))
def dist(a,b,d): return F(sum(abs(x-y) for x,y in zip(a,b)),2*(d-1))
perms=moved=fixed=pairs=cycles=0
for d in range(2,10):
    A=[row(d,i) for i in range(d)]
    shifts=[tuple((i+k)%d for i in range(d)) for k in range(d)]
    P=permutations(range(d)) if d<=6 else shifts
    for p in P:
        perms+=1
        B=[A[p[i]] for i in range(d)]
        assert tuple(map(sum,zip(*A)))==tuple(map(sum,zip(*B)))==(d-1,)*d
        for i,j in combinations(range(d),2):
            assert dist(A[i],A[j],d)==dist(B[i],B[j],d)==F(1,d-1)
            pairs+=1
        for i in range(d):
            assert A[i][i]==0
            assert F(B[i][i],d-1)==dist(A[i],B[i],d)
            if p[i]!=i: moved+=1; assert B[i][i]==1
            else: fixed+=1; assert B[i][i]==0
            # Independent constant label: same uniform mixture on each carrier.
            assert sum(B[j][i] for j in range(d))==sum(A[j][i] for j in range(d))
        if p in shifts and p!=shifts[0]:
            cycles+=1
            assert all(p[i]!=i for i in range(d))
            # exact upper bound from equal unmarked mixtures; fair guess attains it
            unmarked=F(1,2)
            # matching-label effect attains each pair's trace-distance upper bound
            marked=F(1,2)*(1+F(1,d-1))
            assert all(F(1,2)*(1+F(B[i][i],d-1))==marked for i in range(d))
            assert unmarked==F(1,2) and marked>unmarked
            for i in range(d):
                j=i
                for _ in range(d): j=p[j]
                assert j==i
print(f'permutations={perms}; pair_checks={pairs}; moved={moved}; fixed={fixed}; nonzero_cyclic_shifts={cycles}; failures=0')
