import sympy as s
from itertools import product
R=s.Rational
def ket(terms,d):
    v=s.zeros(4*d,1)
    for (x,a,e),c in terms: v[(2*x+a)*d+e]=c
    return v
def marginal(v,dims,keep):
    rest=[j for j in range(len(dims)) if j not in keep]
    K=list(product(*[range(dims[j]) for j in keep]))
    T=list(product(*[range(dims[j]) for j in rest]))
    def idx(k,t):
        z=[0]*len(dims)
        for j,b in zip(keep,k): z[j]=b
        for j,b in zip(rest,t): z[j]=b
        n=0
        for b,h in zip(z,dims): n=n*h+b
        return n
    M=s.Matrix([[v[idx(k,t)] for t in T] for k in K])
    direct=s.Matrix(len(K),len(K),lambda i,j:sum(v[idx(K[i],t)]*s.conjugate(v[idx(K[j],t)]) for t in T))
    assert (M*M.H-direct).applyfunc(s.simplify)==s.zeros(len(K))
    return direct.applyfunc(s.simplify)
def family(q,coherent):
    d=2 if coherent else 3
    u=s.sqrt(R(1,2)); c=s.sqrt((1-q)/2); b=s.sqrt(q/2)
    v0=ket([((0,0,0),u),((1,1,0 if coherent else 1),u)],d)
    v1=ket([((0,0,0 if coherent else 1),c),((1,1,0),c),((0,1,1 if coherent else 2),b),((1,0,1 if coherent else 2),-b if coherent else b)],d)
    return d,v0,v1
def check(q,coherent):
    d,v0,v1=family(q,coherent)
    v=v0.col_join(v1)/s.sqrt(2); dims=[2,2,2,d]
    assert s.simplify((v.H*v)[0])==1
    W=marginal(v,dims,[0])
    assert marginal(v,dims,[0,1])==s.kronecker_product(W,s.eye(2)/2)
    assert marginal(v,dims,[0,2])==s.kronecker_product(W,s.eye(2)/2)
    assert (W[0,1]==0)==(not coherent)
    E0=marginal(v0,[2,2,d],[2]); E1=marginal(v1,[2,2,d],[2])
    outside=1 if coherent else 2
    assert E0[outside,outside]==0 and E1[outside,outside]==q
    assert E0.is_diagonal() and E1.is_diagonal()
    assert sum(abs(E0[i,i]-E1[i,i]) for i in range(d))/2==q
    for w,sector in enumerate([v0,v1]):
        A=[]
        for x in range(2):
            t=sector[x*2*d:(x+1)*2*d,0]*s.sqrt(2)
            A.append(marginal(t,[2,d],[0]))
            assert marginal(t,[2,d],[1])[outside,outside]==(q if w else 0)
        delta=A[0]-A[1]
        assert delta.is_diagonal()
        assert sum(abs(delta[i,i]) for i in range(2))/2==(1-2*q if w else 1)
    # Covariant fixed relabel of both target and decoder; complement support unchanged.
    for fx,fa in product(range(2),repeat=2):
        perm=lambda z: s.Matrix([z[((x^fx)*2+(a^fa))*d+e] for x,a,e in product(range(2),range(2),range(d))])
        p0,p1=perm(v0),perm(v1)
        assert marginal(p0,[2,2,d],[2])==E0 and marginal(p1,[2,2,d],[2])==E1
        for x in range(2):
            t=p1[x*2*d:(x+1)*2*d,0]*s.sqrt(2)
            A=marginal(t,[2,d],[0])
            assert A[x^fx^fa,x^fx^fa]==1-q
    if q>0:
        # Dephasing keeps diagonal statistics but destroys nonzero global coherence.
        rho=v*v.H
        assert any(rho[i,j]!=0 for i in range(len(v)) for j in range(i+1,len(v)))
        assert rho!=s.diag(*rho.diagonal())
    assert (E1[outside,outside]==0)==(q==0)
for coherent in (False,True):
    for k in range(9): check(R(k,16),coherent)
# Removed product control: balanced X, blind A, same E, but WA product fails.
d=2; _,v0,_=family(R(0),True)
v1=ket([((x,a,0),R(1,2)) for x,a in product(range(2),repeat=2)],d)
v=v0.col_join(v1)/s.sqrt(2)
assert marginal(v,[2,2,2,d],[0,2])!=s.kronecker_product(marginal(v,[2,2,2,d],[0]),marginal(v,[2,2,2,d],[2]))
assert marginal(v0,[2,2,d],[2])==marginal(v1,[2,2,d],[2])
assert marginal(v1[:4,0]*s.sqrt(2),[2,d],[0])==marginal(v1[4:,0]*s.sqrt(2),[2,d],[0])
print("18 exact families; 72 fixed relabels; direct and coefficient marginal agreement; support certificate sharp; target-independent certificate in fixtures; duplicate and product-removal controls pass")
