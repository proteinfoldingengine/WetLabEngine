import sympy as s
I=s.I

def projector(v):
    v=s.Matrix(v)
    return v*v.H/(v.H*v)[0]

def coords(A):
    n=A.rows
    return list(map(s.simplify,[A[i,i] for i in range(n)]+[v for i in range(n) for j in range(i+1,n) for v in (s.re(A[i,j]),s.im(A[i,j]))]))

def closure(Ps):
    n=Ps[0].rows
    basis=[]; echelon={}
    def add(A):
        v=coords(A)
        for k,b in sorted(echelon.items()):
            c=v[k]
            if c: v=[s.expand(x-c*y) for x,y in zip(v,b)]
        k=next((k for k,x in enumerate(v) if x!=0),None)
        if k is None: return
        echelon[k]=[x/v[k] for x in v]; basis.append(A)
    for A in [s.eye(n)]+Ps: add(A)
    j=0
    while j<len(basis) and len(basis)<n*n:
        A=basis[j]
        for B in basis[:j+1]: add((A*B+B*A)/2)
        j+=1
    return basis

def audit(name, rays, expected, anchor=True):
    Ps=[projector(v) for v in rays]; n=Ps[0].rows
    h=s.Matrix(rays[0]); h=h/s.sqrt((h.H*h)[0]); P=Ps[0]; Q=s.eye(n)-P
    assert s.Matrix.hstack(*map(s.Matrix,rays)).rank()==n
    J=closure(Ps)
    T=s.Matrix.hstack(*[s.Matrix([s.re(x) for x in Q*A*h]+[s.im(x) for x in Q*A*h]) for A in J]).rank()
    cycles=[s.im(s.trace(P*A*B)).expand() for i,A in enumerate(Ps[1:]) for B in Ps[i+2:]]
    flag=any(x!=0 for x in cycles)
    assert (len(J),T,flag)==expected,(name,len(J),T,flag)
    if anchor:
        assert all(s.trace(P*A)>0 for A in Ps)
        assert (len(J),T)==((n*n,2*(n-1)) if flag else (n*(n+1)//2,n-1))
    # Identity fixes every projector and every computed comparison.
    assert all(s.eye(n)*A*s.eye(n)==A for A in J+Ps)
    print(name, 'Jordan_dim',len(J),'tangent_rank',T,'nonreal_anchor_triangle',flag)
    return Ps,J

h=(1,0,0); a=(2,1,0); y=(1,0,1); b=(1,I,I); z=(1,-I,I); zm=(1,-I,-I)
audit('original',[h,a,y,b,z],(9,4,True))
audit('mirror',[h,a,y,b,zm],(9,4,True))
audit('real3',[h,a,y,(1,1,1),(1,-1,1)],(6,2,False))
audit('real2',[(1,0),(1,1)],(3,1,False))
audit('complex2',[(1,0),(1,1),(1,I)],(4,2,True))
audit('real4',[(1,0,0,0),(1,1,0,0),(1,0,1,0),(1,0,0,1)],(10,3,False))
audit('complex4',[(1,0,0,0),(1,1,0,0),(1,0,1,0),(1,0,0,1),(1,I,0,0)],(16,6,True))
audit('conjugated_permuted_rephased',[tuple(I*x.conjugate() if hasattr(x,'conjugate') else I*x for x in v) for v in [h,zm,b,y,a]],(9,4,True))
audit('zero_anchor_overlap_control',[h,(1,1,0),(0,1,1),(0,1,I)],(9,4,False),anchor=False)
Ps,J=audit('conjugation_permutation_control',[(1,0),(1,1),(1,2*I),(1,-2*I)],(4,2,True))
assert Ps[2].conjugate()==Ps[3]
Delta=projector((1,I))-projector((1,-I))
assert Delta!=s.zeros(2)
assert all(s.trace((A+A.conjugate())*Delta)==0 for A in J)
print('PASS: conjugation-invariant effects cannot separate the imaginary antipodes; unrestricted Jordan effects can.')
print('PASS: exact rank, phase/permutation, premise-removal and stationary identity controls')
