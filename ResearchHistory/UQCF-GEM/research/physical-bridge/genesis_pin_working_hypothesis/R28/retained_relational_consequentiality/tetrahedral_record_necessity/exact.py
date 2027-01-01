"""Exact qutrit checks. Python 3.11+, SymPy. No random inputs or tolerances."""
from itertools import permutations, product
import sympy as s

I = s.eye(3)
J = range(4)
Q = s.Rational
k = Q(3,8)
N = [s.Matrix(v)*s.Matrix(v).T/3 for v in
     ((1,1,1),(1,-1,-1),(-1,1,-1),(-1,-1,1))]
P = [I-n for n in N]
z = (1+s.I*s.sqrt(15))/4
U = [p+z*n for p,n in zip(P,N)]
units = [I[:,a]*I[:,b].T for a,b in product(range(3), repeat=2)]


def col(M):
    return M.reshape(M.rows*M.cols,1)


def columns(ms):
    return s.Matrix.hstack(*(col(m) for m in ms))


def choi_term(a):
    return col(a)*col(a).H


def unread(x, ops):
    return sum((c*a*x*a.H for c,a in ops), s.zeros(3)).expand()


def label(x, ops):
    return [s.expand(c*s.trace(a*x*a.H)) for c,a in ops]


def gram(x):
    return s.Matrix(4,4,lambda i,j: k*s.trace(P[i]*x*P[j]))


def planes(t):
    return [(t*k,p) for p in P]+[((1-t)*k,n) for n in N]+[((1-t)*Q(1,2),I)]


def mean_support(ops):
    return sum(c*s.trace(a*a.H).expand()*a.rank()/3 for c,a in ops)


def check():
    assert sum(N,s.zeros(3)) == Q(4,3)*I
    assert all((u*u.H).expand()==I for u in U)
    native = [(k,p) for p in P]
    silent = [(Q(1,4),u) for u in U]
    assert unread(I/3,native)==I/3
    assert all(unread(x,native)==unread(x,silent)==unread(x,planes(0)) for x in units)
    assert unread(units[0],native)!=units[0]  # idle and invoked differ
    assert native[0][0]*P[0]*(I/3)*P[0] != unread(I/3,silent[:1])
    assert all((u.H*u/4).expand()==I/4 for u in U)
    assert all(label(x,silent)==[s.trace(x)/4]*4 for x in units)
    wrong = [(Q(1,4),p+s.I*n) for p,n in zip(P,N)]
    assert unread(units[0],wrong)!=unread(units[0],native)
    print('all nine matrix units: native, silent and line-plus-idle channels agree')
    print('negative controls: idle map, wrong phase and labelled equality rejected')

    linear = columns([a*b for a,b in product(P,repeat=2)])
    assert linear.rank()==9 and columns([gram(x) for x in units]).rank()==9
    # Linear maps K satisfying N_i K P_i = 0 for all i preserve the four planes.
    fixed = s.Matrix.vstack(*(columns([n*x*p for x in units]) for p,n in zip(P,N)))
    assert fixed.rank()==8 and fixed*col(I)==s.zeros(36,1)
    assert columns(P).rank()==4
    for j in J:
        assert columns([N[j]*a for a in P]).rank()==3
    print('product span 9, coherent Gram rank 9, plane-preserving operator dimension 1')

    matrices = P+N+[I]
    coeff = columns([choi_term(a) for a in matrices])
    target = k*sum((choi_term(p) for p in P),s.zeros(9))
    assert target.rank()==4 and (col(I).T*target*col(I))[0]==6
    assert coeff.rank()==8 and coeff.row_join(col(target)).rank()==8
    t = s.Symbol('t',real=True)
    assert (coeff*s.Matrix([a for a,_ in planes(t)])-col(target)).expand()==s.zeros(81,1)
    # The two distinct endpoints on this affine line span the entire solution.
    assert mean_support(native)==2 and mean_support(silent)==3
    assert mean_support(planes(t)).expand()==2
    assert any(c<0 for c,_ in planes(-1)) and any(c<0 for c,_ in planes(2))
    merged = k*(P[0]+P[1])
    assert merged.rank()==3 and s.trace(merged)/3==Q(1,2)
    assert 3*s.trace(merged)/3+2*Q(1,2)==Q(5,2)
    print('Choi rank 4, invariant 6, coefficient rank 8/9, equality family dimension 1')
    print('mean support: plane 2, line-plus-idle 2, uniform unitary 3, merge two planes 5/2')

    X = {(a,i):Q(9,10)*P[i]*P[a]*P[i] for a,i in permutations(J,2)}
    for (a,i),x in X.items():
        assert s.trace(x)==1 and x.rank()==2
        assert label(x,native)==[k if j==i else Q(41,120) if j==a else Q(17,120) for j in J]
        assert label(x,silent)==[Q(1,4)]*4
        assert unread(x,native)!=x
    for i,a,b in permutations(J,3):
        d = X[a,i]-X[b,i]
        g = gram(d)
        assert g.rank()==2 and g==g.H and s.trace(g)==0
        assert g**3==Q(35,225)*g
        assert all(sum(abs(y) for y in label(d,planes(f)))/2==Q(1,5)
                   for f in (0,Q(1,5),Q(1,2),Q(3,4),1))
        assert label(d,silent)==[0]*4
    print('12 directed histories and 24 ordered source pairs, five rank-minimal mixtures')
    print('native TV 1/5, uniform TV 0, coherent distance sqrt(35)/15')
    print('15 times Gram difference for histories (1,0) and (2,0)')
    print((15*gram(X[1,0]-X[2,0])).tolist())


if __name__=='__main__':
    check()
