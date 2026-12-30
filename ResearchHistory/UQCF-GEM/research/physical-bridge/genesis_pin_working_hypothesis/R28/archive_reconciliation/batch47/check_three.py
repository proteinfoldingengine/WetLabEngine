"""Exact checks of three records. Optionally pass the pinned physical-bridge directory."""
from pathlib import Path
import sys,json,contextlib,io,itertools,hashlib
import sympy as s
import numpy as np
R=s.Rational
count=0
def equal(x,y):
    global count
    d=x-y
    ok=d.applyfunc(s.simplify).is_zero_matrix if isinstance(d,s.MatrixBase) else s.simplify(d)==0
    if not ok: raise AssertionError(d)
    count+=1

def perm(order):
    m=s.zeros(27)
    for col,idx in enumerate(itertools.product(range(3),repeat=3)):
        row=sum(idx[j]*3**(2-i) for i,j in enumerate(order))
        m[row,col]=1
    return m
I=s.eye(27)
A,B,C=[perm(p) for p in [(1,0,2),(0,2,1),(2,1,0)]]
ops=[I,A,B,C,A*B,B*A]
plus=(I+A+B+C+A*B+B*A)/6
minus=(I-A-B-C+A*B+B*A)/6
mixed=I-plus-minus
for op,rank in zip([plus,minus,mixed],[10,1,16]):
    equal(op*op,op)
    equal(op.trace(),rank)
    equal(op.T,op)
equal(plus*minus,s.zeros(27))
X=(A-B)/s.sqrt(3)
equal(X*X,mixed)
equal(X*minus,s.zeros(27))
T=(mixed-X)/2
equal(T*T,T)
equal(T.trace(),8)
b=1/(1+4*s.sqrt(3))
F=minus+b*(I-minus+X)
equal(F,minus+b*plus+2*b*(mixed-T))
equal(minus*T,s.zeros(27))
equal(plus*T,s.zeros(27))
K=-(mixed*(65*B+56*C))/61
equal(K.T,K)
equal(K*K,mixed)
equal(K.trace(),0)
P=(mixed+K)/2
equal(P**2,P)
equal(P.trace(),8)
equal(plus*P,s.zeros(27))
equal(minus*P,s.zeros(27))
H=minus+R(54,61)*plus+P
equal(H,minus+R(54,61)*plus+mixed/2+(121*A-74*B-47*C)/366)
# Laurent polynomials. Complex conjugation inverts the two unit phases.
q,r=s.symbols("q r",nonzero=True)
def vector(j,settled=False):
    return s.Matrix([1,-r**j,0] if settled else [1,0,q**j])/s.sqrt(2)
def pair(expr):
    return expr.subs({q:1/q,r:1/r},simultaneous=True)
def expected(v,op):
    return s.cancel((pair(v).T*op*v)[0])
t=(2+q+1/q)/4
def moments(settled,t):
    if settled: return s.Matrix([1,t,R(1,4),R(1,4),t/4,t/4])
    return s.Matrix([1,t,t,(2*t-1)**2,t*(2*t-1),t*(2*t-1)])
vectors=[s.kronecker_product(vector(0),vector(1),vector(2,arm)) for arm in (False,True)]
for settled,v in enumerate(vectors):
    values=s.Matrix([expected(v,op) for op in ops])
    equal((values+pair(values))/2,moments(settled,t))
    equal(expected(v,minus),(1-t)/12 if settled else 0)
    equal(expected(v,F),b+settled*(1-b)/16)
equal(expected(vectors[1],H)-expected(vectors[0],H),R(27,488))
u=(1+s.sqrt(3))/(1+4*s.sqrt(3))
delta=(1-u)/12
equal(delta,(1-b)/16)
weights=[11*(1-u)/24,(8+u)/12,(3*u-1)/8]
def mix(arm,w):
    equal(sum(w),1)
    if not all(bool(x>=0) for x in w):raise AssertionError(w)
    return sum((p*moments(arm,z) for p,z in zip(w,[0,R(1,2),1])),s.zeros(6,1))
def certify(D,actual,read,positive,gap):
    equal(D.trace(),0)
    equal(s.Matrix([(D*op).trace() for op in ops]),actual)
    equal((D*read).trace(),gap)
    equal((D*positive).trace(),gap)
    equal(D*read,D*positive)
    for op in [plus,minus,mixed]: equal(op*D,D*op)
