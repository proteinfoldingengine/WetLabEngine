"""Exact checks for F16/Q02-R28-INTRINSIC-CONTEXT-DISTINCTION.
Run python3 verify.py without -O. No network or additional data.
seed.py is the unchanged input and operator solver from WetLabEngine #765.
"""
from hashlib import sha256
from itertools import combinations, permutations
from pathlib import Path

from sympy import I, Matrix, Rational as R, diag, eye, simplify, sqrt, trace

import seed as s

BASE = 'b3ea369104ac2faf27e890c6382c964562770635'
SEED = '956ae2852c20d7821b5df337e689b3b1bf21f145c8be3e8d89953c42499e1909'
L = (0, 1, 2, 3)
Z = diag(1, -1, 1, -1)
G = Matrix([[1,-R(1,3),-R(1,3),-R(3,5)],[-R(1,3),1,R(1,9),R(11,15)],
            [-R(1,3),R(1,9),1,-R(1,3)],[-R(3,5),R(11,15),-R(1,3),1]])
H = Matrix([[1,-R(3,5),-R(1,3),-R(1,3)],[-R(3,5),1,-R(1,3),R(11,15)],
            [-R(1,3),-R(1,3),1,R(1,9)],[-R(1,3),R(11,15),R(1,9),1]])
BITS = ((0,0), (1,0), (1,1), (0,1))


def scores(edges, order=L):
    # Local index d is the role and k is the missing label.
    return {(order[d], order[k]): sum(edges[min(d,i),max(d,i)] for i in L if i not in (d,k))
            for d in L for k in L if d != k}


def gram_scores(order, weight=R(3,4)):
    return scores({(i,j): 2025*(weight*G[order[i],order[j]]**2 +
                  (1-weight)*H[order[i],order[j]]**2) for i,j in s.EDGES}, order)


def spin(v):
    return s.reduce_matrix(v.H * Z * v)


def vec(m, b):
    a, z = 2*b, 2*b+1
    return Matrix([(m[a,z]+m[z,a])/2, (m[z,a]-m[a,z])/(2*I), m[a,a]]).applyfunc(simplify)


def matrix_data(faces):
    values, vectors = {}, {}
    for k, face in sorted(faces.items()):
        assert set(face) == set(L) - {k}
        S = {i: spin(v) for i,v in face.items()}
        for i,m in S.items():
            for b in (0,1):
                u = vec(m,b)
                assert u.dot(u) == 1
                vectors[k,i,b] = u
        for i,j in combinations(sorted(face),2):
            C = (S[i]*S[j]+S[j]*S[i])/2
            val = simplify(2025*trace(s.RHO*C*C))
            assert values.setdefault((i,j),val) == val
    assert len(values) == 6
    return values, scores(values), vectors


def cycle(order, b, vectors=None, uniform=False):
    # Compute via rational Gram entries and signed volumes, or from actual matrices.
    K = (G,H)[b].extract(order,order)
    c, = [d for d in L if all(K[d,i] < 0 for i in L if i != d)]
    assert order[c] == 0
    others = [i for i in L if i != c]
    result = []
    for i,j,k in (others, others[1:]+others[:1], others[2:]+others[:2]):
        if vectors is None:
            # In the unreflected templates det(0,1,2), det(0,2,3), det(0,3,1).
            signs = ((1,-1,1),(-1,1,1))[b]
            x,y = order[i],order[j]
            direction = {(1,2):signs[0], (2,3):signs[1], (3,1):signs[2]}
            sign = direction[x,y] if (x,y) in direction else -direction[y,x]
            if not uniform and BITS[order[k]][b]:
                sign = -sign
            triple = (c,i,j)
            volume = sign*sqrt(K.extract(triple,triple).det())
            a,h,f = K[c,i], K[c,j], K[i,j]
        else:
            u,v,w = (vectors[order[k],order[t],b] for t in (c,i,j))
            volume = Matrix.hstack(u,v,w).det()
            a,h,f = u.dot(v),u.dot(w),v.dot(w)
            assert (a,h,f) == (K[c,i],K[c,j],K[i,j])
        value = simplify((f-a*h+I*volume)/sqrt((1-a*a)*(1-h*h)))
        assert simplify(value*value.conjugate()) == 1
        result.append(value)
    assert simplify(result[0]*result[1]*result[2]) == (1 if uniform else -1)
    return result


def counts(faces):
    # Bloch vectors are exact keys for ordered first-row projectors.
    keys = {i:[set() for _ in range(5)] for i in L}
    for face in faces.values():
        for i,V in face.items():
            m = spin(V)
            u,v = (tuple(vec(m,b)) for b in (0,1))
            def ray(x):
                return frozenset((x, tuple(-a for a in x)))
            for group,key in zip(keys[i],(u,v,u+v,ray(u+v),(ray(u),ray(v)))):
                group.add(key)
    return [[len(keys[i][j]) for i in L] for j in range(5)]


