"""Exact algebraic checks and a separate 70-digit fixture. No randomness."""
from fractions import Fraction as Q
from itertools import combinations
import mpmath as mp
import sympy as sp


def exact_checks():
    x, br, bi = sp.symbols("x br bi", real=True)
    d = 8 * (1 - x)
    norm = br**2 + bi**2
    tangent = bi + 8 * br
    crossing = bi + 8 * x * br
    step = -2 * tangent / (d * norm)
    u, v = step * bi, 1 + step * br
    assert sp.factor((1+d*u)**2 + (8*x+d*v)**2 - 65) == 0
    assert sp.factor(br*u-bi*(v-1)) == 0
    assert sp.factor(1-u*u-v*v + 4*tangent*crossing/(d*d*norm)) == 0

    # Conservative bounds consume the signed ref301 a0, b0, x boxes.
    # H>=1, H-T<-1/2, T<=2, 0<delta=lkU(a0-b0)<7/300.
    assert Q(8, 9)*(1-2*Q(142, 1000)) > 0
    correction = Q(7, 300)*(8*Q(142, 1000)-1)
    assert -Q(8, 9)*Q(12, 100)/2 + correction < 0

    # The only variable edge in the Gram matrix is G[a,b].
    a_re, a_im, old_re, old_im = sp.symbols("ar ai or oi", real=True)
    weights = sp.symbols("wa0:3")
    other = sp.symbols("wb0:3")
    def triangles(real, imag):
        ab = real + sp.I*imag
        return sum(ab*other[j]*weights[j] + sp.conjugate(ab*other[j]*weights[j])
                   for j in range(3))
    b = sum(other[j]*weights[j] for j in range(3))
    change = triangles(a_re, a_im) - triangles(old_re, old_im)
    want = b*((a_re-old_re)+sp.I*(a_im-old_im))
    assert sp.expand(change-want-sp.conjugate(want)) == 0

    # Determinant of the residual Gram and the kinematic fourth-moment sign.
    z = sp.symbols("z")
    assert sp.det(sp.Matrix([[1, z], [sp.conjugate(z), 1]])) == 1-z*sp.conjugate(z)
    p1, p2, p3, e4, f4 = sp.symbols("p1 p2 p3 e4 f4")
    e2 = (p1*p1-p2)/2
    e3 = (p3-p1*p2+e2*p1)/3
    fourth = lambda c: p1*p3-e2*p2+e3*p1-4*c
    assert sp.expand(fourth(0)-fourth(e4)) == 4*e4
    print("PASS exact line/circle intersection, strict rank-four bounds, cubic dependence and Newton identities")


def fixture():
    mp.mp.dps = 70
    unit = mp.j
    l, k = mp.mpf(1)/3, mp.sqrt(8)/3
    p, q = mp.mpf(1)/12 + 2*mp.sqrt(2)/9, mp.mpf(1)/4
    s, t = mp.sqrt(1-p*p), mp.sqrt(1-q*q)
    c, d = l*p/(k*s), l*q/(k*t)
    r, R = q/(k*s), p/(k*t)
    J = c*c+d*d
    F = (J+r*r-R*R)/(2*J)
    G = mp.sqrt(r*r/J-F*F)
    alpha = -c+(F-unit*G)*(c+unit*d)
    beta = unit*alpha
    x = abs(alpha)**2
    D = 8*(1-x)
    H, T, U = 1+p*p+q*q, s*s+t*t, p*s+q*t
    B = l*l*H+l*k*U*(alpha+mp.conj(beta))+k*k*T*alpha*mp.conj(beta)
    step = -2*(B.imag+8*B.real)/(D*abs(B)**2)
    collision = unit+step*unit*mp.conj(B)
    reflected = -unit*(1+8*unit*x)/(1-8*unit*x)

    def rays(z):
        residual = 1-abs(z)**2
        if residual < -mp.mpf("1e-64"):
            raise ValueError("residual Gram is not positive")
        return mp.matrix([
            [1,p,q,l,l],
            [0,s,t,k*alpha,k*beta],
            [0,0,0,k*mp.sqrt(1-x),k*mp.sqrt(1-x)*z],
            [0,0,0,0,k*mp.sqrt(1-x)*mp.sqrt(max(0,residual))]
        ])

    def close(a,b):
        assert abs(a-b) < mp.mpf("1e-60"), (a,b)

    def moments(V):
        S = V*V.H
        S2 = S*S
        return [sum(M[j,j] for j in range(M.rows))
                for M in [S,S2,S2*S,S2*S2]]

    A, C, T3 = (rays(z) for z in [unit,collision,reflected])
    ag, cg, tg = (V.H*V for V in [A,C,T3])
    for j in range(5):
        for n in range(5):
            close(abs(ag[j,n])**2,abs(cg[j,n])**2)
            close(abs(ag[j,n])**2,abs(tg[j,n])**2)
    am, cm, tm = (moments(V) for V in [A,C,T3])
    for n in range(3):
        close(am[n],cm[n])
    assert am[2].real-tm[2].real > mp.mpf(3)/20
    assert abs(collision) < 1
    e4 = k**4*(1-x)**2*(1-abs(collision)**2)*(s*s+t*t+(p*t-q*s)**2)
    close(mp.det(C*C.H),e4)
    close(am[3]-cm[3],4*e4)
    close(mp.det(A*A.H),0)
    close(mp.det(T3*T3.H),0)
    assert e4 > 0
    # Remove either outer anchor: every entry of the remaining Gram agrees.
    for removed in (3,4):
        keep = [j for j in range(5) if j != removed]
        for j in keep:
            for n in keep:
                close(ag[j,n],cg[j,n])
    # Permutation, rephasing, common unitary coordinate permutation, conjugation, identity.
    perm = [3,1,4,0,2]
    phase = [unit,-1,-unit,1,1]
    V = mp.matrix([[C[3-i,perm[j]]*phase[j] for j in range(5)] for i in range(4)])
    for transformed in (V,C.conjugate(),mp.eye(4)*C):
        for actual, expected in zip(moments(transformed),cm):
            close(actual,expected)
    try:
        rays(2*unit)
    except ValueError:
        pass
    else:
        raise AssertionError("nonpositive residual accepted")
    print("PASS 70-digit direct Gram, all ten fidelities, anchor removal, rank and invariance controls")
    print("collision zeta =", mp.nstr(collision,18))
    print("aligned and rank-four cubic =", mp.nstr(am[2].real,18))
    print("aligned minus rank-four fourth =", mp.nstr((am[3]-cm[3]).real,18))


if __name__ == "__main__":
    exact_checks()
    fixture()
