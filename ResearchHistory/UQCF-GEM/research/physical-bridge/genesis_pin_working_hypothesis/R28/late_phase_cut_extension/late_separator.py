"""An outward certificate for a phase cut separating the ref320 left branch from the tilted end."""
from fractions import Fraction
from mpmath import iv
from calibration import adjoint, conj, determinant, submatrix, target_value
from certify import block, c_original, displacements, dot, g_original, inverse, norm, square, wide

iv.dps = 55
M = iv.mpf
START = Fraction(7, 8)
STOP = Fraction(1)
SHAPE = [-915240, -1157440, -750050, -241990]


def interval(a, b=None):
    b = a if b is None else b
    left = M(a.numerator) / a.denominator
    right = M(b.numerator) / b.denominator
    return M([left.a, right.b])


def lower_bound(B, phase, v, shift, center):
    # For any Hermitian C approximating the inverse,
    # B^-1 >= 2C-CBC by a matrix square. Use its central value.
    ell, mu, eta = -M(13)/5, M(4)/3, M(1)/50
    B0, *_ = block(center)
    inv0 = inverse(iv, B0)
    C = iv.matrix(4)
    for i in range(4):
        C[i,i] = inv0[i,i].real.mid
        for j in range(i):
            C[i,j] = iv.mpc(inv0[i,j].real.mid, inv0[i,j].imag.mid)
            C[j,i] = conj(iv,C[i,j])
    J0 = B0 + mu * (2*C-C*B0*C)
    # Only the prescribed a-b entry changes. Center differences before multiplication.
    D = iv.matrix(4)
    D[2,3] = B[2,3]-B0[2,3]
    D[3,2] = conj(iv,D[2,3])
    change = D-mu*C*D*C
    J = J0+change
    H = J[:2,:2]+ell*iv.eye(2)
    Heta = H-eta*iv.eye(2)
    if not (Heta[0,0].real>0 and determinant(iv,Heta).real>0):
        return None
    a = iv.matrix([g_original[2]*phase,g_original[3]])
    H0 = J0[:2,:2]+ell*iv.eye(2)
    x = -inverse(iv,H0)*J0[:2,2:]*a
    k = iv.matrix([x[0],x[1],a[0],a[1]])
    Ck = C*k
    residual = H0*x+J0[:2,2:]*a-mu*(C[:2,2]*(D[2,3]*Ck[3])+C[:2,3]*(D[3,2]*Ck[2]))
    # Evaluate at a near-minimizer, then use eta lower curvature to bound correction.
    Ck = C*k
    linear = conj(iv,k[2])*k[3] - mu*conj(iv,Ck[2])*Ck[3] - conj(iv,g_original[2])*g_original[3]
    centered = dot(k,J0*k)+ell*(dot(x,x)-norm)-mu-dot(g_original,B0*g_original)
    return centered + 2*(linear*D[2,3]).real + v*(1-v)*shift - dot(residual,residual)/eta

def separation(v, center):
    B, P, pivot, rate, shift = block(v)
    if not (pivot > 0 and 1 - square(B[1, 2]) > 0 and rate > 0):
        return False
    # q=-1/2 gives the phase (3-4i)/5. The other forbidden point is -1.
    a, b = g_original[2], g_original[3]
    z = B[2, 3]
    antipode = 1 - square(z) - square(a) - square(b) - 2 * (z*b*conj(iv, a)).real
    if not antipode < -M(1) / 6:
        return False
    lb = lower_bound(B, iv.mpc(3, -4) / 5, v, shift, center)
    return lb is not None and lb > M(1) / 100


def valid_cover(leaves):
    cursor = START
    for a, b in sorted(leaves):
        if a != cursor or b <= a:
            return False
        cursor = b
    return cursor == STOP


def cover():
    todo = [(START, STOP, 0)]
    leaves = []
    while todo:
        a, b, depth = todo.pop()
        if separation(interval(a, b), interval((a+b)/2)):
            leaves.append((a, b))
        else:
            if depth >= 16:
                raise ValueError((a, b))
            mid = (a + b) / 2
            todo.extend([(mid, b, depth+1), (a, mid, depth+1)])
    assert valid_cover(leaves)
    assert not valid_cover(leaves[1:])
    assert not valid_cover(leaves + [leaves[0]])
    assert not valid_cover(leaves[1:] + [(START, STOP)])
    return len(leaves)


def point(v, raw, width, far):
    B, P, pivot, rate, shift = block(v)
    assert pivot > 0 and 1 - square(B[1, 2]) > 0 and rate > 0 and v > 0
    shape = [M(x)/1000000 for x in raw]
    low, high = 1-width, 1+width
    root = M([low.a, high.b])
    U = inverse(iv, P)

    def value(r):
        D = displacements(v, r, shape)
        T = v*(1-v)*r
        return shift + r * (2*dot(D,B*g_original)+T*dot(D,B*D))

    assert value(low) > 0 and value(high) < 0
    # Subdivide the bracket to avoid overestimation for the inherited large shift.
    for i in range(64):
        a = low + (high-low)*i/64
        b = low + (high-low)*(i+1)/64
        r = M([a.a, b.b])
        D, derivative, T = displacements(v, r, shape, True)
        assert 2*dot(derivative, B*(g_original+T*D)) < 0
        tail = (B[0:1,1:4]*U*D[1:4,0])[0]
        slack = -2*dot(c_original,D)-T*dot(D[1:4,0],U*D[1:4,0])
        slack -= (1-v)*r*square(D[0]-tail)/rate
        assert slack > 0
    q = shape[3]*v*(1-v)*root
    if far:
        assert q < -M(1)/2
    else:
        assert -M(1)/2 < q < 0


if __name__ == "__main__":
    print("PASS late phase barrier [7/8,1]; dyadic cover leaves:", cover())
    assert wide[-1][0] == 896
    point(interval(START), wide[-1][1], M(2)/100, True)
    point(interval(START), SHAPE, M(1)/1000, False)
    print("PASS two PD negative-phase witnesses at v=7/8 in distinct full-fiber path components")
    print("PASS inherited negative section cannot be continued to the tilted endpoint")
