"""Additional test without fixing the unread channel. Exact probabilities only."""
from itertools import product
from fractions import Fraction as F
import sympy as s

# A separate integer amplitude implementation. Q_i = 3 P_i.
I=(1,0,0,0,1,0,0,0,1)
V=((1,1,1),(1,-1,-1),(-1,1,-1),(-1,-1,1))
Q=[tuple(3*I[k]-v[k//3]*v[k%3] for k in range(9)) for v in V]


def mul(a,b):
    return tuple(a[i]*b[j]+a[i+1]*b[j+3]+a[i+2]*b[j+6]
                 for i in (0,3,6) for j in range(3))


def main():
    words=[w for n in range(6) for w in product(range(4),repeat=n)]
    amp={():I}
    for w in words[1:]:
        amp[w]=mul(Q[w[-1]],amp[w[:-1]])
    p={w:F(sum(x*x for x in a),3*24**len(w)) for w,a in amp.items()}
    assert len(p)==1365 and min(p.values())>0
    for w in words[:341]:
        assert sum(p[w+(i,)] for i in range(4))==p[w]
    small=words[:21]
    h=s.Matrix([[p[u+v] for u in small] for v in small])
    assert h.rank()==6
    assert all(p[(i,)]==F(1,4) for i in range(4))
    for i in range(4):
        tagged=s.Matrix([[p[u+(i,)+v] for u in small] for v in small])
        assert tagged.rank()==3
        assert h[:,small.index((i,i))]==s.Rational(3,8)*h[:,small.index((i,))]
    # Contrast: a rank-one operation as a superoperator can still output a full-rank state.
    # Resetting the carrier to the uniform state on outcome i has that property.
    a=s.eye(3).reshape(9,1)
    reset=a*a.T/12
    assert reset.rank()==1 and (reset*a).reshape(3,3).rank()==3
    print('extended table 1365 words, 1024 of length 5')
    print('concatenation rank 6, all four inserted-label ranks 3, repeat relations exact')
    print('reset control: linear-map rank 1, uniform conditional state rank 3')


if __name__=='__main__':
    main()
