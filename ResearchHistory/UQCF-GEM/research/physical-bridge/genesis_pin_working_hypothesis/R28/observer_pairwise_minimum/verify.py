import itertools as it
import sympy as s
from functools import lru_cache

# Exact static amplitude tests; no physical operation is modeled.
@lru_cache(None)
def simp(x):
    return s.simplify(s.expand(x))
def clean(m): return m.applyfunc(simp)
def equal(a,b): return clean(a-b)==s.zeros(*a.shape)
def ket(n,j): return s.eye(n)[:,j]
def prod(a,e): return s.kronecker_product(a,e)
def outer(v,w): return v*w.conjugate().T

def fixture(name):
    k0,k1=ket(2,0),ket(2,1)
    n=3 if name.startswith('qutrit') else 1 if name=='one_dim' else 2
    e0=ket(n,0); e1=ket(n,min(1,n-1))
    if n==3:
        if name=='qutrit_blind': c=h=s.sqrt(2)/2; a0=s.sqrt(2+s.sqrt(2))/2; a1=s.sqrt(2-s.sqrt(2))/2
        else: a0,a1=s.Rational(3,5),s.Rational(4,5); c=a0*a0-a1*a1; h=2*a0*a1
        e2=ket(n,2); u=[prod(k0,e2),prod(k1,e2)]
        v=[prod(s.Matrix([a0,-a1]),e0),prod(s.Matrix([a1,a0]),e1)]
        z=[c*v[0]+h*v[1],-h*v[0]+c*v[1]]
        return n,u,v,z,True,s.Abs(c*c-h*h)
    if name=='parallel':
        u=[prod(k0,e0),prod(k1,e0)]; v=[prod(k0,e1),-prod(k1,e1)]; z=[prod(k1,e1),prod(k0,e1)]
        return n,u,v,z,True,s.Integer(1)
    if name=='independent':
        u=[prod(k0,e0),prod(k1,e1)]; v=[prod(k1,e1),prod(k0,e0)]; z=[s.I*v[0],-v[1]]
        return n,u,v,z,True,s.Integer(1)
    if name=='one_dim':
        u=[prod(k0,e0),prod(k1,e0)]; v=list(u); z=[v[0],-v[1]]
        return n,u,v,z,False,s.Integer(1)
    u=[prod(k0,e0),prod(k1,e1)]; v=list(u); z=[(v[0]+v[1])/s.sqrt(2),(-v[0]+v[1])/s.sqrt(2)]
    return n,u,v,z,False,s.Integer(0)

def indices(dims): return list(it.product(*(range(n) for n in dims)))
def flat(i,dims):
    x=0
    for a,n in zip(i,dims): x=x*n+a
    return x

def reduce_matrix(rho,dims,keep):
    rem=tuple(i for i in range(len(dims)) if i not in keep); kd=[dims[i] for i in keep]; rd=[dims[i] for i in rem]
    ks=indices(kd); rs=indices(rd)
    def pos(k,r):
        i=[0]*len(dims)
        for j,a in zip(keep,k): i[j]=a
        for j,a in zip(rem,r): i[j]=a
        return flat(i,dims)
    return clean(s.Matrix(len(ks),len(ks),lambda i,j:sum(rho[pos(ks[i],r),pos(ks[j],r)] for r in rs)))

def gram_columns(u,v,p,n):
    # Independent cross-block and diagonal construction from A×E column matrices.
    U=[x.reshape(2,n) for x in u]; V=[x.reshape(2,n) for x in v]
    def A(a,b):return sum((x*y.conjugate().T for x,y in zip(a,b)),s.zeros(2))
    def E(a,b):return sum((x.T*y.conjugate() for x,y in zip(a,b)),s.zeros(n))
    k=s.sqrt(p*(1-p))/2
    def block(f):
        off=k*f(V,U)
        return clean((p*f(U,U)/2).row_join(off.conjugate().T).col_join(off.row_join((1-p)*f(V,V)/2)))
    return block(A),block(E),clean(sum((p*outer(a,a)+(1-p)*outer(b,b) for a,b in zip(u,v)),s.zeros(2*n))/2)

def evidence(u,v,p,n):
    cols=[s.sqrt(p)*a.col_join(s.zeros(2*n,1))+s.sqrt(1-p)*s.zeros(2*n,1).col_join(b) for a,b in zip(u,v)]
    r=sum((outer(x,x) for x in cols),s.zeros(4*n))/2
    dims=(2,2,n); marg=tuple(reduce_matrix(r,dims,k) for k in [(0,1),(0,2),(1,2)])
    assert all(equal(a,b) for a,b in zip(marg,gram_columns(u,v,p,n)))
    return r,marg

def contrast(v,n):
    states=[reduce_matrix(outer(a,a),(2,n),(0,)) for a in v]; delta=clean(states[0]-states[1]); assert simp(s.trace(delta))==0
    return simp(s.sqrt(s.trace(delta*delta)/2))

names=('qutrit_blind','qutrit_rational','parallel','independent','qubit_reject','one_dim')
keys=list(it.product(names,(s.Rational(1,2),s.Rational(1,3),s.Rational(2,3)),(0,1),(1,s.I)))
records={}
for name,p,swap,phase in keys:
    n,u,v,z,match,d=fixture(name)
    if swap:u,v,z=u[::-1],v[::-1],z[::-1]
    u=[u[0],phase*u[1]]; v=[v[0],phase*v[1]]; z=[z[0],phase*z[1]]
    for cols in (u,v,z):assert all(simp((a.conjugate().T*a)[0])==1 for a in cols)
    r,m=evidence(u,v,p,n); t,k=evidence(u,z,p,n)
    flags=tuple(equal(a,b) for a,b in zip(m,k))
    assert all(flags)==match,(name,flags)
    assert contrast(v,n)==1 and simp(contrast(z,n)-d)==0
    # All models keep their W-dephased WAE state, even when coherent pair evidence differs.
    assert equal(r[:2*n,:2*n],t[:2*n,:2*n]) and equal(r[2*n:,2*n:],t[2*n:,2*n:])
    if name=='qutrit_blind':assert not equal(r,t)
    records[(name,p,swap,phase)]=(flags,d)
assert set(records)==set(keys) and len(records)==len(keys)
# Reject omitted, duplicate, substituted and wrong-valued certificate entries.
def valid(items):
    return len(items)==len(keys) and len(dict(items))==len(keys) and dict(items)==records
items=list(records.items()); assert valid(items)
assert not valid(items[:-1]); assert not valid(items[:-1]+items[:1]); assert not valid(items[:-1]+[(('bad',0,0,0),items[-1][1])]); assert not valid(items[:-1]+[(items[-1][0],((False,False,False),-1))])
print('72 canonical exact fixtures; two marginal methods agree; 4 corruption controls rejected')
for name in names:
    p=s.Rational(1,2); flags,d=records[(name,p,0,1)]
    print(f'{name}: WA,WE,AE match={flags}; D=1 vs {d}')
print('All W-dephased WAE matrices match; qutrit blind full coherent WAE differs.')
