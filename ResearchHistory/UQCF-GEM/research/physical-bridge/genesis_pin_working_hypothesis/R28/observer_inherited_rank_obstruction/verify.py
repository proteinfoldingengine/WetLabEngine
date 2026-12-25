from sympy import eye, zeros
from math import gcd

# Exact branch products; no random samples or numerical tolerance.
for d in (3, 4, 9):
    E = [eye(d)[:, j] for j in range(d)]
    def P(v):
        return eye(d) - v*v.H/(v.H*v)[0]
    rays = [E[0]] + [E[j-1]+2*E[j] for j in range(1,d)]
    rays += [rays[0]+rays[-1], rays[0]]
    K = eye(d)
    ranks = []
    for v in rays:
        K = P(v)*K
        ranks.append(K.rank())
        assert K.rank() == d-1
        assert (K*K.H).rank() == d-1
        assert (v.H*K).is_zero_matrix
    K = eye(d)
    losses = []
    for v in E:
        K = P(v)*K
        losses.append(K.rank())
    assert losses == list(range(d-1,-1,-1))
    # Last zero branch has zero probability, not a normalized state.
    assert K == zeros(d)
    assert sum((P(v)/(d-1) for v in E), zeros(d))/d == eye(d)/d
    assert gcd(d,d-1) == 1
    for m in range(2,d):
        if d % m == 0:
            n = d//m
            assert (d-1)%m and (d-1)%n
    print(f'd={d}: generic {ranks}; orthogonal {losses}; idle and factor checks PASS')
print('All exact checks passed; finite controls, not a numerical proof of Haar almost-sure claim.')
