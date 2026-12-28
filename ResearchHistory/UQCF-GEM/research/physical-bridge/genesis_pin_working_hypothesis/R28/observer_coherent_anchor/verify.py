from sympy import Matrix, eye, zeros, sqrt, I, Rational as R, simplify, diag
from itertools import product

def outer(v): return v*v.H

def eq(a,b): return a.shape==b.shape and all(simplify(x)==0 for x in a-b)
def clean(a): return a.applyfunc(simplify)
def trE(a,n): return Matrix(2,2,lambda i,j:sum(a[i*n+k,j*n+k] for k in range(n)))
def vector(n,terms):
    z=zeros(2*n,1)
    for a,e,c in terms: z[a*n+e]+=c
    return z

def evidence(u,v,t):
    # X-indexed columns, tracing out X by Gram multiplication.
    L=Matrix.hstack(*[(sqrt(1-t)*u[x]).col_join(sqrt(t)*v[x])/sqrt(2) for x in range(2)])
    return clean(L*L.H)

def reconstruct(r,n,t,swap=False):
    T=r[2*n:4*n,0:2*n]
    out=[]
    for x in range(2):
        P=diag(*[int(a==(x^int(swap))) for a in range(2) for e in range(n)])
        out.append(clean(4*T*P*T.H/(t*(1-t))))
    return out

def dsq(a,b):
    d=clean(a-b); assert simplify(d.trace())==0
    return simplify((d*d).trace()/2)

def blockdiag(r,n): return diag(r[:2*n,:2*n],r[2*n:,2*n:])

circle=[(1,0),(0,1),(R(3,5),R(4,5)),(R(4,5),-R(3,5)),(-1,0),(0,-1)]
weights=[R(1,4),R(1,2),R(3,4)]; phases=[1,-1,I,-I]
expected=set(product(range(6),range(3),range(2),range(4))); records={}
for k,j,swap,h in sorted(expected):
    c,s=circle[k]; t=weights[j]; phase=phases[h]
    u=[vector(2,[(x^swap,0,1)]) for x in range(2)]
    v=[vector(2,[(x^swap,0,1/sqrt(2)),(x^swap,1,(-1)**x*c/sqrt(2)),((1-x)^swap,1,s/sqrt(2))]) for x in range(2)]
    u[1]*=phase; v[1]*=phase
    r=evidence(u,v,t); recovered=reconstruct(r,2,t,swap)
    for x in range(2): assert eq(recovered[x],outer(v[x]))
    a,b=[clean(trE(m,2)) for m in recovered]; d=dsq(a,b)
    assert simplify(d-c*c)==0
    success=simplify((a[swap,swap]+b[1-swap,1-swap])/2)
    assert simplify(success-(1+c*c)/2)==0
    assert eq(reconstruct(r,2,t,not swap)[0],outer(v[1]))
    # Wrong decoder reverses target identity, even when D is unchanged.
    assert eq(reconstruct(r,2,t,not swap)[1],outer(v[0]))
    records[k,j,swap,h]=(d,success)
assert set(records)==expected
# Reconstruct canonical result universe independently, reject omissions/substitutions/duplicates/wrong values.
canonical={(k,j,b,h):(simplify(circle[k][0]**2),simplify((1+circle[k][0]**2)/2) if isinstance(circle[k][0],R) else R(1+circle[k][0]**2,2)) for k in range(6) for j in range(3) for b in range(2) for h in range(4)}
assert records==canonical
def valid(rows): return len(rows)==len(expected) and len(dict(rows))==len(rows) and dict(rows)==canonical
rows=list(records.items()); assert valid(rows)
assert not valid(rows[:-1]); assert not valid(rows+[rows[0]])
assert not valid(rows[1:]+[((99,0,0,0),rows[0][1])]); assert not valid([(rows[0][0],(-1,-1))]+rows[1:])
# Pure dephased-evidence collision. Anchor support e2, W1 orthogonal e0/e1.
u=[vector(3,[(x,2,1)]) for x in range(2)]
v=[vector(3,[(x,0,1/sqrt(2)),(x,1,(-1)**x/sqrt(2))]) for x in range(2)]
vH=[clean((v[0]+v[1])/sqrt(2)),clean((v[0]-v[1])/sqrt(2))]
t=R(1,2); r=evidence(u,v,t); rH=evidence(u,vH,t)
assert eq(blockdiag(r,3),blockdiag(rH,3)) and not eq(r,rH)
assert dsq(trE(outer(v[0]),3),trE(outer(v[1]),3))==1
assert dsq(trE(outer(vH[0]),3),trE(outer(vH[1]),3))==0
for a,b in [(v,r),(vH,rH)]:
    for x in range(2): assert eq(reconstruct(b,3,t)[x],outer(a[x]))
# Mixed classical controls: same full WAE, WX and WA; W0 perfect; W1 perfect vs independent.
from fractions import Fraction as F
p={ (w,x,a):F(1,4) if x==a else F(0) for w,x,a in product(range(2),repeat=3)}
q={ (w,x,a):(F(1,4) if x==a else F(0)) if w==0 else F(1,8) for w,x,a in product(range(2),repeat=3)}
for axes in [(0,2),(0,1)]:
    assert all(sum(z for k,z in p.items() if tuple(k[i] for i in axes)==r)==sum(z for k,z in q.items() if tuple(k[i] for i in axes)==r) for r in product(range(2),repeat=2))
assert sum(p[1,x,x] for x in range(2))*2==1 and sum(q[1,x,x] for x in range(2))*2==F(1,2)
print('144 exact coherent reconstruction fixtures; canonical universe and 4 corruption rejects PASS')
print('Pure dephased WAE collision D1=1 versus 0; coherent WAE separates PASS')
print('Mixed full WAE collision D1=1 versus 0; WX/WA same PASS')
print('Fixed decoder, label exchange, target phase, wrong decoder control PASS')
