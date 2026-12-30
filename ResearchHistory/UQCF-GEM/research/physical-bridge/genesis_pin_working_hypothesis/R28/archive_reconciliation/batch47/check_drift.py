"""Test the change-of-increment bound and the final-slip counterexample."""
import json, itertools
import numpy as np
import sympy as s
a=s.sqrt(3)/2
e,p,q=s.symbols("e p q",real=True)
r=a/(a-e)
checks=0
def exact(v,w):
    global checks
    if s.simplify(v-w)!=0:raise AssertionError(v-w)
    checks+=1
exact(a*e-((p+e)**2-r*p**2),e*(p-a+e)**2/(a-e))
ps=(6*r*p**2/12+r*(1-p**2/2)+a**2/2)/(6*r+1)
pc=(r*(1-p**2/2)+q**2/2)/(6*r+1)
exact(ps,(r+a**2/2)/(6*r+1))
exact(pc,(r+(q**2-r*p**2)/2)/(6*r+1))
bound=s.Rational(1,2)+a*(a-e)**2/(4*(7*a-e))
exact((1+ps-pc.subs(q**2,a*e+r*p**2))/2,bound)
exact(bound.subs(e,0),s.Rational(59,112))
exact(bound.subs(e,a),s.Rational(1,2))
exact(s.sin(s.pi/3),a)
exact((1+s.cos(2*s.pi/3))/2,s.Rational(1,4))

def perm(i,j):
    return np.eye(27).reshape(3,3,3,27).swapaxes(i,j).reshape(27,27)
X,Y,Z=perm(0,1),perm(1,2),perm(0,2)
I=np.eye(27)
anti=(I-X-Y-Z+X@Y+Y@X)/6
pair=(I+X)/2
last=(I-Y)/2
def ray(theta,settle=False):
    z=np.exp(1j*theta)
    return np.array([1,-z,0] if settle else [1,0,z])/np.sqrt(2)
def product(angles,settle,U):
    return np.kron(np.kron(U@ray(angles[0]),U@ray(angles[1])),U@ray(angles[2],settle))
def expect(ket,M):return np.vdot(ket,M@ket).real
rng=np.random.default_rng(7401)
res=[]
def verify(x,y):
    err=float(np.linalg.norm(x-y))
    if not np.isfinite(err) or err>5e-13:raise AssertionError(err)
    res.append(err)
verify(anti@pair,np.zeros_like(I))
data=[]
for deg in [0,5,15,30,45,60,75,90,105,115,119,119.9]:
    rad=np.radians(deg)
    b=float(a)
    eta=np.sin(rad/2)
    R=b/(b-eta)
    F=(6*R*anti+R*pair+last)/(6*R+1)
    ev=np.linalg.eigvalsh(F)
    if ev.min() < -1e-12 or ev.max()>1+1e-12: raise AssertionError(ev)
    floor=float(bound.subs(e,eta))
    vs,vc=[],[]
    for phi,dphi in itertools.product(np.linspace(-np.pi,np.pi,49),np.linspace(-rad,rad,7)):
        # The angles can cross a branch cut. Their complex phases handle wrapping.
        psi=rng.uniform(-np.pi,np.pi)
        start=rng.uniform(-np.pi,np.pi)
        chi=phi+dphi
        U=np.linalg.qr(rng.normal(size=(3,3))+1j*rng.normal(size=(3,3)))[0]
        S=product([start,start+phi,psi],True,U)
        C=product([start,start+phi,start+phi+chi],False,U)
        p2,q2=np.sin(phi/2)**2,np.sin(chi/2)**2
        verify([expect(S,M) for M in (pair,last,anti)],np.array([1-p2/2,3/8,p2/12]))
        verify([expect(C,M) for M in (pair,last,anti)],np.array([1-p2/2,q2/2,0]))
        vs.append(expect(S,F))
        vc.append(expect(C,F))
        verify(vs[-1],(R+3/8)/(6*R+1))
        verify(vc[-1],(R+(q2-R*p2)/2)/(6*R+1))
    if (1+min(vs)-max(vc))/2+1e-13<floor:raise AssertionError(deg)
    data.append([deg,floor])
# Both final alternatives have the same Gram matrix up to phase at the endpoint.
for n in range(2,18):
    B=ray(0)
    A=ray(0,True)
    Y=ray(2*np.pi/3)
    Y*=np.exp(-1j*np.angle(np.vdot(B,Y)))
    L=np.column_stack([B]*(n-1)+[A])
    Rm=np.column_stack([B]*(n-1)+[Y])
    verify(L.conj().T@L,Rm.conj().T@Rm)
print(json.dumps(dict(exact_identities=checks,phase_cases=len(data)*49*7,
      numerical_comparisons=len(res),maximum_residual=max(res),
      endpoint_gram_lengths=[2,17],threshold_degrees=120,
      fields=['bound_degrees','achievable_accuracy_lower_bound'],guarantees=data),indent=2))
