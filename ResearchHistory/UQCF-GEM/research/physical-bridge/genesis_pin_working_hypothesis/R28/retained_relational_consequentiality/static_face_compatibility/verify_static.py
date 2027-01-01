"""Independent 3D matrix calculation and controls. Python 3.9+, standard library."""
from fractions import Fraction as F
from itertools import product
from enumerate_words import states

V = ((1,1,1),(1,-1,-1),(-1,1,-1),(-1,-1,1))
I = (1,0,0,0,1,0,0,0,1)
J = range(4)


def outer(u):
    return tuple(x*y for x in u for y in u)


def mul(a,b):
    return tuple(a[i]*b[j]+a[i+1]*b[j+3]+a[i+2]*b[j+6]
                 for i in (0,3,6) for j in (0,1,2))


def dot(a,b):
    return sum(x*y for x,y in zip(a,b))


def tr(a):
    return a[0]+a[4]+a[8]


def det_plane(a):
    return (tr(a)**2-dot(a,a))//2


def psd(a):
    # Real symmetric 3x3 via every principal minor.
    k,l,m,j,n,p,r,s,t = a
    assert (l,m,p)==(j,r,s)
    return min(k,n,t,k*n-l*l,k*t-m*m,n*t-p*p,
               k*(n*t-p*p)-l*(l*t-p*m)+m*(l*p-m*n)) >= 0


def line(v,w):
    return tuple((v[i-2]*w[i-1]-v[i-1]*w[i-2])//2 for i in range(3))


Q = [tuple(3*x-y for x,y in zip(I,outer(v))) for v in V]
U2 = {(i,j):outer(line(V[i],V[j])) for i in J for j in J if i!=j}
assert all(tr(o)==2 for o in U2.values())


def step(a,j):
    return mul(mul(Q[j],a),Q[j])


def matrix(w):
    a = I
    for j in w:
        a = step(a,j)
    return a


def weights(a):
    p = [dot(q,a) for q in Q]
    assert min(p)>0 and sum(p)==8*tr(a)
    return p


def residual(a,i):
    z = weights(a)
    # Units 16*trace(a). Each intersection projector is U2/2.
    r = tuple(16*a[k]-sum(z[j]*U2[i,j][k] for j in J if i!=j) for k in range(9))
    assert r==tuple(12*x-tr(a)*q for x,q in zip(a,Q[i]))
    assert tr(r)==6*tr(a)
    return r


def controls():
    # Exact boundary from each plane along each intersection axis.
    for i,j in U2:
        u = U2[i,j]
        for num in (1,2,3,4):  # smaller plane eigenvalue num/8
            a = tuple(2*num*q+3*(8-2*num)*r for q,r in zip(Q[i],u))
            assert psd(residual(a,i)) == (num>=2)
        a = matrix((j,i))
        p = weights(a)
        assert F(dot(u,a),2*tr(a))==F(9,10)
        assert not psd(residual(a,i))
        forced = tuple(16*x-y for x,y in zip(a,residual(a,i)))
        for f,ok in ((F(47,100),True),(F(8,17),True),(F(48,100),False)):
            assert psd(tuple(16*x-f*y for x,y in zip(a,forced)))==ok
        # Max line projection in each face is attained by the normalized projection.
        high = F(0)
        proj = [step(u,l) for l in J]
        for l in J:
            assert dot(outer(V[l]),proj[l]) == 0
            h = F(dot(u,proj[l]),2*tr(proj[l]))
            assert h==F(dot(u,Q[l]),6)
            high += F(p[l],8*tr(a))*h
        assert high==F(73,90) and F(9,10)-high==F(4,45)
        native = tuple(map(sum,zip(*(step(a,l) for l in J))))
        assert F(9,10)-F(dot(u,native),2*tr(native))==F(5,36)
    print('12 ordered source pairs, 48 spectral tests, 36 scaled-weight controls passed')
    print('maximum possible line weight 73/90, actual unread weight 137/180')
    # The Gram identity is tested independently on all pairs through length 3.
    words = [w for n in range(4) for w in product(J,repeat=n)]
    mats = {w:matrix(w) for w in words}
    for u,v in product(words,repeat=2):
        assert tr(matrix(u+v))==dot(mats[u],mats[v[::-1]])
        assert tr(mats[u])==tr(mats[u[::-1]])
    print('reversal and overlap pairs',len(words)**2)
    # Skipping and ignoring an intermediate instrument give unequal predictions.
    assert F(sum(tr(matrix((0,j,0))) for j in J),3*24**3)==F(17,192)
    assert F(tr(matrix((0,0))),3*24**2)==F(18,192)


def compare():
    expected = {}
    for w,value in states():
        assert w not in expected
        expected[w] = value
    current = {():matrix((1,0))}
    count = 0
    for n in range(9):
        assert len(current)==4**n
        ok_words = set()
        for w in product(J,repeat=n):
            a = current[w]
            i = w[-1] if w else 0
            assert dot(a,outer(V[i]))==0 and psd(a)
            ok = psd(residual(a,i))
            assert expected.pop(w)==(tr(a),det_plane(a),ok)
            if ok:
                ok_words.add(w)
            count += 1
        if n==2:
            assert ok_words=={(2,3),(3,2)}
        print('length', n, 'compatible words', len(ok_words))
        if n<8:
            current={w+(j,):step(a,j) for w,a in current.items() for j in J}
    assert not expected and count==87381
    print('distinct word identities, traces, determinants and decomposition decisions',count)


if __name__ == '__main__':
    controls()
    compare()
