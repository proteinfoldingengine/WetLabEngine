"""OPENBLAS_NUM_THREADS=1 python always_on.py beside downstream.py"""
import contextlib,io,numpy as np,sympy as s
from scipy.linalg import expm
with contextlib.redirect_stdout(io.StringIO()):
    import downstream as d
r=d.r
J=d.J
G=(J-d.T)/2
Q=d.P@np.kron(np.eye(9),np.kron(r.p.pr(r.z),r.I))
V=np.kron(d.m.W.conj().T@r.V,r.I)
Y=d.Y
checks=[]
def ck(a,b):
    e=np.linalg.norm(np.asarray(a)-np.asarray(b))
    assert e<1e-10,e
    checks.append(e)
def comm(a,b):return a@b-b@a
def out(g,h,t,inp=Y,phase=Q):
    return r.act(expm(-1j*t*(g*G+h*phase)),inp)
ck(G@V,0);ck(Q@V,0);ck(Q@Y,0)
assert np.linalg.norm(d.P@V)>1e-3
assert np.linalg.norm(comm(Q,comm(G,Y)))>.01
print('nested commutator norm',np.linalg.norm(comm(Q,comm(G,Y))))
# basis: populated |z><x|,u then empty |u><x|,z
a,b=s.symbols('g h',real=True)
def H(h):return s.Matrix([[a/2,-a/2],[-a/2,a/2+h]])
for j in (0,2,4):
    coeff=s.factor((-1)**(j//2)*(H(b)**j-H(-b)**j)[0,0]/s.factorial(j))
    print('order',j,'real survival amplitude contrast',coeff)
    assert s.simplify(coeff-(a**3*b/24 if j==4 else 0))==0
def survival(g,h,t):
    f=np.hypot(g,h)
    return np.exp(-.5j*(g+h)*t)*(np.cos(f*t/2)+1j*h/f*np.sin(f*t/2))
def population(g,h,t):
    f=np.hypot(g,h)
    return 2/33*(g/f*np.sin(f*t/2))**2
D=d.m.diag(Y)
# Dephase only u vs {z,x} on pointer. This leaves the token and the earlier carrier marginals fixed.
U=np.kron(np.eye(9),np.kron(r.p.pr(r.u),r.I))
pin=U@Y@U+(J-U)@Y@(J-U)
ck(r.tr_pair(pin),r.tr_pair(Y));ck(d.m.split(pin)[0],d.m.split(Y)[0])
for g,h in [(1,1),(.3,-1.7),(1.4,.53)]:
    for t in np.linspace(0,5,21):
        plus=out(g,h,t)
        minus=out(g,-h,t)
        ck(plus,out(g,h,t,phase=d.P))
        ck(out(0,h,t),Y)
        ck(d.read(plus)[0]-d.read(Y)[0],population(g,h,t))
        ck(np.diag(plus),np.diag(minus))
        contrast=d.read(plus)-d.read(minus)
        c=-2/165*(survival(g,h,t)-survival(g,-h,t)).real
        ck(contrast,np.array([0,0,0,c,-c]))
        for control in [pin,D]:
            ck(d.read(out(g,h,t,control)),d.read(out(g,-h,t,control)))
            ck(d.read(out(g,h,t,control))[0]-d.read(control)[0],population(g,h,t))
        ck(np.linalg.eigvalsh(plus),np.linalg.eigvalsh(Y))
        if g==h==1 and t in [1,2,3,4]:
            print('parameter',t,'tag3 +/-',d.read(plus)[3],d.read(minus)[3],'difference',c)
print('PASS',len(checks),'max residual',max(checks))