def shift(face, right):
    assert s.equal(right*right.H,eye(4))
    out = {i:s.reduce_matrix(v*right) for i,v in face.items()}
    s.check_stationary(out)
    for i,j in combinations(sorted(face),2):
        assert s.equal(s.overlap(out,i,j),s.overlap(face,i,j))
    return out


def validate(rows, expected, base=BASE, n=12):
    assert n == len(rows) == len(dict(rows)) == 12 and base == BASE
    assert dict(rows) == expected


def reject(*args, **kwargs):
    try:
        validate(*args,**kwargs)
    except AssertionError:
        return
    raise AssertionError('bad data accepted')


def main():
    assert sha256(Path(s.__file__).read_bytes()).hexdigest() == SEED
    faces = {}
    for subset,(o,) in s.classify().items():
        face = s.make_face(subset,o)
        k, = set(L) - set(face)
        assert BITS[k] == o
        faces[k] = face
    assert set(faces) == set(L)
    for K in (G,H):
        assert K.rank() == 3 and all(K[i,j] != 0 for i,j in s.EDGES)
        assert all(K.extract(t,t).det() > 0 for t in combinations(L,3))
        assert sorted(2/(1-abs(K[0,i])) for i in (1,2,3)) == [3,3,5]
    values, actual, vectors = matrix_data(faces)
    assert [values[e] for e in s.EDGES] == [351,225,603,75,1089,175]
    assert len(set(actual.values())) == 12
    gaps = [(abs(actual[p]-actual[q]),p[0]==q[0]) for p,q in combinations(actual,2)]
    assert min(d for d,_ in gaps) == 26 and min(d for d,equal in gaps if equal) == 50
    print('2025 k by edge', sorted(values.items()))
    print('2025 L by (role, omitted)', sorted(actual.items()))
    print('Minimum overall and within role', R(26,2025), R(50,2025))
    native = {i:diag(*(s.normalized(s.frame(g[i])) for g in s.FRAMES)) for i in L}
    s.check_stationary(native)
    uniform = {k:{i:native[i] for i in L if i != k} for k in L}
    edges, control, plain = matrix_data(uniform)
    assert (edges,control) == (values,actual)
    assert all(row == [1]*4 for row in counts(uniform))
    assert s.solve(tuple(range(6)),(0,0)) is None
    equal_weight = gram_scores(L,R(1,2))
    assert len(set(equal_weight.values())) < 12
    print('Equal-weight distinct scores',len(set(equal_weight.values())))
    for order in permutations(L):
        assert gram_scores(order) == actual
        for b in (0,1):
            for vecs,unif in ((vectors,False),(plain,True)):
                expected = cycle(order,b,uniform=unif)
                direct = cycle(order,b,vecs,unif)
                assert all(simplify(x-y) == 0 for x,y in zip(expected,direct))
                if order == L:
                    print('Block', b, 'uniform' if unif else 'given', direct, 'product', 1 if unif else -1)
    print('24 simultaneous relabelings, including both traversal directions, passed')
    delta = (sqrt(29)-sqrt(5))/12
    assert 0 < delta < 1/sqrt(5)
    assert simplify(6*delta**2+sqrt(5)*delta-1) == 0
    print('Lower bound per block',delta)
    rows = sorted(actual.items())
    target = gram_scores(L)
    validate(rows,target)
    reject(rows[:-1],target)
    reject(rows + rows[:1],target)
    reject(rows[:-1] + rows[:1],target)
    reject([((4,1),rows[0][1])] + rows[1:],target)
    reject([(rows[0][0],rows[1][1])] + rows[1:],target)
    reject(rows,target,n=11)
    reject(rows,target,base='0'*40)
    print('Seven data/metadata mutations rejected')
    J = Matrix([[0,1],[-1,0]])
    erased = {k:shift(f,diag(*(J if bit else eye(2) for bit in BITS[k]))) for k,f in faces.items()}
    er = counts(erased)
    assert er[3] == [2]*4 and er[4] == [1]*4
    print('Order forgotten jointly and independently',er[3:])
    for d in L:
        ref = faces[d]
        atlas = {k:s.align(ref,f) if k != d else f for k,f in faces.items()}
        n = counts(atlas)
        assert all(row == [3 if i == d else 1 for i in L] for row in n[:4])
        print('Free role',d,'counts first/second/ordered pair/joint quotient',n[:4])
        same = {k:shift(f,f[d].H) if k != d else f for k,f in faces.items()}
        assert all(s.equal(f[d],eye(4)) for k,f in same.items() if k != d)
        k = next(k for k in L if k != d)
        changed = shift(same[k],diag(J,J))
        assert s.equal(spin(changed[d]),-Z)
    print('All four roles individually made identical, then reversed on one face')
    print('All exact checks passed')


if __name__ == '__main__':
    main()
