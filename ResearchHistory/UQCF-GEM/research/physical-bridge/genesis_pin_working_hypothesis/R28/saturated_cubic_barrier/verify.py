"""Exact identities and deterministic Gram-matrix checks for ref302 paths."""
from itertools import combinations
import mpmath as mp
import sympy as sp


def symbolic():
    h, j, l, u, v, q = sp.symbols("h j l u v q", real=True)
    outer = u*u+v*v-h*h-j*j
    cubic = 2*outer/27+4*l*(u-h)/27
    circle = (u+l)**2+v*v-(h+l)**2-j*j
    assert sp.expand(cubic-2*circle/27) == 0
    assert sp.expand((q+l)**2-l*l-2*l*h-h*h-j*j
                     - (q*q-h*h-j*j+2*l*(q-h))) == 0
    x = sp.symbols("x")
    assert sp.expand((65+1+64*x*x-64*(1-x)**2)/2-1-64*x) == 0
    print("PASS exact full-cubic identity and half-plane reduction")


def fixture():
    mp.mp.dps = 70
    l, k = mp.mpf(1)/3, mp.sqrt(8)/3
    p, q = mp.mpf(1)/12+2*mp.sqrt(2)/9, mp.mpf(1)/4
    s, t = mp.sqrt(1-p*p), mp.sqrt(1-q*q)
    c, d = l*p/(k*s), l*q/(k*t)
    r, R = q/(k*s), p/(k*t)
    j2 = c*c+d*d
    f = (j2+r*r-R*R)/(2*j2)
    g = mp.sqrt(r*r/j2-f*f)
    alpha = -c+(f-mp.j*g)*(c+mp.j*d)
    beta = mp.j*alpha
    x = abs(alpha)**2
    center, width = 1+8*mp.j*x, 8*(1-x)

    def gram(u):
        residual = (u-center)/width
        tail = 1-abs(residual)**2
        assert tail > -mp.mpf("1e-62")
        rays = mp.matrix([[1,p,q,l,l],[0,s,t,k*alpha,k*beta],
                          [0,0,0,k*mp.sqrt(1-x),k*mp.sqrt(1-x)*residual],
                          [0,0,0,0,k*mp.sqrt(1-x)*mp.sqrt(max(0,tail))]])
        return rays.H*rays

    def trace3(matrix):
        cube = matrix**3
        return mp.re(sum(cube[i,i] for i in range(5)))

    def close(a, b):
        assert abs(a-b) < mp.mpf("1e-60"), (a,b)

    u0 = 1+8*mp.j
    origin = gram(u0)
    B = sum(origin[4,j]*origin[j,3] for j in range(3))
    unit = mp.conj(B)/abs(B)
    h, j = (u0/unit).real, (u0/unit).imag
    assert h > 0 and j > 0
    length = 9*abs(B)/2
    fixed_radius, free_radius = abs(u0), abs(h+length+mp.j*j)
    barrier = 2*abs(B)*(fixed_radius-h)/3
    relax = (65-(free_radius-length)**2)/81
    assert barrier > 0 and relax > 0
    assert abs(-fixed_radius*unit-center) > width
    assert abs((-length-free_radius)*unit-center) > width
    assert trace3(gram(unit*h)) < trace3(origin)
    for radius, shift in [(fixed_radius,mp.mpf(0)),(free_radius,length)]:
        start = mp.atan2(j,h+shift)
        values = []
        distortions = []
        for step in range(-8,9):
            u = unit*(radius*mp.exp(mp.j*start*step/8)-shift)
            matrix = gram(u)
            for a,b in combinations(range(5),2):
                if (a,b) != (3,4) or shift == 0:
                    close(abs(matrix[a,b])**2,abs(origin[a,b])**2)
            values.append(trace3(matrix)-trace3(origin))
            distortions.append(abs(abs(matrix[3,4])**2-abs(origin[3,4])**2))
        close(values[0],0)
        close(values[-1],0)
        close(values[8],barrier if shift == 0 else 0)
        close(max(distortions),relax if shift else 0)
        if shift:
            for delta in values:
                close(delta,0)
            assert distortions[8] > relax/2
    print("PASS direct Gram matrix, both arcs, negative crossings and naive chord")
    print("sharp cubic rise =",mp.nstr(barrier,18))
    print("sharp outer-fidelity decrease =",mp.nstr(relax,18))


if __name__ == "__main__":
    symbolic()
    fixture()
