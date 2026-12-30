"""Independent numerical check of the two extremizing Gram witnesses.
Run with NumPy and assertions enabled. The interval proof is separate.
"""
import numpy as np
if not __debug__:
    raise RuntimeError("Enable assertions")
s=np.sqrt
u,v=s(242/265),s(23/265)
U=np.eye(4,dtype=complex)
U[:2,:2]=[[-u,1j*v],[-1j*v,u]]
f,g,n,m=np.eye(4)
a,b=59/69,16*s(5)/69
r=s(101-20*a)
A,B=(10-a)/r,b/r
F,G=.25,.0059334056489767795
roots=[1,(-1+1j*s(3))/2,(-1-1j*s(3))/2]
for j in (0,1):
    x=(-1)**j/400
    l=-2*a*x/b
    h=l*(1-u)/v
    y=v*(G-F)/(2*u)
    # Build f and g images. Solve for the minimum norm n with the
    # two fixed real components, then add a perpendicular vector.
    f0=np.array([.5+0j,0j])
    g0=np.array([2*(x+1j*y),s(G-4*(x*x+y*y))])
    def real(z): return np.r_[z.real,z.imag]
    R=np.stack([real(f0),real(1j*g0)])
    n0=np.linalg.lstsq(R,[l,h],rcond=None)[0]
    t=real(g0)-np.linalg.lstsq(R, R@real(g0),rcond=None)[0]
    nr=n0+t*s((1-F-G-n0@n0)/(t@t))
    W=np.stack([f0,g0,nr[:2]+1j*nr[2:],np.zeros(2)],axis=1)@np.linalg.matrix_power(U,j)
    Y=W.conj().T@W
    assert abs(Y.trace()-1)<1e-13 and np.linalg.eigvalsh(Y).min()>-1e-13
    def p(x): return np.vdot(x,Y@x).real
    def cross(x,z): return 2*np.vdot(x,Y@z).real
    def scores():
        out=[]
        for k in (0,1):
            T=np.linalg.matrix_power(U,k)
            fj,gj=T@f,T@g
            assert abs(p(fj)-F)<1e-13 and abs(cross(fj,gj)-(-1)**k/200)<1e-13
            for w in roots:
                q=(n+s(3)*w*m)/2
                assert abs(cross(fj,a*gj+b*q))<1e-13
                out.append(min(p((fj+sign*(A*gj-B*q))/s(2)) for sign in (-1,1)))
        return np.array(out)
    values=scores()
    assert max(abs(values[3*j:3*j+3]-.123739232717623734))<1e-13
    assert values[3*(1-j)]>.126
    print("Witness",j," ".join("%.12f"%x for x in values))
    if j==0: left=Y.copy()
Y=(left+Y)/2
assert min(scores())>.124
print("Interior control"," ".join("%.12f"%x for x in scores()))