D1=delta*(minus-T/8)
certify(D1,moments(1,u)-mix(0,weights),F,minus,delta)
g=R(121,2196)
D2=g*minus+(-g*mixed+K/18)/16
weights2=[R(x,1464) for x in (475,986,3)]
certify(D2,mix(1,weights2)-mix(0,weights2),H,minus+P,R(27,488))
equal(D2,g*minus+P*(R(1,18)-g)/16-(mixed-P)*(R(1,18)+g)/16)
eno=plus/30+(2*mixed/3-mixed*C/3)/16
equal(s.Matrix([(eno*op).trace() for op in ops]),moments(0,R(1,2)))
equal(eno.rank(),26)
# A 120 degree slip only on the final B hides the distinction.
w=s.Matrix([1,0,(-1+s.I*s.sqrt(3))/2])/s.sqrt(2)
for last in [w,vector(0,True)]:
    v=s.kronecker_product(vector(0),vector(0),last)
    equal(s.Matrix([(s.conjugate(v).T*op*v)[0] for op in ops]),moments(1,s.Integer(1)))

def replay(root):
    files=json.loads(Path(__file__).with_name('manifest.json').read_text())['files']
    for entry in files:
        if hashlib.sha256((root/entry['path']).read_bytes()).hexdigest()!=entry['sha256']:
            raise ValueError(entry['path'])
    sys.path.insert(0,str(root/'stopped_record_correction'))
    with contextlib.redirect_stdout(io.StringIO()):
        import record_correction as src
    rng=np.random.default_rng(4702)
    errors=[]
    def test(v,y):
        err=float(np.linalg.norm(v-y))
        if not np.isfinite(err) or err>1e-12: raise AssertionError(err)
        errors.append(err)
    f,h=[np.array(m,dtype=complex) for m in (F,H)]
    for op in (f,h):
        ev=np.linalg.eigvalsh(op)
        test([ev.min(),ev.max()],np.array([0,1]))
    fixed=[(0,0),(0,np.pi),(np.pi*2/3,0),(np.pi,1.42),(np.pi/2,2.5)]
    angles=fixed+list(rng.uniform(-np.pi,np.pi,(32,2)))
    for phi,psi in angles:
        columns=src.x.reshape(1,3)
        rays=[]
        for j in range(3):
            phases=np.exp(1j*j*np.array([0,0,0,psi,phi]))
            legs=[phases[i]*m for i,m in enumerate(src.m.legs)]
            for rotated,original in zip(legs,src.m.legs):
                test(np.kron(rotated.conj(),rotated),np.kron(original.conj(),original))
            W=src.isometry_from_kraus(tuple(legs)).reshape(5,3,3)[[1,3,4]]
            columns=np.einsum("kij,aj->aki",W,columns).reshape(-1,3)
            rays.append(np.array([1,0,phases[4]])/np.sqrt(2))
        U=np.linalg.qr(rng.normal(size=(3,3))+1j*rng.normal(size=(3,3)))[0]
        U3=np.kron(np.kron(U,U),U)
        probs=[]
        for idx,y in enumerate([src.x,src.z]):
            last=rays[2] if idx==0 else np.array([1,-np.exp(2j*psi),0])/np.sqrt(2)
            vec=columns@y
            test(np.vdot(vec,vec),1/8)
            test(np.sqrt(8)*vec,np.kron(np.kron(rays[0],rays[1]),last))
            vv=U3@vec*np.sqrt(8)
            test(np.vdot(vv,f@vv),float(b+idx*delta))
            probs.append(np.vdot(vv,h@vv).real)
        test(probs[1]-probs[0],27/488)
    return dict(phase_pairs=len(angles),comparisons=len(errors),tolerance=1e-12,
                maximum_residual=max(errors))

if __name__=='__main__':
    output=dict(symbolic_checks=count,occupied_mass='1/4',mass_each='1/8',
                separate_drift_accuracy=str(s.Rational(1,2)+s.sqrt(3)/(8*(1+4*s.sqrt(3)))),
                shared_drift_accuracy='515/976',arbitrary_slips_accuracy='1/2')
    if len(sys.argv)>1: output['source_replay']=replay(Path(sys.argv[1]).resolve())
    print(json.dumps(output,indent=2))
