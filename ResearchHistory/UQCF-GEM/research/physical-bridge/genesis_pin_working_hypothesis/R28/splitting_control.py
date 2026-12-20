"""Numerical stress test for §4.35. NumPy and assertions required."""
import numpy as np
from itertools import permutations
if not __debug__:
    raise RuntimeError("Enable assertions")
s=np.sqrt
a,b=59/69,16*s(5)/69
r=s(101-20*a)
A,B=(10-a)/r,b/r
F,G=.25,.0059334056489767795
floor=.1237392327176237335
u,v=s(242/265),s(23/265)
U=np.eye(4,dtype=complex)
U[:2,:2]=[[-u,1j*v],[-1j*v,u]]
f,g,n,m=np.eye(4)
omega=np.exp(2j*np.pi*np.arange(3)/3)
def real(z): return np.r_[z.real,z.imag]
def form(o):
    a=np.array([1,s(3)*o])
    return .00160399679550543*np.eye(2)+B**2/4*np.outer(a.conj(),a)
def ratio(j,k,l,t):
    x=(-1)**j/400
    y=v*(G-F)/(2*u)
    f0=np.array([.5+0j,0j])
    g0=np.array([2*(x+1j*y),s(G-4*(x*x+y*y))])
    R=np.stack([real(f0),real(1j*g0)])
    L=-2*a*x/b
    h=L*(1-u)/v
    center=np.linalg.lstsq(R,[L,h],rcond=None)[0]
    tangent=real(g0)-np.linalg.lstsq(R,R@real(g0),rcond=None)[0]
    proj=center+tangent*s((1-F-G-t-center@center)/(tangent@tangent))
    lam,vec=np.linalg.eig(np.linalg.solve(form(omega[l]),form(omega[k])))
    d,w=s(t)*vec[:,lam.real.argmax()]
    W=np.stack([np.r_[f0,0],np.r_[g0,0],np.r_[proj[:2]+1j*proj[2:],d],np.array([0,0,w])],axis=1)@np.linalg.matrix_power(U,j)
    assert abs(np.linalg.norm(W)**2-1)<1e-13
    values=[]
    for i in [0,1]:
        T=np.linalg.matrix_power(U,i)
        fj,gj=T@f,T@g
        assert abs(np.linalg.norm(W@fj)**2-F)<1e-13
        assert abs(np.vdot(W@fj,W@gj).real-(-1)**i/400)<1e-13
        for o in omega:
            q=(n+s(3)*o*m)/2
            assert abs(np.vdot(W@fj,W@(a*gj+b*q)).real)<1e-13
            values.append(np.linalg.norm(W@(fj-(-1)**i*(A*gj-B*q)))**2/2)
    return (values[3*j+k]-floor)/(values[3*j+l]-floor)
for t in [.1,.01,.001,.0001,.00001]:
    data=[ratio(j,k,l,t) for j in (0,1) for k,l in permutations(range(3),2)]
    assert max(data)<2.31738306125
    print("Residual weight %g, 12 ratios from %.9f to %.9f"%(t,min(data),max(data)))
assert min(data)>2.3173
