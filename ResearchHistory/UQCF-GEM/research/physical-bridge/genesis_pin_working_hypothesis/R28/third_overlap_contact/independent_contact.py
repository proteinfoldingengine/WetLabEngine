"""Recheck exact segment geometry using full Gram traces and LDL elimination."""
from mpmath import iv
from verify import terms
from contact import CANDIDATES


def inner(z):
    return sum(w.real*w.real + w.imag*w.imag for w in z)


def endpoint(B, g):
    return iv.matrix([
        [B[i,j] if i < 4 and j < 4 else
         g[i] if i < 4 else
         iv.mpc(g[j].real,-g[j].imag) if j < 4 else 1
         for j in range(5)] for i in range(5)
    ])


def sum_diagonal(G):
    return sum(G[i,i].real for i in range(5))


def family(g, keep, t):
    q = CANDIDATES[keep]
    raw = [iv.mpc(iv.mpf(q[i])/100000 + (t if i == 0 else 0),
                  iv.mpf(q[i+3])/100000) for i in range(3)]
    first, second = [raw[i] * iv.sqrt(inner([g[0],g[1]]) / inner(raw[:2])) for i in range(2)]
    move = 5 - keep
    phase = raw[2] * abs(g[move]) / abs(raw[2])
    return [first, second, g[keep] if keep == 2 else phase, g[keep] if keep == 3 else phase]


def pivots(G):
    M = iv.matrix(G)
    for col in range(5):
        d = M[col,col].real
        yield d
        assert d > 0
        for i in range(col+1,5):
            for j in range(col+1,5):
                M[i,j] -= M[i,col]*M[col,j]/d


def contains_zero(x):
    return x.a <= 0 <= x.b


iv.dps = 65
B,g,_,_ = terms(iv)
B0=iv.matrix(B)
B0[2,3], B0[3,2] = iv.mpc(1,8)/9, iv.mpc(1,-8)/9
G0 = endpoint(B0,list(g))
q0,c0 = sum_diagonal(G0**2), sum_diagonal(G0**3)
perm = [3,1,0,4,2]
gauge = [iv.mpc(1),iv.j,iv.mpc(-1),-iv.j,iv.j]
for keep in (2,3):
    corners=[]
    for sign in (-1,1):
        C = endpoint(B,family(g,keep,iv.mpf(sign)/1000))
        K = iv.matrix([[gauge[i]*C[perm[i],perm[j]]/gauge[j] for j in range(5)]
                       for i in range(5)])
        assert contains_zero(sum_diagonal(K**2) - q0)
        assert sign*(sum_diagonal(K**3) - c0) > iv.mpf(3)/10000
        assert all(p>0 for p in pivots(K))
        corners.append(K)
    for j in range(-50,50):
        I = iv.mpf([j,j+1])/50000
        C = endpoint(B,family(g,keep,I))
        assert all(p>0 for p in pivots(C))
    # Sign and modulus corruption are decisively rejected.
    assert sum_diagonal(corners[0]**3)-c0 < 0
    bot = family(g,keep,iv.mpf(0))
    bot[5-keep] *= iv.mpf(99)/100
    assert sum_diagonal(endpoint(B,bot)**2)-q0 < -iv.mpf(1)/1000
    print(f"PASS full 5x5 interval LDL, exact endpoint trace brackets and gauge control for fixed anchor {keep}")
