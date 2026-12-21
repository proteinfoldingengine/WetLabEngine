"""Exact finite-QM audit of three original PR365 receiver routes; no random inputs."""
import json
import sympy as s
I=s.eye(3)
z,x,u=[I[:,i] for i in range(3)]
d=(x+u)/s.sqrt(2); n=(z+x+u)/s.sqrt(3)
adj=lambda a:a.conjugate().T
P=lambda a:a*adj(a)
kron=s.kronecker_product
simp=lambda a:a.applyfunc(s.simplify) if isinstance(a,s.MatrixBase) else s.simplify(a)
def eq(a,b):
    assert simp(a-b)==(s.zeros(*a.shape) if isinstance(a,s.MatrixBase) else 0),(a,b)
def move(a,b):
    v=a.row_join(b)
    h=v*(adj(v)*v).inv()*adj(v)
    c=s.sqrt((adj(a)*b)[0]**2)
    return simp(I+(c-1)*h+(P(b)*P(a)-P(a)*P(b))/c)
rx,ru=move(d,x),move(d,u)
eq(rx*d,x);eq(ru*d,u)
def controlled(blocks):
    return sum((kron(P(v),m) for v,m in zip((z,x,u),blocks)),s.zeros(9))
routes={"idle":controlled([rx]*3),"partial":controlled([I,rx,rx]),"optimal":controlled([ru,rx,rx]),
        "archived":controlled([move((z+x)/s.sqrt(2),z),move(n,z),I])}
for a in routes.values():eq(adj(a)*a,s.eye(9))
K=lambda q:(I+P(q))/s.sqrt(2)
A=kron(x,n).row_join(kron(u,z))
B=s.Matrix([[9,-s.sqrt(12)],[-s.sqrt(12),5]])/14
F=kron(I,P(u)/3)
Q=s.Matrix.hstack(kron(x,z),kron(x,d),kron(u,z),kron(u,d),kron(z,z))
m=kron(z,d)
eq(adj(Q)*Q,s.eye(5));eq(adj(Q)*m,s.zeros(5,1))
quiet=[z,x,u,(x+u)/s.sqrt(2),(z+u)/s.sqrt(2),(x+s.I*u)/s.sqrt(2),(z+s.I*u)/s.sqrt(2)]
columns=s.Matrix.hstack(*[simp(kron(K(q),I)*A) for q in quiet])
assert columns.rank()==5
eq((s.eye(9)-Q*adj(Q))*columns,s.zeros(9,2*len(quiet)))
for name in ("idle","partial","optimal"):
    eq(routes[name]*Q,routes["idle"]*Q)
    eq(F*routes[name]*Q,s.zeros(9,5))
def act(a,r):return simp(a*r*adj(a))
def ptr(r):return simp(s.Matrix(3,3,lambda i,j:sum(r[3*i+k,3*j+k] for k in range(3))))
def old(r):return simp(s.Matrix(3,3,lambda i,j:sum(r[3*k+i,3*k+j] for k in range(3))))
def hit(r):return simp(s.trace(F*r))
def state(q,B):
    a=kron(K(q),I)*A
    r=act(a,B); D=s.trace(r)
    return simp(r/D),D
results={}
for prior in (B,s.Matrix([[2,s.I],[-s.I,1]])/3):
    assert prior.det()>0
    for q in quiet:
        r,D=state(q,prior)
        out=act(routes["idle"],r)
        eq(ptr(out),ptr(r))
        for name in ("partial","optimal"):
            eq(act(routes[name],r),out)
        eq(hit(out),0)
    for label,q in [("focus",(z+x)/s.sqrt(2)),("complex",(z+s.I*x)/s.sqrt(2)),("generic",n)]:
        r,D=state(q,prior)
        bound=simp(prior[0,0]*abs(q[0]*q[1])**2/(9*D))
        eq((adj(m)*r*m)[0],3*bound)
        vals={name:hit(act(routes[name],r)) for name in ("idle","partial","optimal")}
        for name,v in zip(("idle","partial","optimal"),(0,bound/2,bound)):eq(vals[name],v)
        if prior==B:results[label]={name:str(v) for name,v in vals.items()}
raw=act(A,B)
for name in routes:
    eq(hit(act(routes[name],raw)),0)
    q=(z+x)/s.sqrt(2)
    rev=act(kron(K(q),I),act(routes[name],raw))
    eq(hit(rev),0)
unread=simp(7*raw/8+kron(I/3,old(raw))/8)
results["unread"]={name:str(hit(act(routes[name],unread))) for name in ("idle","partial","optimal")}
assert results["unread"]=={"idle":"0","partial":"1/336","optimal":"1/168"}
r,D=state((x+u)/s.sqrt(2),B)
arch=act(routes["archived"],r)
eq(hit(arch),s.Rational(7,522))
assert ptr(arch)!=ptr(r)
results["archived_quiet_inside"]=str(hit(arch))
# Joint coordinate covariance (including a complex phase and permutation).
T=s.Matrix([[0,0,s.I],[1,0,0],[0,1,0]])
C=kron(T,T)
r,D=state((z+x)/s.sqrt(2),B)
for a in routes.values():
    eq(s.trace(act(C,F)*act(C*a*adj(C),act(C,r))),hit(act(a,r)))
assert results["focus"]=={"idle":"0","partial":"1/110","optimal":"1/55"}
print(json.dumps({"quiet_span_rank":columns.rank(),"occupied_rank":6,"results":results,
 "controls":"exact unitarity, complete quiet span, same joint outputs, pointer preservation, alternative complex prior, complex/generic rays, original unread, no-weak/reverse, archived failure, coordinate covariance",
 "sympy":s.__version__},indent=2,sort_keys=True))
