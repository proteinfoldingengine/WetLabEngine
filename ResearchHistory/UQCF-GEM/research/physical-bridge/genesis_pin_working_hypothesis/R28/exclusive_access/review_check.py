"""Post-review check for Grok's marginal formula and scope controls. No external files."""
from itertools import combinations, permutations, product
from sympy import Matrix, Rational as Q, diag, eye, kronecker_product as kron, sqrt, zeros

if not __debug__:
    raise RuntimeError("run with assertions")


def trace_out_group(m,keep,sign):
    # Trace in the density matrix. Do not rely on the state-vector reshaping in verify.py.
    state=(eye(2**m)[:,0]+sign*eye(2**m)[:,-1])/sqrt(2)
    rho=state*state.H
    reduced=zeros(2**len(keep))
    def split(i):
        group=rest=0
        for bit in range(m):
            if bit in keep:
                group=2*group+((i>>bit)&1)
            else:
                rest=2*rest+((i>>bit)&1)
        return group,rest
    for i,j in product(range(2**m),repeat=2):
        u,s=split(i)
        v,t=split(j)
        if s==t:
            reduced[u,v]+=rho[i,j]
    return reduced


count=0
for m in (2,3,4,5):
    for k in range(1,m):
        target=zeros(2**k)
        target[0,0]=target[-1,-1]=Q(1,2)
        for keep in combinations(range(m),k):
            for sign in (-1,1):
                matrix=trace_out_group(m,keep,sign)
                assert matrix==target
                assert (matrix==eye(2**k)/2**k)==(k==1)
                count+=1
assert count==104
print("104 labelled reductions. Equal for both labels, maximally mixed only for k=1.")
for spec,r in [([Q(1,2),0,0,-Q(1,2)],0),([Q(1,2),0,-Q(1,4),-Q(1,4)],Q(1,4))]:
    assert max(abs(i+j)-(abs(i+k)+abs(j+l))/2 for i,j,k,l in permutations(spec))==Q(1,2)-r
u,v=diag(1,0,0),diag(1,0,1)
assert Matrix.hstack(*(t.reshape(9,1) for t in [eye(3),u,v])).rank()==3
s0,s1=[Matrix([[7,s*2],[s*2,1]])/8 for s in [1,-1]]
a0=diag(3*s0/4,s0/4)
a1=diag(s1/4,3*s1/4)
assert Q(1,2)+((a0-a1)*diag(1,1,0,0)).trace()/2==Q(3,4)
diff=kron(s0-s1,eye(2)/2)
for p,q in [(diag(1,1,0,0),0),(diag(1,0,1,0),Q(1,4))]:
    assert sum(a*b for a,b in (p*diff*p).eigenvals().items() if a>0)==q
print("Degenerate spectral examples, ambient tie, center readout and corner contrasts checked.")
