"""Symbolic reduction and direct Gram checks for the exact site-fidelity path."""
from itertools import combinations
import mpmath as mp
import sympy as sp


def identities():
    a, b, r, h, q = sp.symbols("s t rho eta g", real=True)
    block = sp.Matrix([[a*a*r,a*b*r-h],[a*b*r-h,b*b*r]])
    assert sp.expand(block.det()-h*(2*a*b*r-h)) == 0
    x, re, im = sp.symbols("x re im", real=True)
    numerator = (1-x)**2-re**2-(im-x)**2
    assert sp.expand(numerator-(1-re**2-im**2)+2*x*(1-im)) == 0
    X, Y, Q = sp.symbols("X Y Q", real=True)
    def cubic(g):
        mat = sp.Matrix([[1,g,X],[g,1,Y],[X,Y,1]])
        return sp.trace(mat**3)
    assert sp.expand(cubic(q)-cubic(q-h)-6*h*(2*q+X*Y-h)) == 0
    frac = sp.Rational
    assert ((frac(8,9)*frac(12,100)/2-frac(136,1000)*frac(7,300)) /
            (frac(8,9)*frac(142,1000)*2+frac(7,300))) > frac(1,6)
    assert frac(6,10)*(frac(165,100)-frac(1,10)) > frac(8,9)
    print("PASS exact determinant, trace and rational margin identities")


def fixture():
    mp.mp.dps = 70
    l, k = mp.mpf(1)/3, mp.sqrt(8)/3
    p, q = 1/mp.mpf(12)+2*mp.sqrt(2)/9, mp.mpf(1)/4
    s, t = mp.sqrt(1-p*p), mp.sqrt(1-q*q)
    c, d, r, R = l*p/(k*s), l*q/(k*t), q/(k*s), p/(k*t)
    j2 = c*c+d*d
    f = (j2+r*r-R*R)/(2*j2)
    alpha = -c+(f-mp.j*mp.sqrt(r*r/j2-f*f))*(c+mp.j*d)
    beta = mp.j*alpha
    x = abs(alpha)**2
    center, width = 1+8*mp.j*x, 8*(1-x)

    def gram(u):
        # Construct the original rank-four Gram directly from five columns.
        zeta = (u-center)/width
        tail = max(mp.mpf(0),1-abs(zeta)**2)
        V = mp.matrix([[1,p,q,l,l],[0,s,t,k*alpha,k*beta],
                       [0,0,0,k*mp.sqrt(1-x),k*mp.sqrt(1-x)*zeta],
                       [0,0,0,0,k*mp.sqrt(1-x)*mp.sqrt(tail)]])
        return V.H*V

    def close(a,b):
        assert abs(a-b) < mp.mpf("1e-60"), (a,b)

    u0 = 1+8*mp.j
    initial = gram(u0)
    def trace3(matrix):
        cube = matrix**3
        return mp.re(sum(cube[i,i] for i in range(5)))

    target_trace = trace3(initial)
    g0 = p*q+s*t
    Q = mp.re(sum(initial[2,j]*initial[j,1] for j in (0,3,4)))
    L = 2*g0+Q
    B = sum(initial[4,j]*initial[j,3] for j in range(3))
    first, last = mp.mpf(1)/8, B.real/(-B.imag)
    u_peak = mp.sqrt(65)*mp.conj(B)/abs(B)
    k_peak = (8-u_peak.imag)/(u_peak.real-1)
    assert first < k_peak < last

    def check(kappa, interior):
        step = (16*kappa-2)/(1+kappa*kappa)
        u = u0+step*(1-mp.j*kappa)
        matrix = gram(u)
        E = 2*mp.re(B*(u-u0))/3
        eta = E/(3*(L+mp.sqrt(L*L-2*E/3)))
        matrix[1,2] = matrix[2,1] = g0-eta
        Eigens = mp.eighe(matrix,eigvals_only=True)
        rank = sum(v > mp.mpf("1e-55") for v in Eigens)
        close(trace3(matrix),target_trace)
        for a,b in combinations(range(5),2):
            if (a,b) != (1,2):
                close(abs(matrix[a,b])**2, abs(initial[a,b])**2)
        if interior:
            assert rank == 5 and eta > 0
            pivot = mp.matrix([[matrix[a,b] for b in (0,3,4)] for a in (0,3,4)])
            assert mp.re(mp.det(pivot)) > 0
            rho = 1-8*x*kappa
            close(mp.re(mp.det(matrix)/mp.det(pivot)),eta*(2*s*t*rho-eta))
            assert (-eta)*(2*s*t*rho+eta) < 0
            assert (2*s*t*rho+eta)*(-eta) < 0
        return rank, g0**2-(g0-eta)**2

    assert check(first,False)[0]==3 and check(last,False)[0]==4
    for j in range(1,16):
        check(first+(last-first)*j/16,True)
    _, peak = check(k_peak,True)
    assert peak > 0
    print("PASS direct Hermitian Gram, nine fixed fidelities, cubic, rank 3→5→4 and rejected Schur slack")
    print("maximum site-fidelity decrease on this path =",mp.nstr(peak,18))


if __name__ == "__main__":
    identities()
    fixture()
